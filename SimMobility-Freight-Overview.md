SimMobility Freight is composed by a set of models integrated in SimMobility. The model explicitly represents the following actors in the freight system:
* businesses, that can have one or more of the following roles: suppliers, receivers, and carrier, with these agents predominantly active in Long-term and Mid-term demand simulation; and
* freight drivers, that have active role in the Supply Simulation.

SimMobility Freight was developed in line with the following objectives:
* Have models that represent the sensitivity of freight agents to a wide range of freight-movement influencing policies.
* Allow quantification of the impact of freight trips on overall traffic and mobility system.
* Have a flexible structure to extend the agents with minimal adjustment to the core models.
* Estimate, validate and calibrate a set of realistic supply chain interactions and freight vehicle tours, subject to:
     * being fully functional using existing data sources,
     * having a model formulation compatible with the undergoing MIT/SMART/SUTD data collection processes.

The following freight system conceptualization diagram is the foundation of the developed model system.

<img src="assets/SimMobility-Freight-Overview-bf843feb.png" width="336" height="435">

The SimMobility Freight model is currently composed by a series of sub-models labeled into timescales. Timescales are defined as follows:
* Strategic, also denominated as **[long-term](https://www.dropbox.com/s/3xl2iobr5oz5fo3/SimMobilityFreight_LT.docx?dl=0)** planning and commonly involving capital investment such as location of facilities, resource acquisition (e.g. goods or fleet) and definition of long-term contracts between agents. These decisions would be impacted by planned land-use changes or road network changes which could impact on the accessibility between locations.
* Tactic(al), or **[medium-term](https://github.com/smart-fm/simmobility/wiki/Mid-Term-Framework)** planning, focuses on the carrier agents. Decisions range from the selection of a carrier to transport goods to an adequate allocation of fleet resources (dispatching of vehicles/crews) to serve demand in an efficient way.
* Operative/Operational, or **short-term planning**, pertains choices where time is an essential element in the decision process, ranging from en-route route choice to parking choices.

![](assets/SimMobility-Freight-Overview-ad82f7f4.png)

The main information flows between the sub-models are represented in the figure below.

![](assets/SimMobility-Freight-Overview-851d3376.png)

The main data sources used in the sub-models are represented in the figure below.

![](assets/SimMobility-Freight-Overview-c4354217.png)