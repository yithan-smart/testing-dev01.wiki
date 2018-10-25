The overall flow of the parking model is illustrated in the following diagram. With more detail following. The overall purpose of this implementation is to account for queuing when facility capacity is reached. It is assumed vehicles do not cruise for parking (e.g. around the block) nor postpone the activity to later time. If a service road is present, the queue first will start block this road, and only after will start spilling over the main road link, blocking the general traffic flow of the left-most lane of the link. However, if the road link is made of a single lane only, then we assume no queue will form. We assume this independently of lane width to prevent clogging the network.

![](assets/Freight-parking-model-79072ff1.png)

## Notations

- SR = service road
- P = parking
- C = universal choice set
- Cn = individual choice set
- LB = Loading Bay (parking type)
- CRP = Carpark (parking type)
- DP = Double parking (parking type)

## N1. attempt parking?

Three conditions must be met such that parking is attempted:
- Vehicle has a set of establishments to deliver to or pickup from in a destination node
- Vehicle is located in the segment leading to the destination node
- At least one establishments is in a mall.

If the above conditions are met, then the vehicle will attempt park. For this the pickups/deliveries are aggregated (if required) into two types:
1. establishments in one or more malls
2. establishments outside malls

Example:

|Establishment| Mall | Processing Group|
|--- |--- |---|
| A | No | 1 |  
| B | A | 2 |
| C | A | 2 |
| D | No | 1 |

It is assumed only one mall is served per node. This check can be performed by accessing the table mall_establishment_map in the _HPC_ server, _simmobility_ database, _synpop12_ schema (or equivalent location). More details [here](https://github.com/smart-fm/lt-data/wiki/Firm-establishment-extra-processing).

The delivery time is aggregated across processing groups and the parking choice model is triggered once per mall.

Following, vehicle status changes from “drive” to “cruise” (UPDATE).

NOTE: make explicit that parking choice model is to be triggered first. Extra dwell time for non-mall activities is added before allowing the vehicle back on the network. Exception when choice is double parking, where vehicle needs to be removed for extra dwell time.

## N2. Choice set generation
The universal choice (C) set consists in three types of parking: LB (Loading Bays), CRP (Carpark), DP (Double Parking). To generate the individual choice set (Cn) we apply we following filters:
* CRP is in Cn if
  * vehicle is LGV AND
  * there is at least one available parking lot in CRP
* DP is in Cn if
  * segment number of lanes >1 per direction
  * there is no LTA-CCTV
* LB is in Cn if
  * segment number of lanes >1 per direction (TO BE CHECKED)

## N3. Parking choice

Details on the parking choice model can be found [here](https://github.com/smart-fm/simmobility/wiki/Freight-parking-choice-model).

## N4. Dwell until activity completion (DP parking)

1. Vehicle state is changed to "wait to park_DP"
2. The vehicle remains in such state until dwell time is completed
3. the vehicle can leave the queue, independently of the position in queue

## N5. Continue driving

Vehicle state is changed to "moving" and continue its journey to the next destination.

## N6. Wait until available capacity

1. Vehicle state is changed to "wait to park"
2. Vehicle remains in such state until  SR or P has spare capacity.

## Q1. Wait until P available

1. Capacity of the SR is reduced by 1 unit
2. The vehicle remain in the SR until  P has spare capacity
3. the SR capacity is increased back by 1 unit and the vehicle is removed from SR.

## V1. Dwell until activity completion

1. Vehicle state is changed to "parked"
2. P capacity is reduced by 1 unit
3. The vehicle stays in such state until dwell time completion
4. the vehicle leaves P and its spare capacity is increased by 1 unit
