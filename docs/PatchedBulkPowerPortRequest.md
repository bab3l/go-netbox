# PatchedBulkPowerPortRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Device** | Pointer to **int64** |  | [optional] 
**Module** | Pointer to **NullableInt64** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Label** | Pointer to **string** | Physical label | [optional] 
**Type** | Pointer to [**NullablePowerPortTypeValue**](PowerPortTypeValue.md) | * &#x60;iec-60320-c6&#x60; - C6 * &#x60;iec-60320-c8&#x60; - C8 * &#x60;iec-60320-c14&#x60; - C14 * &#x60;iec-60320-c16&#x60; - C16 * &#x60;iec-60320-c18&#x60; - C18 * &#x60;iec-60320-c20&#x60; - C20 * &#x60;iec-60320-c22&#x60; - C22 * &#x60;iec-60309-p-n-e-4h&#x60; - P+N+E 4H * &#x60;iec-60309-p-n-e-6h&#x60; - P+N+E 6H * &#x60;iec-60309-p-n-e-9h&#x60; - P+N+E 9H * &#x60;iec-60309-2p-e-4h&#x60; - 2P+E 4H * &#x60;iec-60309-2p-e-6h&#x60; - 2P+E 6H * &#x60;iec-60309-2p-e-9h&#x60; - 2P+E 9H * &#x60;iec-60309-3p-e-4h&#x60; - 3P+E 4H * &#x60;iec-60309-3p-e-6h&#x60; - 3P+E 6H * &#x60;iec-60309-3p-e-9h&#x60; - 3P+E 9H * &#x60;iec-60309-3p-n-e-4h&#x60; - 3P+N+E 4H * &#x60;iec-60309-3p-n-e-6h&#x60; - 3P+N+E 6H * &#x60;iec-60309-3p-n-e-9h&#x60; - 3P+N+E 9H * &#x60;iec-60906-1&#x60; - IEC 60906-1 * &#x60;nbr-14136-10a&#x60; - 2P+T 10A (NBR 14136) * &#x60;nbr-14136-20a&#x60; - 2P+T 20A (NBR 14136) * &#x60;nema-1-15p&#x60; - NEMA 1-15P * &#x60;nema-5-15p&#x60; - NEMA 5-15P * &#x60;nema-5-20p&#x60; - NEMA 5-20P * &#x60;nema-5-30p&#x60; - NEMA 5-30P * &#x60;nema-5-50p&#x60; - NEMA 5-50P * &#x60;nema-6-15p&#x60; - NEMA 6-15P * &#x60;nema-6-20p&#x60; - NEMA 6-20P * &#x60;nema-6-30p&#x60; - NEMA 6-30P * &#x60;nema-6-50p&#x60; - NEMA 6-50P * &#x60;nema-10-30p&#x60; - NEMA 10-30P * &#x60;nema-10-50p&#x60; - NEMA 10-50P * &#x60;nema-14-20p&#x60; - NEMA 14-20P * &#x60;nema-14-30p&#x60; - NEMA 14-30P * &#x60;nema-14-50p&#x60; - NEMA 14-50P * &#x60;nema-14-60p&#x60; - NEMA 14-60P * &#x60;nema-15-15p&#x60; - NEMA 15-15P * &#x60;nema-15-20p&#x60; - NEMA 15-20P * &#x60;nema-15-30p&#x60; - NEMA 15-30P * &#x60;nema-15-50p&#x60; - NEMA 15-50P * &#x60;nema-15-60p&#x60; - NEMA 15-60P * &#x60;nema-l1-15p&#x60; - NEMA L1-15P * &#x60;nema-l5-15p&#x60; - NEMA L5-15P * &#x60;nema-l5-20p&#x60; - NEMA L5-20P * &#x60;nema-l5-30p&#x60; - NEMA L5-30P * &#x60;nema-l5-50p&#x60; - NEMA L5-50P * &#x60;nema-l6-15p&#x60; - NEMA L6-15P * &#x60;nema-l6-20p&#x60; - NEMA L6-20P * &#x60;nema-l6-30p&#x60; - NEMA L6-30P * &#x60;nema-l6-50p&#x60; - NEMA L6-50P * &#x60;nema-l10-30p&#x60; - NEMA L10-30P * &#x60;nema-l14-20p&#x60; - NEMA L14-20P * &#x60;nema-l14-30p&#x60; - NEMA L14-30P * &#x60;nema-l14-50p&#x60; - NEMA L14-50P * &#x60;nema-l14-60p&#x60; - NEMA L14-60P * &#x60;nema-l15-20p&#x60; - NEMA L15-20P * &#x60;nema-l15-30p&#x60; - NEMA L15-30P * &#x60;nema-l15-50p&#x60; - NEMA L15-50P * &#x60;nema-l15-60p&#x60; - NEMA L15-60P * &#x60;nema-l21-20p&#x60; - NEMA L21-20P * &#x60;nema-l21-30p&#x60; - NEMA L21-30P * &#x60;nema-l22-20p&#x60; - NEMA L22-20P * &#x60;nema-l22-30p&#x60; - NEMA L22-30P * &#x60;cs6361c&#x60; - CS6361C * &#x60;cs6365c&#x60; - CS6365C * &#x60;cs8165c&#x60; - CS8165C * &#x60;cs8265c&#x60; - CS8265C * &#x60;cs8365c&#x60; - CS8365C * &#x60;cs8465c&#x60; - CS8465C * &#x60;ita-c&#x60; - ITA Type C (CEE 7/16) * &#x60;ita-e&#x60; - ITA Type E (CEE 7/6) * &#x60;ita-f&#x60; - ITA Type F (CEE 7/4) * &#x60;ita-ef&#x60; - ITA Type E/F (CEE 7/7) * &#x60;ita-g&#x60; - ITA Type G (BS 1363) * &#x60;ita-h&#x60; - ITA Type H * &#x60;ita-i&#x60; - ITA Type I * &#x60;ita-j&#x60; - ITA Type J * &#x60;ita-k&#x60; - ITA Type K * &#x60;ita-l&#x60; - ITA Type L (CEI 23-50) * &#x60;ita-m&#x60; - ITA Type M (BS 546) * &#x60;ita-n&#x60; - ITA Type N * &#x60;ita-o&#x60; - ITA Type O * &#x60;usb-a&#x60; - USB Type A * &#x60;usb-b&#x60; - USB Type B * &#x60;usb-c&#x60; - USB Type C * &#x60;usb-mini-a&#x60; - USB Mini A * &#x60;usb-mini-b&#x60; - USB Mini B * &#x60;usb-micro-a&#x60; - USB Micro A * &#x60;usb-micro-b&#x60; - USB Micro B * &#x60;usb-micro-ab&#x60; - USB Micro AB * &#x60;usb-3-b&#x60; - USB 3.0 Type B * &#x60;usb-3-micro-b&#x60; - USB 3.0 Micro B * &#x60;molex-micro-fit-1x2&#x60; - Molex Micro-Fit 1x2 * &#x60;molex-micro-fit-2x2&#x60; - Molex Micro-Fit 2x2 * &#x60;molex-micro-fit-2x3&#x60; - Molex Micro-Fit 2x3 * &#x60;molex-micro-fit-2x4&#x60; - Molex Micro-Fit 2x4 * &#x60;dc-terminal&#x60; - DC Terminal * &#x60;saf-d-grid&#x60; - Saf-D-Grid * &#x60;neutrik-powercon-20&#x60; - Neutrik powerCON (20A) * &#x60;neutrik-powercon-32&#x60; - Neutrik powerCON (32A) * &#x60;neutrik-powercon-true1&#x60; - Neutrik powerCON TRUE1 * &#x60;neutrik-powercon-true1-top&#x60; - Neutrik powerCON TRUE1 TOP * &#x60;ubiquiti-smartpower&#x60; - Ubiquiti SmartPower * &#x60;hardwired&#x60; - Hardwired * &#x60;other&#x60; - Other | [optional] 
**MaximumDraw** | Pointer to **NullableInt32** | Maximum power draw (watts) | [optional] 
**AllocatedDraw** | Pointer to **NullableInt32** | Allocated power draw (watts) | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**MarkConnected** | Pointer to **bool** | Treat as if a cable is connected | [optional] 
**Owner** | Pointer to **NullableInt64** |  | [optional] 
**Tags** | Pointer to [**[]NestedTagRequest**](NestedTagRequest.md) |  | [optional] 
**CustomFields** | Pointer to **map[string]interface{}** |  | [optional] 

