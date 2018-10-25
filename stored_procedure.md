SimMobility provide a clean interface called stored procedure between the code base and the database for accessing the data. There are several advantages for using this stored procedure interface in terms of efficiency, productivity, ease of use, scalability, maintainability, security etc.

* One of the major benefit you will realize that if for any reason the database schema need changes as long as the stored procedure return value is same there is no need of code changes in the application side.

* A table can content full set of data and the stored procedure can be configured to filter the required data for any application (e.g. case study)

Here is the overview of the stored procedure interface. All the stored procedures are located in 'Public' schema --> Functions and the tables are in different schemas.

<a href="images/Database.png"><img src="images/Database.png"  height="200" width="330" ></a>

User can pass the input parameter to the stored procedure which is indicated as 'IN' and the parameters can be used within the stored procedure for filtering data. Output results are generated and they are indicated as 'OUT' parameter.
