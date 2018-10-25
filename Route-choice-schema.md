**pt_edge**

| Column name        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| start_stop         | Stop id for the starting vertex                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| end_stop           | Stop_id for the ending vertex                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| r_type             | Service line type. Example: “Bus”, “LRT”, “Walk”                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| service_line       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| road_index         | Index for road type: 0 for Bus, 1 for LRT, 2 for Walk                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| stop_link_sequence |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| road_edge_id       | Strings of passing road segments by current edge as specified in edge_id. Example:”4/15/35/43”, each number corresponds to a road segment between two adjacent stops along service lines. Road_edge_id containing single “edge_id” are referring to the road segment between two adjacent stops along service lines as specified in R_service_lines. Road_edge_id containing more than 1 “edge_id” are virtual edges representing traversing the edges sequentially without a transfer in between. |
| r_service_lines    | if the edge is a route segement, it contains services line/direction that travelling on this route segment. If this edge is a walking leg, it is string “Walk”                                                                                                                                                                                                                                                                                                                                     |
| link_travel_time   | Estimated travel time (in seconds) on current edge. If it is a transit leg such as RTS or Bus, it is the estimated in-vehicle travel time on current route segment. If it is a walking leg, it is the estimated walking time on current walking leg.                                                                                                                                                                                                                                                            |
| edge_id            | Id for current edge                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| wait_time          | Estimated waiting time to embark on current edge. Data obtained from scheduled service line information.                                                                                                                                                                                                                                                                                                                                                                                           |
| walk_time          | Estimated time (in seconds) required to walk to the stop                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| transit_time       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| transfer_penalty   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| day_transit_time   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| dist               | Distance in km                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

**pt_path**

| Column name                        | Description |
|------------------------------------|-------------|
| pathset_origin_node                |             |
| pathset_dest_node                  |             |
| scenario                           |             |
| path                               |             |
| path_travel_time_secs              |             |
| total_distance_kms                 |             |
| path_size                          |             |
| total_cost                         |             |
| total_in_vehicle_travel_time_secs  |             |
| total_waiting_time                 |             |
| total_walking_time                 |             |
| total_number_of_transfers          |             |
| is_min_distance                    |             |
| is_valid_path                      |             |
| is_shortest_path                   |             |
| is_min_in_vehicle_traveltime       |             |
| is_min_number_of_transfers         |             |
| is_min_walking_distance            |             |
| is_min_travel_on_mrt               |             |

**pt_vertex**

| Column name  | Description |
|--------------|-------------|
| stop_id      |             |
| stop_code    |             |
| stop_name    |             |
| stop_lat     |             |
| stop_lon     |             |
| ezlink_name  |             |
| stop_type    |             |

**pvt_path**

| Column name                        | Description |
|------------------------------------|-------------|
| pathset_origin_node                |             |
| pathset_dest_node                  |             |
| scenario                           |             |
| path                               |             |
| path_travel_time_secs              |             |
| total_distance_kms                 |             |
| path_size                          |             |
| total_cost                         |             |
| total_in_vehicle_travel_time_secs  |             |
| total_waiting_time                 |             |
| total_walking_time                 |             |
| total_number_of_transfers          |             |
| is_min_distance                    |             |
| is_valid_path                      |             |
| is_shortest_path                   |             |
| is_min_in_vehicle_traveltime       |             |
| is_min_number_of_transfers         |             |
| is_min_walking_distance            |             |
| is_min_travel_on_mrt               |             |

**erp_gantry_zone**

| Column name | Description |
|-------------|-------------|
| Gantry_no   |             |
| Zone_Id     |             |

**erp_section**

| Column name    | Description |
|----------------|-------------|
| section_id     |             |
| link_id        |             |
| ERP_Gantry_No  |             |
| aimsun_id      |             |