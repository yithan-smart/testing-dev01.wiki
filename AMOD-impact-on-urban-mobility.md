We use `simmobility_virtualcity` database. We want to see what happens from 9h to 11h. 

### Produce sub trips table
We will run MidTerm in order to do so.
We empty the table `demand.subtrips`. We modify `public.get_persons_between(..)` in order to read from `demand.das_nov25`. 
We modify `data/simulation.xml` as follows:
* `start time` = 0:00:00, because otherwise only people whose first trip is in the interval 9h-11h will be considered
* `total_runtime`=660 minutes
* `base_granularity`=5 seconds
* `<workers>.person.count`=20
* `thread_number_in_person_loader`=20
* `CellLoader::numThreads` in `medium/entities/MT_PersonLoader.cpp` equal to 20