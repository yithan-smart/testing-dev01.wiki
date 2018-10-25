Now for Mid Term Simulation, a Taxi Trajectory file (~<CodeBase>/simmobility/dev/Basic/Taxi_trajectory.csv) would be generated  containing complete trajectory points for all the taxis in the simulation.

Below is the format for generated file:



|Vehicle Number|Driver ID|Current Node ID|Current Time|Segment ID|Lane ID|Driver Status (Mode)|Passenger ID|
|:------ |:-----|:--|:--------|:-----|:-------|:-----|:-----|
|SHD3753A|2513243|53|00:01:00|0|0|CRUSING|No Passenger|
|SHA3552D|1589186|92|00:01:10|360|36000|DRIVE_WITH_PASSENGER|1334448-1|



Note:
=====
1.The point When any Taxi entered in Simulation, can easily filtered as for that point Segment ID and Lane ID are kept as 0.

2.Simulation start time for any Taxi can be get from the row when it entered in simulation (from the row for which Segment ID and Lane ID are '0'). Note that this start time is not actually calculated , it is taken from Database.For rest other trajectory point the current time is actually calculated.

3.Currently we have below Driver Status (Mode):

 	DRIVE_START
	CRUISING
	DRIVE_TO_TAXISTAND
	DRIVE_WITH_PASSENGER
	DRIVE_FOR_DRIVER_CHANGE_SHIFT
	QUEUING_AT_TAXISTAND
	DRIVE_FOR_BREAK
	DRIVER_IN_BREAK
	DRIVE_ON_CALL
	DRIVE_TO_PARK
	QUEUED_AT_PARKING

4.Please note Passenger ID is only reflected for Driver Mode "DRIVE_WITH_PASSENGER". For rest cases ,since there's No Passenger in Taxi. So it will show "No Passenger". 
  