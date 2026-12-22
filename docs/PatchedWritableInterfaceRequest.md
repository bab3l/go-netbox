# PatchedWritableInterfaceRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Device** | Pointer to **int64** |  | [optional] 
**Vdcs** | Pointer to **[]int64** |  | [optional] 
**Module** | Pointer to **NullableInt64** |  | [optional] 
**Name** | Pointer to **string** |  | [optional] 
**Label** | Pointer to **string** | Physical label | [optional] 
**Type** | Pointer to [**InterfaceTypeValue**](InterfaceTypeValue.md) |  | [optional] 
**Channels** | Pointer to **NullableInt32** | The number of channels into which this interface is channelized | [optional] 
**ChannelId** | Pointer to **NullableInt32** | The channel on the parent interface to which this subinterface is bound | [optional] 
**Enabled** | Pointer to **bool** |  | [optional] 
**Parent** | Pointer to **NullableInt64** |  | [optional] 
**Bridge** | Pointer to **NullableInt64** |  | [optional] 
**Lag** | Pointer to **NullableInt64** |  | [optional] 
**Mtu** | Pointer to **NullableInt32** |  | [optional] 
**MacAddress** | Pointer to **NullableString** |  | [optional] 
**PrimaryMacAddress** | Pointer to **NullableInt64** |  | [optional] 
**Speed** | Pointer to **NullableInt64** |  | [optional] 
**Duplex** | Pointer to [**NullableInterfaceDuplexValue**](InterfaceDuplexValue.md) | * &#x60;half&#x60; - Half * &#x60;full&#x60; - Full * &#x60;auto&#x60; - Auto | [optional] 
**Wwn** | Pointer to **NullableString** |  | [optional] 
**MgmtOnly** | Pointer to **bool** | This interface is used only for out-of-band management | [optional] 
**Description** | Pointer to **string** |  | [optional] 
**Mode** | Pointer to [**NullableInterfaceModeValue**](InterfaceModeValue.md) | IEEE 802.1Q tagging strategy  * &#x60;access&#x60; - Access * &#x60;tagged&#x60; - Tagged * &#x60;tagged-all&#x60; - Tagged (All) * &#x60;q-in-q&#x60; - Q-in-Q (802.1ad) | [optional] 
**RfRole** | Pointer to [**NullableInterfaceRfRoleValue**](InterfaceRfRoleValue.md) | * &#x60;ap&#x60; - Access point * &#x60;station&#x60; - Station | [optional] 
**RfChannel** | Pointer to [**NullableInterfaceRfChannelValue**](InterfaceRfChannelValue.md) | * &#x60;2.4g-1-2412-22&#x60; - 1 (2412 MHz) * &#x60;2.4g-2-2417-22&#x60; - 2 (2417 MHz) * &#x60;2.4g-3-2422-22&#x60; - 3 (2422 MHz) * &#x60;2.4g-4-2427-22&#x60; - 4 (2427 MHz) * &#x60;2.4g-5-2432-22&#x60; - 5 (2432 MHz) * &#x60;2.4g-6-2437-22&#x60; - 6 (2437 MHz) * &#x60;2.4g-7-2442-22&#x60; - 7 (2442 MHz) * &#x60;2.4g-8-2447-22&#x60; - 8 (2447 MHz) * &#x60;2.4g-9-2452-22&#x60; - 9 (2452 MHz) * &#x60;2.4g-10-2457-22&#x60; - 10 (2457 MHz) * &#x60;2.4g-11-2462-22&#x60; - 11 (2462 MHz) * &#x60;2.4g-12-2467-22&#x60; - 12 (2467 MHz) * &#x60;2.4g-13-2472-22&#x60; - 13 (2472 MHz) * &#x60;5g-32-5160-20&#x60; - 32 (5160/20 MHz) * &#x60;5g-34-5170-40&#x60; - 34 (5170/40 MHz) * &#x60;5g-36-5180-20&#x60; - 36 (5180/20 MHz) * &#x60;5g-38-5190-40&#x60; - 38 (5190/40 MHz) * &#x60;5g-40-5200-20&#x60; - 40 (5200/20 MHz) * &#x60;5g-42-5210-80&#x60; - 42 (5210/80 MHz) * &#x60;5g-44-5220-20&#x60; - 44 (5220/20 MHz) * &#x60;5g-46-5230-40&#x60; - 46 (5230/40 MHz) * &#x60;5g-48-5240-20&#x60; - 48 (5240/20 MHz) * &#x60;5g-50-5250-160&#x60; - 50 (5250/160 MHz) * &#x60;5g-52-5260-20&#x60; - 52 (5260/20 MHz) * &#x60;5g-54-5270-40&#x60; - 54 (5270/40 MHz) * &#x60;5g-56-5280-20&#x60; - 56 (5280/20 MHz) * &#x60;5g-58-5290-80&#x60; - 58 (5290/80 MHz) * &#x60;5g-60-5300-20&#x60; - 60 (5300/20 MHz) * &#x60;5g-62-5310-40&#x60; - 62 (5310/40 MHz) * &#x60;5g-64-5320-20&#x60; - 64 (5320/20 MHz) * &#x60;5g-100-5500-20&#x60; - 100 (5500/20 MHz) * &#x60;5g-102-5510-40&#x60; - 102 (5510/40 MHz) * &#x60;5g-104-5520-20&#x60; - 104 (5520/20 MHz) * &#x60;5g-106-5530-80&#x60; - 106 (5530/80 MHz) * &#x60;5g-108-5540-20&#x60; - 108 (5540/20 MHz) * &#x60;5g-110-5550-40&#x60; - 110 (5550/40 MHz) * &#x60;5g-112-5560-20&#x60; - 112 (5560/20 MHz) * &#x60;5g-114-5570-160&#x60; - 114 (5570/160 MHz) * &#x60;5g-116-5580-20&#x60; - 116 (5580/20 MHz) * &#x60;5g-118-5590-40&#x60; - 118 (5590/40 MHz) * &#x60;5g-120-5600-20&#x60; - 120 (5600/20 MHz) * &#x60;5g-122-5610-80&#x60; - 122 (5610/80 MHz) * &#x60;5g-124-5620-20&#x60; - 124 (5620/20 MHz) * &#x60;5g-126-5630-40&#x60; - 126 (5630/40 MHz) * &#x60;5g-128-5640-20&#x60; - 128 (5640/20 MHz) * &#x60;5g-132-5660-20&#x60; - 132 (5660/20 MHz) * &#x60;5g-134-5670-40&#x60; - 134 (5670/40 MHz) * &#x60;5g-136-5680-20&#x60; - 136 (5680/20 MHz) * &#x60;5g-138-5690-80&#x60; - 138 (5690/80 MHz) * &#x60;5g-140-5700-20&#x60; - 140 (5700/20 MHz) * &#x60;5g-142-5710-40&#x60; - 142 (5710/40 MHz) * &#x60;5g-144-5720-20&#x60; - 144 (5720/20 MHz) * &#x60;5g-149-5745-20&#x60; - 149 (5745/20 MHz) * &#x60;5g-151-5755-40&#x60; - 151 (5755/40 MHz) * &#x60;5g-153-5765-20&#x60; - 153 (5765/20 MHz) * &#x60;5g-155-5775-80&#x60; - 155 (5775/80 MHz) * &#x60;5g-157-5785-20&#x60; - 157 (5785/20 MHz) * &#x60;5g-159-5795-40&#x60; - 159 (5795/40 MHz) * &#x60;5g-161-5805-20&#x60; - 161 (5805/20 MHz) * &#x60;5g-163-5815-160&#x60; - 163 (5815/160 MHz) * &#x60;5g-165-5825-20&#x60; - 165 (5825/20 MHz) * &#x60;5g-167-5835-40&#x60; - 167 (5835/40 MHz) * &#x60;5g-169-5845-20&#x60; - 169 (5845/20 MHz) * &#x60;5g-171-5855-80&#x60; - 171 (5855/80 MHz) * &#x60;5g-173-5865-20&#x60; - 173 (5865/20 MHz) * &#x60;5g-175-5875-40&#x60; - 175 (5875/40 MHz) * &#x60;5g-177-5885-20&#x60; - 177 (5885/20 MHz) * &#x60;6g-1-5955-20&#x60; - 1 (5955/20 MHz) * &#x60;6g-3-5965-40&#x60; - 3 (5965/40 MHz) * &#x60;6g-5-5975-20&#x60; - 5 (5975/20 MHz) * &#x60;6g-7-5985-80&#x60; - 7 (5985/80 MHz) * &#x60;6g-9-5995-20&#x60; - 9 (5995/20 MHz) * &#x60;6g-11-6005-40&#x60; - 11 (6005/40 MHz) * &#x60;6g-13-6015-20&#x60; - 13 (6015/20 MHz) * &#x60;6g-15-6025-160&#x60; - 15 (6025/160 MHz) * &#x60;6g-17-6035-20&#x60; - 17 (6035/20 MHz) * &#x60;6g-19-6045-40&#x60; - 19 (6045/40 MHz) * &#x60;6g-21-6055-20&#x60; - 21 (6055/20 MHz) * &#x60;6g-23-6065-80&#x60; - 23 (6065/80 MHz) * &#x60;6g-25-6075-20&#x60; - 25 (6075/20 MHz) * &#x60;6g-27-6085-40&#x60; - 27 (6085/40 MHz) * &#x60;6g-29-6095-20&#x60; - 29 (6095/20 MHz) * &#x60;6g-31-6105-320&#x60; - 31 (6105/320 MHz) * &#x60;6g-33-6115-20&#x60; - 33 (6115/20 MHz) * &#x60;6g-35-6125-40&#x60; - 35 (6125/40 MHz) * &#x60;6g-37-6135-20&#x60; - 37 (6135/20 MHz) * &#x60;6g-39-6145-80&#x60; - 39 (6145/80 MHz) * &#x60;6g-41-6155-20&#x60; - 41 (6155/20 MHz) * &#x60;6g-43-6165-40&#x60; - 43 (6165/40 MHz) * &#x60;6g-45-6175-20&#x60; - 45 (6175/20 MHz) * &#x60;6g-47-6185-160&#x60; - 47 (6185/160 MHz) * &#x60;6g-49-6195-20&#x60; - 49 (6195/20 MHz) * &#x60;6g-51-6205-40&#x60; - 51 (6205/40 MHz) * &#x60;6g-53-6215-20&#x60; - 53 (6215/20 MHz) * &#x60;6g-55-6225-80&#x60; - 55 (6225/80 MHz) * &#x60;6g-57-6235-20&#x60; - 57 (6235/20 MHz) * &#x60;6g-59-6245-40&#x60; - 59 (6245/40 MHz) * &#x60;6g-61-6255-20&#x60; - 61 (6255/20 MHz) * &#x60;6g-65-6275-20&#x60; - 65 (6275/20 MHz) * &#x60;6g-67-6285-40&#x60; - 67 (6285/40 MHz) * &#x60;6g-69-6295-20&#x60; - 69 (6295/20 MHz) * &#x60;6g-71-6305-80&#x60; - 71 (6305/80 MHz) * &#x60;6g-73-6315-20&#x60; - 73 (6315/20 MHz) * &#x60;6g-75-6325-40&#x60; - 75 (6325/40 MHz) * &#x60;6g-77-6335-20&#x60; - 77 (6335/20 MHz) * &#x60;6g-79-6345-160&#x60; - 79 (6345/160 MHz) * &#x60;6g-81-6355-20&#x60; - 81 (6355/20 MHz) * &#x60;6g-83-6365-40&#x60; - 83 (6365/40 MHz) * &#x60;6g-85-6375-20&#x60; - 85 (6375/20 MHz) * &#x60;6g-87-6385-80&#x60; - 87 (6385/80 MHz) * &#x60;6g-89-6395-20&#x60; - 89 (6395/20 MHz) * &#x60;6g-91-6405-40&#x60; - 91 (6405/40 MHz) * &#x60;6g-93-6415-20&#x60; - 93 (6415/20 MHz) * &#x60;6g-95-6425-320&#x60; - 95 (6425/320 MHz) * &#x60;6g-97-6435-20&#x60; - 97 (6435/20 MHz) * &#x60;6g-99-6445-40&#x60; - 99 (6445/40 MHz) * &#x60;6g-101-6455-20&#x60; - 101 (6455/20 MHz) * &#x60;6g-103-6465-80&#x60; - 103 (6465/80 MHz) * &#x60;6g-105-6475-20&#x60; - 105 (6475/20 MHz) * &#x60;6g-107-6485-40&#x60; - 107 (6485/40 MHz) * &#x60;6g-109-6495-20&#x60; - 109 (6495/20 MHz) * &#x60;6g-111-6505-160&#x60; - 111 (6505/160 MHz) * &#x60;6g-113-6515-20&#x60; - 113 (6515/20 MHz) * &#x60;6g-115-6525-40&#x60; - 115 (6525/40 MHz) * &#x60;6g-117-6535-20&#x60; - 117 (6535/20 MHz) * &#x60;6g-119-6545-80&#x60; - 119 (6545/80 MHz) * &#x60;6g-121-6555-20&#x60; - 121 (6555/20 MHz) * &#x60;6g-123-6565-40&#x60; - 123 (6565/40 MHz) * &#x60;6g-125-6575-20&#x60; - 125 (6575/20 MHz) * &#x60;6g-129-6595-20&#x60; - 129 (6595/20 MHz) * &#x60;6g-131-6605-40&#x60; - 131 (6605/40 MHz) * &#x60;6g-133-6615-20&#x60; - 133 (6615/20 MHz) * &#x60;6g-135-6625-80&#x60; - 135 (6625/80 MHz) * &#x60;6g-137-6635-20&#x60; - 137 (6635/20 MHz) * &#x60;6g-139-6645-40&#x60; - 139 (6645/40 MHz) * &#x60;6g-141-6655-20&#x60; - 141 (6655/20 MHz) * &#x60;6g-143-6665-160&#x60; - 143 (6665/160 MHz) * &#x60;6g-145-6675-20&#x60; - 145 (6675/20 MHz) * &#x60;6g-147-6685-40&#x60; - 147 (6685/40 MHz) * &#x60;6g-149-6695-20&#x60; - 149 (6695/20 MHz) * &#x60;6g-151-6705-80&#x60; - 151 (6705/80 MHz) * &#x60;6g-153-6715-20&#x60; - 153 (6715/20 MHz) * &#x60;6g-155-6725-40&#x60; - 155 (6725/40 MHz) * &#x60;6g-157-6735-20&#x60; - 157 (6735/20 MHz) * &#x60;6g-159-6745-320&#x60; - 159 (6745/320 MHz) * &#x60;6g-161-6755-20&#x60; - 161 (6755/20 MHz) * &#x60;6g-163-6765-40&#x60; - 163 (6765/40 MHz) * &#x60;6g-165-6775-20&#x60; - 165 (6775/20 MHz) * &#x60;6g-167-6785-80&#x60; - 167 (6785/80 MHz) * &#x60;6g-169-6795-20&#x60; - 169 (6795/20 MHz) * &#x60;6g-171-6805-40&#x60; - 171 (6805/40 MHz) * &#x60;6g-173-6815-20&#x60; - 173 (6815/20 MHz) * &#x60;6g-175-6825-160&#x60; - 175 (6825/160 MHz) * &#x60;6g-177-6835-20&#x60; - 177 (6835/20 MHz) * &#x60;6g-179-6845-40&#x60; - 179 (6845/40 MHz) * &#x60;6g-181-6855-20&#x60; - 181 (6855/20 MHz) * &#x60;6g-183-6865-80&#x60; - 183 (6865/80 MHz) * &#x60;6g-185-6875-20&#x60; - 185 (6875/20 MHz) * &#x60;6g-187-6885-40&#x60; - 187 (6885/40 MHz) * &#x60;6g-189-6895-20&#x60; - 189 (6895/20 MHz) * &#x60;6g-193-6915-20&#x60; - 193 (6915/20 MHz) * &#x60;6g-195-6925-40&#x60; - 195 (6925/40 MHz) * &#x60;6g-197-6935-20&#x60; - 197 (6935/20 MHz) * &#x60;6g-199-6945-80&#x60; - 199 (6945/80 MHz) * &#x60;6g-201-6955-20&#x60; - 201 (6955/20 MHz) * &#x60;6g-203-6965-40&#x60; - 203 (6965/40 MHz) * &#x60;6g-205-6975-20&#x60; - 205 (6975/20 MHz) * &#x60;6g-207-6985-160&#x60; - 207 (6985/160 MHz) * &#x60;6g-209-6995-20&#x60; - 209 (6995/20 MHz) * &#x60;6g-211-7005-40&#x60; - 211 (7005/40 MHz) * &#x60;6g-213-7015-20&#x60; - 213 (7015/20 MHz) * &#x60;6g-215-7025-80&#x60; - 215 (7025/80 MHz) * &#x60;6g-217-7035-20&#x60; - 217 (7035/20 MHz) * &#x60;6g-219-7045-40&#x60; - 219 (7045/40 MHz) * &#x60;6g-221-7055-20&#x60; - 221 (7055/20 MHz) * &#x60;6g-225-7075-20&#x60; - 225 (7075/20 MHz) * &#x60;6g-227-7085-40&#x60; - 227 (7085/40 MHz) * &#x60;6g-229-7095-20&#x60; - 229 (7095/20 MHz) * &#x60;6g-233-7115-20&#x60; - 233 (7115/20 MHz) * &#x60;60g-1-58320-2160&#x60; - 1 (58.32/2.16 GHz) * &#x60;60g-2-60480-2160&#x60; - 2 (60.48/2.16 GHz) * &#x60;60g-3-62640-2160&#x60; - 3 (62.64/2.16 GHz) * &#x60;60g-4-64800-2160&#x60; - 4 (64.80/2.16 GHz) * &#x60;60g-5-66960-2160&#x60; - 5 (66.96/2.16 GHz) * &#x60;60g-6-69120-2160&#x60; - 6 (69.12/2.16 GHz) * &#x60;60g-9-59400-4320&#x60; - 9 (59.40/4.32 GHz) * &#x60;60g-10-61560-4320&#x60; - 10 (61.56/4.32 GHz) * &#x60;60g-11-63720-4320&#x60; - 11 (63.72/4.32 GHz) * &#x60;60g-12-65880-4320&#x60; - 12 (65.88/4.32 GHz) * &#x60;60g-13-68040-4320&#x60; - 13 (68.04/4.32 GHz) * &#x60;60g-17-60480-6480&#x60; - 17 (60.48/6.48 GHz) * &#x60;60g-18-62640-6480&#x60; - 18 (62.64/6.48 GHz) * &#x60;60g-19-64800-6480&#x60; - 19 (64.80/6.48 GHz) * &#x60;60g-20-66960-6480&#x60; - 20 (66.96/6.48 GHz) * &#x60;60g-25-61560-6480&#x60; - 25 (61.56/8.64 GHz) * &#x60;60g-26-63720-6480&#x60; - 26 (63.72/8.64 GHz) * &#x60;60g-27-65880-6480&#x60; - 27 (65.88/8.64 GHz) | [optional] 
**PoeMode** | Pointer to [**NullableInterfacePoeModeValue**](InterfacePoeModeValue.md) | * &#x60;pd&#x60; - PD * &#x60;pse&#x60; - PSE | [optional] 
**PoeType** | Pointer to [**NullableInterfacePoeTypeValue**](InterfacePoeTypeValue.md) | * &#x60;type1-ieee802.3af&#x60; - 802.3af (Type 1) * &#x60;type2-ieee802.3at&#x60; - 802.3at (Type 2) * &#x60;type3-ieee802.3bt&#x60; - 802.3bt (Type 3) * &#x60;type4-ieee802.3bt&#x60; - 802.3bt (Type 4) * &#x60;passive-24v-2pair&#x60; - Passive 24V (2-pair) * &#x60;passive-24v-4pair&#x60; - Passive 24V (4-pair) * &#x60;passive-48v-2pair&#x60; - Passive 48V (2-pair) * &#x60;passive-48v-4pair&#x60; - Passive 48V (4-pair) | [optional] 
**RfChannelFrequency** | Pointer to **NullableFloat64** | Populated by selected channel (if set) | [optional] 
**RfChannelWidth** | Pointer to **NullableFloat64** | Populated by selected channel (if set) | [optional] 
**TxPower** | Pointer to **NullableInt32** |  | [optional] 
**UntaggedVlan** | Pointer to **NullableInt64** |  | [optional] 
**TaggedVlans** | Pointer to **[]int64** |  | [optional] 
**QinqSvlan** | Pointer to **NullableInt64** |  | [optional] 
**VlanTranslationPolicy** | Pointer to **NullableInt64** |  | [optional] 
**MarkConnected** | Pointer to **bool** | Treat as if a cable is connected | [optional] 
**WirelessLans** | Pointer to **[]int64** |  | [optional] 
**Vrf** | Pointer to **NullableInt64** |  | [optional] 
**Owner** | Pointer to **NullableInt64** |  | [optional] 
**Tags** | Pointer to [**[]NestedTagRequest**](NestedTagRequest.md) |  | [optional] 
**CustomFields** | Pointer to **map[string]interface{}** |  | [optional] 

