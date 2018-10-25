The freight models use a two-step calibration process: (1) Long-term and (2) Mid-term. The Mid-term calibration process is set up to run the Simultaneous Perturbation Stochastic Approximation (SPSA) and Weighted Simultaneous Perturbation Stochastic Approximation (W-SPSA) algorithm (similarly to the mid-term passenger models). However, current calibrations are performed manually by changing the input parameters due to:
* Sensitivity of the algorithm to seed values
* Slow computational performance

These algorithms are available in the [calibration-freight branch of SM tools](https://github.com/smart-fm/sm-tools/tree/Calibration-freight). 

In the Singapore application, calibration is performed against screenline counts for LGV and HGV (any vehicle > HGV), using the same dataset as SimMobility "Passsenger" (LTA 2013 traffic counts, single day, ~400 sensors).

The calibration algorithms read all variables defined in the file freight_calibration.csv, whose explanation and seed values are detailed below:

| Variable name | Seed Value | Purpose |
|---------------|------------|---------|
| CARRIER_UNAVAILABLE_VEHICLE_FACTOR | 0.025 | % vehicles that are "stopped” (e.g. maintenance, others), thus not allowed to enter the simulation. Only vehicles belonging to categories not specified as "for-hire" carriers will be target of this. Parameter allows shifting demand from "own-account" to "for-hire", by increasing vehicles not in use. |
| WL_LGV_a | 0.173 | Payload factors distribution function parameters, currently not in use  |
| WL_LGV_b | 3.439 | |
| WL_LGV_c | -0.1458 | |
| WL_HGV_a | 0.00459 | |
| WL_HGV_b | 4.803 | |
| WL_HGV_c | -3.787e-17 | |
| WL_HGV_d | 37.02 | |
| WL_VHGV_a | 0.5166 | |
| WL_VHGV_b | 0.9403 | |
| WL_VHGV_c | 0.0369 | |
| DT_LGV_a | 0.03694 | Delivery thresholds distribution function parameters |
| DT_LGV_b | -0.2351 | |
| DT_HGV_a | 0.03785 | |
| DT_HGV_b | 1.303 | |
| DT_VHGV_a | 0.007684 | |
| DT_VHGV_b | 2.149 | |
| LGV_STOP_THRESHOLD | 55 | Upper bound of stop frequency distribution draw |
| HGV_STOP_THRESHOLD | 40 | |
| VHGV_STOP_THRESHOLD | 30 | |
| MU_STOPTIME | 2.62 | Stop time distribution mean |
| SD_STOPTIME | 1.00 | stop time distribution standard deviation|
| UPPER_STOP_DURATION | 53.0 | Upper bound of stop time distribution draw |
| LOWER_STOP_DURATION | 4.0 | Lower bound of stop time distribution draw |
| CARRIER_SAVING_TYPE_DISTANCE_PROBABILITY | 0.5 | Probability of a carrier optimizing route given travel time or travel distance (*not used at the moment*) |
| VEHICLE_UTIL_TIME | 12.0 | Maximum time a vehicle can be driver for in a day |
| MIN_VEHICLE_AVAIL_TIME | 2.0 | Minimum available time for a vehicle to be selected to perform a tour |
| MAX_TOUR_TIME | 8.0 | Maximum tour time allowed for in the tour building process|
| DIRECT_BIAS | 0.05 | % of shipments that are 'direct', meaning that the vehicle will only carry that shipment in the created tour |
| LATEST_DEPARTURE_INTERVAL | 44 | The input value should range from 1~48 (same as the interval column in freight.DepartureTimeProbabilities). |
| SUPPLIER_SELECTION_ALPHA | 0.0283 | Alpha coefficient of supplier choice model |
| SUPPLIER_SELECTION_BETA | 0.0383 | Beta coefficient of supplier choice model |
| SUPPLIER_SELECTION_GAMMA |-0.0249 | Gamma coefficient of supplier choice model |
