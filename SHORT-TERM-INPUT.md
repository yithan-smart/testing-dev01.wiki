SimMobilityST requires the following inputs:           
        
- Road network of the area that is to be simulated            
- The traveler trip chain information of the agents in the simulation            
- The driver characteristics (e.g., aggressiveness, planning capabilities, look-ahead distance, reaction time etc)               
- The pathsets that are generated as a part of the Mid-term model        
                  
These main inputs are supplied to SimMobilityST through a series of configuration files as follows.          
             
####Road Network 
***
The Network Database contains the physical representation of the network. The network in SimMobilityST is composed of a road network layer, a pedestrian layer and a public transportation layer. The network layer, in turn, is composed of Nodes and Links, with Segments, Polylines and Lanes, the public transportation layer with bus stops, bus routes etc.   

This network is supplied as an input to the simulation through the network section in the file **simrun_ShortTerm.xml** either as a database or as files.  

#####How to supply network through database   
   
In order to supply the network through database, the _network_source_value_ should be specified as "database". In this case, it is mandatory to give information on the source and log in credentials for the database in the _network_database_ where _database_ specifies the database id and _credentials_ specifies the credential id. Sample of this section is as follows.   

``` 
<network>   
   < network_source value= "database" />   
   < network_database database= <database_id> credentials= <credential_id> proc_map=simmobilitycity />         
</network>   
```     
      
This is used to establish connection with the database that is holding the network data. The database and credential information can be configured in the simulation.xml file (details mentioned in the configuration section). _proc_map_ specifies the group of stored procedures that are to be executed in order to load the various components of the network into the simulation. This is specified in the _db_proc_groups_ section in the same file simrun_ShortTerm.xml. Sample of the section is as follows.   

```        
<db_proc_groups>          
     <proc_map id="simmobilitycity" format="aimsun" >   
       <mapping name="nodes" procedure="get_nodes()" />    
       <mapping name="links" procedure="get_links()" />          
       <mapping name="turning_groups" procedure="get_turning_groups()" />              
       <mapping name="turning_paths" procedure="get_turning_paths()" />            
       <mapping name="turning_polylines" procedure="get_turning_polylines()" />            
       <mapping name="turning_conflicts" procedure="get_turning_conflicts()" />            
       <mapping name="road_segments" procedure="get_road_segments()" />          
       <mapping name="segment_polylines" procedure="get_segment_polylines()" />        
       <mapping name="lanes" procedure="get_lanes()" />       
       <mapping name="lane_polylines" procedure="get_lane_polylines()" />        
       <mapping name="lane_connectors" procedure="get_lane_connectors()" />          
       <mapping name="bus_stops" procedure="get_bus_stops()" />      
       <mapping name="pt_bus_dispatch_freq" procedure="get_pt_bus_dispatch_freq()" />      
       <mapping name="pt_bus_routes" procedure="get_pt_bus_routes()" />      
       <mapping name="pt_bus_stops" procedure="get_pt_bus_stops()" />         
       <mapping name="erp_gantry_zone" procedure="get_erp_gantry_zone()" />          
       <mapping name="erp_section" procedure="get_erp_section()" />            
       <mapping name="erp_surcharge" procedure="get_erp_surcharge()" />       
       <mapping name="trip_chains" procedure="get_trip_chains()" />  
     </proc_map>         
     .        
     .        
     .             
</db_proc_groups>    
```      
If the network pertaining to this proc_map is to be loaded, then the _proc_map_ in the _network_database_ should be specified as "simmobilitycity". This is how network is supplied to a simulation through database.   
    
#####How to supply network through xml files:    
The other case is to supply the network through files. If so, the _network_source_value_ should be specified as "xml" and the paths for the input and output file should be given in _network_xml_file_input_ and _network_xml_file_output_ respectively in the following format.   

```       
<network>    
     < network_source value= "xml" />   
     < network_xml_file_input value= <file_path> />    
     < network_xml_file_output value= <file_path> />         
</network>   
```     
(Need to add explanation on xml file formats)      
    
####Traveller Trip Chains   
***
SimMobilityST takes the trip chain as input and provides a microscopic level simulation. These trip chains are supplied either through database or through files. The _load_agents_ is used to specify the order in which the agents are to be loaded into the simulation.   
   
#####How to supply trip chains through database:  
If the value is set to “database” as `<load_agents order = “database”>`, the agents will be loaded from the database based on the stored procedure specified in the proc_map _trip_chains_ pertaining to the network.  
   
#####How to supply trip chains through xml files:   
If the value is set to “drivers” as the following format, 
`<load_agents order = “drivers”>`, the agents will be loaded from the files that are specified in _tripFiles_. The tripchain files can be specified in the following format.  
   
```    
<tripFiles>     
     <tripFile name = “CarTrips” fileName = <file-path> />         
     <tripFile name = “TruckTrips” fileName = <file-path> />         
</tripFiles>  
```   
   
A  sample format of the file carTrips is shown below.    
    
```   
<?xml version="1.0" encoding="UTF-8"?>   
   <trips>   
     <trip>   
       <subTrip mode="Car" originNode="10318" destNode="10334" time="0"/>   
     </trip>   
     <trip>   
       <subTrip mode="Car" originNode="12283" destNode="19650" time="0"/>    
     </trip>   
     .  
     .  
   </trips>  
```      
   
####Pathsets   
***
Pathsets are a set of paths that are available for any given origin-destination pair. The pathsets are to be generated before running SimMobilityST. The procedure to generate these pathsets is explained in the Pathset Generation section.  
    
The generated pathsets are passed to SimMobilityST as an input through pathset_config.xml file. The path of this file is specified in _path-set-config-file_ in simrun_ShortTerm.xml as follows.     
`<path-set-config-file value=<file-path> />`       
In the pathset-config file, it is required that _private_pathset_ and _public_pathset_ are enabled and are set to normal mode. The tables for private pathsets, historical travel time and default travel time are provided. The stored procedures that are required to access the required tables are also mentioned. The other sections such as the _utility_parameters_ etc are used for path choice.     
Sample of the file is as follows.   
    
```     
<pathset enabled = "true">          
   <private_pathset enabled="true" mode="normal">      
     <tables pathset_table=<private_pathset_table> ...../>        
     .      
     .              
   </private_pathset>      
   .      
   .        
   <public_pathset enabled="true" mode="normal">      
   .    
   .            
   </public_pathset>        
</pathset> 
```     
   
####Driver Characteristics:   
***
The driver characteristics and behaviour are in a file named _driver_param.xml_. This file is given as an input to SimMobilityST by specifying the filename in the _generic_props_ section as follows.   
   
```   
<generic_props>        
<property key="driver_behaviour_file" value=<file-path> />     
.     
</generic_props>  
```    
     
The _driver_param.xml_ is explained in detail in the parameters section.   
    
####Configuration Files:   
***
Apart from the above inputs, all the configuration files also act as an input to SimMobilityST.     
- simulation.xml   
The simulation.xml file contains execution and simulation parameters related to SimMobility.        
- simrun_ShortTerm.xml  
The simrun_ShortTerm.xml contains all short-term specific configuration parameters    
- pathset_config.xml    
The pathset_config.xml file contains the configuration settings related to private traffic route choice.     
- driver_param.xml       
The driver_param file contains the driver behaviour parameters and characteristics used by SimMobilityST  
   
A detailed explanation of all the above given configuration files is provided in the Configuration section.  





            

  
  