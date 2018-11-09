## Mid-term database
Mid term database consist of 4 schemas
* Demand Schema contains the tables related to demand for mid term e.g. daily activity schedule
* Route choice schema contains the tables related to route choice e.g. choice set table
* Supply Schema contains table related to supply side data e.g. road network
* Output schema contains tables generated from simulation

<a href="images/SimMobility_DB_Design2.jpg"><img src="images/SimMobility_DB_Design2.jpg"  height="200" width="300" ></a>

### [Demand Schema](https://github.com/yithan-smart/testing-dev01/wiki/Demand-Schema)
### [Route choice schema](https://github.com/yithan-smart/testing-dev01/wiki/Route-choice-schema)
### [Supply schema](https://github.com/yithan-smart/testing-dev01/wiki/Supply-Schema)

## Create Database Schema (without data)


Steps to create Database Schema using pgAdmin:<br><br>
1. To create empty schema download the scripts from the below link
* Download scripts to create database schema
<br> [demand schema](https://www.dropbox.com/s/9eebh0mqa67c9va/demand_schema.txt?dl=0)
<br> [supply schema](https://www.dropbox.com/s/56kltjcz5h78g06/supply_schema.txt?dl=0)
<br> [routechoice schema](https://www.dropbox.com/s/htgefikcfvk49w9/routechoice_schema.txt?dl=0)
2. Create a database in pgAdmin <br>
3. Include the database in pg_hba_conf file and restart postgres<br>
4. Select the database and go to the SQL pane in pgAdmin <br>
5. Copy and paste the content of the script file mentioned above<br>
6. Press pgscript to execute the script<br>

Once the schema is created data can be pushed in the tables.

## Create Stored Procedures

Steps to create Stored Procedure using pgAdmin:<br><br>
1. To create stored procedure download the scripts from the below link 

* [Scripts to create stored procedure](https://www.dropbox.com/s/nw85txn1kwfmunj/SimMobility_StoreProcedures_Script.txt?dl=0)

2. Go to pgAdmin and select Public schema<br>
3. Go to SQL pane and copy paste the script<br>
4. Execute the script