The major differences between private (i.e., for personal usage) and freight vehicles route choice are summarized as below.
1. The model structure is different. Truck route choice has two stages: the first step is the planning of routes by carriers in pre-day and the the second step is routing by drivers in within-day.
2. The route choice model is freight-vehicle specific and incorporates in the utility function: driver characteristics, truck characteristics, and route attributes.

# 1. Structure
Truck route choice consist of two steps, in pre-day and within-day respectively.
1. Before making a trip, the carrier plans for the route in advance. Usually in one tour (defined as a sequence of trips starting from and ending at the base), a truck delivers to multiple locations. The carrier decides the sequence of stops as well as the routes between stops. We assume the carrier minimizes the total generalized cost (assumed = time) based on historical traffic data.
1. In ‘within-day’ re-routing is triggered to produce on-the-fly routes between origins and destinations.

# 2. Pre-day (enhancement to current implementation)
In the planning phase, each driver departs from his base and visits predefined stops, and then finally return to the base. The departure time from the base is also specified. We perform a “next-closest” heuristic to determine the sequence of stops and the routes. The heuristic selects the stop that is the closest to the current stop as the next stop to visit and selects the shortest path as the route chosen. Here the shortest path is defined by shortest in travel time for the period of day (1 hour periods, historical data). The time to lay over at each stop is drawn from a random distribution.

# 3. Within-day (new implementation)
There are two steps in the within-day route choice. First, given an OD pair, a set of alternative routes are generated for the driver to choose from. This step is called pathset generation. Second, a discrete choice model is specified, which describes the perceived utility of each alternative route. Then the probability of choosing each route is calculated and the final route chosen is determined by comparing with a randomly drawn number. See following sections for more details.

## 3.1 Pathset generation
No modifications are required to the pathset generation algorithm. Since pathsets are stored in the database, we just need to retrieve them for simulation.

However, vehicles exceeding 2.6 meters width (oversized trucks) are restricted from using controlled roads. The controlled roads are matched with SimMobility links and the links inaccessible for these vehicles are stored in a CSV file [(link here)](assets/Freight-vehicles-route-choice-b2bf6ad9.csv).

