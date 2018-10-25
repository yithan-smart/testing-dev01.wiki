Extra attributes for the parkingInfra table which are project or case-study specific should be created in separate tables and listed here. For example, an instance could be _ParkingInfra_ElectricVehicle_ which appends a parameter for _AverageChargingRate_. These children of _ParkingInfra_ should be listed in the wiki to allow modelers full visibility over existing functionality. Take note of the example for bus stops below with bus stop specific attributes (e.g. length, code).

# Implemented 

## parkingInfra_OrchardFreight Study

| Attribute | Type | Purpose |
| --- | --- | --- | 
| parking_id | integer | link to parent table |
|cost_a | float | aka "A", cost first time period |
| time_b | float | aka "B", first time period duration |
| cost_c | float | aka "C", cost subsequent time period |
| time_d | float | aka "D", subsequent time periods duration |

# Pending

## **Conversion of bus stop representation to new format**

### **Table _bus_stop_**
| ﻿Column name | Description | Revision |
|---|---|---|
| x | x position | ParkingInfrastructure, same name |
| y | y position | ParkingInfrastructure, same name |
| z | z position (we currently do not have any data) | ParkingInfrastructure, same name |
| id | id of the bus stop | ParkingInfrastructure_Bus |
| code | bus stop code (assigned by the land transport authority of Singapore) | ParkingInfrastructure_Bus |
| section_id | segment id nearest to the bus stop | ParkingAccess, segment_id |
| name | bus stop name given by LTA Singapore | ParkingInfrastructure_Bus |
| status | status (operational or non-operational ) | ParkingInfrastructure_Bus |
| terminal | whether a terminal bus stop (0 - not bus terminal; 1 - is bus terminal) | ParkingInfrastructure_Bus|
| length | the length of bus stops bay | ParkingInfrastructure_Bus |
| section_offset | the distance of bus stops from the starting of segment (in meters). Please refer to Computation of Bus Stop's offset. | ParkingInfrastructure, same name |
| tags | any additional info | ParkingInfrastructure_Bus |
| reverse_section | (For Bus Terminal Only) the opposite segment of "section_id" | ParkingInfrastructure_Bus |
| terminal_node | (For Bus Terminal Only) node id which is sink node of "section_id" and source node of "reverse_section" | ParkingInfrastructure_Bus |

## **Conversion of "taxi" stop representation to new format**

Taxi team to specify.