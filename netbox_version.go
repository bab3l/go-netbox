// Package netbox is a client for the NetBox REST API, generated from the
// OpenAPI schema of the NetBox release named by NetBoxVersion.
package netbox

// This file is maintained by hand: the generator does not create or purge it.
// TestNetBoxVersionMatchesSpec keeps it in step with api/openapi.yaml, so a
// regeneration against another NetBox release fails the tests until these
// constants are updated.

// NetBoxVersion is the NetBox release whose OpenAPI schema this SDK was
// generated from. It is the only NetBox version the SDK is tested against.
const NetBoxVersion = "4.1.11"

// NetBoxSeries is the major.minor NetBox series of NetBoxVersion. API changes
// within a series are backwards compatible, so a NetBox server reporting this
// series is expected to work with the SDK.
const NetBoxSeries = "4.1"