## Methods

### NewPatchedBulkPowerPortRequest

`func NewPatchedBulkPowerPortRequest(id int64, ) *PatchedBulkPowerPortRequest`

NewPatchedBulkPowerPortRequest instantiates a new PatchedBulkPowerPortRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewPatchedBulkPowerPortRequestWithDefaults

`func NewPatchedBulkPowerPortRequestWithDefaults() *PatchedBulkPowerPortRequest`

NewPatchedBulkPowerPortRequestWithDefaults instantiates a new PatchedBulkPowerPortRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *PatchedBulkPowerPortRequest) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *PatchedBulkPowerPortRequest) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *PatchedBulkPowerPortRequest) SetId(v int64)`

SetId sets Id field to given value.


### GetDevice

`func (o *PatchedBulkPowerPortRequest) GetDevice() int64`

GetDevice returns the Device field if non-nil, zero value otherwise.

### GetDeviceOk

`func (o *PatchedBulkPowerPortRequest) GetDeviceOk() (*int64, bool)`

GetDeviceOk returns a tuple with the Device field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDevice

`func (o *PatchedBulkPowerPortRequest) SetDevice(v int64)`

SetDevice sets Device field to given value.

### HasDevice

`func (o *PatchedBulkPowerPortRequest) HasDevice() bool`

HasDevice returns a boolean if a field has been set.

### GetModule

`func (o *PatchedBulkPowerPortRequest) GetModule() int64`

GetModule returns the Module field if non-nil, zero value otherwise.

### GetModuleOk

`func (o *PatchedBulkPowerPortRequest) GetModuleOk() (*int64, bool)`

GetModuleOk returns a tuple with the Module field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetModule

`func (o *PatchedBulkPowerPortRequest) SetModule(v int64)`

SetModule sets Module field to given value.

### HasModule

`func (o *PatchedBulkPowerPortRequest) HasModule() bool`

HasModule returns a boolean if a field has been set.

### SetModuleNil

`func (o *PatchedBulkPowerPortRequest) SetModuleNil(b bool)`

 SetModuleNil sets the value for Module to be an explicit nil

### UnsetModule
`func (o *PatchedBulkPowerPortRequest) UnsetModule()`

UnsetModule ensures that no value is present for Module, not even an explicit nil
### GetName

`func (o *PatchedBulkPowerPortRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *PatchedBulkPowerPortRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *PatchedBulkPowerPortRequest) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *PatchedBulkPowerPortRequest) HasName() bool`

HasName returns a boolean if a field has been set.

### GetLabel

`func (o *PatchedBulkPowerPortRequest) GetLabel() string`

GetLabel returns the Label field if non-nil, zero value otherwise.

### GetLabelOk

`func (o *PatchedBulkPowerPortRequest) GetLabelOk() (*string, bool)`

GetLabelOk returns a tuple with the Label field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLabel

`func (o *PatchedBulkPowerPortRequest) SetLabel(v string)`

SetLabel sets Label field to given value.

### HasLabel

`func (o *PatchedBulkPowerPortRequest) HasLabel() bool`

HasLabel returns a boolean if a field has been set.

### GetType

`func (o *PatchedBulkPowerPortRequest) GetType() PowerPortTypeValue`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *PatchedBulkPowerPortRequest) GetTypeOk() (*PowerPortTypeValue, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *PatchedBulkPowerPortRequest) SetType(v PowerPortTypeValue)`

