# Population Synthesis
This example illustrates a complete population synthesis process with a Multilevel Iterative Proportional Fitting (MultiLevelIPF) method. MultilevelIPF method extends Iterative Proportional Fitting (IPF) to nested structures, such as individuals in households We synthesize Baltimore metropolitan population covering seven counties: Anne Arundel County, Baltimore County, Baltimore City, Carroll County, Harford County, Howard County and Queen Anne's County. Since we could acquire county level totals, we synthesize seven county populations separately and then merge them.

# MultilevelIPF
MultilevelIPF algorithm finds scaling factors for sample data to meet its attribute marginal totals. It operates on count data while controlling numerical totals for nested structures: "household” and “individual.” To their totals, we have to categorize our data into value bins or categories and find their counts. With some extra care, we can have extra attributes. We deploy a MultiLevelIPF R package from https://github.com/krlmlr/MultiLevelIPF.

## Data
Data for population synthesis can be divided into two types: aggregate and disaggregate. Disaggregate data are composed of individual records (e.g. person, age and sex), and are referred to as microdata. Aggregate data are the numerical total of records, often by category (e.g. total number of men and women), and are referred to as marginal data.

### Marginal data
Using MultilevelIPF method, we control numerical total of records. These totals can be at either household or individual level. We collect marginal data from The American Community Survey (ACS) on https://factfinder.census.gov/. For the R library function, we  create table files for each category total in the following format. Category should be coded into categories with their counts. Files are space separated and should end with .dat.

| gender            | total |
|-------------------|-------|
| 0                 | 35249 |
| 1                 | 38300 |

If an attribute has numeric value, then we can create range bins, like {0: <10'000$, 1: 10'000-20'000$, .., 15: > 500'000$} and create a proper category table as shown below.

| household_income  | total |
|-------------------|-------|
| 0                 | 3059 |
| 1                 | 9820 |
| 2                 | 4211 |
| 4                 | 1830 |

Note: Total number of households and individuals must be consistent in these marginal total tables.

### Microdata sample
We obtain Public Use Microdata Samples (PUMS) from www.ipums.org. The PUMS are five percent disaggregate population samples collected as part of the ACS. The samples are compiled and anonymized for public use. The sample used in this paper is for the entire Baltimore Baltimore-Columbia-Towson, MD, a sample of approximately 6303 persons and 3002 households. For the R script, we must format samples in the following format: 

| household_id | individual_id | APER | gender | age  | edu | vehicle | household_income |
|------|-------|-----|---------|-------|------|--------|----|
| 10001 | 1 | 1 | 0 | 8 | 6 | 1 | 3 |
| 10002 | 2 | 2 | 0 | 8 |10 | 1 | 5|
| 10002 | 3 | 2 | 1 | 1 |  1 | 1 | 6|
| 10003 | 4  | 1 | 1 | 0 | 0 | 1 | 8 |
| 10004 | 5 | 1 | 0 | 0 | 0 | 1 | 9|

The file can be named as samples.dat and must have household id, individual id, APER (number of people in the household) and numerically coded categories. 

### Generating population weights using R script
Run the following scripts, providing sample and category files. It will output sample weights.

```R
library(MultiLevelIPF)
library(stringr)

samples <- read.table("samples.dat", header=TRUE)

age <- read.table("totals/age.dat", header=TRUE)
gender <- read.table("totals/gender.dat", header=TRUE)
edu <- read.table("totals/edu.dat", header=TRUE)

household_income <- read.table("totals/household_income.dat", header=TRUE)
vehicles <- read.table("totals/vehicles.dat", header=TRUE)

fit_problem <- fitting_problem(ref_sample = samples,
           field_names = special_field_names(groupId = "household_id", individualId = "individual_id", count = "count"),
           group_controls = list(household_income, vehicles),
           individual_controls = list(age, gender, edu))

result <- ml_fit_ipu(fit_problem)
write.csv(result["weights"], "multilevel_sample_weights.csv", append=False, sep = " ")

```

## Scaling samples based on the weights.
Given the household weights, we can duplicate households with their individuals proportionally to match the total population. Individuals and households can have extra attributes which are not controlled. For that, an exemplary code is shown below.

```Python
import pandas as pd
import math
import numpy as np

def create_county_population(sampleFile, total_population, weightFile):
    weights = pd.read_csv(weightFile)
    samples = pd.read_csv(sampleFile)

    w_scaling = total_population / weights['weights'].sum()
    samples['weight'] = weights['weights'] * w_scaling

    ######################### Integerize households #########################
    unique_hh = samples.drop_duplicates('hhid', inplace=False)
    counts = samples['hhid'].value_counts()

    error_weight = 0
    num_in_population = {}
    syn_pop = 0

    SMALL_HHID = {}
    for index, row in unique_hh.iterrows():
        if error_weight > 0:
            int_num = math.floor(row.weight)
        else:
            int_num = math.ceil(row.weight)
        error_weight += (int_num - row.weight) * row.APER # ind weight
        syn_pop +=  int_num * row.APER
        num_in_population[row.hhid] = int_num
        SMALL_HHID[row.hhid] = index
    print('synthetic total population', syn_pop, ' number of households', sum(num_in_population.values())) # (unique_hh['weight']*unique_hh['APER']).sum())

    ####################### Write new population ############################
    max_num = max(num_in_population.values())
    scale = 10**(math.ceil(math.log(max_num, 10)))
    hhsample = 0

    new_population = []
    new_columns = ['hhid', 'indid', 'APER', 'gender' , 'age', 'educ', 'vehicles', 'income', 'school', 'employment']

    for index, sample in samples.iterrows():
        for i in range(num_in_population[sample.hhid]):
            # hhid = sample.hhid * scale + i # using old hhid
            hhid = SMALL_HHID[sample.hhid] * scale + i
            indid = hhid * 100 + (sample.indid % 100)
            new_population.append((int(hhid), int(indid),
                                    int(sample.APER), int(sample.gender),
                                    int(sample.age), int(sample.educ),
                                    int(sample.vehicles), int(sample.income_earn),
                                    int(sample.school), int(sample.employment)))

    synthetic_population = pd.DataFrame.from_records(new_population, columns=new_columns)
    synthetic_population.to_csv('synthesized_population.csv', index=False)
```

## Fixed work-trip locations
Fixed work locations are assigned using an iteratively fitted origin-destination matrix for age and industry sector using employment travel data from ACS. The program called Longitudinal Employer-Household Dynamics (LEHD), and the LEHD Origin-Destination Employment Statistics (LODES) provides aggregated origin and destination tables of home based work trips with a spatial resolution to the block level. These tables are aggregated to TAZs and used to generate a multidimensional origin-destination (OD) matrix stratified by age group and industry sector. This OD matrix generation is the same method as IPF, but using LODES tables at marginals across origins and destinations. The matrix is then converted to probabilities (e.g. the probability that a person in an origin will go to a destination given industry and age), which is used to randomly assign matching persons to destinations using Monte-Carlo sampling. This was process was further constrained using approximate travel time to destinations, limiting the possible destinations to only those reachable within the individual’s travel time.

## Fixed school locations
School locations for enrolled students are assigned primarily using a deterministic approach of shortest distance, assuming students will travel to the nearest school. However, constraints are placed on assignment to account for complexities, such as private, charter, or regional schools. The constraints are grade level of student, public or private option, and school size. This is done by first determining the student’s grade level by age (e.g. Kindergarten or 12 grade), then a multinomial logit choice model for public or private is built using the PUMS data based on the student’s age, grade, and household characteristics (e.g. size and income).
