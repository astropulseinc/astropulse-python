# NodeGroupInterconnect


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**InterconnectType**](InterconnectType.md) | type is the network that connects the nodes; omitted, they share the cluster&#39;s network only. It cannot change on an existing node group. | [optional] 

## Example

```python
from astropulse._generated.models.node_group_interconnect import NodeGroupInterconnect

# TODO update the JSON string below
json = "{}"
# create an instance of NodeGroupInterconnect from a JSON string
node_group_interconnect_instance = NodeGroupInterconnect.from_json(json)
# print the JSON string representation of the object
print(NodeGroupInterconnect.to_json())

# convert the object into a dict
node_group_interconnect_dict = node_group_interconnect_instance.to_dict()
# create an instance of NodeGroupInterconnect from a dict
node_group_interconnect_from_dict = NodeGroupInterconnect.from_dict(node_group_interconnect_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


