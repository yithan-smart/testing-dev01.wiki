# Overview
Data for the L2NIC2b project are stored in the following databases: 
* simmobility_l2nic2b in the HPC (172.25.184.156:5432): this is the working database, which contains the most updated (but not yet confirmed) model results. 
* SMART L2NIC2B (172.25.184.48:5432): this is a back-up database. Only stable baselines are stored here i.e. data/models that are tested/confirmed/workable. 
* l2nic2b_analytics (172.25.184.71:5432): contains mostly output from MT supply simulation, including functions to extract information from the output.
* l2nicb (172.25.182.21:5432): contains only data shared and exchanged with FCL. 

The first version of the working database should be named e.g. l2nicb2_v1.2017 (then e.g. l2nic2b_v2.2017, l2nic2b_v3.2018), where the earlier version is the stable version. 

# Schemas
Data are organized in different schemas as below:
1. demand
1. public
1. routechoice
1. supply
1. synpop30
1. geometry
1. temp: store temporary tables created in between 
1. estimation12: copy of all tables of model coefficients used in 2012 version e.g. job assignment model and bidding model coefs tables. 
1. estimation: tables of model coefficients used for 2030. As there are three scenarios to simulate, the coefs table should be named accordingly.
1. output: output tables from the simulation e.g. job location from job assignment model and vehicle ownership category.
1. analysis: data extracted from model outputs 

Schemas 1-6 are similar to current simmobility database structures, whereas schemas 7-11 are specific to the project. 

# Guidelines
* Work on the “working database”, do not write or edit anything on the stable database (previous version) without informing the team. 
* Tables in schema 1-6 should be named according to simmobility 2012 format (keep the same name with 2012 but store data for 2030).
* Do not create any new or temporary  tables in schema 1-6.  
* Name of new tables should follow the same guidelines with LT. 
