# Input
SimMobility requires a detailed representation of the road network. The details about the various components of the road network can be found [here](https://github.com/smart-fm/simmobility/wiki/SimMobility-road-network).
Besides, public transits (bus and train) data are required. The details of public transit data can be found [Bus](https://github.com/smart-fm/simmobility/wiki/Bus-Controller) and [Train](https://github.com/smart-fm/simmobility/wiki/Train-Controller). 

# Data generation
## Road Network
Combined the existing SimMobility Singapore road network 2012 with the proposed Mount Pleasant network and proposed North-South Expressway which provided from LTA??
### Data Source: LTA's proposed Mount Pleasant network
- Converted the network into SimMobility data format. 
- The no. of lane and speed limit are determined based on the road category, the major roads have the more no. of lanes and higher speed limit.
- No turning restrictions except U-turn. 
- Signalized intersections. 
### Data Source: LTA's proposed North-South Expressway
- Converted the network into SimMobility data format.
- Added ramps (the exits of the expressway) at the left, located major links at the right of the roads. 
- Included expressway U-turn from (to-city) way to (to-woodlands) way.

## Public Transit
### Bus Services
Combined the existing SimMobility Singapore Bus Transit 2012 with two shuttle bus lines (loop service) which proposed by ETH in Jun 2017. The shuttle bus lines serve 18 new bus stops within Mount Pleasant area.

_(Notes: Mount Plesant's Shuttle Bus Services, the bus stop, bus dispatch frequency and pt_bus_stop data were provided by ETH. However, the shuttle bus routes are different from ETH's design, because of the differences road network between SimMobility Singapore 2030 and ETH Singapore 2030.)_

### Train Services
Provided by LTA. Converted them into SimMobility data format. Only included all the train stations located in Singapore. In yr 2030, there are 190 MRT stations in Singapore and 11 train service line (Circle Line, East-West Line, Downtown Line, North-East, North-South, Thomson-East Coast Line, Bukit Panjang LRT, Punggol West LRT, Punggol East LRT, Sengkang West LRT, Sengkang East LRT). The time average of train frequency is around 6 mins. 