## Methods

### NewPatchedWritableInterfaceRequest

`func NewPatchedWritableInterfaceRequest() *PatchedWritableInterfaceRequest`

NewPatchedWritableInterfaceRequest instantiates a new PatchedWritableInterfaceRequest object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewPatchedWritableInterfaceRequestWithDefaults

`func NewPatchedWritableInterfaceRequestWithDefaults() *PatchedWritableInterfaceRequest`

NewPatchedWritableInterfaceRequestWithDefaults instantiates a new PatchedWritableInterfaceRequest object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetDevice

`func (o *PatchedWritableInterfaceRequest) GetDevice() int64`

GetDevice returns the Device field if non-nil, zero value otherwise.

### GetDeviceOk

`func (o *PatchedWritableInterfaceRequest) GetDeviceOk() (*int64, bool)`

GetDeviceOk returns a tuple with the Device field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDevice

`func (o *PatchedWritableInterfaceRequest) SetDevice(v int64)`

SetDevice sets Device field to given value.

### HasDevice

`func (o *PatchedWritableInterfaceRequest) HasDevice() bool`

HasDevice returns a boolean if a field has been set.

### GetVdcs

`func (o *PatchedWritableInterfaceRequest) GetVdcs() []int64`

GetVdcs returns the Vdcs field if non-nil, zero value otherwise.

