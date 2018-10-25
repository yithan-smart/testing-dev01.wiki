# Scenario Discovery
Scenario discovery (SD) is an approach allows for robust policymaking across a range of futures spanning deeply uncertain parameters. Rather than selecting only a few extreme or likely combination of levels from uncertainty sources that have been identified, SD prescribes an efficient sampling of the space and offers a methodology to analyze and identify robust strategies and critical driving factors given desired performance outcomes.

In this document, we describe the key steps of SD and also discuss the needs and requirements for SimMobility.

## Identify sources of uncertainty
These are the variables that we consider deeply uncertain. We enumerate these and determine their levels based on domain knowledge, current trends and plausible outcomes. We then describe their distributions. At this time, they can be considered discretely distributed and all levels for each source may be considered equally probable for now. In the urban mobility realm (and especially for mesoscopic traffic simulation), these sources can be broadly categorized into the following:
* Population characteristics (age, income, vehicle ownership, etc)
* Externalities (fuel costs, parking costs, tolls, etc)
* Demand (trip purpose distributions, modeshares, etc)

## State generation
We use Latin Hypercube Sampling (LHS) or some other efficient method to generate the scenarios for our experiment. A **state** in this case is defined as a unique combination of discrete outcomes of each of the uncertainty sources. With LHS, we decide the number of scenarios (e.g. 50, 100, or more) we need and then divide each uncertainty source into the same number of bins. Independent permutation (per uncertainty source) of the outcome in each bin generates the scenario. This process also ensures that bins are not re-used once they are sampled from.

## Enumerate strategies
These are "known unknowns" that correspond to policy realizations or implementations. Within SimMobility these may be considered as specific outcomes based on supply parameters to specify mobility approaches. Examples are:
* Congestion pricing
* Vehicle restrictions (e.g. no conventional vehicles in CBD during peak hours)
* Autonomous mobility on demand saturation

## Ensemble
From the above steps we obtain a matrix of state-strategy