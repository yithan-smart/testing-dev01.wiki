## 1. Temporal Trip Distribution
![](https://github.com/kakalibasak/wiki-images/blob/master/Screen%20Shot%202017-09-08%20at%2012.07.49%20PM.png)

### Data Prep<br>
                select prev_stop_departure_time, count(*) from demand.<das_table>
                group by prev_stop_departure_time
                order by prev_stop_departure_time asc;

### Plotting<br>
(a) Change the x-axis labels to a more readable format<br>
(b) Plot in Excel

## 2. Temporal Distribution of Demand and Supply
![](https://github.com/kakalibasak/wiki-images/blob/master/Screen%20Shot%202017-09-08%20at%2012.08.03%20PM.png)

### Data Prep
[Use the Python script 'ProcessTaxiTrajectory.py'](https://github.com/smart-fm/sm-tools/blob/sms-casestudy-2017-plots/ProcessTaxiTrajectory.py)

### Plotting
[Use the Python script 'makePlot.py'](https://github.com/smart-fm/sm-tools/blob/sms-casestudy-2017-plots/makePlot.py)

## 3. Mode Choices across the scenarios

![](https://github.com/kakalibasak/wiki-images/blob/master/Screen%20Shot%202017-09-08%20at%2012.08.15%20PM.png)

[Tableau visualization File](https://github.com/smart-fm/sm-tools/blob/sms-casestudy-2017-plots/Fig3.twbx)

## 4. Congestion Map
![](https://github.com/kakalibasak/wiki-images/blob/master/Screen%20Shot%202017-09-08%20at%2012.08.25%20PM.png)

### Plotting
(a) Make appropriate color legend in DynaVis setting<br>
(b) Take out.txt after running supply and run DynaVis<br>
(b) Take screenshots of Dynavis at specific timestamps<br>

## 5. Overall User Experience metrics
![](https://github.com/kakalibasak/wiki-images/blob/master/Screen%20Shot%202017-09-08%20at%2012.08.33%20PM.png)

### Data Prep

[1] Consider served trips only, i.e. **trips with waiting time less than 1 hour**

            drop table if exists output.served_trips_rb;

            create table output.served_trips_rb
            as
            select distinct person_id, trip_origin_id, trip_dest_id from output.travel_time
            where (person_id, trip_origin_id, trip_dest_id) not in
            (select distinct person_id, trip_origin_id, trip_dest_id from output.travel_time
               where travel_mode in ('WAIT_BUS', 'WAIT_MRT', 'WAIT_TAXI', 'WAIT_SMS', 'WAIT_RAIL_SMS') 
                  and travel_time > 3600);`

[2] Create CDFs for **total travel time, in-vehicle travel time, waiting time** for served trips segmented by mode

-- _Sample query shown below for Bus_
-- _Need to change mode and time periods for morning peak, off peak and evening peak_

#### Total Travel Time
Filename: **CDF_TT_Serv_Bus_Base.csv OR CDF_TT_Serv_Bus_AllModes.csv OR CDF_TT_Serv_Bus_NoPT.csv**

          select (sub.tt/3600) as tt_hr, sub.tt, sum(count(*)) over (order by sub.tt) as cumul_count, sum(count(*)) over (order by sub.tt)/(select count(*) 
          from
          (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1`
           inner join output.served_trips_rb as t2
           on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
           inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
           on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
           where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS')
           group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
           order by tt asc) as subq) as prob, 'All' as indicator from
           (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
            inner join output.served_trips_rb as t2
            on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
            inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
            on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
            where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS')
            group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
            order by tt asc) as sub
            group by sub.tt

            union

            select (sub.tt/3600) as tt_hr, sub.tt, sum(count(*)) over (order by sub.tt) as cumul_count, sum(count(*)) over (order by sub.tt)/(select count(*) from
           (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
            inner join output.served_trips_rb as t2
            on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
            inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
            on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
            where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 8.25 and das.prev_stop_departure_time <= 9.75
            group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
            order by tt asc) as subq) as prob, 'MP' as indicator from
            (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
            inner join output.served_trips_rb as t2
            on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
            inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
            on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
            where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 8.25 and das.prev_stop_departure_time <= 9.75
            group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
            order by tt asc) as sub
            group by sub.tt

            union

            select (sub.tt/3600) as tt_hr, sub.tt, sum(count(*)) over (order by sub.tt) as cumul_count, sum(count(*)) over (order by sub.tt)/(select count(*) from
            (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
             inner join output.served_trips_rb as t2
             on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
             inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
             on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
             where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 13.25 and               das.prev_stop_departure_time <= 14.75
             group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
             order by tt asc) as subq) as prob, 'OP' as indicator from
             (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
              inner join output.served_trips_rb as t2
              on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
              inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
              on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
              where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 13.25 and das.prev_stop_departure_time <= 14.75
              group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
              order by tt asc) as sub
              group by sub.tt

              union

              select (sub.tt/3600) as tt_hr, sub.tt, sum(count(*)) over (order by sub.tt) as cumul_count, sum(count(*)) over (order by sub.tt)/(select count(*) from
              (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
              inner join output.served_trips_rb as t2
              on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
              inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
              on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
              where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 17.25 and das.prev_stop_departure_time <= 18.75
              group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
              order by tt asc) as subq) as prob, 'EP' as indicator from
              (select t1.person_id, t1.trip_origin_id, t1.trip_dest_id, sum(t1.travel_time) as tt from output.travel_time as t1
              inner join output.served_trips_rb as t2
              on t1.person_id = t2.person_id and t1.trip_origin_id = t2.trip_origin_id and t1.trip_dest_id = t2.trip_dest_id
              inner join demand.das_vc_no_public_no_pvt_bus_06072017 as das
              on das.person_id = t2.person_id and das.prev_stop_location = cast (t2.trip_origin_id as integer) and das.stop_location = cast (t2.trip_dest_id as integer)
              where t1.travel_mode in ('ON_BUS', 'ON_PBUS', 'WAIT_BUS') and das.prev_stop_departure_time >= 17.25 and das.prev_stop_departure_time <= 18.75
              group by t1.person_id, t1.trip_origin_id, t1.trip_dest_id
              order by tt asc) as sub
              group by sub.tt
              order by indicator, prob asc;

## Subtrip metrics processing
Look at the [image sample](https://photos-3.dropbox.com/t/2/AADnvo40-uEUTpm1gjN-PyyZRB5wIdyIdYOwTSTR2EcRNw/12/25822401/png/32x32/1/_/1/2/travel_time_cdf.png/EK2duBMYo8YaIAIoAg/c_4lvJ23srhjETjRDlGjEK1OkW2nviznfdrkcv-tYj8?size=1280x960&size_mode=3).

To obtain the CDFs of the travel times with the following scripts, you need to have gnuplot and octave (with nan package) installed.
Go to a folder of your choice. Create these two scripts there:
**compute_cdf.m**
```
#!/usr/bin/octave-cli -qf

## usage ./compute_cdf.m filename

arg_list = argv ();
filename = arg_list{1};

pkg load nan;

rowdata = dlmread(filename);




[f,x] = ecdf(rowdata);
plot(x,f);
grid minor;
#axis ([0 290])
outfile = sprintf("%s.cdf.eps", filename);
outdatafile = sprintf("%s.cdf.dat", filename);

saveas(gcf,outfile)
printf("\n\nImage written %s\n" ,outfile)

dlmwrite(outdatafile, [x,f], " ")
printf("Data file written %s\n\n" ,outdatafile)
```

and **compute_travel_time_cdf.bash**
```
#!/usr/bin/octave-cli -qf

## usage ./compute_cdf.m filename

arg_list = argv ();
filename = arg_list{1};

pkg load nan;

rowdata = dlmread(filename);




[f,x] = ecdf(rowdata);
plot(x,f);
grid minor;
#axis ([0 290])
outfile = sprintf("%s.cdf.eps", filename);
outdatafile = sprintf("%s.cdf.dat", filename);

saveas(gcf,outfile)
printf("\n\nImage written %s\n" ,outfile)

dlmwrite(outdatafile, [x,f], " ")
printf("Data file written %s\n\n" ,outdatafile)
```

Create a `DATA` folder and put your `subtrip_metrics.csv` there. Then, invoke:
```
./compute_travel_time_cdf.bash DATA/subtrip_metrics.csv MRT
```
This will create `DATA/MRT.dat.cdf.eps`, i.e., the image of the CDF of the MRT travel times. You can invoke the same command for `TaxiTravel`, `Car`, etc. Note also that files like `DATA/MRT.dat.cdf.dat` are also created. You can use these files to plot all the CDFs together, e.g., with a gnuplot script like:
**travel_time_cdfs.gp**
```
set ylabel "Frequency"
set xlabel "Travel Time (h)"
set grid

plot 'DATA/TaxiTravel.dat.cdf.dat' using 1:2 title "Taxi" with lines,\
'DATA/BusTravel.dat.cdf.dat' using 1:2 title "Bus" with lines,\
'DATA/Car.dat.cdf.dat' using 1:2 title "Taxi" with lines,\
'DATA/Motorcycle.dat.cdf.dat' using 1:2 title "Taxi" with lines,\
'DATA/MRT.dat.cdf.dat' using 1:2 title "MRT" with lines,\
'DATA/ALL.dat.cdf.dat' using 1:2 title "All" with lines linewidth 3,\
```