### GetVdcsOk

`func (o *PatchedWritableInterfaceRequest) GetVdcsOk() (*[]int64, bool)`

GetVdcsOk returns a tuple with the Vdcs field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVdcs

`func (o *PatchedWritableInterfaceRequest) SetVdcs(v []int64)`

SetVdcs sets Vdcs field to given value.

### HasVdcs

`func (o *PatchedWritableInterfaceRequest) HasVdcs() bool`

HasVdcs returns a boolean if a field has been set.

### GetModule

`func (o *PatchedWritableInterfaceRequest) GetModule() int64`

GetModule returns the Module field if non-nil, zero value otherwise.

### GetModuleOk

`func (o *PatchedWritableInterfaceRequest) GetModuleOk() (*int64, bool)`

GetModuleOk returns a tuple with the Module field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetModule

`func (o *PatchedWritableInterfaceRequest) SetModule(v int64)`

SetModule sets Module field to given value.

### HasModule

`func (o *PatchedWritableInterfaceRequest) HasModule() bool`

HasModule returns a boolean if a field has been set.

### SetModuleNil

`func (o *PatchedWritableInterfaceRequest) SetModuleNil(b bool)`

 SetModuleNil sets the value for Module to be an explicit nil

### UnsetModule
`func (o *PatchedWritableInterfaceRequest) UnsetModule()`

