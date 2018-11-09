### <a href="images/road_network_diagram.png"><img src="images/road_network_diagram.png" height="300" width="800"></a>
 
The building blocks of SimMobility road network are described below. 
* **Links** are contiguous stretches of single directional roads. 
* **Nodes** are the end points of links. 
	It included different types of nodes: 
<br>- default node (node type = 0)
<br>- sink/source node (node type = 1)
<br>(*source node-only has outgoing road sections connected to it ; Sink node - only has incoming road sections connected to it*)
<br>- intersection node (node type = 2) 
<br>- merging/diverging node (node type = 3)
<br>-  unreachable / closed nodes (node type = 9)
<br>- loop node (if a nodes fromLink = toLink) -- This is identified in the get_loop_node() stored procedure

**Please Note:** There should not be any pickup/drop off demand at the node type 1 and 9. Also the cars cruising freely on the road should avoid those nodes. Because once the cars will reach there either for pickup/dropoff/cruising they cannot come back to the network.

<a href="images/node_type.png"><img src="images/node_type.png" height="300" width="800"></a> 
* **Segments** are sub-divisions of a link. These are typically based on changes in the link geometry, such as change in the number of lanes.
* **Lanes** are a part of segments that are designated for use by a single line of vehicles.
* **Connectors** connect lanes of two consecutive segments within the same link.
* **Turning path** is a path connecting specific lanes of two connected links.
* **Turning group** is a set of all turning paths that connect the same pair of links.
* **Turning conflicts** are overlapping points of two turning paths that have the same traffic phases. 
* **Poly-line** is a sequence of points defining the shape of road network constructs such as segments, lanes, links and turning paths.

[Database Design's supply schema](https://github.com/yithan-smart/testing-dev01/wiki/Database-Design#supply-schema) shows the table structures and relationships of the above road network elements. 

# Boston Implementation

[Boston road network generation code](https://www.dropbox.com/sh/coj4glbwzq8nkii/AACfgabmZ4T5WJMGxUMyazhTa?dl=0) shows how to generate road network.