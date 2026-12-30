#!/usr/bin/env python3

import yaml


def _normalize_version(version: str) -> str:
    """Normalize NetBox version strings to semver-like tokens.

    Examples:
        "4.1.11" -> "4.1.11"
        "4.1.11 (4.1)" -> "4.1.11"
    """
    return version.split()[0] if version else ""


def _apply_version_patches(data: dict) -> None:
    """Apply version-specific OpenAPI patches.

    This is intentionally structured to make it easy to add new patches per
    NetBox version without touching the generic transforms below.
    """
    version = _normalize_version(data.get("info", {}).get("version", ""))

    # NetBox 4.1.11 errata: nested Group objects inside NotificationGroup omit
    # user_count in API responses, but the OpenAPI spec marks it as required.
    # This causes generated clients to reject valid responses during unmarshal.
    if version == "4.1.11":
        schemas = data.get("components", {}).get("schemas", {})
        group_schema = schemas.get("Group")
        if group_schema and "required" in group_schema:
            if "user_count" in group_schema["required"]:
                group_schema["required"].remove("user_count")

# ---------------------------------------------------------------------------
# Shape normalisations (NetBox 4.2+)
#
# From NetBox 4.2 the schema describes several fields as unions (oneOf). The
# generator turns every union into a wrapper type and reuses the first wrapper
# it made for any later union of the same shape, so a prefix's tenant became
# NullableASNRangeRequestTenant: a name taken from an unrelated model, which
# moves whenever NetBox adds or reorders models. Each normalisation below
# replaces a union with the one member a client needs, so field types are plain
# Go types with stable names.
# ---------------------------------------------------------------------------

_SCHEMA_REF = "#/components/schemas/"

# Keys of a union that describe the field as a whole and are kept when the
# union is replaced by one of its members.
_FIELD_KEYS = ("description", "nullable", "readOnly", "writeOnly", "default", "title")


def _ref_name(member: dict):
    """The component name a union member refers to, directly or through a
    single-element allOf (the form NetBox uses for nullable references)."""
    if "$ref" in member:
        ref = member["$ref"]
    elif len(member.get("allOf", [])) == 1 and "$ref" in member["allOf"][0]:
        ref = member["allOf"][0]["$ref"]
    else:
        return None
    return ref[len(_SCHEMA_REF):] if ref.startswith(_SCHEMA_REF) else None


def _replace_union(node: dict, member: dict) -> None:
    """Replace the union in node with member, keeping node's field-level keys.
    The field is nullable if the union or the chosen member is."""
    kept = {k: node[k] for k in _FIELD_KEYS if k in node}
    nullable = node.get("nullable") or member.get("nullable")
    node.clear()
    node.update({k: v for k, v in member.items() if k != "nullable"})
    node.update(kept)
    if nullable:
        node["nullable"] = True


def _is_reference_union(members: list) -> bool:
    """oneOf[integer, <X>Request]: a related object, given by primary key or by
    a brief object NetBox looks up by its attributes."""
    if len(members) != 2:
        return False
    integer, obj = members
    return integer.get("type") == "integer" and (_ref_name(obj) or "").endswith("Request")


def _is_empty_string_union(members: list) -> bool:
    """oneOf[<constrained string>, string of length 0]: a string that must match
    a pattern or format, or be empty."""
    if len(members) != 2:
        return False
    value, empty = members
    return (value.get("type") == "string" and empty.get("type") == "string"
            and empty.get("maxLength") == 0 and len(empty) == 2)


def _normalize_unions(node) -> None:
    """Collapse the union shapes NetBox uses for fields, recursively.

    - Reference fields, oneOf[integer, Brief<X>Request], become the integer:
      a 64-bit primary key. Every NetBox release accepts a primary key for a
      related object, while the brief-object form is resolved by attributes
      such as name, which can be ambiguous.
    - Constrained-or-empty strings, oneOf[string with pattern or format,
      string of length 0], become a plain string with the same maximum length.
      The pattern is dropped: the generator would emit it as a validate tag
      that wrongly calls the allowed empty string invalid.
    """
    if isinstance(node, list):
        for item in node:
            _normalize_unions(item)
        return
    if not isinstance(node, dict):
        return
    members = node.get("oneOf")
    if isinstance(members, list):
        if _is_reference_union(members):
            _replace_union(node, {"type": "integer", "format": "int64"})
        elif _is_empty_string_union(members):
            value = {k: v for k, v in members[0].items() if k != "pattern"}
            _replace_union(node, value)
    for value in node.values():
        _normalize_unions(value)


