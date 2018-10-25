Queries to transform data from FCL to SimMobility format: 

https://docs.google.com/spreadsheets/d/1Yhb8kZ7e9VB8u6yd53YYb5qcDN35B7toMl_zBBUM4ho/edit#gid=0

(to be updated)

1.	Calculate the empty dwelling units in each postcode by comparing the total units and total households
2.	Create “pseudo-households” that virtually occupy those empty dwelling units, and then combine with the real households to get the total comprehensive households 
3.	Combine the list of units (ordered by postcode) and the list of total comprehensive households (ordered by postcode) to create the correspondence between households and dwelling units. Namely, each real household is assigned with one dwelling unit. Each pseudo household is assigned with an empty dwelling unit.
4.	Delete those pseudo households to get the final list of households
5.	Editing on the properties of households based on the individuals from FCL
a.	Income: summarize the income of all household members
b.	Age of household head: the individual with the largest income and age
c.	Household size
d.	Number of workers
e.	Number of child under 5
f.	Number of child under 14
g.	Number of adult
h.	Vehicle ownership (Converted from the number of car and motorcycle from FCL)
Table: convert the vehicle ownership in the categorization of FCL to categorization of FM
FCL categorization	FM categorization
Number of cars	Number of motorcycles	Vehicle Ownership id in FM
0	0	0
0	1	1
1	0	3
>=1	>=1	4
>=2	>=0	5
p.s: there is only binary types (0 or 1) FCL format, the number of motorcycle is 0, so there is only 0 or 3 in vehicle ownership option on FM format.