SetType sets Type field to given value.

### HasType

`func (o *PatchedBulkPowerPortRequest) HasType() bool`

HasType returns a boolean if a field has been set.

### SetTypeNil

`func (o *PatchedBulkPowerPortRequest) SetTypeNil(b bool)`

 SetTypeNil sets the value for Type to be an explicit nil

### UnsetType
`func (o *PatchedBulkPowerPortRequest) UnsetType()`

UnsetType ensures that no value is present for Type, not even an explicit nil
### GetMaximumDraw

`func (o *PatchedBulkPowerPortRequest) GetMaximumDraw() int32`

GetMaximumDraw returns the MaximumDraw field if non-nil, zero value otherwise.

### GetMaximumDrawOk

`func (o *PatchedBulkPowerPortRequest) GetMaximumDrawOk() (*int32, bool)`

GetMaximumDrawOk returns a tuple with the MaximumDraw field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMaximumDraw

`func (o *PatchedBulkPowerPortRequest) SetMaximumDraw(v int32)`

SetMaximumDraw sets MaximumDraw field to given value.

### HasMaximumDraw

`func (o *PatchedBulkPowerPortRequest) HasMaximumDraw() bool`

HasMaximumDraw returns a boolean if a field has been set.

### SetMaximumDrawNil

`func (o *PatchedBulkPowerPortRequest) SetMaximumDrawNil(b bool)`

 SetMaximumDrawNil sets the value for MaximumDraw to be an explicit nil

### UnsetMaximumDraw
`func (o *PatchedBulkPowerPortRequest) UnsetMaximumDraw()`

UnsetMaximumDraw ensures that no value is present for MaximumDraw, not even an explicit nil
### GetAllocatedDraw

