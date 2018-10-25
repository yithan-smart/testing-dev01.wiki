< This page describes the list of outputs generated from MT-supply simulation with 2030 data>
### 1. Supply Output Tables
Supply output are stored in 172.25.184.71 server, under simmobility_l2nic2b database, schema *scenario_id*. Other main input tables which are DAS, vehicle_fleet, and parking_operation are also stored in the same schema. The list of tables is shown below:
 - ctlr_assignments
 - ctlr_dropoffs
 - ctlr_pickups
 - ctlr_requests
 - journey_time
 - link_travel_time
 - parking_info
 - sms_status
 - sms_time_segment
 - subtrip_metrics
 - travel_time
 - waiting_time
 - input_das
 - input_veh_fleet
 - input_parking

The **ctlr_requests, ctlr_assignments, ctlr_dropoffs, ctlr_pickups** tables contain information about the requests, assignments, pick-up, drop-off activities. They are derived from the Oncall_Taxi_Trajectory.csv. The format of those tables is given as below:
  1. t_s: time of day in second
  2. controller_id: applicable to ctlr_request and ctlr_assignments only.
  3. person_id
  4. driver_id
  5. origin_node
  6. destination_node

For the other tables, please refer to [SimMobility Mid Term Output page](https://github.com/smart-fm/simmobility/wiki/Mid-Term-Output).

### 2. Stored Procedures to analyze supply output

In order to obtain the indicators for scenario evaluation, the analysis SQL functions are created and put under **analytics** schema. The scenario_id is passed as variable to execute these functions. For example, to get the controller statistics for "s2b_base_mp_1909" scenario, run the query:

  SELECT * FROM analytics.controller_stats('s2b_base_mp_1909')

For the list of functions, input tables and output criteria, please refer to [this document](https://docs.google.com/document/d/1xhGsrl5JjFzGQNnBlEzX0-nRf0FKP-RGKgHK5_ZOh7o/edit?ts=5ba9c656).

 

