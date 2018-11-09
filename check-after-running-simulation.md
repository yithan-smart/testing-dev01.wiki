During the simulation run the console will show the simulation run progress. Once it is 100% done it will print on the console the overall statistics of the run. The visualization file named `out.txt` will be produced.

After the simulation run finish it will generate the following files<br>
`csv` files(if they are enable in the config file) and 
<br>`log` files.<br><br>
[**CSV Files**](https://github.com/yithan-smart/testing-dev01/wiki/Mid-Term-Output)<br>
`journeytime.csv`<br>
`link_travel_time.csv`<br>
`od_scenario.csv`<br>
`onCall_taxi_trajectory.csv`<br>
`onhail_taxi_trajectory.csv`<br>
`parking.csv`<br>
`ptstopstats.csv`<br>
`screen_line_count.csv`<br>
`subtrip_metrics.csv`<br>
`taxi_trajectory.csv`<br>
`traveltime.csv`<br>
`waitingcount.csv`<br>
`waitingtime.csv`<br>

**LOG files**<br>
`controller.log`: Messages related to interaction with Smart Mobility Controller can be found here <br><br>
`warn.log`: Any informations related to the simulation which are not critical are written here. It will also include the information regarding the trips which cannot be simulated for some inconsistency. 

Once the output is generated the following verification can be done:<br>

1. Run [DynaVis](https://github.com/yithan-smart/testing-dev01/wiki/Simulation-output-visualization) with the `out.txt` file produced.

2. SMS controller statistics can be verified by the python scripts in `/dev/tools/withinday-output-analysis` folder. Please refer to the `README` file in the folder for usage instructions.

3. Overall statistics e.g. Travel_time, waiting_time by modes can be found by running the script `analyze_withinday_output_metrics.py` in `dev/tools/midterm-output-analysis` folder. The python file contains the instruction for running.
