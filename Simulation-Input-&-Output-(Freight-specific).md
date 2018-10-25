# **Summary**
After running _Pre-day (Freight)_ some output files are provided. The **FAS** is the direct input to Within-day/Supply. Other two files are created to check how the model is generating vehicle/shipment flows and vehicle tours:
* FAS - Freight Activity Schedule
* Vehicle usage report file and "Tableau" visualization
* Shipment report and "Tableau" visualization

After running _Within-day_ vehicle counts will be generated at predefined screenline locations. We can compare the simulated traffic counts against the observed values using the following [script](https://github.com/smart-fm/sm-tools/tree/plotting-screenLine-Counts-Freight).

Both "core" and "auxiliary" tables used in LT and MT are listed at the end of this document.

# **FAS - Freight Activity Schedule**
This file is the equivalent to the Day Activity Schedule (DAS) in SimMobility "Passenger". It's an output of pre-day and an input to within-day/supply. The FAS can also be an output of within-day with details of the route chosen dynamically by the drivers (chosen path / length / segment ids). The output can be enabled/disabled by changing the configuration file simrun_MidTerm.xml which will create a copy of the FAS locally with the extra fields (fas_withinday.csv) as detailed in the second table below.


**FAS - Freight Activity Schedule**

| Name | Source | Notes |
| --- | --- | --- |
| id | trip id | |
| carrier_estbl_id | carried id | |
| driver_id | driver id | "Freight" concatenated with "-" and "vehicle ID" |
| vehicle_id | vehicle id | |
| tour_no | tour id | tour id for the day|
| tour_type | default value "Base/Pickup/Delivery" | To be expanded when more than "peddle type" tours are represented |
| tour_mode | vehicle_class | SG Maximum Laden Weight ranges |
| stop_no | stop id for the tour_no | for some reason 1 is subtracted, maybe for compatibility with pax implementation?|
| stop_type | stop purpose, either: overnight, base, pickup, delivery | pickups at base are considered a distinct stop from base |
| stop_location | node id | |
| stop_zone | zone id | |
| primary_stop | (stop.seqNo < 2 ? "true" : "false")  | not set by modelers, unknown meaning |
| arrival_time | expected arrival time | |
| duration_time | (int)floor(stop.stopDuration * 3600 * 1000) ms units | only field not aligned with passenger implementation |
| departure_time | expected departure time | |
| prev_stop_type | previous stop purpose | |
| prev_stop_location | previous node id | |
| prev_stop_zone | previous zone id | |
| prev_stop_departure_time | previous stop expected departure time | |
| workers | number of workers in the vehicle, probability distribution based | currently only applicable to freight-en-route-parking branch |
| shipment_ids | shipments delivered in this fas | currently only applicable to freight-en-route-parking branch |

**fas_withinday.csv**

| Name                 | Source                                                               | Notes                                                              |
|---|---|---|
| fas_id               | fas_id from freight activity schedule                                |                                                                    |
| origin_node          | prev_stop_location from freight activity schedule                    |                                                                    |
| origin_activity      | prev_stop_type from freight activity schedule                        |                                                                    |
| dest_node            | stop_location from freight activity schedule                         |                                                                    |
| dest_activity        | stop_type from freight activity schedule                             |                                                                    |
| chosen_path_scenario | Key to get the full path                                             |                                                                    |
| length               | Length of the path chosen between the previous stop and current stop | Unit is meters                                                     |
| path                 | Sequence of links in the chosen path                                 | Full path may not be printed in this file if the path is very long |

# **Vehicle usage report**


The vehicle usage report details for every vehicle selected to be simulated in within-day/supply the following attributes:


| Name | Source | Notes |
| --- | --- | --- |
| Vehicle ID | synpop12.vehicle, vehicle_id | |  
| Shipper ID | freight.contract | establishment at pickup location of the tour |
| Shipper is Carrier? | ? | 1 if shipper has vehicles, 0 otherwise |
| Carrier ID | synpop12.vehicle_ownership, establishment_id| vehicle owner |
| Own-Carrier vehicle? |? | 1 if vehicle from shipper (shipper id = carrier id), 0 if from 3rd party |
| Vehicle type | synpop12.vehicle, vehicle_class | based on maximum laden weight, Singapore thresholds: LGV, HVG, VGHV|
| Shipment product category | freight.contract table, commodity_type_id | commodity type loaded for this tour |
| Weight Capacity | Maximum Laden Weight – Unladwen Weight | |
| Volume Capacity | 18.218 * ln( vehicle weight capacity) - 119.39  | Formula derived from capacity and weight of representative SG vehicles |
| Estimated capacity | capacity load factor| named: capacity_limit_factor |
| Tour ID |Recorded during pre-day simulation |  |
| is_Direct |1, if a vehicle is carrying only direct shipments| |
| Estimated Payload weight | Load factor estimated from VIUS data | |
| Estimated Payload volume | Load factor estimated from VIUS data | |
| Initial stop criteria | Heuristic in pre-day simulation | X means not "used" and "letter" means "used" during the Pre-day simulation. Letter codes: "D" -> "DIRECT_SHIPMENT", meaning that it restricted the vehicle movement to loading a single shipment); "R" -> "NO_RECEIVER", edge case stop criteria where number of stops planned goes to 0; "T" -> "RE_PLANNING", tour length capped due to duration above "maximum vehicle usage time" set in calibration_variables.csv, means shipments initially loaded were dropped. Note that this usually invalidates some of the other criteria; "Z" -> "NO_MORE_SHIPMENT" at the shipper; "C" -> "CAPACITY", vehicle capacity/payload reached; "S" -> "STOP_NUMBER", delivery stop number constraint reached. |
| Tour Capacity Constraint | Indicates the type of capacity constraint used in this tour; 0 if weight, 1 if volume, 2 if both | |
| Initial Tour duration | estimated total tour time = travel + stops, PRIOR tour duration check| Recorded during pre-day simulation |
| Expected tour duration | estimated total tour time = travel + stops, POST tour duration check OR Previous Vehicle Left Time - Current Vehicle Left time| |
| Final tour duration | tour duration| Recorded during supply simulation, from traveltime.csv, sum travel_time for the driver - i.e., person_id - associated with the vehicle, NOT IN USE |
| Vehicle Left Time | Remaining time after this tour |
| Initial Number of stops | Number of nodes to be visited PRIOR tour duration check| |
| Expected number of stops |  Number of nodes to be visited POST tour duration check| |
| Final number of stops | Final number of stops  | Recorded during supply simulation, NOT IN USE |
| Initial Shipments loaded | total shipments assigned vehicle | PRIOR tour duration check |
| Final Shipments loaded | total shipments in vehicle | POST tour duration check |
| Weight loaded | Sum shipment weights| |
| Payload usage weight | weight loaded / vehicle weight capacity| Note this value might go over 100% if not using it as a constraint |
| Volume loaded | Sum shipment volumes| |
| Payload usage volume | volume loaded / vehicle volume capacity| Note this value might go over 100% if not using it as a constraint |

