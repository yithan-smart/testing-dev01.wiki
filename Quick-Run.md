To quickly run SimMobility, copy the following code into a .sh file.
The following code will store your SimMobility outputs and inputs in uniqu location, so you can track your simulations over time.

	#!/bin/bash

	location=location/of/your/choice	# Specify desired output location.
	#This should be a permanent directory.

	echo Run new simulation on SimMobility? [y/n]	# This asks the user if they want to
	# run a new simulation, or just copy an existing output. 
	read answer
	a=`date +%s`		# meansure the time at starting point

	cd ~/$location		# we will now move to our desired output directory
	d=$(date +%F)		# today's date is stored under d
	if [ ! -d $d ]; then	# The program starts by craeting a directory for today's date
		mkdir $d
		cd $d
		echo "1">index.txt	# And we start counting the number of simulations
	# produced today. This is stored in a text file called "index", within the date's
	# directory.
		i=1
	else cd $d			# if today's directory already exists, we enter it
		i=`cat index.txt`	# We check what the index is.
		i="$(($i+1))"		# We raise the index by 1.
		echo "$i">index.txt	# And we put the new index back into the index file
	fi

	cd ~/simmobility/dev/Basic	# Now we move to where the magic happens. This
	# should be a standard directory for anyone who properly installs SimMobility on Linux.

	if [ $answer == y -o $answer == Y ]; then # We check if the user chooses to run a new
	# simulation
		./Debug/SimMobility_Medium data/simulation.xml data/simrun_MidTerm.xml
		echo Simulation Produced
	else
		echo No new simulation produced 
	fi

	# Here we start copying the output files. Each file is copied into today's directory
	# and the index is added to its name.
	cp BoardingCount.csv ~/$location/$d/$i'_BoardingCount'.csv
	cp journeytime.csv ~/$location/$d/$i'_journey_time'.csv
	cp link_travel_time.csv ~/$location/$d/$i'_link_travel_time'.csv
	cp out.siminfo.txt ~/$location/$d/$i'_out_siminfo'.txt
	cp out.txt ~/$location/$d/$i'_out'.txt
	cp pt_mrt_Boarding_Alighting_DwellTime.csv ~/$location/$d/$i'_PT_boarding_alighting_dwell_time'.csv
	cp pt_mrt_dwellTime.csv ~/$location/$d/$i'_PT_dwell_time'.csv
	cp pt_mrt_move.csv ~/$location/$d/$i'_PT_move'.csv
	cp ptstopstats.csv ~/$location/$d/$i'_pt_stop_stats'.csv
	cp pulledTrainId.csv ~/$location/$d/$i'_pulled_train_ID'.csv
	cp returnedTrainId.csv ~/$location/$d/$i'_returned_train_ID'.csv
	#cp screen_line_count.csv ~/$location/$d/$i'_screen_line_count'.csv
	cp subtrip_metrics.csv ~/$location/$d/$i'_subtrip_metrics'.csv
	cp sub_trips.csv ~/$location/$d/$i'_sub_trips'.csv
	cp traveltime.csv ~/$location/$d/$i'_travel_time'.csv
	cp TravelTimeBetweenStations.csv ~/$location/$d/$i'_time_between_stations'.csv
	cp trip_activities.csv ~/$location/$d/$i'_trip_activities'.csv
	#cp waitingcount.csv ~/$location/$d/$i'_waiting_count'.csv
	#cp waitingtime.csv ~/$location/$d/$i'_waiting_time'.csv

	cd data # We also copy the input files
	cp simulation.xml ~/$location/$d/$i'_simulation'.xml
	cp simrun_MidTerm.xml ~/$location/$d/$i'_simrun_MidTerm'.xml
	mintues=$(grep "  <total_runtime" simulation.xml)

	cd ~/$location/$d # A few files are also converted to excel.
	# one must install the gnumeric library for the ssconvert command to work.
	ssconvert $i'_journey_time'.csv $i'_journey_time'.xlsx
	ssconvert $i'_sub_trips'.csv $i'_sub_trips'.xlsx
	ssconvert $i'_travel_time'.csv $i'_travel_time'.xlsx

	echo Simulation output files copied.
	b=`date +%s`	# meansure the time at ending point
	c=$((b - a))	# running time in seconds
	m=$((c/60))	# running time in minutes
	c=$((c-(m*60)))	# Remaining seconds

	if [ "$m" -gt 0 ]; then
		echo Program ran in $m mintes and $c seconds.
	else
		echo Program ran in $c seconds
	fi

	echo Program ran in $m mintes and $c seconds.>>$i'_out_siminfo'.txt

It is recommended you name file `new_simulation.sh`, and store it anywhere you like.
You MUST specify an output file directory. It is recommended this be a permanent directory.

To call this file, you can insert into the terminal:
	`bash ~/location/where/file/is/stored/new_simulation.sh`