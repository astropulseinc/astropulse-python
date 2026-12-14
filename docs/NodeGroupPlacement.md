# NodeGroupPlacement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**strategy** | [**PlacementStrategy**](PlacementStrategy.md) | strategy is how the nodes are placed; omitted, the cloud places them. It cannot change on an existing node group. | [optional] 

## Example

```python
from astropulse._generated.models.node_group_placement import NodeGroupPlacement

# TODO update the JSON string below
json = "{}"
# create an instance of NodeGroupPlacement from a JSON string
node_group_placement_instance = NodeGroupPlacement.from_json(json)
# print the JSON string representation of the object
print(NodeGroupPlacement.to_json())

# convert the object into a dict
node_group_placement_dict = node_group_placement_instance.to_dict()
# create an instance of NodeGroupPlacement from a dict
node_group_placement_from_dict = NodeGroupPlacement.from_dict(node_group_placement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


