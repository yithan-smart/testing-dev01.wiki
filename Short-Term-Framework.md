* SimMobility Short-term (ST) is an integrated microscopic mobility simulator. By integrated, we mean the nature of its models, input/outputs, simulated components and code-base that is specifically design to be integrated within a multiscale agent- and activity-based simulation platform. By microscopic, we mean that both the demand (agents and its vehicles) and the supply (their movement on the network) are microscopic. Finally, by mobility, we emphasis on the multimodality of current and the need for a capability of flexible simulation of innovative transportation services such as on-demand and smart mobility solutions. 
* SimMobility ST aims at simulating the movement of agents (traffic, transit, pedestrians and goods) and the decisions and operation of control centers, within one day. It also allows for a modular integration of specific behaviors associated with new mobility services and transportation modes. Its modelling framework and system architecture are presented here in Wiki, reporting its successful calibration for Singapore and its use in several mobility applications. 

<p align="center">
  <img src="images/STwiki_STframework.png" alt="ST framework" />
</p>

# Modeling & Framework of Short-term<br>
* [1. Main modules](https://github.com/yithan-smart/testing-dev01/wiki/Framework-of-Short-term)<br>
   - [1.1 Microscopic Traffic Simulator](https://github.com/yithan-smart/testing-dev01/wiki/MicroscopicTrafficSimulator)<br>
   - [1.2 Control and Operation Systems](https://github.com/yithan-smart/testing-dev01/wiki/Control-and-Operation-Systems) <br>
   - [1.3 Communication Network Simulator](https://github.com/yithan-smart/testing-dev01/wiki/CommunicationNetworkSimulator) <br>
* [2. Travel Demand](https://github.com/yithan-smart/testing-dev01/wiki/2.-Travel-Demand) <br>
* [3. Agents Movement](https://github.com/yithan-smart/testing-dev01/wiki/3.-AgentsMovements) and [Roles](Roles-in-Short-term)<br>
* [4. Reaction Time](https://drive.google.com/open?id=0B7nY3SIrOWlSTXVZWl9kNmpITTg)<br>
* [5. Acceleration Model](https://github.com/yithan-smart/testing-dev01/wiki/5.-AccelerationModel)<br>
  - [5.1 Acceleration Decision](https://github.com/yithan-smart/testing-dev01/wiki/5.1-AccelerationDecision) <br>
  - [5.2 Acceleration Regimes Description](https://github.com/yithan-smart/testing-dev01/wiki/5.2-AccelerationRegimesDescription)<br>
  - [5.3 Auxiliary Functions](https://github.com/yithan-smart/testing-dev01/wiki/5.3-AuxiliaryFunctions)<br>
  - [5.4 Acceleration Parameter Definition](https://github.com/yithan-smart/testing-dev01/wiki/5.4-AccelerationParameterDefinition)<br>
* [6. Lane-changing Model](https://github.com/yithan-smart/testing-dev01/wiki/6.-LaneChangingModels) <br>
  - [6.1 Vehicle State and Regime Variables](https://github.com/yithan-smart/testing-dev01/wiki/6.1-VehicleStateRegimeVariables) <br>
  - [6.2 Lane Choice Model](https://github.com/yithan-smart/testing-dev01/wiki/6.2-LaneChoiceModel) <br>
  - [6.3 Executing the Lane Change](https://github.com/yithan-smart/testing-dev01/wiki/6.3-ExecutingLaneChange) <br>
  - [6.4 Auxiliary Functions](https://github.com/yithan-smart/testing-dev01/wiki/6.4-AuxiliaryFunctions)<br> 
  - [6.5 Gap Model](https://github.com/yithan-smart/testing-dev01/wiki/6.5-GapModel) <br>
  - [6.6 Lane Changing Parameters](https://github.com/yithan-smart/testing-dev01/wiki/6.6-LaneChangingParameters) <br>
* [7. Intersection Behavior](https://github.com/yithan-smart/testing-dev01/wiki/7.-IntersectionBehavior) <br>
* [8. Route-choice Behavior](https://github.com/yithan-smart/testing-dev01/wiki/8.-RouteChoiceModel) <br>
* [9. Parking supply] -> not implemented!<br>
   - [9.1 In/Output](https://github.com/yithan-smart/testing-dev01/wiki/9.1-InputAndOutputs) <br>
   - [9.2 Parking infrastructure](https://github.com/yithan-smart/testing-dev01/wiki/9.2-ParkingInfrastructure) <br>
   - [9.3 Parking driving behavior](https://github.com/yithan-smart/testing-dev01/wiki/9.3-ParkingDrivingBehavior)<br> 
* [10. Vehicle loading model](https://github.com/yithan-smart/testing-dev01/wiki/10.-VehicleLoadingModel) <br>
* [11. Incident implementation in SimMobilityST](https://github.com/yithan-smart/testing-dev01/wiki/Incident-Implementation-in-SimMobility-ST)<br>


# Calibration of SimMobility Short-term
   * Recent changes / Issues on calibration
    * ST enhancement
      * Vehicle loading model (On-going, https://github.com/yithan-smart/testing-dev01/wiki/10.-VehicleLoadingModel)
    * Algorithm change
      * Normalization of parameters
      * Gradient approximation 
    * Network correction
      *	Additional turning restriction in reality (Done)
      * Discrepancy in terms of the number of lanes (Done)
      * Additional link in reality (Done)
      * Signal issue (Signal phase discrepancy, Signal phase issue (https://github.com/smart-fm/simmobility/issues
      * Intersection design
      * U-turn inside ext. CBD (Partially Done)
          For more detail, see: https://github.com/smart-fm/simmobility/issues/431. 
    * Visualizer (On-going)
      * Condition triggering segment gridlock
      * Initial parameters validation (DB, RC)

* [1. Calibration Framework and Implementation](https://github.com/yithan-smart/testing-dev01/wiki/1.Calibration-framework-and-implementation)
* [2. Parameters to be tuned](https://github.com/yithan-smart/testing-dev01/wiki/2.Parameters-to-be-tuned)
* [3. Study site and Data](https://github.com/yithan-smart/testing-dev01/wiki/3.Study-site-and-Data)
* [4. Calibration result](https://github.com/yithan-smart/testing-dev01/wiki/4.Calibration-result)
* [5. Execution procedure](https://github.com/yithan-smart/testing-dev01/wiki/Execution-procedure)

