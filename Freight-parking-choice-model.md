# General Description

The parking choice model is described according to the following dimensions
1. Model inputs
2. Model formulation

# Parking choice model inputs

Inputs can be broadly defined in three categories:
* tour attributes: attributes that describe the freight tour
* activity attributes: attributes that describe the type of activity to be performed at a given stop
* attributes of the alternatives: attributes that describe the spatial (static) features and the dynamic state of congestion of the alternative parking locations

| ﻿Attribute | Notation | Description | Variable values | Unit |
| --- | --- | --- | --- |--- |
| vehicle type | LGV | Maximum laden weight | 1,0 |  |
| number of workers | N_WORKERS | driver plus number of number of helpers. Defined in pre-day and available in the FAS as detailed [here](https://github.com/yithan-smart/testing-dev01/wiki/Pre-Day---Carrier-Operations-Planning).| 1, 2, 3 |  |
| parking duration | DURATION | Planned stop time, determined by the FAS table for a given destination ID | Continuous ≥0 | min. |
| shipment volume | VOLUME | Volume of goods | Continuous ≥0 | m^3 |
| cost | COST_LB, COST_CRP | Attribute of a parking location. Given a planned parking duration d of a vehicle, it returns the total amount of parking fee to be paid c. The total parking cost is described by four parameters (A, B, C, D). An example of parking cost function is: "A$ for first B minutes and C$ for each subsequent D minutes or part thereof". The total cost is therefore computed as follows: A + 1[d>B]\*⎡(d-B)/D⎤\*C ; where ⎡⎤ is the ceiling function, 1[x] is a binary variable taking value 1 whenever x is true and d is the parking duration. Examples of parking cost functions and relative parameters can be found in OneMotoring website. | Continuous ≥0 | SG$ |
| capacity | N_SERVERS | Number of parking slots at the virtual stop (VS) | Integer ≥0 |  |
| queue length | QUEUE | Number of vehicles waiting to park at a given time. This is the sum of the vehicles waiting to park located in the queue buffer (QB) and in the queue spillover (QS) | Integer ≥0 |  |
| Fine | FINE | Level of the fine (SGD) and is computed as follows: if vehicleType==LGV then fine=70, if vehicleType==HGV then fine=100 | Continuous ≥0 | SG$ |
| Patrolling frequency | PATROL_FREQ | Average number of visits of patrolling police car to the area per day (24h) | Discrete ≥0 |  |

# Parking choice model

The utility score obtained by an agent choosing an alternative is computed by sum of the products of the attributes (of the vehicle, activity and alternatives) and the respective beta coefficients, representing the sensitivity of an agent towards the attributes. The table below provides the coefficient estimates represented in a lua file, which are multiplied with the respective variables. The "Alternative" indicates in which utility function the product enters (three utility functions: LB, STR, CRP). ASC stands for alternative-specific constants. 

NOTE: HGVs face a choice only between LB and STR (they cannot enter the CRP), therefore the probability of CRP should be fixed at 0 and only probabilities for LB and STR parking should be computed.

|ID| Coeff. name | Input var. | Alt. | Coeff. value |
|--- |--- |---| ---| ---|
| 1 | b_queue     | ((((QUEUE/N_SERVERS)+1)^delta)-1)/delta   | LB | -10.5756 |
| 2 | b_cost_lb   | COST_LB                                   | LB | -1.01366 |
| 3 | b_volume    | (VOLUME/N_WORKERS)                        | LB | 0.602112 |
| 4 |  asc_crp    | 1                          | CRP | -3.638925 |
| 5 |  b_cost_crp | COST_CRP                   | CRP | -0.964774 |
| 6 |  asc_str        | 1                      | STR | -4.165678 |
| 7 |  b_expfine      | EXPFINE                | STR | -1.40715 |
| 8 |  b_expfine_hgv  | EXPFINE*(LGV==0)       | STR | 0.773932 |
| 9 |  b_workers      | WORKERS                | STR | 1.348070 |


Where:
* delta = -3.84706

* WORKERS is a dummy variable taking value 1 if there are more than 1 worker (hence whenever the driver has helpers), and is calculated as follows:
WORKERS=1 if N_WORKERS>1, 0 otherwise.

* EXPFINE is the expected fine for on-street parking, and is calculated as follows:
EXPFINE=FINE*(1-exp(-(PATROL_FREQ/(24*60))*DURATION))

* PATROL_FREQ=2