UnsetModule ensures that no value is present for Module, not even an explicit nil
### GetName

`func (o *PatchedWritableInterfaceRequest) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *PatchedWritableInterfaceRequest) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *PatchedWritableInterfaceRequest) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *PatchedWritableInterfaceRequest) HasName() bool`

HasName returns a boolean if a field has been set.

### GetLabel

`func (o *PatchedWritableInterfaceRequest) GetLabel() string`

GetLabel returns the Label field if non-nil, zero value otherwise.

### GetLabelOk

`func (o *PatchedWritableInterfaceRequest) GetLabelOk() (*string, bool)`

GetLabelOk returns a tuple with the Label field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLabel

`func (o *PatchedWritableInterfaceRequest) SetLabel(v string)`

SetLabel sets Label field to given value.

### HasLabel

`func (o *PatchedWritableInterfaceRequest) HasLabel() bool`

HasLabel returns a boolean if a field has been set.

### GetType

`func (o *PatchedWritableInterfaceRequest) GetType() InterfaceTypeValue`

GetType returns the Type field if non-nil, zero value otherwise.

### GetTypeOk

`func (o *PatchedWritableInterfaceRequest) GetTypeOk() (*InterfaceTypeValue, bool)`

GetTypeOk returns a tuple with the Type field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetType

`func (o *PatchedWritableInterfaceRequest) SetType(v InterfaceTypeValue)`

SetType sets Type field to given value.

### HasType

`func (o *PatchedWritableInterfaceRequest) HasType() bool`

HasType returns a boolean if a field has been set.

### GetChannels

`func (o *PatchedWritableInterfaceRequest) GetChannels() int32`

GetChannels returns the Channels field if non-nil, zero value otherwise.

### GetChannelsOk

`func (o *PatchedWritableInterfaceRequest) GetChannelsOk() (*int32, bool)`

GetChannelsOk returns a tuple with the Channels field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannels

`func (o *PatchedWritableInterfaceRequest) SetChannels(v int32)`

SetChannels sets Channels field to given value.

### HasChannels

`func (o *PatchedWritableInterfaceRequest) HasChannels() bool`

HasChannels returns a boolean if a field has been set.

### SetChannelsNil

`func (o *PatchedWritableInterfaceRequest) SetChannelsNil(b bool)`

 SetChannelsNil sets the value for Channels to be an explicit nil

### UnsetChannels
`func (o *PatchedWritableInterfaceRequest) UnsetChannels()`

UnsetChannels ensures that no value is present for Channels, not even an explicit nil
### GetChannelId

`func (o *PatchedWritableInterfaceRequest) GetChannelId() int32`

GetChannelId returns the ChannelId field if non-nil, zero value otherwise.

### GetChannelIdOk

`func (o *PatchedWritableInterfaceRequest) GetChannelIdOk() (*int32, bool)`

GetChannelIdOk returns a tuple with the ChannelId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannelId

`func (o *PatchedWritableInterfaceRequest) SetChannelId(v int32)`

SetChannelId sets ChannelId field to given value.

### HasChannelId

`func (o *PatchedWritableInterfaceRequest) HasChannelId() bool`

HasChannelId returns a boolean if a field has been set.

### SetChannelIdNil

`func (o *PatchedWritableInterfaceRequest) SetChannelIdNil(b bool)`

 SetChannelIdNil sets the value for ChannelId to be an explicit nil

### UnsetChannelId
`func (o *PatchedWritableInterfaceRequest) UnsetChannelId()`

UnsetChannelId ensures that no value is present for ChannelId, not even an explicit nil
### GetEnabled

`func (o *PatchedWritableInterfaceRequest) GetEnabled() bool`

GetEnabled returns the Enabled field if non-nil, zero value otherwise.

### GetEnabledOk

`func (o *PatchedWritableInterfaceRequest) GetEnabledOk() (*bool, bool)`

GetEnabledOk returns a tuple with the Enabled field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEnabled

`func (o *PatchedWritableInterfaceRequest) SetEnabled(v bool)`

SetEnabled sets Enabled field to given value.

### HasEnabled

`func (o *PatchedWritableInterfaceRequest) HasEnabled() bool`

HasEnabled returns a boolean if a field has been set.

### GetParent