The list of controlled roads is from [LTA website](https://prompt.lta.gov.sg/WebUIPWAS/Information/RoadsControlledList.aspx). Vehicle width should be read from the _vehicle_ table in the database. We should not consider paths containing these links when reading from the pathset table nor when generating new paths.

## 3.2 Route choice model
A path-size logit model is specified as the route choice model. The utility consists of travel time, travel cost, travel distance, highway distance, number of signals, number of right turns, and corresponding dummy variables. In addition, travel time, travel cost, and travel distance are interacted with an owner-operator dummy variable; highway distance is interacted with an LGV dummy variable, respectively. Based on the model, the probability of choosing each route can be calculated. Then a random number is drawn to determine which route is chosen.

### 3.2.1 Utility function
The utility for a path is the sum of variables multiplied by corresponding coefficients. The variables included in the utility function are listed in the table below.

Some of them are invariant (indicated in the last row by N), so they are already stored in the database. Check from schema _routechoice_, table _pvt_path_. These attributes can be found in the table. Others need to be generated (indicated in the last row by Y), which will be further explained in the following.

The coefficients will need to be calibrated further using real-world sensor counts of truck flows (also used in MT calibration, meaning that these parameters will be added to the freight_calibration.csv file), so that the simulated flows can match well with the ground truth.

| |Variable | Coefficient | Generated during supply |
|--|--|--|--|
|1|     Travel Time|    -0.0036| Y|
|2| 	Travel Cost|	-0.167|	Y|
|3|	Highway Distance / Length|	1.349|	N|
|4|	Path with Minimum Distance|	0.325|	N|
|5|	Path with Minimum Travel Time|	0.578|	Y|
|6|	Path with Maximum Highway Usage|	0.122|	N|
|7|	Path Size|	1.0|	N|
|8|	Travel Time * Owner Operator|	-0.000938|	Y|
|9|	Travel Cost * Owner Operator|	-0.00279|	Y|
|10|	(Highway Distance / Length) * LGV|	-0.842|	Y|

### 3.2.2 Path attributes
Variables 1 – 8 are attributes only associated with the path. Only travel time (and minimal travel time dummy) and travel cost variables need to be generated during simulation. The reason is that the former is dependent on traffic conditions updated in simulation, and the latter is dependent on period of day that the vehicle passes through the ERP toll gantry.

**Travel Cost**

The unit of travel cost variable is SGD. The travel cost variable is the sum of two parts: ERP cost and petrol cost.
The information for ERP gantries (locations and time-dependent toll rates) are stored in the SimMobility database. The total ERP cost for a path is the addictive sum of ERP costs of all links along the path. Note that ERP is also dependent on the vehicle configuration.
Petrol cost is calculated by: the total distance times petrol consumption per km times the petrol price per unit consumption.

Based on [summary statistics from LTA](https://www.lta.gov.sg/content/dam/ltaweb/corp/PublicationsResearch/files/FactsandFigures/Statistics_in_Brief_2009.pdf), petrol consumption (litres per 100km) is: 10.0 for LGV, 14.9 for HGV, and 50.2 for VHGV (2008 statistics). The petrol price is 2.11$/litre (Shell FuelSave 95). So petrol cost (in SGD) per km is: 0.211 (LGV), 0.314 (HGV), 1.0592 (VHGV).
The function that calculates the travel cost for private use cars with the information retrieved from database: _PathSetManager.cpp :: getPathTravelCost()_. Modify the petrol cost parameter to **0.211 SGD/km for LGV**, **0.689 SGD/km for HGV/VHGV**, the latter being an average of HGV and VHGV.

**Travel Time**

The unit of travel time is seconds. There are two types of travel time: one is the Default Travel Time attributed to each segment based on some previous calculations; the other is Real Time Travel Time, which is based on the average time experienced in previous simulation runs. Each road segment has several travel time records for different period of day. During simulation, the time to traverse for each segment for a specific period of day is stored in a temporary data structure, after which the data is updated to the table in database. Table names:
_realtime_traveltime= "realtime_travel_time"_
_default_traveltime = "Singapore_Updated_link_default_travel_time"_.

We need to use Real Time Travel Time. As mentioned above, during the simulation run the travel time is updated. However, it is insufficient to only simulate truck flows in the network since passenger vehicle and public vehicle flows also have impacts on traffic conditions. In that sense, we need to load background traffic data to the network while simulating truck route choice.

### 3.2.3 Driver and truck characteristics
Different from private passenger vehicle route choice, truck route choice shows higher taste variations among specific groups. We capture this effect by considering the following characteristics:
1. The employment type of truck driver – owner-operators are more likely to be cost bearers so they have different choice behaviors from 'hired' drivers. An owner-operator driver is defined as a driver who: (A) works for a company having only 1 employee (Check the _jobs_ table and _establishment_ table); and (B) has only one freight vehicle associated with that company (vehicleOwnership table). A hired driver is a driver who works for a company with more than one employees.
2. The configuration of truck – HGVs and VHGVs are heavier and in general wider than LGVs, so they have higher tendency to avoid narrow roads of low classes compared to LGVs. LGV is defined as a truck with maximum laden weight (Mlw) no more than 3,500 tons, while an HGV_VHGV has Mlw of more than 3,500 tons.

In the table above, variables 9 – 12 are path attributes interacted with dummy characteristic variables. For an example, Travel Time * Owner Operator equals travel time for owner operators and 0 for hired drivers, i.e., meaning travel time if driver type is owner operator. Highway Distance * LGV equals highway distance if vehicle type is LGV or 0 otherwise.

### 3.2.4 Route selection
Finally, the utility for each route for each driver is calculated.
1. Obtain logsum by summing up the exponent of all the utilities for an OD pair.
1. In the pathset C_n for this OD pair, the probability for user n to choose route i: P(i|C_n) = exp(utility)_in/logsum.
1. Draw a random value from uniform distribution U(0,1).
1. Iterate the pathset while accumulating their P(i|C_n) and comparing it with the random number. Stop the process until the accumulated value exceeds the random number, and the last route of which the utility is accumulated is considered as the chosen one.

Here is the pseudo code:

```
Set upperProb = 0.   
Draw a random number X between 0.0 and 1.0 for agent n.    

For each path i in the PathSet(O, D):    
    Set prob = exp(utility)_in / logsum.    
    Set upperProb += prob.   
    If X <= upperProb:   
        agent n chooses path i from the Pathset.   
```

Find the implementation of route selection in: _sim_mob::PathSetManager::getBestPathChoiceFromPathSet_.