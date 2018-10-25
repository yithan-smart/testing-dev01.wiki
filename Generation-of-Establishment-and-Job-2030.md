The generation of establishment and job data for the year 2030 follows a similar procedure with the generation of establishment and job for the year 2012. The only difference lies in the input data: estimated numbers and inputs from government agencies were used as marginal controls. 

**Data**

The input data to generate Establishment and Job tables 2030 include:

  * Marginal Control Data: 
    * Total number of workers and establishments (MOM, SingStats): estimated for 2030 based on historical data
    * Total number of employment by TAZ: data provided by LTA
    * Total floor area and vacancy rate by floor type by planning area (URA/REALIS): assumed the same rate as in 2012
    * Building data (SLA) with estimated floor area by floor type (LT building data): based on building data 2012 but modified to accommodate the number of employment by TAZ provided by LTA

  * Sample Data: 
    * JTC tenant profile February 2017 (JTC)
    * List of entities registered in Singapore in February 2016 at the Accounting and Corporate Regulatory Authority (ACRA)

**Method**

The Establishment table was generated following a multi-step procedure, as described in the table below.

| Step| Task          | Data          | Method        |
| ----| ------------- | ------------- | ------------- |
| 1   | Finalize marginal totals on (1) establishment, (2) worker, and (3) floor space  | SingStats, MOM, EDB, REALIS | Based on marginal data, NA values were replaced with averages
| 2   | Locate establishments| ACRA 2012, building data | Based on ACRA locations, building type and assigned floor space
| 3   | Assign floor area for each establishment | ACRA/REALIS and JTC tenant profile | Refer to flowchart
| 4   | Adjust floor area | REALIS | Adjust total of floor space of establishments within the same floor type to match with occupied floor space within a building  
| 5   |Assign worker for each establishment  | MOM, SingStats | Establishment's worker/ Total workers = Establishments' floor area/ Total floor area 
| 6 | Assign foundation year, capital and revenue | ACRA 2012 | Refer to flowchart
| 7 | Perform Iterative Proportional  Fitting | LTA 2030, MOM, SingStats | Adjust the number of employment using IPF method so that the total employment in each Taz meets LTA 2030 controls and the total employment in each industry type meets the estimated numbers from MOM and Singstat |
| 8 | Assign workers to establishment after IPF |                  | From the IPF result, assign workers back to establishment base on the proportion of their areas in the same Taz and industry type |

*Cloning Establishment Procedure Flowchart:*

![](https://github.com/smart-fm/lt-data/blob/master/wiki/images/step3_flowchart.jpg)


The above procedure is implemented by a R script. The Remake package is applied in order to make reproduce results faster if any changes in the input. The following diagram illustrates relation between different data during the process of creating establishment table:
 
![](https://github.com/smart-fm/lt-data/blob/master/wiki/images/diagram_5steps_synpop.jpeg)

**Output**

Table establishment includes 305,928 establishments with the following variables:
- id
- fm_building_id
- firm_id
- firm_foundation_year
- detailed_industry_type_id
- floor_area
- job_size
- revenue
- capital
- establishment_lifestyle_id
