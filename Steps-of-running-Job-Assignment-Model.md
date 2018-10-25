The following procedure describes steps to run the job assignment model:

1. Download the code from GitHub from this link: [GitHub](https://github.com/smart-fm/simmobility), select branch **long-test-job-assignment-l2nic2b**.

2. Connect to database
* Database used for running job assignment model: **simmobility_l2nic2b_lt_models**
* Check in dev/Basic/private folder whether the file **lt-db.init** exist. This is the file used to connect to the database.

3. Examine the input tables:
* **calibration2012.inds_logsums_job_assignment** (this table is updated from the output of Mid Term model)
* **calibration2012.jobs_by_industry_type_by_taz**

4. Edit the configuration file
* Open the **simrun_LongTerm.xml** file in dev/Basic/data folder
* Edit the long term parameters as following:
<!-- Long Term Configurations parameters -->
    <longTermParams enabled ="true">
	<days value="2"/> <!-- fix it to 2 days of simulation run-->
	<workers value="8"/> <!-- number of threads using to run the model --->
* Set the tag for job assignment model become TRUE as following:
 ` <jobAssignmentModel enabled = 'true'>`

5. Run the model
* Navigate to dev/Basic folder
* Run the file **scriptsToCompile.sh** using command "sh scriptsToCompile.sh" to compile the code
* Run the file **jobscript_mtl2pg_04.sh** using command "sh jobscript_mtl2pg_04.sh" to run the model

6. Check the output file
* Output file name in Basic folder: **indJobAssign.csv**