SimMoblity is the simulation platform of FM that aims to serve as the nexus of FM research evaluations across the three pillars. It aims to integrate and link together various mobility-sensitive behavioural models with state-of-the-art simulators to predict impacts of mobility demands on transportation networks, intelligent transportation services and vehicular emissions, thereby enabling the simulation of the effects of a portfolio of technology, policy and investment options under alternative future scenarios. In short, SimMobility encompasses the modeling of millions of agents, from pedestrians to drivers, from phones, traffic lights to GPS, from cars to buses and trains, from second-by-second to year-by-year simulations, across entire countries.
SimMobility is a parallel & distributed simulation engine to integrate short, medium and long-term modelling capability of urban mobility. Simulation engine will be heart of the overall framework which will handle the events generated in various parts of the software, responsible for message passing between the processes, distribute the load among various processes.


<p align="center">
  <img src="https://raw.github.com/kakalibasak/wiki-images/master/d-sim-02-new-1.png" alt="Framework image" height="400" width="400"/>
</p>

In practice, SimMobility incorporates three different sub-models: <br><br>
• **Short-term(ST) simulator** - The time step can be a fraction of a second and agent decisions include lane changing, braking, accelerating, gap acceptance, but also route choice. SimMobility short-term model is a trafﬁc micro-simulator, extended with a communications simulator as well as pedestrians and public transport.
<br>
• **Mid-term(MT) simulator** - The time step is in the range of seconds to minutes and agent decisions include route choice, mode choice, activity pattern and its (re)scheduling, departure time choice. SimMobility mid-term is a mesoscopic simulator, designed for activity-based modeling, with explicit pre-day and within-day behavior including re-routing and re-scheduling, and multiple transport modes.
<br>
• **Long-term(LT) simulator** - The time step is in the range of days to months to years, and agent decisions include house location choice, job location choice, land development, car ownership. It is a land-use and transport (LUT) simulator, with a market transaction bidding model.
<br><br>
 Across all these scales, SimMobility implements the activity-based modeling paradigm. In other words, all choices are ultimately tied to the agents goal of performing activities on the corresponding time scale. Agents can be grouped in broad ways, from households to ﬁrms, and can have varying roles including operators, bus drivers or real-estate agents. Finally, SimMobility is a research laboratory in which a wide variety of future mobility concepts can be tested, including adaptive trafﬁc control systems, real time trafﬁc advisory, autonomous mobility on demand (AMoD), and others. 