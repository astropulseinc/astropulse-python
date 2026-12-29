# NodeGroupZones


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The node group&#39;s name. | [optional] 
**zones** | **List[str]** | The zones the node group&#39;s nodes run in; empty on aks for a node group that runs regional, its VM size offered in no zone, or whose zones could not be read. | [optional] 

## Example

```python
from astropulse._generated.models.node_group_zones import NodeGroupZones

# TODO update the JSON string below
json = "{}"
# create an instance of NodeGroupZones from a JSON string
node_group_zones_instance = NodeGroupZones.from_json(json)
# print the JSON string representation of the object
print(NodeGroupZones.to_json())

# convert the object into a dict
node_group_zones_dict = node_group_zones_instance.to_dict()
# create an instance of NodeGroupZones from a dict
node_group_zones_from_dict = NodeGroupZones.from_dict(node_group_zones_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


