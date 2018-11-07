
-- Energy Output
The following columns are written in the `energy_output.csv` file:
- `ind_id`: ID of the vehicle driver
- `veh_type`: Drivetrain type for private vehicles or for service vehicles `BUS`, `SMS`, `TRAIN`.
- `trip_id`: ID number of trips (same as `ind_id` if a private trip)
- `subtrip_id`: ID of subtrip (relevant for bus/train)
- `fromNode`: origin node of trip
- `toNode`: destination node
- `start_time`: start time of trip
- `distance`: distance in kilometers
- `time`: time in minutes
- `kWh`: energy consumption in kiloWatt-hours
- `GGE`: gasoline gallon equivalent (this field is currently unused, so it always returns 0).