`func (o *PatchedWritableInterfaceRequest) GetParent() int64`

GetParent returns the Parent field if non-nil, zero value otherwise.

### GetParentOk

`func (o *PatchedWritableInterfaceRequest) GetParentOk() (*int64, bool)`

GetParentOk returns a tuple with the Parent field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetParent

`func (o *PatchedWritableInterfaceRequest) SetParent(v int64)`

SetParent sets Parent field to given value.

### HasParent

`func (o *PatchedWritableInterfaceRequest) HasParent() bool`

HasParent returns a boolean if a field has been set.

### SetParentNil

`func (o *PatchedWritableInterfaceRequest) SetParentNil(b bool)`

 SetParentNil sets the value for Parent to be an explicit nil

### UnsetParent
`func (o *PatchedWritableInterfaceRequest) UnsetParent()`

UnsetParent ensures that no value is present for Parent, not even an explicit nil
### GetBridge

`func (o *PatchedWritableInterfaceRequest) GetBridge() int64`

GetBridge returns the Bridge field if non-nil, zero value otherwise.

### GetBridgeOk

`func (o *PatchedWritableInterfaceRequest) GetBridgeOk() (*int64, bool)`

GetBridgeOk returns a tuple with the Bridge field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBridge

`func (o *PatchedWritableInterfaceRequest) SetBridge(v int64)`

SetBridge sets Bridge field to given value.

### HasBridge

`func (o *PatchedWritableInterfaceRequest) HasBridge() bool`

HasBridge returns a boolean if a field has been set.

### SetBridgeNil

`func (o *PatchedWritableInterfaceRequest) SetBridgeNil(b bool)`

 SetBridgeNil sets the value for Bridge to be an explicit nil

### UnsetBridge
`func (o *PatchedWritableInterfaceRequest) UnsetBridge()`

UnsetBridge ensures that no value is present for Bridge, not even an explicit nil
### GetLag

`func (o *PatchedWritableInterfaceRequest) GetLag() int64`

GetLag returns the Lag field if non-nil, zero value otherwise.

### GetLagOk

`func (o *PatchedWritableInterfaceRequest) GetLagOk() (*int64, bool)`

GetLagOk returns a tuple with the Lag field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLag

`func (o *PatchedWritableInterfaceRequest) SetLag(v int64)`

SetLag sets Lag field to given value.

### HasLag

`func (o *PatchedWritableInterfaceRequest) HasLag() bool`

HasLag returns a boolean if a field has been set.

### SetLagNil

`func (o *PatchedWritableInterfaceRequest) SetLagNil(b bool)`

 SetLagNil sets the value for Lag to be an explicit nil

### UnsetLag
`func (o *PatchedWritableInterfaceRequest) UnsetLag()`

UnsetLag ensures that no value is present for Lag, not even an explicit nil
### GetMtu

`func (o *PatchedWritableInterfaceRequest) GetMtu() int32`

GetMtu returns the Mtu field if non-nil, zero value otherwise.

### GetMtuOk

`func (o *PatchedWritableInterfaceRequest) GetMtuOk() (*int32, bool)`

GetMtuOk returns a tuple with the Mtu field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMtu

`func (o *PatchedWritableInterfaceRequest) SetMtu(v int32)`

SetMtu sets Mtu field to given value.

### HasMtu

`func (o *PatchedWritableInterfaceRequest) HasMtu() bool`

HasMtu returns a boolean if a field has been set.

### SetMtuNil

`func (o *PatchedWritableInterfaceRequest) SetMtuNil(b bool)`

 SetMtuNil sets the value for Mtu to be an explicit nil

### UnsetMtu
`func (o *PatchedWritableInterfaceRequest) UnsetMtu()`

UnsetMtu ensures that no value is present for Mtu, not even an explicit nil
### GetMacAddress

`func (o *PatchedWritableInterfaceRequest) GetMacAddress() string`

GetMacAddress returns the MacAddress field if non-nil, zero value otherwise.

### GetMacAddressOk

`func (o *PatchedWritableInterfaceRequest) GetMacAddressOk() (*string, bool)`

GetMacAddressOk returns a tuple with the MacAddress field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMacAddress

`func (o *PatchedWritableInterfaceRequest) SetMacAddress(v string)`

SetMacAddress sets MacAddress field to given value.

### HasMacAddress

`func (o *PatchedWritableInterfaceRequest) HasMacAddress() bool`

HasMacAddress returns a boolean if a field has been set.

### SetMacAddressNil

`func (o *PatchedWritableInterfaceRequest) SetMacAddressNil(b bool)`

 SetMacAddressNil sets the value for MacAddress to be an explicit nil

### UnsetMacAddress
`func (o *PatchedWritableInterfaceRequest) UnsetMacAddress()`

UnsetMacAddress ensures that no value is present for MacAddress, not even an explicit nil
### GetPrimaryMacAddress

`func (o *PatchedWritableInterfaceRequest) GetPrimaryMacAddress() int64`

GetPrimaryMacAddress returns the PrimaryMacAddress field if non-nil, zero value otherwise.

### GetPrimaryMacAddressOk

`func (o *PatchedWritableInterfaceRequest) GetPrimaryMacAddressOk() (*int64, bool)`

GetPrimaryMacAddressOk returns a tuple with the PrimaryMacAddress field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPrimaryMacAddress

`func (o *PatchedWritableInterfaceRequest) SetPrimaryMacAddress(v int64)`

SetPrimaryMacAddress sets PrimaryMacAddress field to given value.

### HasPrimaryMacAddress

`func (o *PatchedWritableInterfaceRequest) HasPrimaryMacAddress() bool`

HasPrimaryMacAddress returns a boolean if a field has been set.

### SetPrimaryMacAddressNil

`func (o *PatchedWritableInterfaceRequest) SetPrimaryMacAddressNil(b bool)`

 SetPrimaryMacAddressNil sets the value for PrimaryMacAddress to be an explicit nil

### UnsetPrimaryMacAddress
`func (o *PatchedWritableInterfaceRequest) UnsetPrimaryMacAddress()`

UnsetPrimaryMacAddress ensures that no value is present for PrimaryMacAddress, not even an explicit nil
### GetSpeed

`func (o *PatchedWritableInterfaceRequest) GetSpeed() int64`

GetSpeed returns the Speed field if non-nil, zero value otherwise.

### GetSpeedOk

`func (o *PatchedWritableInterfaceRequest) GetSpeedOk() (*int64, bool)`

GetSpeedOk returns a tuple with the Speed field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeed

`func (o *PatchedWritableInterfaceRequest) SetSpeed(v int64)`

SetSpeed sets Speed field to given value.

### HasSpeed

`func (o *PatchedWritableInterfaceRequest) HasSpeed() bool`

HasSpeed returns a boolean if a field has been set.

### SetSpeedNil

`func (o *PatchedWritableInterfaceRequest) SetSpeedNil(b bool)`

 SetSpeedNil sets the value for Speed to be an explicit nil

### UnsetSpeed
`func (o *PatchedWritableInterfaceRequest) UnsetSpeed()`

UnsetSpeed ensures that no value is present for Speed, not even an explicit nil
### GetDuplex

