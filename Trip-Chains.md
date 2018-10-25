**TODO: How do you create this Trip Chains? From where do they come from?**

<br> '''Trip chain implementation'''<br>

<p align="center">
  <img src="images/TripChainClassDiagram22.jpg" alt="framework image" />
</p>
<center>Fig 1: Trip Chain Class Diagram</center>

<br>Each ''Person'' in the simulation has a trip chain (**TODO: where? Long, Short or Mid term?**) which specifies the sequence of trips and activities for the person. The trip chain is implemented as a vector of ''TripChainItem''-s. As shown in the diagram, classes ''Trip'' and ''Activity'' are derived from the base class TripChainitem. Class ''SubTrip'' is derived from the Trip class. SubTrip is the representation of smaller elements of a Trip and a trip may be viewed as a collection of sub-trips. For example, walking from home to bus stop may be a sub-trip of the trip from home to work. Therefore, class Trip has a vector of SubTrip-s as its private member. 

<br>Currently, the trip chains are read from the database and Person objects are created for each trip chain. The trip chains are loaded into the tripChain vector of Person objects and the first Trip or Activity is initialized as the current trip chain item (currTripChainItem) for the Person. As the simulation progresses, in each frame tick we check if the Person’s current item (trip or an activity) has come to an end. For trips, we move the agent in the network in accordance to the origin, destination, path and other parameters. We check if the agent has reached the trip destination to determine the end of the trip. For activities, the agent does nothing and ticks through the activity duration at the activity location. The end of activity is when the agent has waited for the entire activity duration. 

<br>If the end of the current trip or activity is reached, we check if the Person has anymore items left in his trip chain. If we have items, we will update the current item accordingly, change roles of the Person if required and continue with the simulation. The point to note here is that we are now able to make the agents switch roles and continue his activities and trips (in multiple modes of transport, if necessary) throughout his day. We now have functions in the Person class to find the next trip chain item and update the currTripChainItem and currSubTrip accordingly. On the other hand we schedule the Person for removal from the simulation if there are no more items in his trip chain. This denotes the end of the day for the agent. 

<br>To be compatible with the agents loaded from XML input file, we construct a trip chain for them as well. The trip chain for Drivers or Pedestrians or other types of agents which are loaded from the XML will typically contain a single Trip (with a single sub-trip as of now). These agents will execute the trip chain and exit the simulation exactly like those loaded from the database.

<br>'''Database design for trip chains'''<br>

<p align="center">
  <img src="images/TripChainTableRelationships.jpeg" alt="framework image" />
</p>
<center>Fig 2: Tables used for Trip Chaining</center>

<br>The data pertinent to trip chains are stored in tables shown in the simplified diagram above. ''Trip_Chain'' is the table which stores the trip chains for each person with sequence numbering. The columns Person_Id links to the ''Person'' table, TripId links to the ''Trips'' table and the ActivityId links to the ''Activities'' table through foreign keys. Trips, which in turn may contain a number of sub-trips is linked to the Sub_Trips table through the Trip_Id column. The data columns that each table contains is shown in the diagram. 

<br>We make use of a stored procedure named ''get_tripchains()'' to extract the trip chains from the tables shown above. This procedure executes a select query which joins these tables and produces the trip chain sequence for each person.