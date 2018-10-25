_NOTE: This has not been implemented in SimMobility Medium at this time, but the process has begun_

_NOTE: Edits needed: It is not clear in the implementation which utilities and model from pre-day are used in the equation, what is C_i and how the scale is obtained (although you mentioned it briefly). Also we should point where in the code is it._

_NOTE: IMPORTANT - Is there coordination with the ABA in LT for residential location??? https://github.com/smart-fm/lt-data/wiki._

We use the activity-based accessibility measure (ABA) as an outcome of interest. 
The ABA been shown to be more effective for evaluating the overall performance of an urban mobility network.
The definitions given here follow from [\[1\]](http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.574.8424&rep=rep1&type=pdf).

## Formulation
For each individual ![$i$](http://mathurl.com/6n44dr.png) in the network, the ABA is given by the following equations.
First, we define the accessibility measure ![$A_i$](http://mathurl.com/pu78my7.png) as the expected maximum utility achieved from a set of alternatives:

![A_i =  E\left(\max_{a\in C_i} U_{ai}\right) = \frac{1}{\mu}\ln \sum_{a\in C_i}\exp\left( \mu V_{ai} \right)](http://mathurl.com/y7aznmfg.png)

where ![$V_{ai}$](http://mathurl.com/yb3pwzbb.png) is the systematic component of utility ![$U_{ai}$](http://mathurl.com/y7me7xxt.png) for individual ![$i$](http://mathurl.com/6n44dr.png) choosing alternative ![$a$](http://mathurl.com/pcdgfnm.png) from choice set ![$C_i$](http://mathurl.com/y7ctpguo.png).

The ABA is then given as the \textit{scaled} difference in individual accessibilities before (![$A_i^0$](http://mathurl.com/y79t9vvr.png)) and after a policy or strategy is implemented:

![ABA_i = \frac{1}{\alpha_{ix}}\left( A_i - A_i^0 \right)](http://mathurl.com/y74keqog.png)

The scaling factor ![](http://mathurl.com/y86ykp5e.png) for individual ![$i$](http://mathurl.com/6n44dr.png) with respect to model variable ![$x$](http://mathurl.com/odokakt.png), e.g. travel time or cost, is defined by

![\alpha_{ix} =  \frac{A_i^{0\left(\Delta x \right)} - A_i^0}{ \Delta x \sum_{ a \in C_i } p_{ai} t_a }](http://mathurl.com/y7lnzfwr.png)

The term ![$A_i^{0\left(\Delta x \right)} - A_i^0$](http://mathurl.com/ybeykq8v.png) represents the change in accessibility when the value of a particular model variable ![$x$](http://mathurl.com/odokakt.png) is perturbed (i.e. increased) for all trips for all activity schedules.
Further, ![$p_{ai}$](http://mathurl.com/y9u35odr.png) is individual ![$i$](http://mathurl.com/6n44dr.png)'s probability of activity [travel] schedule ![$a$](http://mathurl.com/pcdgfnm.png) and ![$t_a$](http://mathurl.com/ybpnfjlt.png) is the number of trips in activity schedule ![$a$](http://mathurl.com/pcdgfnm.png).

## Explanations
In order to capture taste heterogeneity across individuals and the effects of scheduling and trip chaining across all levels, the accessibility is computed at the root level of the day pattern model.
Thus ![$A_i$](http://mathurl.com/pu78my7.png) is essentially the day pattern binary logsum.
To scale or transform to units of time or cost, we divide by factor ![$\alpha_{ix}$](http://mathurl.com/y86ykp5e.png), which represents the marginal utility with respect to the variable of choice (time or cost).
If done with respect to cost, then the ABA is proportional to the [change in] consumer surplus.
However, computing the consumer surplus directly from the logsum is more straightforward.

We note that the disturbance (Gumbel distributed) scale parameter ![$\mu$](http://mathurl.com/2bhj6g2.png) was left undefined.
This needs to be measured properly in order to make meaningful inferences from the ABA.
We also need to properly specify the implications of computing ![$p_{ai}$](http://mathurl.com/y9u35odr.png), which is the probability of an individual's activity schedule, i.e. the type and sequence of tours (and stops). 

### Computing the probability of an individual's activity schedule
If obtaining the probability of every possible activity schedule (and corresponding number of trips) for each individual is tractable, then this should be straightforward to obtain (multiplying the probabilities of each choice across all the levels in the model, while the number of trips is determined by the number of tours and stops).

<!--- If, however, the above is not feasible to compute, then we propose using the probability of a certain tour occurring, instead, and the number of tours for each purpose. 
The effectiveness of this must be verified. (The above may work, but the outcome is no longer "A"BA.) --->

## Implementation
SimMobility must be run in a full loop in order for the ABA to be realized.
Further, a framework needs to be put in place to perform the travel time/cost perturbations for the scale factor computation.
In addition to this, updates must be made to `PredaySystem.cpp` in order to obtain the relevant probabilities ![$p_{ai}$](http://mathurl.com/y9u35odr.png) and number of trips/tours for each activity/pattern ![$t_a$](http://mathurl.com/ybpnfjlt.png)

### Requirements
* The size of the model variable perturbation should be configurable in `simulation_MidTerm.xml` or other appropriate location
* The number of iterations or the option to run SimMobility to convergence should also be configurable in the appropriate `.xml` file. (This is not specific only to the accessibility computation)
*The ABA should be written to a separate output file (`.csv`) if no other current output file is indexed by individual. (If this is the case, then ABA may be appended)

### References
[1]: Xiaojing Dong et al. “Moving from trip-based to activity-based measures of accessibility”. In:
_Transportation Research Part A: Policy and Practice_ 40.2 (2006), pp. 163–180. ISSN: 0965-8564.
DOI: http://dx.doi.org/10.1016/j.tra.2005.05.002.