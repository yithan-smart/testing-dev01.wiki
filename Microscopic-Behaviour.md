## Public Transit Implementation in SimMobility Short-term
SimMobility mid-term provides the trip-chains containing the origin, destination and the mode of transport to SimMobility short-term. The persons marked with mode of transport as `BusTravel` or `MRT` or `PT` will use public transportation to complete their trips. The persons may choose any of the available public transportation options based on the current network situation. 

### System Initialization
1. Load the road network and the public transit network. 
2. Load the bus schedule and bus route information from the database. This information is used by the `BusController` to assign the bus routes to drivers and dispatch them as per the given schedule.
3. Load the trips chains from the database or the XML file (based on the [configuration](https://github.com/smart-fm/simmobility/wiki/Short-Term-Configuration#load_agents)). 
4. Generate the person objects corresponding to the loaded trip-chains. 
5. Perform public-transit route choice for person objects that have the mode of transport as `PT`, `BusTravel` or `MRT` and generate detailed sub-trips.

### System Behaviour
The agent's behaviour is governed by its role. This behaviour is carried out during every frame tick. The responsibilities of the different roles (relevant to Public transit) are detailed below.

####Pedestrian
1. A person takes up this role on the way to the public transit stops, such as `BusStop` or `TrainStop`, or from the stops to the final destination.
2. Currently, the pedestrian model is rudimentary. The pedestrian covers the straight line distance to the destination at a constant speed defined in the [configuration file](https://github.com/smart-fm/simmobility/wiki/Short-Term-Configuration#person_characteristics).
3. Once the destination is reached the person changes to the next role.

####WaitBusActivity
1. A person takes up this role while waiting for a bus at the bus stop.
2. On receiving a message indicating the arrival of a bus, the person makes the boarding decision. This is based on whether the bus route contains the person's destination bus stop.
3. If the person has decided to board the bus, it sends a message to the `BusDriver` indicating the desire to board the bus.
4. If the waiting person receives an success message, the WaitBusActivity role ends and the person assumes the role of a Passenger.If the waiting person receives a failure message, the person continues the WaitBusActivity role.

####Passenger
1. A person assumes this role when it is inside a Bus or a Train. As a result, this role is sub-divided into 2 types: Bus Passenger and Train Passenger.
2. The train passenger role is rudimentary. The train passenger receives a message informing it of the arrival of the destination station. This message is sent based on the expected travel time in the train. On receipt of this message, the person switches to the next role.
3. As a bus passenger, the person decides to alight at a bus stop on the receipt of a stop arrival message from the bus driver.
4. If the person has decided to alight, it sends a message to the bus driver indicating its desire to alight. On alighting, the person switches to the next role.

####BusDriver
1. The main task of the BusDriver is to drive along the bus route. The driving behaviour is governed by the driver behaviour models. However, with respect to the public transit implementation, the bus driver performs additional tasks.
2. The bus driver notifies all passengers of the arrival of a stop so that the passengers can make the decision to alight.
3. The bus driver also notifies the waiting persons of the bus arrival via the `BusStopAgent`.
4. On receiving the attempt to board message from the waiting person, the bus driver checks for available space in the bus and responds accordingly.
5. The bus driver also calculates the dwell time at each stop based on the number of person that are boarding and alighting. The boarding and alighting characteristics of each person is defined in the [configuration file](https://github.com/smart-fm/simmobility/wiki/Short-Term-Configuration#person_characteristics).

####BusStopAgent
1. This agent is not a person agent. It is created for every bus stop in order to handle the waiting persons.
2. A waiting person at a bus stop sends a message to the BusStopAgent to indicate that it is waiting for a bus.
3. On the arrival of a bus, this agent notifies every waiting person who then decide whether or not to board.
4. Once a person has successfully boarded a bus, the BusStopAgent removes it from its list of waiting persons.