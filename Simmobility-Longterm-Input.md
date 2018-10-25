#### Introduction

Simrun Long Term requires the following data:

* the synthetic population stored in a postgres database with a schema named "sim_mob_lt"
* configurations parameters stored in simrun_LT.xml

#### Sample command line usage

user:~$./SimMobility_Long ../data/simrun_LT.xml

####sim_mob_lt postgres database

To connect to the sim_mob_lt database, a local copy can be downloaded and installed on the localhost of the machine running simmobLT. For more info contact [Chetan](chetan.rogbeer@smart.mit.edu).

Alternatively, the database can be accessed publicly with a ip address specified in simrun_LT.xml


#### simrun_LT.xml configuration file

In simrun_LT, we will need to first configure the database connection. In this example, we are using a localhost.

            <database id="fm_local_lt" dbtype="postgres">
                <host value="localhost"/>
                <port value="5432"/>
                <dbname value="sim_mob_lt"/>
            </database>


The next tag will be to set up the long term configuration parameters as such:

    <!-- Long Term Configurations parameters -->
    <longTermParams enabled ="true">
    	<days value="365"/>
    	<maxIterations value="1"/>
    	<workers value="8"/>
    	<tickStep value="1"/>  
	<year value = "2012" />  
	<simulationScenario value="baselline"/> 
	<resume value ="false"/> 
	<currentOutputSchema value = "baselline_2012_20151123052357"/> <!--if resume is true give the current op schema name-->
        <opSchemaloadingInterval value = "365"/>
    	<developerModel enabled="true">
    		<timeInterval value="30"/>
		<InitialPostcode value = "1000000"/>
		<initialBuildingId value = "300000" />
		<initialUnitId value = "2000000" />
		<initialProjectId value = "200000" />
		<minLotSize value = "100.00" />
    	</developerModel>
        <housingModel enabled="true"> 
	    <outputHouseholdLogsums value="false"/>
            <timeOnMarket value="90"/>
            <timeOffMarket value="150"/>
            <timeInterval value="7"/>
	    <InitialHouseholdsOnMarket value="10000"/>
	    <vacantUnitActivationProbability value="0.375"/>
	    <housingMarketSearchPercentage value="0.15"/>
	    <housingMoveInDaysInterval value="30"/>
	    <offsetBetweenUnitBuyingAndSelling value ="7"/>
	    <bidderUnitsChoiceSet value = "100"/>
	    <householdBiddingWindow value = "30" />
        </housingModel>
	<vehicleOwnershipModel enabled='true'>
		<vehicleBuyingWaitingTimeInDays value= "1"/>
	</vehicleOwnershipModel>
    </longTermParams>



Finally, we need to set up the logsum configuration files as such:

    <model_scripts path="scripts/lua/mid/behavior-models/" format="lua">
	<script name="logit" file="logit.lua"/> <!--The main logit code for multinomial and nested logit models-->
	<script name="dpb" file="dpb.lua"/> <!-- Day Pattern Binary -->
	<script name="dpt" file="dpt.lua"/> <!-- Day Pattern Tours -->
	<script name="dps" file="dps.lua"/> <!-- Day Pattern Stops -->
	<script name="tmw" file="tmw.lua"/> <!--Tour Mode/Destination Work -->
	<script name="tmdw" file="tmdw.lua"/> <!--Tour Mode/Destination Work -->
	<script name="tmds" file="tmds.lua"/> <!--Tour Mode/Destination Shopping -->
	<script name="tmdo" file="tmdo.lua"/> <!--Tour Mode/Destination Others -->                    
    </model_scripts>



