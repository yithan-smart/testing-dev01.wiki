The Network Database contains the physical representation of the network. The network in SimMobilityST is composed of a road network layer, a pedestrian layer and a public transportation layer. The network layer, in turn, is composed of Nodes and Links, with Segments, Polylines and Lanes, the public transportation layer with bus stops, bus routes etc.   

This network is supplied as an input to the simulation through the network section in the file **simrun_MidTerm.xml** either as a database or as files.  

>Note: Providing the network as input through XML files is yet to be implemented

**How to supply network through database:**   
   
In order to supply the network through database, the _network_source_value_ should be specified as "database". In this case, it is mandatory to give information on the source and login credentials for the database in the _network_database_ where _database_ specifies the database id and _credentials_ specifies the credential id. Sample of this section is as follows.   

``` 
<network>   
   < network_source value= "database" />   
   < network_database database= <database_id> credentials= <credential_id> proc_map=simmobilitycity />         
</network>   
```     
      
This is used to establish connection with the database that is holding the network data. The database and credential information can be configured in the simulation.xml file (details mentioned in the configuration section). _proc_map_ specifies the group of stored procedures that are to be executed in order to load the various components of the network into the simulation. This is specified in the _db_proc_groups_ section in the same file simrun_MidTerm.xml. Sample of the section is as follows.   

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
       <!-- MT specific stored procedures -->
       <mapping name="pt_vertices" procedure="get_pt_map_vertices()"/>
       <mapping name="pt_edges" procedure="get_pt_map_edges()"/>
       <mapping name="pt_pathset" procedure="get_pt_pathset"/>
       <mapping name="mrt_road_segments" procedure="get_pt_mrt_segments()"/>
       <mapping name="erp_gantry_zone" procedure="get_erp_gantry_zone()"/>
       <mapping name="erp_section" procedure="get_erp_section()"/>
       <mapping name="erp_surcharge" procedure="get_erp_surcharge()"/>
       <mapping name="day_activity_schedule" procedure="get_persons"/>
       <mapping name="insert_trips" procedure="insert_trips()">
       <mapping name="insert_subTrips" procedure="insert_subtrips()">
       <mapping name="screen_line" procedure="get_screen_line_segments()"/>        
     </proc_map>         
     .        
     .        
     .             
</db_proc_groups>    
```      
If the network pertaining to this proc_map is to be loaded, then the _proc_map_ in the _network_database_ should be specified as "simmobilitycity". This is how network is supplied to a simulation through database.   
    
**How to supply network through xml files (To be implemented):**   
    
The other case is to supply the network through files. If so, the _network_source_value_ should be specified as "xml" and the paths for the input and output file should be given in _network_xml_file_input_ and _network_xml_file_output_ respectively in the following format.   

```       
<network>    
     < network_source value= "xml" />   
     < network_xml_file_input value= <file_path> />    
     < network_xml_file_output value= <file_path> />         
</network>   
```     
   