`func (o *PatchedWritableInterfaceRequest) GetDuplex() InterfaceDuplexValue`

GetDuplex returns the Duplex field if non-nil, zero value otherwise.

### GetDuplexOk

`func (o *PatchedWritableInterfaceRequest) GetDuplexOk() (*InterfaceDuplexValue, bool)`

GetDuplexOk returns a tuple with the Duplex field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDuplex

`func (o *PatchedWritableInterfaceRequest) SetDuplex(v InterfaceDuplexValue)`

SetDuplex sets Duplex field to given value.

### HasDuplex

`func (o *PatchedWritableInterfaceRequest) HasDuplex() bool`

HasDuplex returns a boolean if a field has been set.

### SetDuplexNil

`func (o *PatchedWritableInterfaceRequest) SetDuplexNil(b bool)`

 SetDuplexNil sets the value for Duplex to be an explicit nil

### UnsetDuplex
`func (o *PatchedWritableInterfaceRequest) UnsetDuplex()`

UnsetDuplex ensures that no value is present for Duplex, not even an explicit nil
### GetWwn

`func (o *PatchedWritableInterfaceRequest) GetWwn() string`

GetWwn returns the Wwn field if non-nil, zero value otherwise.

### GetWwnOk

`func (o *PatchedWritableInterfaceRequest) GetWwnOk() (*string, bool)`

GetWwnOk returns a tuple with the Wwn field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWwn

`func (o *PatchedWritableInterfaceRequest) SetWwn(v string)`

SetWwn sets Wwn field to given value.

### HasWwn

`func (o *PatchedWritableInterfaceRequest) HasWwn() bool`

HasWwn returns a boolean if a field has been set.

### SetWwnNil

`func (o *PatchedWritableInterfaceRequest) SetWwnNil(b bool)`

 SetWwnNil sets the value for Wwn to be an explicit nil

### UnsetWwn
`func (o *PatchedWritableInterfaceRequest) UnsetWwn()`

UnsetWwn ensures that no value is present for Wwn, not even an explicit nil
### GetMgmtOnly

`func (o *PatchedWritableInterfaceRequest) GetMgmtOnly() bool`

GetMgmtOnly returns the MgmtOnly field if non-nil, zero value otherwise.

### GetMgmtOnlyOk

`func (o *PatchedWritableInterfaceRequest) GetMgmtOnlyOk() (*bool, bool)`

GetMgmtOnlyOk returns a tuple with the MgmtOnly field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMgmtOnly

`func (o *PatchedWritableInterfaceRequest) SetMgmtOnly(v bool)`

SetMgmtOnly sets MgmtOnly field to given value.

### HasMgmtOnly

`func (o *PatchedWritableInterfaceRequest) HasMgmtOnly() bool`

HasMgmtOnly returns a boolean if a field has been set.

### GetDescription