def _single_object_writes(data: dict) -> None:
    """Describe list-endpoint POSTs as single-object creates.

    From NetBox 4.2 the POST body of a list endpoint is oneOf[object, array of
    objects], and its 400 response oneOf[field errors, bulk-operation error].
    The SDK creates one object per call (bulk updates and deletes keep their
    own array-bodied PUT, PATCH and DELETE operations), so the body becomes the
    object and the error the field-error map, as in NetBox 4.1.
    """
    for operations in data.get("paths", {}).values():
        post = operations.get("post") if isinstance(operations, dict) else None
        if not post:
            continue
        body = post.get("requestBody", {}).get("content", {}).get("application/json", {})
        members = body.get("schema", {}).get("oneOf")
        if (isinstance(members, list) and len(members) == 2 and "$ref" in members[0]
                and members[1].get("type") == "array"
                and members[1].get("items", {}).get("$ref") == members[0]["$ref"]):
            body["schema"] = members[0]
        error = (post.get("responses", {}).get("400", {}).get("content", {})
                 .get("application/json", {}).get("schema", {}))
        members = error.get("oneOf")
        if (isinstance(members, list) and len(members) == 2 and members[0].get("type") == "object"
                and members[1].get("$ref", "").endswith("/BulkOperationError")):
            error.clear()
            error.update(members[0])


def _referenced_schemas(data: dict) -> set:
    """Names of the component schemas reachable from the paths."""
    schemas = data.get("components", {}).get("schemas", {})
    seen, pending = set(), []

    def collect(node):
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str) and ref.startswith(_SCHEMA_REF):
                pending.append(ref[len(_SCHEMA_REF):])
            for value in node.values():
                collect(value)
        elif isinstance(node, list):
            for item in node:
                collect(item)

    collect(data.get("paths", {}))
    while pending:
        name = pending.pop()
        if name not in seen and name in schemas:
            seen.add(name)
            collect(schemas[name])
    return seen


def _drop_unused_brief_requests(data: dict) -> None:
    """Remove Brief<X>Request schemas nothing refers to any more.

    They describe the brief-object form of a reference, which
    _normalize_unions replaces with a primary key; left in, they would become
    models that no request uses. Only these schemas are removed: anything else
    unreferenced is kept, as NetBox defines it.
    """
    schemas = data.get("components", {}).get("schemas", {})
    used = _referenced_schemas(data)
    for name in [n for n in schemas if n.startswith("Brief") and n.endswith("Request") and n not in used]:
        del schemas[name]


def _normalize_info_version(data: dict) -> None:
    """Drop the netbox-docker suffix from info.version.

    Schemas fetched from a netbox-docker container report e.g.
    "4.7.7-Docker-5.1.2 (4.7)"; the SDK is generated from NetBox, not from the
    container, so this becomes "4.7.7 (4.7)".
    """
    info = data.get("info", {})
    version = info.get("version")
    if isinstance(version, str) and "-Docker-" in version:
        release, _, rest = version.partition("-Docker-")
        series = rest.partition(" ")[2]
        info["version"] = f"{release} {series}".strip()


_VARIANT_PREFIXES = ("Patched", "Bulk", "Writable", "Brief")


def _model_base(name: str) -> str:
    """The model a schema is a variant of: PatchedBulkPrefixRequest,
    WritablePrefixRequest, BriefPrefix and Prefix all give Prefix. NetBox
    before 4.7 called the full device and virtual machine models
    DeviceWithConfigContext and VirtualMachineWithConfigContext; those give
    Device and VirtualMachine, so enum names do not change between releases."""
    stripped = True
    while stripped:
        stripped = False
        for prefix in _VARIANT_PREFIXES:
            if name.startswith(prefix) and len(name) > len(prefix) and name[len(prefix)].isupper():
                name, stripped = name[len(prefix):], True
    if name.endswith("Request") and name != "Request":
        name = name[:-len("Request")]
    if name.endswith("WithConfigContext") and name != "WithConfigContext":
        name = name[:-len("WithConfigContext")]
    return name


def _pascal(field: str) -> str:
    """distance_unit -> DistanceUnit, as the generator names fields."""
    return "".join(part[:1].upper() + part[1:] for part in field.split("_") if part)


