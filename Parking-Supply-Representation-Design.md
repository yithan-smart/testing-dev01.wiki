# **Contents**

1. Design of tables and their relationships
2. Conversion of existing parking implementations (bus and taxi)
3. Implementation cases

# **Design**

1. **_parkingInfra_** details a range of  parking facilities (from roadside parking to heavy vehicle lots) and their general / common attributes, mainly geographical, physical and overall capacity attributes. The _parkingInfra_ table can be expanded to different children while inheriting the main class attributes, adding usage related attributes. For more information click [here](https://github.com/smart-fm/simmobility/wiki/Parking-Supply-Extra-Tables).
2. **_parkingAccess_** is a one-to-many table which details all access points to the parking infrastructure.
3. **_parkingRegion_** aggregates parking attributes for vehicle cruising purposes.

The interaction between the tables is demonstrated in the diagram below and further details explained under.

**NOTE THAT IN THE IMPLEMENTATION TEST CASE (FREIGHT) BUS STOPS AND "TAXI" STOPS AND ARE NOT YET REPRESENTED IN THIS FORMAT. TO DO SO REQUIRED CHANGES ARE DETAILED IN THE END OF THIS DOCUMENT.**

![](assets/Parking-Supply-Representation-Design-6af3073e.png)

## **Table _parkingInfrastructure_**

Proposed set of common attributes:

| Attribute | Type | Purpose |
| --- | --- | --- |
| parking_id  | Text | Dataset identifier + "_" + Dataset unique ID, this approach allows mapping the infrastructure back to the original dataset and still keeping a unique identifier for each parking infrastructure entity. |
| parking_type | integer | See "parking types" below |
| coord_x | float | |
| coord_y  | float | |
| postcode | integer | if available |
| capacity_car | integer | Cars, car-like passenger vehicles and light goods vehicles |
| capacity_lorrycoach | integer | Lorries, medium-sized freight vehicles and "coaches", i.e. small buses|
| capacity_heavy | integer | Heavy Vehicles such as buses, large freight vehicles, freight trailers |
| capacity_moto | integer | Motorbikes |
| shared_capacity | binary | 1 means capacity is shared for all vehicles and not defined by vehicle type. Further explanation below. |

**Parking types**

| Parking_type | Type detail | Notes |
| --- | --- | --- |
| 0 | Road parking | Also known as double or in-lane parking, implemented leveraging parking infrastructure but without capacity |
| 1 | On-street Bus stop |  |
| 2 | Off-street Bus stop |  |
| 3 | Bus terminal | |
| 4 | Taxi stand | To drop-off and pickup passengers |
| 5 | Carpark public | The carpark is a parking area usually dedicated for passenger vehicles. It is usually located off-street, although legal on-street parking areas can also be considered as carparks. Carparks often have a vehicle height limit at around 2 meters, such that only smaller commercial vehicles (cars and vans) can physically able to access the facility. Some carparks dedicate a share of the parking lots to commercial vehicles, while others discourage commercial vehicles to park inside. Usually, all carparks charge a price per unit of parking duration and are characterized by large parking capacities. Open to public, free or paid for. |
| 6 | Carpark private | Any parking infrastructure which is not open to public and requires permit for access |
| 7 | Freight bay | A loading/unloading area reserved for commercial vehicles, with capacity for one or more vehicles. Provides direct and facilitated access for goods handling to a building through dedicated logistics infrastructures. In SG it is usually, an off-street parking facility, located away from the main road links and accessible through a “service road”, a road that only leads to the parking facility; other times the facility is directly accessible from a main road link. A LB can be free of charge or have a gantry, such that vehicles parking will be charged according to a price per unit of parking duration. Other services might be provided: presence of guards, CCTV, elevated platforms etc. but these are not explicitly modelled. |
| 8 | Service road | Implemented as parking to avoid extensive network modifications |

Implementation cases as follows, in which infrastructure can be identified by the parking_id prefix:

| Prefix | Meaning |
| --- | --- |
| URA | URA owned heavy vehicle lots, vehicles require permit to park overnight, short stays allowed but not simulated |
| HDB | HDB owned lots for light and medium vehicles, vehicles require permit to park, short stays allowed but not simulated. There's a capacity field "superior" which is not used due to unknown vehicle type target|
| PO | "Privately owned but open to public" parking lots for heavy vehicles. LTA dataset w/ capacity for other vehicles unknown. |
| PC | "Privately owned" parking lots for heavy vehicles. LTA dataset w/ capacity for other vehicles unknown |
| PI | Parking inventory of private lots provided by LTA, capacity for heavy vehicles merged with trailers| 
| PS_O | Parking Slots at Orchard. |
| LB_O | Loading Bays at Orchard. |
| DBL | Illegal / Double Parking. |
| URAHVP2023/2025 | For future scenario only. Refers to URA off-street HVPs |
| NewHVP2023/2025 | Refers to replacement or new HVPs. Most of them are HVPs integrated with industrial developments (based on JTC’s inputs on iGLS plans)|

**Shared_capacity**

Particularly useful to model use of other vehicles in infrastructure not intended for their use. For example, lorries parking in bus bays, a coach parking in a taxi stand. Below examples:
* Example 1 illustrates a freight bay in which we allow all vehicle types to access it,
* Example 2 illustrates a taxi stand where only cars can enter,
* Example 3 illustrates a parking lot with slots for two vehicle types,
* Example 4 illustrates a parking lot where slots can be used by two vehicle types interchangeably.

| Attribute | PCU | Example 1 | Example 2 | Example 3 | Example 4 |
| --- | --- | --- | ---| ---| ---|
|Capacity_car | 1  | 10 | 10 | 50 | 50 |
| Capacity_lorrycoach | 1.5 | 7 | 0 | 0 | 0 |
| Capacity_heavy | 2.5 | 4 | 0 | 0 | 0 |
| Capacity_moto | 0.5 | 20 | 0 |10 | 100 |
| Shared_capacity | n/a | 1 | 0 | 0 | 1|

PCU values above are illustrative, they should follow specifications in the simulation.

Thus, capacity usage of parking infrastructure has to be tracked both in terms of vehicle types and PCU as illustrated below for an occupancy of 5 cars and 5 motorbikes in examples 3 and 4.

| Attribute | Example 3 | Example 4 |
| --- | --- | --- |
|Capacity_car | 45  | 42.5 |
| Capacity_lorrycoach | 0 | 0 |
| Capacity_heavy | 0 | 0 |
| Capacity_moto | 5 | 85 |
| Shared_capacity | 0 | 1 |

**Examples of "under consideration" but not yet implemented attributes**

| Attribute | Type | Purpose |
| --- | --- | --- |
| coord_z | float | multi-storey |
| fm_parcel_id |  |  |
| Height | float | potential restriction to entry (single value) |
| Layout | integer | (1) perpendicular, (2) parallel, (3) diagonal, (4) not applicable / off-road, - to model movement duration  |
| StartFrom | Vector of Time | usage time window for vehicle type |
| EndAt | Vector of  Time | usage time window for vehicle type |
| MaxDwellTime | Vector of floats | |
| Bookable | Vector of integers | |

## **Table _parkingAccess_**

Details parking access for all parking infrastructure. Note:
* Design is independent of parkingInfra for allowing multiple access and egress points. However, in trial implementation, we only consider the same access and egress point (virtual node).
* Last two attributes _"parking_region_id"_ and _"area"_ are currently not in use and were proposed by the "Taxi" implementation team.

| Attribute | Purpose |
| --- | --- |
| parking_id |  |
| segment_id |  |
| access_node | from_node of the segment |
| egress_node | from_node of the segment |
| dist_service_road | meters(m). Mimics the existence of service roads through the assignment of a capacity and by linking it to the due _parkingInfra_. This allows skipping network modifications along with route choice pathset re-generation.  |
| capacity_service_road | round(dist_service_road / 5.4 meters). Capacity defined in PCU, when specified in meters it is assumed that 5.4 m = 1 PCU (source: Standard Parallel Parking' length by LTA, https://www.lta.gov.sg/content/dam/ltaweb/corp/Industry/files/VPCOP2011.pdf). It is assumed a one-to-one relationship between service road and parking infrastructure. |
| segment_offset | from beginning of segment to the parking access |
| parking_region_id | ("Taxi" implementation) |
| area | ("Taxi" implementation) |

## **Table _serviceRoad_**

Used to model service roads which are not capture in SimMobility. Just like a parking facility they have a capacity (pcu) which upon full leads to spillovers. Whenever a parking facility identified through its _parkingAccess_ table has a non-null _serviceRoad_id_ its capacity must be considered in the simulation.

It is assumed that the service road only leads to a single parking infrastructure.

| Attribute | Purpose |
| --- | --- |
| serviceRoad_id | parking_id of type service road (8) |
| parking_id  | parking infrastructure that follows the service road |

## **Conversions / enhancements required**

### **Table _parking_**

Already overlapping with the proposed _parkingAccess_ table.

### **Table _parking_region_**

Aggregates some individual parking attributes over a zone for vehicle cruising purposes. Currently not in use and purpose of fields unknown.

| Attribute | Purpose |
| --- | --- |
| parking_region_id |  |
| num_open_parking |  |
| sum_area_open_parking |  |
| num_multistorey_parking |  |
| sum_area_multistorey_parking |  |
| total_area_parking_region |  |
