Every driver has his/her own unique driving characteristics. This is modelled in SimMobility ShortTerm (ST) by using various driver behaviour parameters. These paramters are defined in the file named _driver_param.xml_. This file is given as an input to SimMobilityST by specifying the filename in the `generic_props` section of the [common settings configuration file](https://github.com/yithan-smart/testing-dev01/wiki/Short-Term-Configuration#simulationxml) as follows:
   
```xml
<generic_props>        
   <property key="driver_behaviour_file" value=<file-path> />     
   .     
</generic_props>  
```    
     
The _driver_param.xml_ is explained in detail in the [parameters] (https://github.com/yithan-smart/testing-dev01/wiki/Short-Term-Parameters) section.   