`func (o *PatchedWritableInterfaceRequest) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *PatchedWritableInterfaceRequest) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *PatchedWritableInterfaceRequest) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *PatchedWritableInterfaceRequest) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### GetMode

`func (o *PatchedWritableInterfaceRequest) GetMode() InterfaceModeValue`

GetMode returns the Mode field if non-nil, zero value otherwise.

### GetModeOk

`func (o *PatchedWritableInterfaceRequest) GetModeOk() (*InterfaceModeValue, bool)`

GetModeOk returns a tuple with the Mode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMode

`func (o *PatchedWritableInterfaceRequest) SetMode(v InterfaceModeValue)`

SetMode sets Mode field to given value.

### HasMode

`func (o *PatchedWritableInterfaceRequest) HasMode() bool`

HasMode returns a boolean if a field has been set.

### SetModeNil

`func (o *PatchedWritableInterfaceRequest) SetModeNil(b bool)`

 SetModeNil sets the value for Mode to be an explicit nil

### UnsetMode
`func (o *PatchedWritableInterfaceRequest) UnsetMode()`

UnsetMode ensures that no value is present for Mode, not even an explicit nil
### GetRfRole

`func (o *PatchedWritableInterfaceRequest) GetRfRole() InterfaceRfRoleValue`

GetRfRole returns the RfRole field if non-nil, zero value otherwise.

### GetRfRoleOk

`func (o *PatchedWritableInterfaceRequest) GetRfRoleOk() (*InterfaceRfRoleValue, bool)`

GetRfRoleOk returns a tuple with the RfRole field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRfRole

`func (o *PatchedWritableInterfaceRequest) SetRfRole(v InterfaceRfRoleValue)`

SetRfRole sets RfRole field to given value.

### HasRfRole

`func (o *PatchedWritableInterfaceRequest) HasRfRole() bool`

HasRfRole returns a boolean if a field has been set.

### SetRfRoleNil

`func (o *PatchedWritableInterfaceRequest) SetRfRoleNil(b bool)`

 SetRfRoleNil sets the value for RfRole to be an explicit nil

### UnsetRfRole
`func (o *PatchedWritableInterfaceRequest) UnsetRfRole()`

UnsetRfRole ensures that no value is present for RfRole, not even an explicit nil
### GetRfChannel

`func (o *PatchedWritableInterfaceRequest) GetRfChannel() InterfaceRfChannelValue`

GetRfChannel returns the RfChannel field if non-nil, zero value otherwise.

### GetRfChannelOk

`func (o *PatchedWritableInterfaceRequest) GetRfChannelOk() (*InterfaceRfChannelValue, bool)`

GetRfChannelOk returns a tuple with the RfChannel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRfChannel

`func (o *PatchedWritableInterfaceRequest) SetRfChannel(v InterfaceRfChannelValue)`

SetRfChannel sets RfChannel field to given value.

### HasRfChannel

`func (o *PatchedWritableInterfaceRequest) HasRfChannel() bool`

HasRfChannel returns a boolean if a field has been set.

### SetRfChannelNil

`func (o *PatchedWritableInterfaceRequest) SetRfChannelNil(b bool)`

 SetRfChannelNil sets the value for RfChannel to be an explicit nil

### UnsetRfChannel
`func (o *PatchedWritableInterfaceRequest) UnsetRfChannel()`

UnsetRfChannel ensures that no value is present for RfChannel, not even an explicit nil
### GetPoeMode

`func (o *PatchedWritableInterfaceRequest) GetPoeMode() InterfacePoeModeValue`

GetPoeMode returns the PoeMode field if non-nil, zero value otherwise.

### GetPoeModeOk

`func (o *PatchedWritableInterfaceRequest) GetPoeModeOk() (*InterfacePoeModeValue, bool)`

GetPoeModeOk returns a tuple with the PoeMode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPoeMode

`func (o *PatchedWritableInterfaceRequest) SetPoeMode(v InterfacePoeModeValue)`

SetPoeMode sets PoeMode field to given value.

### HasPoeMode

`func (o *PatchedWritableInterfaceRequest) HasPoeMode() bool`

HasPoeMode returns a boolean if a field has been set.

### SetPoeModeNil

`func (o *PatchedWritableInterfaceRequest) SetPoeModeNil(b bool)`

 SetPoeModeNil sets the value for PoeMode to be an explicit nil

### UnsetPoeMode
`func (o *PatchedWritableInterfaceRequest) UnsetPoeMode()`

UnsetPoeMode ensures that no value is present for PoeMode, not even an explicit nil
### GetPoeType

`func (o *PatchedWritableInterfaceRequest) GetPoeType() InterfacePoeTypeValue`

GetPoeType returns the PoeType field if non-nil, zero value otherwise.

### GetPoeTypeOk

`func (o *PatchedWritableInterfaceRequest) GetPoeTypeOk() (*InterfacePoeTypeValue, bool)`

GetPoeTypeOk returns a tuple with the PoeType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPoeType

`func (o *PatchedWritableInterfaceRequest) SetPoeType(v InterfacePoeTypeValue)`

SetPoeType sets PoeType field to given value.

### HasPoeType

`func (o *PatchedWritableInterfaceRequest) HasPoeType() bool`

HasPoeType returns a boolean if a field has been set.

### SetPoeTypeNil

`func (o *PatchedWritableInterfaceRequest) SetPoeTypeNil(b bool)`

 SetPoeTypeNil sets the value for PoeType to be an explicit nil

### UnsetPoeType
`func (o *PatchedWritableInterfaceRequest) UnsetPoeType()`

UnsetPoeType ensures that no value is present for PoeType, not even an explicit nil
### GetRfChannelFrequency

`func (o *PatchedWritableInterfaceRequest) GetRfChannelFrequency() float64`

GetRfChannelFrequency returns the RfChannelFrequency field if non-nil, zero value otherwise.

### GetRfChannelFrequencyOk

`func (o *PatchedWritableInterfaceRequest) GetRfChannelFrequencyOk() (*float64, bool)`

GetRfChannelFrequencyOk returns a tuple with the RfChannelFrequency field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRfChannelFrequency

`func (o *PatchedWritableInterfaceRequest) SetRfChannelFrequency(v float64)`

SetRfChannelFrequency sets RfChannelFrequency field to given value.

### HasRfChannelFrequency

`func (o *PatchedWritableInterfaceRequest) HasRfChannelFrequency() bool`

HasRfChannelFrequency returns a boolean if a field has been set.

### SetRfChannelFrequencyNil

`func (o *PatchedWritableInterfaceRequest) SetRfChannelFrequencyNil(b bool)`

 SetRfChannelFrequencyNil sets the value for RfChannelFrequency to be an explicit nil

### UnsetRfChannelFrequency
`func (o *PatchedWritableInterfaceRequest) UnsetRfChannelFrequency()`

UnsetRfChannelFrequency ensures that no value is present for RfChannelFrequency, not even an explicit nil
### GetRfChannelWidth

`func (o *PatchedWritableInterfaceRequest) GetRfChannelWidth() float64`

GetRfChannelWidth returns the RfChannelWidth field if non-nil, zero value otherwise.

### GetRfChannelWidthOk

`func (o *PatchedWritableInterfaceRequest) GetRfChannelWidthOk() (*float64, bool)`

GetRfChannelWidthOk returns a tuple with the RfChannelWidth field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRfChannelWidth

`func (o *PatchedWritableInterfaceRequest) SetRfChannelWidth(v float64)`

SetRfChannelWidth sets RfChannelWidth field to given value.

### HasRfChannelWidth

`func (o *PatchedWritableInterfaceRequest) HasRfChannelWidth() bool`

HasRfChannelWidth returns a boolean if a field has been set.

### SetRfChannelWidthNil

`func (o *PatchedWritableInterfaceRequest) SetRfChannelWidthNil(b bool)`

 SetRfChannelWidthNil sets the value for RfChannelWidth to be an explicit nil

### UnsetRfChannelWidth
`func (o *PatchedWritableInterfaceRequest) UnsetRfChannelWidth()`

UnsetRfChannelWidth ensures that no value is present for RfChannelWidth, not even an explicit nil
### GetTxPower

`func (o *PatchedWritableInterfaceRequest) GetTxPower() int32`

GetTxPower returns the TxPower field if non-nil, zero value otherwise.

### GetTxPowerOk

`func (o *PatchedWritableInterfaceRequest) GetTxPowerOk() (*int32, bool)`

GetTxPowerOk returns a tuple with the TxPower field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTxPower

`func (o *PatchedWritableInterfaceRequest) SetTxPower(v int32)`

SetTxPower sets TxPower field to given value.

### HasTxPower

`func (o *PatchedWritableInterfaceRequest) HasTxPower() bool`

HasTxPower returns a boolean if a field has been set.

### SetTxPowerNil

`func (o *PatchedWritableInterfaceRequest) SetTxPowerNil(b bool)`

 SetTxPowerNil sets the value for TxPower to be an explicit nil

### UnsetTxPower
`func (o *PatchedWritableInterfaceRequest) UnsetTxPower()`

UnsetTxPower ensures that no value is present for TxPower, not even an explicit nil
### GetUntaggedVlan

`func (o *PatchedWritableInterfaceRequest) GetUntaggedVlan() int64`

GetUntaggedVlan returns the UntaggedVlan field if non-nil, zero value otherwise.

### GetUntaggedVlanOk

`func (o *PatchedWritableInterfaceRequest) GetUntaggedVlanOk() (*int64, bool)`

GetUntaggedVlanOk returns a tuple with the UntaggedVlan field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUntaggedVlan

`func (o *PatchedWritableInterfaceRequest) SetUntaggedVlan(v int64)`

SetUntaggedVlan sets UntaggedVlan field to given value.

### HasUntaggedVlan

`func (o *PatchedWritableInterfaceRequest) HasUntaggedVlan() bool`

HasUntaggedVlan returns a boolean if a field has been set.

### SetUntaggedVlanNil

`func (o *PatchedWritableInterfaceRequest) SetUntaggedVlanNil(b bool)`

 SetUntaggedVlanNil sets the value for UntaggedVlan to be an explicit nil

### UnsetUntaggedVlan
`func (o *PatchedWritableInterfaceRequest) UnsetUntaggedVlan()`

UnsetUntaggedVlan ensures that no value is present for UntaggedVlan, not even an explicit nil
### GetTaggedVlans

`func (o *PatchedWritableInterfaceRequest) GetTaggedVlans() []int64`

GetTaggedVlans returns the TaggedVlans field if non-nil, zero value otherwise.

### GetTaggedVlansOk

`func (o *PatchedWritableInterfaceRequest) GetTaggedVlansOk() (*[]int64, bool)`

GetTaggedVlansOk returns a tuple with the TaggedVlans field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTaggedVlans

`func (o *PatchedWritableInterfaceRequest) SetTaggedVlans(v []int64)`

SetTaggedVlans sets TaggedVlans field to given value.

### HasTaggedVlans

`func (o *PatchedWritableInterfaceRequest) HasTaggedVlans() bool`

HasTaggedVlans returns a boolean if a field has been set.

### GetQinqSvlan

`func (o *PatchedWritableInterfaceRequest) GetQinqSvlan() int64`

GetQinqSvlan returns the QinqSvlan field if non-nil, zero value otherwise.

### GetQinqSvlanOk

`func (o *PatchedWritableInterfaceRequest) GetQinqSvlanOk() (*int64, bool)`

GetQinqSvlanOk returns a tuple with the QinqSvlan field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetQinqSvlan

`func (o *PatchedWritableInterfaceRequest) SetQinqSvlan(v int64)`

SetQinqSvlan sets QinqSvlan field to given value.

### HasQinqSvlan

`func (o *PatchedWritableInterfaceRequest) HasQinqSvlan() bool`

HasQinqSvlan returns a boolean if a field has been set.

### SetQinqSvlanNil

`func (o *PatchedWritableInterfaceRequest) SetQinqSvlanNil(b bool)`

 SetQinqSvlanNil sets the value for QinqSvlan to be an explicit nil

### UnsetQinqSvlan
`func (o *PatchedWritableInterfaceRequest) UnsetQinqSvlan()`

UnsetQinqSvlan ensures that no value is present for QinqSvlan, not even an explicit nil
### GetVlanTranslationPolicy

`func (o *PatchedWritableInterfaceRequest) GetVlanTranslationPolicy() int64`

GetVlanTranslationPolicy returns the VlanTranslationPolicy field if non-nil, zero value otherwise.

### GetVlanTranslationPolicyOk

`func (o *PatchedWritableInterfaceRequest) GetVlanTranslationPolicyOk() (*int64, bool)`

GetVlanTranslationPolicyOk returns a tuple with the VlanTranslationPolicy field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVlanTranslationPolicy

`func (o *PatchedWritableInterfaceRequest) SetVlanTranslationPolicy(v int64)`

SetVlanTranslationPolicy sets VlanTranslationPolicy field to given value.

### HasVlanTranslationPolicy

`func (o *PatchedWritableInterfaceRequest) HasVlanTranslationPolicy() bool`

HasVlanTranslationPolicy returns a boolean if a field has been set.

### SetVlanTranslationPolicyNil

`func (o *PatchedWritableInterfaceRequest) SetVlanTranslationPolicyNil(b bool)`

 SetVlanTranslationPolicyNil sets the value for VlanTranslationPolicy to be an explicit nil

### UnsetVlanTranslationPolicy
`func (o *PatchedWritableInterfaceRequest) UnsetVlanTranslationPolicy()`

UnsetVlanTranslationPolicy ensures that no value is present for VlanTranslationPolicy, not even an explicit nil
### GetMarkConnected

`func (o *PatchedWritableInterfaceRequest) GetMarkConnected() bool`

GetMarkConnected returns the MarkConnected field if non-nil, zero value otherwise.

### GetMarkConnectedOk

`func (o *PatchedWritableInterfaceRequest) GetMarkConnectedOk() (*bool, bool)`

GetMarkConnectedOk returns a tuple with the MarkConnected field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMarkConnected

`func (o *PatchedWritableInterfaceRequest) SetMarkConnected(v bool)`

SetMarkConnected sets MarkConnected field to given value.

### HasMarkConnected

`func (o *PatchedWritableInterfaceRequest) HasMarkConnected() bool`

HasMarkConnected returns a boolean if a field has been set.

### GetWirelessLans

`func (o *PatchedWritableInterfaceRequest) GetWirelessLans() []int64`

GetWirelessLans returns the WirelessLans field if non-nil, zero value otherwise.

### GetWirelessLansOk

`func (o *PatchedWritableInterfaceRequest) GetWirelessLansOk() (*[]int64, bool)`

GetWirelessLansOk returns a tuple with the WirelessLans field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWirelessLans

`func (o *PatchedWritableInterfaceRequest) SetWirelessLans(v []int64)`

SetWirelessLans sets WirelessLans field to given value.

### HasWirelessLans

`func (o *PatchedWritableInterfaceRequest) HasWirelessLans() bool`

HasWirelessLans returns a boolean if a field has been set.

### GetVrf

`func (o *PatchedWritableInterfaceRequest) GetVrf() int64`

GetVrf returns the Vrf field if non-nil, zero value otherwise.

### GetVrfOk

`func (o *PatchedWritableInterfaceRequest) GetVrfOk() (*int64, bool)`

GetVrfOk returns a tuple with the Vrf field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetVrf

`func (o *PatchedWritableInterfaceRequest) SetVrf(v int64)`

SetVrf sets Vrf field to given value.

### HasVrf

`func (o *PatchedWritableInterfaceRequest) HasVrf() bool`

HasVrf returns a boolean if a field has been set.

### SetVrfNil

`func (o *PatchedWritableInterfaceRequest) SetVrfNil(b bool)`

 SetVrfNil sets the value for Vrf to be an explicit nil

### UnsetVrf
`func (o *PatchedWritableInterfaceRequest) UnsetVrf()`

UnsetVrf ensures that no value is present for Vrf, not even an explicit nil
### GetOwner

`func (o *PatchedWritableInterfaceRequest) GetOwner() int64`

GetOwner returns the Owner field if non-nil, zero value otherwise.

### GetOwnerOk

`func (o *PatchedWritableInterfaceRequest) GetOwnerOk() (*int64, bool)`

GetOwnerOk returns a tuple with the Owner field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetOwner

`func (o *PatchedWritableInterfaceRequest) SetOwner(v int64)`

SetOwner sets Owner field to given value.

### HasOwner

`func (o *PatchedWritableInterfaceRequest) HasOwner() bool`

HasOwner returns a boolean if a field has been set.

### SetOwnerNil

`func (o *PatchedWritableInterfaceRequest) SetOwnerNil(b bool)`

 SetOwnerNil sets the value for Owner to be an explicit nil

### UnsetOwner
`func (o *PatchedWritableInterfaceRequest) UnsetOwner()`

UnsetOwner ensures that no value is present for Owner, not even an explicit nil
### GetTags

`func (o *PatchedWritableInterfaceRequest) GetTags() []NestedTagRequest`

GetTags returns the Tags field if non-nil, zero value otherwise.

### GetTagsOk

`func (o *PatchedWritableInterfaceRequest) GetTagsOk() (*[]NestedTagRequest, bool)`

GetTagsOk returns a tuple with the Tags field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTags

`func (o *PatchedWritableInterfaceRequest) SetTags(v []NestedTagRequest)`

SetTags sets Tags field to given value.

### HasTags

`func (o *PatchedWritableInterfaceRequest) HasTags() bool`

HasTags returns a boolean if a field has been set.

### GetCustomFields

`func (o *PatchedWritableInterfaceRequest) GetCustomFields() map[string]interface{}`

GetCustomFields returns the CustomFields field if non-nil, zero value otherwise.

### GetCustomFieldsOk

`func (o *PatchedWritableInterfaceRequest) GetCustomFieldsOk() (*map[string]interface{}, bool)`

GetCustomFieldsOk returns a tuple with the CustomFields field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCustomFields

`func (o *PatchedWritableInterfaceRequest) SetCustomFields(v map[string]interface{})`

SetCustomFields sets CustomFields field to given value.

### HasCustomFields

`func (o *PatchedWritableInterfaceRequest) HasCustomFields() bool`

HasCustomFields returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


