Once the pre-day is run with "activity schedule" run-mode it will generate 'activity_schedule' file. Before processing it further (e.g. inserting into the Database and running within-day) it is always advisable to run the validation result to make sure the output is generated is correct.

There are two python scripts under `/dev/tools/preday-output-analysis`. These scripts require the `matplotlib` library to be installed for plotting. The instructions to install the library can be found  [here](https://matplotlib.org/faq/installing_faq.html).


1. **getPredayStats.py**: Run the following command<br><br>
 `python2.7 getStats.py activity_schedule_fileName > outputFile.csv`<br> (_need to specify the location of the activity_schedule_fileName_)<br><br>
2. **das_analysis.py**: 
<br><br>
`python2.7 das_analysis.py > error.txt`<br>
(_need to specify the path of the activity_schedule file under `inputFolder` and dasFile variable in the 'das_analysis.py' file and outFolder variable in the 'plotsDas.py' file_)

**getPredayStats.py**
==================
This script  will generate the mode share statistics in the `outputFile.csv` and the following graph images


`Education_time_of_Day.png`
![Education_time_of_Day.png](https://github.com/kakalibasak/wiki-images/blob/master/Education_time_of_Day.png)

`Home_time_of_Day.png`<br>
![Home_time_of_Day.png](https://github.com/kakalibasak/wiki-images/blob/master/Home_time_of_Day.png)
`Other_time_of_Day.png`<br>
![Other_time_of_Day.png](https://github.com/kakalibasak/wiki-images/blob/master/Other_time_of_Day.png)
`Shop_time_of_Day.png`<br>
![Shop_time_of_Day.png](https://github.com/kakalibasak/wiki-images/blob/master/Shop_time_of_Day.png)
`Work_time_of_Day.png`<br>
![Work_time_of_Day.png](https://github.com/kakalibasak/wiki-images/blob/master/Work_time_of_Day.png)

**das_analysis.py**
=================
This script will generate the following graph images in the output folder specified in the script

`TodTrips_depTime_activity.png`![TodTrips_depTime_activity.png](https://github.com/kakalibasak/wiki-images/blob/master/TodTrips_depTime_activity.png)


`TodTrips_depTime_total.png`![TodTrips_depTime_total.png](https://github.com/kakalibasak/wiki-images/blob/master/TodTrips_depTime_total.png)<br>

`TourModeShares.png`![TourModeShares.png](https://github.com/kakalibasak/wiki-images/blob/master/TourModeShares.png_of_Day.png)<br>

`TripModeShares.png` ![TripModeShares.png](https://github.com/kakalibasak/wiki-images/blob/master/TripModeShares.png)<br>

`TripStopShares.png`![TripStopShares.png](https://github.com/kakalibasak/wiki-images/blob/master/TripStopShares.png)<br>


`TodTrips_depTime_mode.png` ![TodTrips_depTime_mode.png](https://github.com/kakalibasak/wiki-images/blob/master/TodTrips_depTime_mode.png)<br>


  `TourActivityShares.png`  ![TourActivityShares.png](https://github.com/kakalibasak/wiki-images/blob/master/TourActivityShares.png)<br>


 `Tournumdist.png`  ![Tournumdist.png](https://github.com/kakalibasak/wiki-images/blob/master/Tournumdist.png)<br>


 `Tripnumdist.png` ![Tripnumdist.png](https://github.com/kakalibasak/wiki-images/blob/master/Tripnumdist.png)<br>