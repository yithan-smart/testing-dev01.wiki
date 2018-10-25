### The full pathset for private & public route choice.
   The full pathset from all nodes to all nodes are generated and stored in database. The total size of full private pathset is about 1.6 TB. Because the data size is so huge for private & public pathset, the query processing will consume a lot of time. In order to speed up query time for pathset, a cache table is introduced to store most frequently used data. When to query pathset for a particular O-D pair, the cache table is checked first, if the corresponding data is found,  the pathset data directly is returned from the cache table rather than original pathset tables are checked every time. Otherwise if the corresponding data can not be found in the cache table, the original pathset tables are checked and the result is stored into the cache table at the same time. The two interfaces functions are provided to access private & public pathset respectively.

### The query function for full private pathset. The function name is as following in the public schema of database:
                 ```
                 get_pvt_pathset_full
                 ```
   
The above function can be used to query private pathset for any O-D pairs existed in entire road network of Singapore. This function will first try to find the result from the cache table named like 'pvt_path', if the result is not found, this function will continue to query data from original private pathset tables. because most data will be retrieved from the cache table which size is much smaller compared with original full pathset tables, the two-steps access to database for private pathset will greatly improve the query speed. The experiment show that 24 hours simulation need only about 4 hours to complete. 

### The query function for full public pathset. The function name is as following in the public schema of database:
                 ```
                 get_pt_pathset_full
                 ```

This function will work in the same way as the private pathset query function, the two-steps access to database is introduced too. This function will first query the result in the cache table 'pt_path', if the result is not found, this function will continue to check the original public pathset tables. 