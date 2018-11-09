# **1st run configuration**

**!!!!! PLEASE CONTACT TAKA OR ANDRE AS THIS SECTION IS UNDER REVISION !!!!!** 


Before running mid-term for the first time you should do the following:
1. Run a script to configure database tables with your name (so that we can identify new tables). The script can be found [here](https://github.com/smart-fm/sm-tools/tree/DBtables_MT).
     * git clone -b DBtables_MT https://github.com/smart-fm/sm-tools.git

2. Run a script to sequentially call LT, MT Pre-day, MT Within-day. This script will configure all the necessary .xml files with the table names from (1). The script can be found [here](https://github.com/smart-fm/sm-tools/tree/SimmobilityLauncher).
      * git clone -b SimmobilityLauncher https://github.com/smart-fm/sm-tools.git

      * Some additional packages might be required, install as prompted. E.g below
           * pip: sudo apt-get install python-pip 
           * cython: pip install Cython
           * numpy, scipy: sudo pip install numpy scipy
           * pandas: sudo pip install pandas
           * matplotlib : sudo pip install matplotlib
           * tkinter: sudo apt-get install python-tk
           * pyscopg2: sudo apt-get install python-psycopg2

3. Make the following changes in the file **`simmobility/dev/basic/data/simulation.xml`**
``` xml
<databases>      
     <database id="fm_remote" dbtype="postgres"/>    
         <host value="137.132.22.82"/>    
         <port value="15061"/>    
         <dbname value="simmobility"/>    
     </database>    
          
</databases>    
```   
``` xml
<plaintext-credential id="fm_remote">
        <username value="simmobility_readonly"/>
        <password value="p@ssR3@D!"/>
</plaintext-credential>
```
4. Make the following changes in the **`simmobility/dev/basic/data/simrun_MidTerm.xml`**

``` xml
 <network_database database="fm_remote" credentials="fm_remote" proc_map="singapore"/>
```        

E.g if you are connecting to the server 'fm_remote', replace the string with  conn_string = "dbname='simmobility' user='postgres' host='137.132.22.82' port='15061' password=XXXX "

# **Long-term**

_Commodity Consumption/Production_

Please go [here](https://github.com/smart-fm/lt-data/wiki/Running-SimMobility-Freight-Long-term).

_Supplier Selection, Shipment Size and Frequency_

1. Note that if you just want to run freight you must turn 'on' freight and 'off' passenger in simrun_LongTerm.xml.
2. Call the (...) Release/SimMobility_Long

# **Mid-term**

Most configurations for the below are available in the _simrun_MidTerm.xml_ and _simulation.xml_ files (both in simmobility/dev/Basic/data).

## **Pre-day**

You have the following configurations available:
* If you want to run just freight movements you need to disable passenger and public transit as below. Note that if freight route choice models are "on", passenger movements should be "on" too.
     * Under _simrun_MidTerm.xml_:
        * mapping name="day_activity_schedule" procedure="get_persons_between_limit_zero"/
        * busController enabled="false"/
        * public_transit enabled="false"/
     * Under _simulation.xml_:
          * pax enabled="false"/
* You can define the industry type of establishments that make the vehicles available in the [_for_hire_](https://github.com/yithan-smart/testing-dev01/wiki/Pre-Day---Carrier-Operations-Planning ) module. SSIC codes range from 1 to 43 and can be found in Table 5.1.2 of the [LT working-document](https://www.dropbox.com/s/3xl2iobr5oz5fo3/SimMobilityFreight_LT.docx?dl=0). For the Singapore simulation with the current (Dec 2017) vehicle population, We use the following set: _"12,25,26,27,28,29,30"_.(under _simrun_MidTerm.xml_) 

## **Within-day**

You have the following configurations available:
* You can specify the running time under _start_time_ (under _simulation.xml_) .

If you come across a "path not found" error or crashes it's likely because of RAM maxing out (check RAM usage). If this happens you need to navigate to the _PersonParams.cpp_ file (.../shared/behavioral/params/) and 'comment out' Line 69 by adding '//' before _initTimeWindows()_. Then you need to delete the 'Release' folder and recompile the code. Let us know if this fix didn't work.

## **Freight specific configurations**
| Config Name | Description | Notes |
| --- | --- | --- |
| generateUserModeFiles | Enables/disables the generation of freight_shipment_report and freight_vehicle_report. | Freight MT Pre-day. |
| freight_payload_factor | Enables/disables the distribution function used to limit payload weight by a factor. | Freight MT Pre-day. |
| freight_stop_threshold | Enables/disables the distribution function used to limit number of stops by a threshold. | Freight MT Pre-day. |
| freight_unassigned_shipment_limit | Sets the threshold number of unassigned shipment for early termination of carrier selection process. | Setting value="0" will disable this feature. Freight MT Pre-day. |
| freight_route_choice | Switches between freight route choice and pvt route choice for freight vehicles. | Parameter controlled_links="true" will enable controlled links. Over-sized freight vehicles will not be able to use these roads. Freight MT Within-day. |
| fas_withinday | Enables/disables the printing of selected route choice and path for freight tours in the fas. | Freight MT Within-day. |
| freight_tour_screen_line | Enables/disables the printing of tours passing through a selection of segment screen lines. | Freight MT Within-day. |
| ltt_refer_past_output | Enables/disables the printing of link travel time information when the in-simulation travel time retrieved was from a past record (not from the immediate previous time tick).  | Freight MT Within-day. |
| freight_empty_path_output | Enables/disables the printing of freight tour information when "Can't DriverMovement::initializePath(); path is empty for driver" error occurs for freight trips. | Freight MT Within-day. |
| freight_capacity_constraint | Sets the freight tour capacity constraint mode. | Admissible modes are "weight", "volume", "both" and "probability". Freight MT Pre-day. |
| freight_activity_schedule_table | Sets the fas table to **write** into. | Does not affect where the fas table is read from. Freight MT Pre-day. |
| freight_shipment_table | Sets the shipments table to **write** into. | Does not affect where the shipments table is read from. Freight MT Pre-day. |
| freight_contract_table | Sets the contracts table to **write** into. | Does not affect where the contracts table is read from. Freight MT Pre-day.  |
| freight_shipment_report | Sets the output file name for shipment report. | Freight MT Pre-day. |
| freight_vehicle_report | Sets the output file name for vehicle report. | Freight MT Pre-day. |
| vehicle_filter_parameters | Sets the availability of vehicles by industry type for for-hire vehicles. | Freight MT Pre-day. |