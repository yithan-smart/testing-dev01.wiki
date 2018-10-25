The job table lists down all the available jobs in 2030. It includes 2 fields:
   * job_id: An integer represents the id of the job
   * establishment_id: The establishment to which that job belongs 

These two columns are created from the establishment table as following:
  * For each establishment, the *job_size* value is used as a total number to create the number of job_ids which belong to that establishment. 
  * Repeat the step above for all establishments. The final output is a list of around 4.4 million jobs which belong to 305,928 establishments.

The distribution of job by TAZ is shown in the map below:

![](https://github.com/smart-fm/lt-data/blob/master/wiki/images/num_job_avai_by_taz.jpg)