`func (o *PatchedBulkPowerPortRequest) GetAllocatedDraw() int32`

GetAllocatedDraw returns the AllocatedDraw field if non-nil, zero value otherwise.

### GetAllocatedDrawOk

`func (o *PatchedBulkPowerPortRequest) GetAllocatedDrawOk() (*int32, bool)`

GetAllocatedDrawOk returns a tuple with the AllocatedDraw field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAllocatedDraw

`func (o *PatchedBulkPowerPortRequest) SetAllocatedDraw(v int32)`

SetAllocatedDraw sets AllocatedDraw field to given value.

### HasAllocatedDraw

`func (o *PatchedBulkPowerPortRequest) HasAllocatedDraw() bool`

HasAllocatedDraw returns a boolean if a field has been set.

### SetAllocatedDrawNil

`func (o *PatchedBulkPowerPortRequest) SetAllocatedDrawNil(b bool)`

 SetAllocatedDrawNil sets the value for AllocatedDraw to be an explicit nil

### UnsetAllocatedDraw
`func (o *PatchedBulkPowerPortRequest) UnsetAllocatedDraw()`

UnsetAllocatedDraw ensures that no value is present for AllocatedDraw, not even an explicit nil
### GetDescription

`func (o *PatchedBulkPowerPortRequest) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *PatchedBulkPowerPortRequest) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *PatchedBulkPowerPortRequest) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *PatchedBulkPowerPortRequest) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetMarkConnected

`func (o *PatchedBulkPowerPortRequest) GetMarkConnected() bool`

GetMarkConnected returns the MarkConnected field if non-nil, zero value otherwise.

### GetMarkConnectedOk

`func (o *PatchedBulkPowerPortRequest) GetMarkConnectedOk() (*bool, bool)`

GetMarkConnectedOk returns a tuple with the MarkConnected field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMarkConnected

`func (o *PatchedBulkPowerPortRequest) SetMarkConnected(v bool)`

SetMarkConnected sets MarkConnected field to given value.

### HasMarkConnected

`func (o *PatchedBulkPowerPortRequest) HasMarkConnected() bool`

HasMarkConnected returns a boolean if a field has been set.

### GetOwner

`func (o *PatchedBulkPowerPortRequest) GetOwner() int64`

GetOwner returns the Owner field if non-nil, zero value otherwise.

### GetOwnerOk

`func (o *PatchedBulkPowerPortRequest) GetOwnerOk() (*int64, bool)`

GetOwnerOk returns a tuple with the Owner field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOwner

`func (o *PatchedBulkPowerPortRequest) SetOwner(v int64)`

SetOwner sets Owner field to given value.

### HasOwner

`func (o *PatchedBulkPowerPortRequest) HasOwner() bool`

HasOwner returns a boolean if a field has been set.

### SetOwnerNil

`func (o *PatchedBulkPowerPortRequest) SetOwnerNil(b bool)`

 SetOwnerNil sets the value for Owner to be an explicit nil

### UnsetOwner
`func (o *PatchedBulkPowerPortRequest) UnsetOwner()`

UnsetOwner ensures that no value is present for Owner, not even an explicit nil
### GetTags

`func (o *PatchedBulkPowerPortRequest) GetTags() []NestedTagRequest`

GetTags returns the Tags field if non-nil, zero value otherwise.

### GetTagsOk

`func (o *PatchedBulkPowerPortRequest) GetTagsOk() (*[]NestedTagRequest, bool)`

GetTagsOk returns a tuple with the Tags field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTags

`func (o *PatchedBulkPowerPortRequest) SetTags(v []NestedTagRequest)`

SetTags sets Tags field to given value.

### HasTags

`func (o *PatchedBulkPowerPortRequest) HasTags() bool`

HasTags returns a boolean if a field has been set.

### GetCustomFields

`func (o *PatchedBulkPowerPortRequest) GetCustomFields() map[string]interface{}`

GetCustomFields returns the CustomFields field if non-nil, zero value otherwise.

### GetCustomFieldsOk

`func (o *PatchedBulkPowerPortRequest) GetCustomFieldsOk() (*map[string]interface{}, bool)`

GetCustomFieldsOk returns a tuple with the CustomFields field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCustomFields

`func (o *PatchedBulkPowerPortRequest) SetCustomFields(v map[string]interface{})`

SetCustomFields sets CustomFields field to given value.

### HasCustomFields

`func (o *PatchedBulkPowerPortRequest) HasCustomFields() bool`

HasCustomFields returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


