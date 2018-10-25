# Parking model

Details on the parking choice model can be found [here](https://github.com/smart-fm/simmobility/wiki/Freight-parking-choice-model).

Details on the behavioral model framework can be found [here](https://github.com/smart-fm/simmobility/wiki/Freight-parking-model).

# Supply model

The parking supply model follows largely the bus movement _in to_ and _out of_ bus stops as well as the bus stop implementation. These are detailed in:
1. _[Virtual bus stop and bus simulation](https://github.com/smart-fm/simmobility/wiki/Supply)_
2. _[Movement and dwell time of buses in DynaMIT 2.0 and SimMobility: Technical Specifications](https://github.com/smart-fm/simmobility/wiki/images/Tech_Spec_PT_Supply_DynaMIT_SimMobility_20131122.pdf)_

However, it also expands the prior model by:

1. Generalizing the bus stop as a **parking**. Further details [here](https://github.com/smart-fm/simmobility/wiki/Parking-Supply-Representation-Design).
2. Adding a **service_road** element, which represents a secondary road connecting the parking facility to the main road link.

Furthermore, we leverage on this implementation to model in-lane / double parking.If vehicles choose to further queue on the "main street" upon capacity unavailability in both (1) and (2), and leading to a queue **Spillover**. The direct impact of in-lane / double  parking is a reduction in road capacity with subsequent increase in travel time. In-lane parking is assumed to take place in the outermost lane and never if the road has only one lane, as in that case the whole traffic will be blocked. This is controlled simply by not placing infrastructure in one-lane roads.

All above mentioned vehicle movements are illustrated below.

![](assets/Freight-Parking-(Parking-implementation-test-case)-fa49f57e.png)

In the figure above:
* Green arrows mimic the vehicle movement when both service road and parking are full, requiring the latter to release 1 unit of capacity and propagate to the first.
* Yellow arrows mimic the vehicle movement when parking is full but there is capacity left in the service road.
* Blue arrows mimic the movement direct to the parking infrastructure and back into the road network.
* The orange arrow indicates when capacity left  of the service road is set to zero and leaving the queue after the dwell time is allowed, mimicking in-road parking.

# Outputs

Several reports specific to parking are detailed [here](https://github.com/smart-fm/simmobility/wiki/Simulation-Input-&-Output-(Freight-specific)), namely:
* vehicle parking report
* mall parking report
* area parking report 