The following "Tableau" visualization was created. The user just needs to update the input file:
* Payload usage distributions (LGV; HGV, VHGV) should be compared with data distributions and differences assessed (Vehicle report, Vehicle Type, Payload usage).
* Stop total per tour distributions (LGV; HGV, VHGV) should be compared with data distributions and differences assessed (Vehicle report, Vehicle Type, Expected number of stops).
* Number of tours per vehicle (LGV; HGV, VHGV) (Vehicle report, Vehicle Type, Expected number of stops).
* Total usage time per vehicle (sum of tours per vehicle ID, plot distributions by vehicle type).
* Tour duration per vehicle (LGV, HGV, VHGV).
* Plot loading constraints frequency per vehicle type (LGV, HGV, VHGV).

All allow filtering for _Own-account_ or _for-hire_ tours and _vehicle class_ (SG MLW weight range).

The Tableau file can be found [here](https://www.dropbox.com/sh/czdl0wczbfv8rm9/AAB8I69adDZ72Us-yxG4pgJoa?dl=0).
Please ensure you have access to the SimMobility database on the HPC server in order to be able to use the file.

# **Shipment report**

The shipment report details for every shipment selected to be simulated in the "Day selection model" the following attributes, regardless of whether it got loaded or not into the vehicle,:

| Name | Source | Notes |
| --- | --- | --- |
| Shipment ID | supply.shipments table, id| |
| Shipper ID | freight.contract table, shipper_est_id | |
| Shipper Carrier? |  Shipper has own vehicles |1 y, 0 n |
| Carrier ID | only if shipper is not carrier, thus establishment ID associated with carrying vehicle | |
| Own-Carrier vehicle? |? | 1 if vehicle from shipper, 0 if from 3rd party |
| Receiver ID | freight.contract table, received_est_id | |
| Shipment product category | freight.contract table, commodity_type_id | |
| Shipment weight | demand.contract table, shipment_size_weight| |
| Shipment volume |  demand.contract table, shipment_size_volume| |
| Vehicle ID | vehicle.vehicle_id | empty if no vehicle assigned, estimated during pre-day simulation |
| Vehicle type | vehicle.weight_range | empty if no vehicle assigned, estimated during pre-day simulation, SG weight range |
| loading_fas_id |  ID of FAS row where shipment gets loaded into the vehicle (pickup)| |
| unloading_fas_id |  ID of FAS row where shipment gets delivered (delivery) | |

The following "Tableau" visualizations were created. The user just needs to update the input file:
* Map plot: % assigned shipments at zonal level (taz).
* Histogram of % shipments assigned own / for hire / unassigned.
* Pie chart shipments assigned to vehicle weight ranges.
* Histogram of distance between shipper and for hire carrier (i.e., for for-hire shipments only).

All allow filtering for _Own-account_ or _for-hire_ tours, _industry type_ and _commodity type_.

The visualization can be found [here](https://www.dropbox.com/sh/czdl0wczbfv8rm9/AAB8I69adDZ72Us-yxG4pgJoa?dl=0).
Please ensure you have the following in order to be able to use the file:
1. The freight shipment report csv file
2. Other supporting data included in the link

Ensure that the Tableau workbook points to the correct data in order to view the file.

1. Select "Regenerate Extract" and select the correct source files for the workbook.
2. Drag the file from the files pane on the left onto the existing table on the right in order to replace the contents
3. Click on any worksheet to import the data and open the sheet

# **Within-tour Parking reports**

We classify indicators in vehicle/node-specific (reported per vehicle/node), mall-specific indicators (reported at each timestamp, per parking type belonging to a given mallID), area-specific indicators (reported per segment within an area of interest)

## **Vehicle parking report**

| Field | Method |
| ---   | ---    |
| vehicleID |      |
| tourID    |         |
| nodeID |         |
| parkingID | parking choice, null for failed |
| failed_delivery| binary variable =1 when the ParkingID == NULL |
| parking_Type | parking type, null for failed |
| choice set size| size of individual parking choice set |
| timestamp | Simulation time |
| queued    | binary variable =1 the vehicle was in state "wait_to_park" |
| queueing_time | time spent in state "wait_to_park"  |
| queue length | number of vehicles observed at arrival in queue spillover |
| parking_duration | time spent in state "parked" |

## **Mall parking report**

| Field | Method |
| --- | --- |
| mall_ID |  |
| node_ID |  |
| parking_ID |  |
| parking_type | |
| timestamp |  |

and for each 15 minute periods

| Field | Method |
| --- | --- |
| parking_usage | number of vehicle in virtual stop (VS) |
| service_road_usage | number of vehicles in the service road/queue buffer (QB), count distinct vehicle id with status = waiting to park AND common parking_ID |
| queue_spillover | number of vehicle in the queue spillover, count distinct vehicle id with status = waiting to park AND common parking_ID |
| queue_total | service road usage + queue spillover |

## **Area parking report**
Indicators aggregated per segment within an area of interest:

| Field | Method |
| --- | --- |
| areaID | |
| segment_group | group of segment id|
| timestamp |  |

and for each 15 minute periods

| Field | Method |
| --- | --- |
| average speed | |
| total all vehicles | total number of vehicles in segment |
| total commercial vehicles | total number of commercial vehicles in segment |

# **Auxiliary tables**

| Time-scale | Name | Schema | Description |
| --- | --- | --- | --- |
| LT | annual_production_consumption | freight | Goods production and consumption by business |
| LT | business_type_attributes | freight | Supply chain position rank used in LT Supplier Selection |
| LT | contract | freight | Output of LT, details contracts for commodity exchange between businesses |
| LT | sctg_comm | freight | US to SG commodity type conversion |
| LT | ssic_naics | freight | Singapore to US industry type conversion |
| LT | cfs_shipment | freight | US CFS shipment data used in the LT Shipment Size model |
| LT & MT | commodityattributes | freight | Details commodity attributes such as value to weight conversion, density and probability of loading being restricted by weight |
| LT & MT | shipments | demand | Shipments "on current day" to be simulated in MT |
| MT | DepartureTimeProbabilities | freight | Initial tour departure time probabilities used in MT Pre-day |