def _enum_slot(prop):
    """Where a property holds a choice enum, as (container, key): a request
    field (the property itself), a response field ({value, label}: its value),
    or a list of choices (its items). None for any other property."""
    if not isinstance(prop, dict):
        return None
    if "enum" in prop and prop.get("type") in ("string", "integer"):
        return prop, None
    if prop.get("type") == "object":
        value = (prop.get("properties") or {}).get("value")
        if isinstance(value, dict) and "enum" in value and value.get("type") in ("string", "integer"):
            return prop["properties"], "value"
    if prop.get("type") == "array":
        items = prop.get("items")
        if isinstance(items, dict) and "enum" in items and items.get("type") in ("string", "integer"):
            return prop, "items"
    return None


def _hoist_choice_enums(data: dict) -> None:
    """Give each choice field one shared, predictably named enum type.

    NetBox repeats a field's choices inline in every variant of its model
    (Prefix, PrefixRequest, WritablePrefixRequest, PatchedWritablePrefixRequest,
    BulkPrefixRequest, ...). The generator would make an enum type per copy, or,
    reusing identical copies, name the shared type after whichever schema came
    first: WritableWirelessLinkRequest.status became BulkCableRequestStatus.

    Here each (model, field) gets one component schema, <Model><Field>Value
    (PrefixStatusValue), used by every variant's request field, response
    value and choice list. The variants differ at most in whether the blank
    choice "" is listed, so the type lists every value any variant allows, in
    first-seen order. Enum types decode values they do not list (see
    utils/templates/README.md), so a wider list never rejects a response.
    """
    schemas = data.get("components", {}).get("schemas", {})
    groups = {}
    for name in sorted(schemas):
        for field, prop in sorted((schemas[name].get("properties") or {}).items()):
            slot = _enum_slot(prop)
            if slot is not None:
                groups.setdefault((_model_base(name), field), []).append(slot)

    for (model, field), slots in sorted(groups.items()):
        enums = [container[key] if key else container for container, key in slots]
        if len({e["type"] for e in enums}) != 1:
            continue  # mixed types: leave each copy as NetBox defines it
        target = model + _pascal(field) + "Value"
        if target in schemas:
            raise ValueError(f"fix-spec: enum name {target} for {model}.{field} is already a schema")
        values = []
        for e in enums:
            values.extend(v for v in e["enum"] if v is not None and v not in values)
        hoisted = {"type": enums[0]["type"], "enum": values}
        described = next((e for e in enums if "description" in e), None)
        if described:
            hoisted["description"] = described["description"]
        schemas[target] = hoisted

        ref = {"$ref": _SCHEMA_REF + target}
        for container, key in slots:
            if key:
                # Response value or list items: the nullability, if any, is on
                # the enclosing property.
                container[key] = dict(ref)
                continue
            kept = {k: container[k] for k in ("description", "readOnly", "writeOnly") if k in container}
            nullable = container.get("nullable") or None in container["enum"]
            container.clear()
            if nullable:
                container.update({"allOf": [dict(ref)], "nullable": True})
            else:
                container.update(ref)
            container.update(kept)


# Schema keywords whose value maps names chosen by NetBox to schemas. Those names
# can equal any keyword, so they must never be treated as one.
_NAME_MAPS = ("properties", "patternProperties", "definitions", "$defs", "dependentSchemas")

# Schema keywords whose value is data, not a schema.
_DATA_KEYS = ("default", "enum", "const", "example", "examples", "required", "discriminator")


def _strip_titles(data: dict) -> None:
    """Remove "title" below the top level of each component schema, and from
    operation parameters.

    Titles are display text, but the generator names inline enums after them
    and numbers the clashes (AuthenticationType1 ... AuthenticationType8, or
    RackFace and RackFace1 for the face and face__n filters), so a type's name
    would depend on schema order. Without titles, inline types are named after
    their schema and field, or operation and parameter. Fields that are
    themselves called "title" are kept.
    """
    def strip(schema):
        """Remove the title of a schema object and of the schemas inside it."""
        if isinstance(schema, list):
            for item in schema:
                strip(item)
        elif isinstance(schema, dict):
            schema.pop("title", None)
            strip_below(schema)

    def strip_below(schema):
        for key, value in schema.items():
            if key in _NAME_MAPS and isinstance(value, dict):
                # The keys are names (a contact has a field called "title"),
                # so only the schemas they map to are cleaned.
                for named in value.values():
                    strip(named)
            elif key not in _DATA_KEYS:
                strip(value)

    for schema in data.get("components", {}).get("schemas", {}).values():
        if isinstance(schema, dict):
            strip_below(schema)
    for operations in data.get("paths", {}).values():
        if isinstance(operations, dict):
            for operation in operations.values():
                if isinstance(operation, dict):
                    strip(operation.get("parameters", []))


