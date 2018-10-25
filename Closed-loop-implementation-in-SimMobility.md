# The General Idea
The closed loop was set up for the Tripod project. SimMobility simulates what would happen in the real world when Tripod Advisor app is implemented and people are actually using it. Four parts of programs/scripts are involved in the running of the closed loop.
* Python control architecture (`simmobility/dev/Basic/scripts/python/closed_loop/closed_loop.py`)
* SimMobility
* DynaMIT
* UE MySQL server

The closed-loop flow is entirely controlled by the python control architecture. In this control architecture, it makes SimMobility and DynaMIT runs in turns (we always use 5 mins but it's actually configurable). In a typical run, after SimMobility runs for 5 mins simulation time, it pauses and waits for DynaMIT. SimMobility informs DynaMIT that it has finished 5 mins of simulation by writing to `sensor_out.txt` under `dev/Basic`, the name of which is also configurable in `simulation.xml`, but it has to be consistent with DynaMIT (both the name and directory).

After DynaMIT catches the signal that SimMobility has stopped. DynaMIT runs and updates the guidance file after it finishes. Then the python script detects it and uploads relevant information to the UE database. After the upload finishes, SimMobility starts again by the python script.
# Technical Details about Inputs and Running
## Branch name
`mid-ftr-TripodBoston_temp`

## Compilation 
The luasocket used in menu_choice.lua is set up to work with lua5.1, hence for compilation extra cmake arguments are needed to point SimMobility to the correct lua directory. Please use the following command and replace the lua directory with appropriate ones when necessary

`
cmake ../ -DCMAKE_BUILD_TYPE:STRING=Debug -DBUILD_SHORT:BOOL=OFF -DBUILD_MEDIUM:BOOL=ON -DBUILD_LONG:BOOL=OFF -DBUILD_STATIC=OFF -DLUA_LIBRARIES=/usr/lib/x86_64-linux-gnu/liblua5.1.so -DLUA_INCLUDE_DIRS=/usr/include/lua5.1
`

## Configuration
Under `simmobility/dev/Basic/data/simulation.xml`, look for the section looks like

        <closed_loop mode="disabled">
            <closed_loop_guidance file="" is_guidance_directional="false"/>
            <closed_loop_toll file=""/>
            <closed_loop_incentives file=""/>
            <sensor_output file="sensor_out.txt" step_size="300" />
	    <TripoduserPR file="0.2" />
        </closed_loop>
the closed_loop mode specifies whether to run closed loop. If it is specified as "disabled", SimMobility runs as normal. If it is specified as "mid_term", SimMobility pauses in the runs. sensor_output specifies the output file of sensor counts and the step size in seconds (after how long SimMobility should pause). TripoduserPR specifies the penetration rate of Tripod. TripoduserPR = 1 means everyone is a Tripod user. TripoduserPR = 0 means no one is Tripod user.

## Running closed loop
There are 3 ways of testing closed-loop and 1 way of running it actually.

The first way of testing is only running SimMobility itself with closed-loop enabled. The running is like how you would run SimMobility normally by command `gdb --args ./Debug/SimMobility_Medium data/simulation.xml data/simrun_MidTerm.xml`. Once SimMobility stops, hit enter to make it continues.

The second way of testing is very similar to the first way, but this time you have a python script to press enter for you. The script is in `simmobility/dev/Basic/scripts/python/batched_runner.py`. To run it, do `scripts/python/batched_runner.py Debug/SimMobility_Medium [simulation.xml] [simrun_MidTerm.xml]`

The third way of testing is to actually use the python control architecture mentioned at the beginning, but instead of interacting with the real DynaMIT, it interacts with a fake DynaMIT created for debugging purpose. The fake DynaMIT is `simmobility/dev/Basic/scripts/python/closed_loop/test/mock_dynamit.sh`. To run this procedure, change the directory in `simmobility/dev/Basic/scripts/python/closed_loop/test/test.sh` and run this `test.sh`.

To run the real closed loop, you will need to put DynaMIT and SimMobility in one directory and make the directory specified consistent. The start command is what specified in the test.sh mentioned above, but don't forget to change the directories accordingly.
