The components specific for the short-term simulator reside in the _short_ directory. These components are nothing but a group of classes that perform specific tasks in the simulator. We can define the components as follows:
* Configuration Loader - These classes parse the XML configuration files and store the settings
* Controllers - These are entities that manage the functionality of other entities
* Signalling System - These classes manage simulation of the traffic signals in the network
* [Roles](https://github.com/yithan-smart/testing-dev01/wiki/Roles-in-Short-term) - These classes define the various behavioural aspects of the simulated people
* [Vehicles](https://github.com/yithan-smart/testing-dev01/wiki/Vehicles) - These classed define the different types of vehicles