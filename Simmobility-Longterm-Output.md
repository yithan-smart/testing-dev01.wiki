#Output Files

The output of Simmobility_LT consists of 3 types of outputs. They are csv files, console output, and database dumps.

## csv files

This is an overview of all the csv files of Simmobility_LT

#### bids.csv

The bids file is the biggest and most elaborate file output. It contains all the bids that households have done on units on simulation day <i>x</i>. The colums of this file are like this:

    bid_timestamp, seller_id, bidder_id, unit_id, bidder wtp, bidder wp+wp_error, wp_error, affordability, currentUnitHP,target_price, hedonicprice, lagCoefficient, asking_price, bid_value, bids_counter (daily), bid_status, logsum, floor_area, type_id, HHPC, UPC


####screeningProbabilities.csv

This file will contain the cummulative probability that a household would want to move to a certain <i>alternative</i>. An <i>alternative</i> is a set of planning zone and housing type combination.

####errors.csv

This file will contain all the error messages that were generated during the simulation


## console output

The Simmobility_LT console output is generally used to monitor the simulation and looks as such:


    [Tue Feb 16 11:03:37 2016][main_impl.cpp:489] Simulation #:  1
	[Tue Feb 16 11:03:37 2016][main_impl.cpp:219] Starting SimMobility, version 0.1
	[Tue Feb 16 11:03:40 2016][DataManager.cpp:70] Loaded 171654 buildings.
	[Tue Feb 16 11:03:41 2016][DataManager.cpp:72] Loaded 116468 postcodes.
	[Tue Feb 16 11:03:42 2016][DataManager.cpp:74] Loaded 116468 amenities.
	[Tue Feb 16 11:03:43 2016][DataManager.cpp:95] amenitiesById pairs 113363
	TAZs loaded
	AM costs loaded
	PM costs loaded
	OP costs loaded
	[Tue Feb 16 11:06:07 2016][HM_Model.cpp:1247] Initial Individuals: 4040920
	[Tue Feb 16 11:06:31 2016][HM_Model.cpp:1251] Number of households: 1149325. Households used: 1149325
	[Tue Feb 16 11:06:56 2016][HM_Model.cpp:1255] Number of units: 1354103. Units Used: 1354103
	[Tue Feb 16 11:07:05 2016][HM_Model.cpp:1258] Awakening probability: 982563
	[Tue Feb 16 11:07:05 2016][HM_Model.cpp:1261] Number of postcodes: 116468
	[Tue Feb 16 11:07:05 2016][HM_Model.cpp:1264] Vehicle Ownership coefficients: 41
	[Tue Feb 16 11:07:05 2016][HM_Model.cpp:1267] Taxi access coefficients: 22
	[Tue Feb 16 11:07:07 2016][HM_Model.cpp:1270] Number of establishments: 161761
	[Tue Feb 16 11:07:24 2016][HM_Model.cpp:1273] Number of jobs: 4042889
	[Tue Feb 16 11:07:24 2016][HM_Model.cpp:1276] Number of interest rate quarters: 8
	[Tue Feb 16 11:07:31 2016][HM_Model.cpp:1279] Number of vehicle ownership logsums: 1141881
	[Tue Feb 16 11:07:34 2016][HM_Model.cpp:1282] Number of mrt distances: 1048575
	[Tue Feb 16 11:07:34 2016][HM_Model.cpp:1285] Number of taz: 1267
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1288] Number of houseHoldHits: 1149325
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1291] Number of tazLogsumWeights: 0
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1294] Number of LogsumMtzV2: 1092
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1297] Number of planning areas: 57
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1300] Number of planing subzones: 311
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1303] Number of Mtz: 515
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1306] Number of mtz taz lookups: 1265
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1309] Number of alternative region names: 216
	[Tue Feb 16 11:07:37 2016][HM_Model.cpp:1316] Number of zonal landuse variable values: 216
	[Tue Feb 16 11:07:56 2016][HM_Model.cpp:1319] Number of PopulationPerPlanningArea rows: 32488
	[Tue Feb 16 11:07:56 2016][HM_Model.cpp:1322] Number of Hits Individual Logsum rows: 35714
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1326] Number of Hits Individual VehicleOwnership Logsum rows: 1149325
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1329] Number of Screening Cost Time rows: 1761
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1332] Number of Accessibility fixed pz id rows: 42
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1335] Number of Tenure Transition rate rows: 16
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1338] Number of Owner Tenant Moving Rate rows: 11
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1948] [Prefilter] Total number of HDB: 1017912
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1949] [Prefilter] Total number of Condos: 328654
	[Tue Feb 16 11:08:01 2016][HM_Model.cpp:1950] Total units 1354103
	[Tue Feb 16 11:08:24 2016][HM_Model.cpp:1975] [Postfilter] Total number of HDB: 967017
	[Tue Feb 16 11:08:24 2016][HM_Model.cpp:1976] [Postfilter] Total number of Condos: 295789
	[Tue Feb 16 11:08:24 2016][HM_Model.cpp:1977] Total units 1270343
	[Tue Feb 16 11:08:29 2016][HM_Model.cpp:1444] total Population: 4040920
	[Tue Feb 16 11:08:29 2016][HM_Model.cpp:1446] There are 0 homeless households
	[Tue Feb 16 11:08:45 2016][HM_Model.cpp:1571] Initial Vacant units: 189429 onMarket: 71019 offMarket: 118410
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1598] The synthetic population contains 2294163 adult Singaporeans.
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1599] Minors. Male: 445471 Female: 400804
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1600] Young adults. Male: 836441 Female: 1019625
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1601] Middle-age adults. Male: 489686 Female: 537298
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1602] Elderly adults. Male: 137351 Female: 174244
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1603] Household type Enumeration
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1604] Couple and child 166141
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1605] Siblings and parents 118126
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1606] Single parent 8989
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1607] Engaged couple 63575
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1608] Orphaned siblings 91643
	[Tue Feb 16 11:09:17 2016][HM_Model.cpp:1609] Multigenerational 521978
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:108] Parcels with HDB loaded 9601
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:110] TAO by quarters loaded 78
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:112] unit price sums loaded 0
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:114] land values loaded 1170
	minLotSize100
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:172] Time Interval 30
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:173] Initial Developers 0
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:174] Initial Templates 67
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:175] Initial Parcels 184323
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:176] Initial DevelopmentTypeTemplates 67
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:177] Initial TemplateUnitTypes 211
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:178] Parcel Amenities 9601
	[Tue Feb 16 11:09:42 2016][DeveloperModel.cpp:185] Initial Developer,Agents0
	[Tue Feb 16 11:09:43 2016][main_impl.cpp:366] Started all workgroups.
	[Tue Feb 16 11:09:43 2016][main_impl.cpp:367] Day of Simulation: 
	[Tue Feb 16 11:09:43 2016][main_impl.cpp:384]  Lifestyle1: 14 Lifestyle2: 0 Lifestyle3: 0
	[Tue Feb 16 11:12:34 2016][main_impl.cpp:430] Day 0 Housing market. Units: 80833 Bidders: 9602  Bids: 0 Accepted: 0 Exits: 0 Awakenings: 9608 
	[Tue Feb 16 11:17:56 2016][main_impl.cpp:430] Day 1 Housing market. Units: 81338 Bidders: 9585  Bids: 9017 Accepted: 3643 Exits: 317 Awakenings: 300 
	[Tue Feb 16 11:18:16 2016][main_impl.cpp:430] Day 2 Housing market. Units: 77271 Bidders: 9489  Bids: 379 Accepted: 296 Exits: 341 Awakenings: 300 
	[Tue Feb 16 11:21:30 2016][main_impl.cpp:430] Day 3 Housing market. Units: 76900 Bidders: 6090  Bids: 5072 Accepted: 2608 Exits: 200 Awakenings: 300 
	[Tue Feb 16 11:21:57 2016][main_impl.cpp:430] Day 4 Housing market. Units: 73909 Bidders: 6076  Bids: 560 Accepted: 426 Exits: 200 Awakenings: 300 
	[Tue Feb 16 11:23:31 2016][main_impl.cpp:430] Day 5 Housing market. Units: 73451 Bidders: 3693  Bids: 2413 Accepted: 1549 Exits: 94 Awakenings: 299 
	[Tue Feb 16 11:23:58 2016][main_impl.cpp:430] Day 6 Housing market. Units: 71656 Bidders: 3669  Bids: 599 Accepted: 427 Exits: 102 Awakenings: 300 
	[Tue Feb 16 11:24:44 2016][main_impl.cpp:430] Day 7 Housing market. Units: 71099 Bidders: 2410  Bids: 1008 Accepted: 767 Exits: 60 Awakenings: 300 
	[Tue Feb 16 11:25:17 2016][main_impl.cpp:430] Day 8 Housing market. Units: 70376 Bidders: 2337  Bids: 539 Accepted: 409 Exits: 58 Awakenings: 300 
	[Tue Feb 16 11:25:41 2016][main_impl.cpp:430] Day 9 Housing market. Units: 70115 Bidders: 1877  Bids: 494 Accepted: 405 Exits: 30 Awakenings: 300 
	[Tue Feb 16 11:26:04 2016][main_impl.cpp:430] Day 10 Housing market. Units: 69751 Bidders: 1790  Bids: 440 Accepted: 368 Exits: 35 Awakenings: 300 
	[Tue Feb 16 11:26:28 2016][main_impl.cpp:430] Day 11 Housing market. Units: 69538 Bidders: 1685  Bids: 380 Accepted: 320 Exits: 22 Awakenings: 298 
	