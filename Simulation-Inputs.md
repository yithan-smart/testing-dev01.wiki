## Short-term  
* Demand
  - [Trip Chains](https://github.com/yithan-smart/testing-dev01/wiki/Specifying-the-Short-Term-demand)  
  - [Route Choice](https://github.com/yithan-smart/testing-dev01/wiki/Enabling-Private-Traffic-Route-Choice)   
* Supply      
  - [Road Network](https://github.com/yithan-smart/testing-dev01/wiki/Specifying-the-Road-Network)         
  - [Driver Characteristics](https://github.com/yithan-smart/testing-dev01/wiki/Driver-Characteristics)  
  - [Public Transit](https://github.com/yithan-smart/testing-dev01/wiki/Public-Transit-in-SimMobility)
 
## Mid-term
The SimMobility mid-term architecture comprises three interconnecting components, namely the Pre-day, Within-day and supply simulators, whose roles are explained [here](https://github.com/yithan-smart/testing-dev01/wiki/Mid-Term-Parameters#simmobility-mid-term-module-parameters).
### Pre-Day   
Mid-term preday has two modes of execution - logsum and simulation. All necessary logsums from preday choice models are pre-computed in the logsum mode. The simulation mode uses these pre-computed logsums as it iterates through the system of choice models to build an [activity schedule](https://github.com/yithan-smart/testing-dev01/wiki/Day-activity-schedule) for each individual in the population. The procedure to switch between these two modes is explained [here](https://github.com/yithan-smart/testing-dev01/wiki/Mid-Term-Configuration#preday). The inputs required for each of the two modes are listed below. 
#### logsum mode        
* [population](https://github.com/yithan-smart/testing-dev01/wiki/Population)  
* [zone level inputs](https://github.com/yithan-smart/testing-dev01/wiki/Zonal-data)        

#### simulation mode
* [population](https://github.com/yithan-smart/testing-dev01/wiki/Population)  
* [zone level inputs](https://github.com/yithan-smart/testing-dev01/wiki/Zonal-data)        
* [logsums](https://github.com/yithan-smart/testing-dev01/wiki/Logsums)  
   
### Within-Day     
#### demand 
* [day activity schedule](https://github.com/yithan-smart/testing-dev01/wiki/Day-Activity-Schedule)
* [route-choice related inputs](https://github.com/yithan-smart/testing-dev01/wiki/Route-choice:-public-transit-and-private)    
* [supply-withinday feedback tables](https://github.com/yithan-smart/testing-dev01/wiki/Withinday-feedback-tables)
               
#### supply     
* [road network](https://github.com/yithan-smart/testing-dev01/wiki/SimMobility-road-network) 
* [public transit related inputs](https://github.com/yithan-smart/testing-dev01/wiki/Public-Transit-in-SimMobility) 

## Long-term

Please refer to SimMobility [Long-term wiki page](https://github.com/smart-fm/lt-data/wiki)