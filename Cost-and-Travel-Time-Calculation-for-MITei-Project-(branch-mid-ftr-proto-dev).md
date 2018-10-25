Note: In ALL the travel time calculations, we assume the ones in the DB is in hours and the model coefficients are estimated with travel time in hours. Otherwise conversions need to be done.

# Walk
## Travel Time
`tt_walk=(d1+d2)/5`

# Bike
## Travel Time
`tt_walk=(d1+d2)/20`

https://www.vox.com/2015/10/8/9480951/bike-commute-data-strava

# Public Transit 
## cost
`cost_bus=dbparams.cost_public_first+dbparams.cost_public_second`
 
cost_public_first and cost_public_second are the from the AM_COSTS and PM_COSTS nodes defined in simrun_MidTerm config, usually set to learned_amcosts and learned_pmcosts in the demand schema

## travel time
`tt_bus_ivt=dbparams.tt_public_ivt_first+dbparams.tt_public_ivt_second`

`tt_bus_wait=dbparams.tt_public_waiting_first+dbparams.tt_public_waiting_second`

`tt_bus_walk=dbparams.tt_public_walk_first+dbparams.tt_public_walk_second`

`tt_bus_all=tt_bus_ivt+tt_bus_wait+tt_bus_walk`

In the mode destination models the walk time are not considered

# Private Bus cost
cost and travel time set to be the same as public transit

# Car
## cost
### ERP Cost
`cost_car_ERP_first = dbparams.cost_car_ERP_first`

`cost_car_ERP_second = dbparams.cost_car_ERP_second`

ERP cost are from the AM_COSTS and PM_COSTS tables

### OP Cost
`cost_car_OP_first = dbparams.cost_car_OP_first`

`cost_car_OP_second = dbparams.cost_car_OP_second`

`Per trip operational cost shown above = Distance * Operational Cost`

`For example for hev: Operational Cost = gasoline_cost_per_liter * gasoline_hev_economy_liters_per_km`

gasoline_cost_per_liter and the fuel economy is defined in the simulation config

Params to be used

>gasolineCostPerLiter = 0.66 electricityCostPerKWh = 0.11 gasolineICEVeconomyLitersPerKm = 0.098 gasolineHEVeconomyLitersPerKm = 0.05 BEVeconomyKWhPerKm = 0.212

### Parking Cost
`cost_car_parking = dbparams.cost_car_parking`

Parking cost is from the TAZ node

### Summation
`cost_cardriver=cost_car_ERP_first+cost_car_ERP_second+cost_car_OP_first+cost_car_OP_second+cost_car_parking`

`cost_carpassenger=cost_cardriver`

Cost car driver is used in the drive alone, and Cost car passenger/2 and /3 is used in the carpools.

## travel time
`tt_cardriver_ivt=tt_ivt_car_first+tt_ivt_car_second`

`tt_cardriver_out=1.0/6`

`tt_cardriver_all=tt_cardriver_ivt+tt_cardriver_out`

`tt_carpassenger_all=tt_cardriver_all`

# Motorcycle
## cost
`cost_motor=0.5*(cost_car_ERP_first+cost_car_ERP_second+cost_car_OP_first+cost_car_OP_second)+0.65*cost_car_parking`

## travel time
`tt_motor_all = tt_cardriver_all`

# Taxi
## cost
`cost_taxi_1 = basefare_taxi + fareperd_taxi * d1 + fareperwait * max(0, tt_ivt_car_first - d1/(40/60))`

`cost_taxi_2 = basefare_taxi + fareperd_taxi * d2 + fareperwait * max(0, tt_ivt_car_second - d2/(40/60))`

`cost_taxi =cost_taxi_1+cost_taxi_2`

Auto Sprawl 
>basefare = 1.8$ fareperd = 1.38 $/km fareperwait = 0.4 $/min

https://www.taxi-calculator.com/taxi-rate-baltimore/279

Auto Innovative 
>basefare = 2.6$ fareperd = 1.75 $/km fareperwait = 28/60 $/min

https://www.taxi-calculator.com/taxi-rate-boston/280

## travel time
`tt_taxi_all = tt_cardriver_all`

# SMS
## cost
`cost_SMS_1 = servicefee_SMS + basefare_SMS + fareperd_SMS * d1 + farepermin * tt_ivt_car_first`

`cost_SMS_2 = servicefee_SMS + basefare_SMS + fareperd_SMS * d2 + farepermin * tt_ivt_car_second`

`cost_SMS = math.max(cost_SMS_1,minfare_SMS) + math.max(cost_SMS_2,minfare_SMS)`

Auto Sprawl 
>servicefee = 2.35$ basefare = 1.1$ fareperd = 1.38$/km minfare_SMS = 6.85$ farepermin = 0.12$/min

http://uberestimate.com/prices/Baltimore/

Auto Innovative 
>servicefee = 1.85$ basefare = 2.1$ fareperd = 1.35$/km minfare_SMS = 6.85$ farepermin = 0.21$/min

http://uberestimate.com/prices/Boston/

## travel time
`tt_SMS_all = tt_cardriver_all`

# AMOD
## cost
The cost of AMOD is assumed to be 1.63/3.55 = 0.46 of the taxi cost
`cost_AMOD = 0.46*cost_Taxi`

## travel time
`tt_AMOD_all = tt_cardriver_all`

# AMOD pool
## cost
Assumed to be 0.7 of the AMOD cost
`cost_AMOD_Pool = 0.7 * cost_AMOD`

## travel time
`tt_AMOD_Pool_ivt = tt_ivt_car_first+tt_ivt_car_second+(d1+d2)/2/60`
`tt_AMOD_Pool_out = 1.0/6+1/10`
`tt_AMOD_Pool_all = tt_AMOD_Pool_ivt+tt_AMOD_Pool_out`