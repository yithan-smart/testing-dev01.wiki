SimMobility uses open source database PostgreSQL. It is better to install the database in the same server where the simulation will run if it is a large simulation otherwise network delay may cause slower simulation time. SimMobility is distributed with [demo data](https://www.dropbox.com/s/lxifreuitdun4rb/simmobcity.archive.20190123?dl=0) which should be restored and connect with SimMobility code. If the simulation need to run for a new city then need to create a new database and populate the necessary data for the simulation. 

Check [postgresql download](https://www.postgresql.org/download/) and for front-end [pgAdmin](https://www.pgadmin.org)
<br>For more information about the SimMobility database schema and functions click [here](https://github.com/smart-fm/simmobility-prod/wiki/Database-Design)

Steps to create and connect to a new SimMobility Virtual City database:
* Download and instal PostgreSQL database (its a free software) into your server
* Restore the database from the backup provided. 
 ⋅⋅1. Create new empty DB (i.e. simmobcity) from pgAdmin
 ⋅⋅2. At the command prompt, navigation to the folder containing the downloaded demo data.
 ⋅⋅3. Run the following command
⋅⋅```
⋅⋅pg_restore -U postgres -h localhost -O -x simmobcity.archive.20190123 -d simmobcity`
⋅⋅```
 Click [here](https://get.enterprisedb.com/docs/Tutorial_All_PP_pgAdmin_Backup_Restore.pdf?_ga=2.30056825.750144620.1537175572-939437605.1494992883) for step by step guide
* Configure XML file
Database connection is defined in the `simulation.xml` file

```xml
<database id="fm_remote" dbtype="postgres">
                <host value="xxx.xx.xxx.xx"/>
                <port value="5432"/>
                <dbname value="simmobcity"/>

            <plaintext-credential id="fm_remote_plain">
                <username value="postgres"/>
                <password value="xxxxxx"/>
            </plaintext-credential>
```
* Configure `simrun_MidTerm.xml` with the relevant information
```xml
<network_database database="fm_remote" credentials="fm_remote_plain" proc_map="simmobcity"/>
```

`proc_map` is defined in `simrun_MidTerm.xml` to list the functions