# Fields the request models always send, even when nil (encoded as null): the
# only way to clear them. Read by the model_simple.mustache override as the
# x-go-always-serialize extension.
ALWAYS_SERIALIZE = {
    # A custom field's default is cleared by sending "default": null.
    "CustomFieldRequest": ["default"],
    "WritableCustomFieldRequest": ["default"],
    "PatchedWritableCustomFieldRequest": ["default"],
}


def _mark_always_serialize(data: dict) -> None:
    schemas = data.get("components", {}).get("schemas", {})
    for name, fields in ALWAYS_SERIALIZE.items():
        for field in fields:
            prop = schemas.get(name, {}).get("properties", {}).get(field)
            if prop is not None:
                prop["x-go-always-serialize"] = True


SPEC_PATH = '../api/openapi.yaml'


def transform(data: dict) -> None:
    """Apply all go-netbox fixes to a loaded NetBox OpenAPI document, in place.

    The order matters: version-specific errata first, then the shape
    normalisations, then the generic schema fixes, then the
    Device/DeviceWithConfigContext merge (a no-op from NetBox 4.2, whose schema
    already calls it Device). Kept as a function so
    utils/test_fix_spec.py can exercise each fix on small synthetic schemas.
    """
    # Apply version-specific patches first (if any)
    _apply_version_patches(data)

    # Shape normalisations, before the per-field fixes below see the fields.
    _normalize_info_version(data)
    _normalize_unions(data.get("components", {}).get("schemas", {}))
    _normalize_unions(data.get("paths", {}))
    _single_object_writes(data)
    _drop_unused_brief_requests(data)
    _strip_titles(data)
    _hoist_choice_enums(data)
    _mark_always_serialize(data)

    # Traverse schemas
    if 'components' in data and 'schemas' in data['components']:
        for component_name, schema in data['components']['schemas'].items():
            if 'properties' in schema:
                # Remove "null" item from nullable enums
                for name, prop in schema['properties'].items():
                    if 'enum' in prop and None in prop['enum']:
                        prop['enum'].remove(None)
                    if 'properties' in prop and 'value' in prop['properties'] and 'enum' in prop['properties']['value'] and None in prop['properties']['value']['enum']:
                        prop['properties']['value']['enum'].remove(None)

                # Fix nullable types
                nullable_types = [
                    'parent_device',
                    'primary_ip',
                ]

                for ntype in nullable_types:
                    if ntype in schema['properties']:
                        schema['properties'][ntype]['nullable'] = True

                # Fix non-nullable types
                # See: https://github.com/OpenAPITools/openapi-generator/issues/18006
                non_nullable_types = [
                    'front_image',
                    'rear_image',
                ]

                for ntype in non_nullable_types:
                    if ntype in schema['properties']:
                        if schema['properties'][ntype]['format'] == 'binary':
                            if 'nullable' in schema['properties'][ntype]:
                                schema['properties'][ntype].pop('nullable')

                # Make display_url, created, last_updated, and updated optional globally
                # These fields are read-only and often cause validation issues during import or when nested
                optional_fields = ['display_url', 'created', 'last_updated', 'updated']
                if 'required' in schema:
                    for field in optional_fields:
                        if field in schema['required']:
                            schema['required'].remove(field)

                change_type = {
                    "BriefCustomFieldChoiceSet": {
                        "choices_count": "integer"
                    },
                    "CustomFieldChoiceSet": {
                        "choices_count": "integer"
                    }
                }

                if component_name in change_type.keys():
                    for propertie in change_type[component_name].keys():
                        schema['properties'][propertie]['type'] = change_type[component_name][propertie]

                if 'required' in schema:
                    non_required = {
                        "BriefManufacturer": ["devicetype_count"],
                        "BriefRIR": ["aggregate_count"],
                        "RIR": ["aggregate_count"],
                        "ASN": ["created", "last_updated", "site_count", "provider_count"],
                        "BriefRackRole": ["rack_count"],
                        "RackRole": ["rack_count"],
                        # InventoryItemRole - inventoryitem_count is computed
                        "InventoryItemRole": ["inventoryitem_count"],
                        "BriefInventoryItemRole": ["inventoryitem_count"],
                        "BriefClusterType": ["cluster_count"],
                        "ClusterType": ["cluster_count"],
                        "BriefClusterGroup": ["cluster_count"],
                        "ClusterGroup": ["cluster_count"],
                        "BriefCluster": ["virtualmachine_count"],
                        "Cluster": ["virtualmachine_count", "device_count"],
                        "VirtualMachineWithConfigContext": ["config_context"],
                        "VMInterface": ["l2vpn_termination", "count_ipaddresses", "count_fhrp_groups"],
                        "BriefDeviceRole": ["device_count", "virtualmachine_count"],
                        "DeviceRole": ["device_count", "virtualmachine_count"],
                        "BriefPlatform": ["device_count", "virtualmachine_count"],
                        "BriefVRF": ["prefix_count"],
                        "VRF": ["ipaddress_count", "prefix_count"],
                        "BriefVLANGroup": ["vlan_count", "utilization"],
                        "VLANGroup": ["vlan_count", "utilization"],
                        # Role (IPAM Role) - prefix_count and vlan_count are computed
                        "Role": ["prefix_count", "vlan_count"],
                        "VLAN": ["l2vpn_termination", "created", "last_updated", "prefix_count"],
                        "BriefRole": ["prefix_count", "vlan_count"],
                        # IPAM resources - Prefix and IP Address computed fields
                        "Prefix": ["children", "_depth"],
                        "IPAddress": [],
                        # Tenant and related models - count fields not returned on create/update
                        "Tenant": ["circuit_count", "device_count", "ipaddress_count", "prefix_count", 
                                   "rack_count", "site_count", "virtualmachine_count", "vlan_count", 
                                   "vrf_count", "cluster_count"],
                        "TenantGroup": ["tenant_count"],
                        "Site": ["circuit_count", "device_count", "prefix_count", "rack_count", 
                                 "virtualmachine_count", "vlan_count", "display_url"],
                        "SiteGroup": ["site_count"],
                        # Manufacturer and Platform - count fields not returned on create/update
                        "Manufacturer": ["devicetype_count", "inventoryitem_count", "platform_count"],
                        "Platform": ["device_count", "virtualmachine_count"],
                        # Rack and related - count fields not returned on create/update
                        "Rack": ["device_count", "powerfeed_count"],
                        # DeviceType - count fields not returned on create/update
                        "DeviceType": ["device_count", "console_port_template_count", 
                                       "console_server_port_template_count", "power_port_template_count",
                                       "power_outlet_template_count", "interface_template_count",
                                       "front_port_template_count", "rear_port_template_count",
                                       "device_bay_template_count", "module_bay_template_count",
                                       "inventory_item_template_count"],
                        # DeviceWithConfigContext - count fields and computed fields not returned on create/update
                        "DeviceWithConfigContext": ["config_context"],
                        # Brief models - count fields not returned when nested in other responses
                        "BriefDeviceType": ["device_count"],
                        "BriefDeviceRole": ["device_count", "virtualmachine_count"],
                        "BriefSite": ["circuit_count", "device_count", "prefix_count", "rack_count", 
                                      "virtualmachine_count", "vlan_count", "display_url"],
                        "BriefRack": ["device_count"],
                        "BriefPlatform": ["device_count", "virtualmachine_count"],
                        "BriefLocation": ["rack_count", "device_count"],
                        "BriefTenant": ["circuit_count", "device_count", "ipaddress_count", "prefix_count",
                                        "rack_count", "site_count", "virtualmachine_count", "vlan_count", 
                                        "vrf_count", "cluster_count"],
                        # Interface - cable_end returns empty string when no cable is connected
                        # The OpenAPI spec marks it as required, but Netbox returns "" which fails validation
                        "Interface": ["cable_end"],
                        # Console ports, console server ports, power ports, power outlets - same cable_end issue
                        "ConsolePort": ["cable_end"],
                        "ConsoleServerPort": ["cable_end"],
                        "PowerPort": ["cable_end"],
                        "PowerOutlet": ["cable_end"],
                        "FrontPort": ["cable_end"],
                        "RearPort": ["cable_end"],
                        # Circuit terminations also have cable_end issue
                        "CircuitTermination": ["cable_end"],
                        # Circuit-related models - circuit_count is computed and not returned on create/update
                        "CircuitType": ["circuit_count"],
                        "BriefCircuitType": ["circuit_count"],
                        "Provider": ["circuit_count"],
                        "BriefProvider": ["circuit_count"],
                        "CircuitGroup": ["circuit_count"],
                        "BriefCircuitGroup": ["circuit_count"],
                        # ConfigContext - data_path/data_file/data_synced are only populated when using data source
                        "ConfigContext": ["data_path", "data_file", "data_synced"],
                        # ConfigTemplate - data_path/data_file/data_synced are only populated when using data source
                        "ConfigTemplate": ["data_path", "data_file", "data_synced"],
                        # ExportTemplate - data_path/data_file/data_synced are only populated when using data source
                        "ExportTemplate": ["data_path", "data_file", "data_synced"],
                        # PowerPanel - powerfeed_count is not returned on create
                        "PowerPanel": ["powerfeed_count"],
                        "BriefPowerPanel": ["powerfeed_count"],
                        # PowerFeed - cable_end returns empty string when no cable is connected
                        "PowerFeed": ["cable_end"],
                        # ModuleBay - device validation fails due to empty string comparison bug in generated code
                        "ModuleBay": ["device"],
                        # BriefModule - device and module_bay are not returned in all contexts (e.g., installed_module in ModuleBay)
                        "BriefModule": ["device", "module_bay"],
                        # ConfigContext - display_url is computed and causes validation issues
                        "ConfigContext": ["data_path", "data_file", "data_synced"],
                        # ASNRange - asn_count is computed and not returned on create/retrieve
                        "ASNRange": ["asn_count"],
                        # VPN models - display_url is computed and causes validation issues
                        # IKEProposal/IPSecProposal are also nested in policy responses where some fields may be omitted
                        "IKEProposal": ["display_url", "authentication_method", "encryption_algorithm", "authentication_algorithm", "group", "created", "last_updated"],
                        "IKEPolicy": ["display_url"],
                        "IPSecProposal": ["display_url", "encryption_algorithm", "authentication_algorithm", "created", "last_updated"],
                        "IPSecPolicy": ["display_url"],
                        "IPSecProfile": ["display_url"],
                        # Tunnel - terminations_count is computed and not returned on create/update
                        "Tunnel": ["terminations_count"],
                        # TunnelGroup - tunnel_count is computed and not returned on create/update
                        "TunnelGroup": ["tunnel_count"],
                        "BriefTunnelGroup": ["tunnel_count"],
                        # VirtualDeviceContext - interface_count is computed and not always returned
                        "VirtualDeviceContext": ["interface_count"],
                    }

                    if component_name in non_required.keys():
                        for r in non_required[component_name]:
                            if r in schema['required']:
                                schema['required'].remove(r)


    # Merge Device and DeviceWithConfigContext
    # We want to use DeviceWithConfigContext everywhere, but call it Device
    if 'components' in data and 'schemas' in data['components']:
        if 'Device' in data['components']['schemas'] and 'DeviceWithConfigContext' in data['components']['schemas']:
            # Replace Device with DeviceWithConfigContext
            data['components']['schemas']['Device'] = data['components']['schemas']['DeviceWithConfigContext']
            # Delete DeviceWithConfigContext
            del data['components']['schemas']['DeviceWithConfigContext']

            # Update references
            def update_refs(obj):
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if k == '$ref' and v == '#/components/schemas/DeviceWithConfigContext':
                            obj[k] = '#/components/schemas/Device'
                        else:
                            update_refs(v)
                elif isinstance(obj, list):
                    for item in obj:
                        update_refs(item)

            update_refs(data)


def main(spec_path: str = SPEC_PATH) -> None:
    """Rewrite the spec at spec_path (api/openapi.yaml by default) in place."""
    with open(spec_path, 'r') as file:
        data = yaml.load(file, Loader=yaml.CSafeLoader)
    transform(data)
    with open(spec_path, 'w') as file:
        yaml.dump(data, file, Dumper=yaml.CDumper, sort_keys=False)


if __name__ == '__main__':
    main()
