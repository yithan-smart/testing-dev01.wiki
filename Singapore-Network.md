# SG Map Versions
The followings are 3 versions of SG map/network:

| SG Map           | Database            | Contents                                                          | Purpose/Change                                                                                                                  | Date       |
|:------------------:|:---------------------:|:-------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------|:------------:|
| SG 2012 (old)    | simmobility         | 5424 nodes, 13071 links,  4607 bus stops, 124 train/mrt stations  |                                                                                                                          | 2016-05-23 |
| SG 2012 (latest) | simmobility_171117  | 6220 nodes, 14799 links,  4607 bus stops, 124 train/mrt stations  | > Reviewed and updated road network in Bugis.                                                                            | 2017-08-18 |
|                  |                     |                                                                   | > Reviewed and updated road network in Ext CBD.                                                                          |            |
|                  |                     |                                                                   | > Reviewed and added detailed road network in Changi.                                                                    |            |
|                  |                     |                                                                   | > Removed sink nodes & links which give rise to some problems when taxi roaming                                          |            |
| SG 2030          | simmobility_l2nic2b | 6339 nodes, 15019 links,  4626 bus stops, 190 train/mrt stations. | > Added proposed road network and shuttle bus services in Mount Pleasant in 2030.                                        | 2018-04-06 |
|                  |                     |                                                                   | > Added proposed North South Expressway (between Woodlands and CBD)  in 2030.                                            |            |
|                  |                     |                                                                   | > Added future train/mrt stations in 2030. Added new Thomson-East Coast Line and extended Circle Line and Downtown Line. |            |
|                  |                     |                                                                   | > Reviewed and updated road network in Jurong.                                                                           |            |


<a href="images/road_network_diagram.png"><img src="images/SG2030_map.png" height="300" width="800"></a>

# SG Road Network
## Road Category, Speed, Capacity, Lane Width
Roads in Singapore are classified into **5 categories** as 'A' to 'E'.
* Link Category A - Expressway forms the primary network where all long distance traffic movements should be directed. It is planned to optimise long distance mobility from one part of the island to another.
* Link Category B - Major Arterial predominantly carries through traffic from one region to another, forming principle avenues of communication for urban traffic movements. It interconnects expressways and minor arterial as well as with other major arterial roads.
* Link Category C - Minor Arterial distributes traffic within the major residential and industrial areas. It is planned to optimise circulation within the area and facilitate through traffic between adjacent towns.
* Link Category D - Primary Access forms the link between local accesses and arterial roads. It provides access to developments and through traffic is discouraged. However, where a development is also accessible by a local access road, the access shall be located at the local access road.
* Link Category E - Local Access gives direct access to buildings and other developments and should connect only with primary access.
* Sliproad / Ramp. 
* Roundabout. 

The **speed limit** indicates the maximum speed that motor vehicles are allowed to travel on the road. The speed limit data was provided by [Singapore One Motoring]. (https://www.onemotoring.com.sg/content/onemotoring/en/on_the_roads/road_safety/speed_limits.html)

The **segment's capacity** is determined based on the link category, speed and number of lanes. The table below showed the capacity per lane of each road type:

| LinkCat    | Numlane | 40 km/h | 50 km/h | 60 km/h | 70 km/h | 80 km/h | 90 km/h |
|------------|---------|---------|---------|---------|---------|---------|---------|
| A          | 1       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| A          | 2       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| A          | 3       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| A          | >3      | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
|            |         |         |         |         |         |         |         |
| B          | 1       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| B          | 2       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| B          | 3       | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
| B          | >3      | 1800    | 1800    | 1800    | 1900    | 2100    | 2300    |
|            |         |         |         |         |         |         |         |
| C          | 1       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| C          | 2       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| C          | 3       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| C          | >3      | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
|            |         |         |         |         |         |         |         |
| D          | 1       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| D          | 2       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| D          | 3       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| D          | >3      | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
|            |         |         |         |         |         |         |         |
| E          | 1       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| E          | 2       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| E          | 3       | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
| E          | >3      | 1500    | 1700    | 1700    | 1900    | 2000    | 2100    |
|            |         |         |         |         |         |         |         |
| Sliproad   | 1       | 1500    | 1760    | 1760    | 1760    | 1760    | 1760    |
| Sliproad   | 2       | 1500    | 1760    | 1760    | 1760    | 1760    | 1760    |
| Sliproad   | 3       | 1500    | 1760    | 1760    | 1760    | 1760    | 1760    |
| Sliproad   | >3      | 1500    | 1760    | 1760    | 1760    | 1760    | 1760    |
|            |         |         |         |         |         |         |         |
| Roundabout | 1       | 1200    | 1200    | 1200    | 1200    | 1200    | 1200    |
| Roundabout | 2       | 1200    | 1200    | 1200    | 1200    | 1200    | 1200    |
| Roundabout | 3       | 1200    | 1200    | 1200    | 1200    | 1200    | 1200    |
| Roundabout | >3      | 1200    | 1200    | 1200    | 1200    | 1200    | 1200    |

   >Note: Some modifications in segment's capacity were made (April 2018). Capacity of:
   > > * Ramp of Expressway, set to 1.25 times of regular capacity
   > > * Newton Circle, set to 2.5 times of regular capacity
   > > * Shenton Way, set to 2.5 times of regular capacity
   > > * Kallang Paya Lebar Expressway, set to 3800 vph per segment. 
>
```
---- Changes in certain segment's capacity (by Nishant,Ravi,Adnan)
SELECT id, link_id, sequence_num, num_lanes, 
CASE
-- ramp of the expressway 
WHEN link_id IN (SELECT id FROM supply.link 
  where (category = 6  and from_node in (select supply.link.from_node from supply.link where category = 1 union select supply.link.to_node from supply.link where category = 1  ) )
  or (category = 6  and to_node in (select supply.link.from_node from supply.link where category = 1 union select supply.link.to_node from supply.link where category = 1  ) )
  ) THEN capacity * 1.25

-- Newton Circus segments 
WHEN id IN (6530,5598,6902,6550,5973,5859,6976,5974,5863,6905,6363,6348,6349,6521,6421,6577,5597) THEN capacity * 2.5

-- Shenton Way 
WHEN id IN (7234, 7226, 7248) THEN capacity * 2.5

-- Kallang Paya Lebar Expressway with 1 lane
WHEN id IN (19418, 19419, 19420, 19421) THEN 3800 ELSE capacity END AS capacity, max_speed, tags, link_category 
FROM supply.segment;
```

The default **lane width** was defined by link category as the following:

| LinkCat    | RoadType | CategoryID | Lane Width |
|------------|----------|------------|------------|
| A          | 1        | 1          | 3.6        |
| B          | 2        | 2          | 3.5        |
| C          | 2        | 3          | 3.2        |
| D          | 5        | 4          | 3          |
| E          | 5        | 5          | 2.8        |
| Sliproad   | 3        | 6          | 3          |
| Roundabout | 4        | 7          | 3          |
