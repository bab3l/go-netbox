# BulkSubscriptionRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**ObjectType** | **string** |  | 
**ObjectId** | **int64** |  | 
**User** | **int64** |  | 

## Methods

### NewBulkSubscriptionRequest

`func NewBulkSubscriptionRequest(id int64, objectType string, objectId int64, user int64, ) *BulkSubscriptionRequest`

NewBulkSubscriptionRequest instantiates a new BulkSubscriptionRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSubscriptionRequestWithDefaults

`func NewBulkSubscriptionRequestWithDefaults() *BulkSubscriptionRequest`

NewBulkSubscriptionRequestWithDefaults instantiates a new BulkSubscriptionRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *BulkSubscriptionRequest) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *BulkSubscriptionRequest) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *BulkSubscriptionRequest) SetId(v int64)`

SetId sets Id field to given value.


### GetObjectType

`func (o *BulkSubscriptionRequest) GetObjectType() string`

GetObjectType returns the ObjectType field if non-nil, zero value otherwise.

### GetObjectTypeOk

`func (o *BulkSubscriptionRequest) GetObjectTypeOk() (*string, bool)`

GetObjectTypeOk returns a tuple with the ObjectType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetObjectType

`func (o *BulkSubscriptionRequest) SetObjectType(v string)`

SetObjectType sets ObjectType field to given value.


### GetObjectId

`func (o *BulkSubscriptionRequest) GetObjectId() int64`

GetObjectId returns the ObjectId field if non-nil, zero value otherwise.

### GetObjectIdOk

`func (o *BulkSubscriptionRequest) GetObjectIdOk() (*int64, bool)`

GetObjectIdOk returns a tuple with the ObjectId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetObjectId

`func (o *BulkSubscriptionRequest) SetObjectId(v int64)`

SetObjectId sets ObjectId field to given value.


### GetUser

`func (o *BulkSubscriptionRequest) GetUser() int64`

GetUser returns the User field if non-nil, zero value otherwise.

### GetUserOk

`func (o *BulkSubscriptionRequest) GetUserOk() (*int64, bool)`

GetUserOk returns a tuple with the User field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUser

`func (o *BulkSubscriptionRequest) SetUser(v int64)`

SetUser sets User field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


