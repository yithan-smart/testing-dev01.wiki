# Study Area 
SimMobility is capable of allowing a mode only within a region which is called study area. For example for L2NIC projects Autonomous Mobility On Demand(AMOD) service is available only within a particular region. The AMOD vehicles is allowed to pickup, drop-off and cruise within the study area only. Pre-day simulation will take care of the restriction to choose the mode AMOD only if Pickup drop-off both in the study area. Supply simulation will take care of the AMOD vehicle cruising within the study area only.

## How to run Pre-day with Study Area enabled (@Nishant)

## How to run Within-day with Study Area enabled
To run supply with study-area enabled need to do the following
- Generate all node to all node path-set within study area
- Configure the XML file to enable study area
- Provide the study area related stored procedure in the configuration file

### Generate all node to all node path-set within study area (@cy)

### Configure the XML file to enable study area
There are study area related configuration exist in the `simulation.xml` and `simian_MidTerm.xml` file

In the 