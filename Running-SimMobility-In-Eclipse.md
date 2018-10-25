To test that everything is working, click on "Run-&gt;Run", or click the green arrow button in the main toolbar. 
If you get an error about run configurations, don't worry: just go to the next step. 

### Creating a Run Configuration
The previous output was just a test run of the simulator. No agents were created, and no actual simulation took place. You should take the time now to create a "Run Configuration", which will help you manage your own experiment runs. 

Click on "Run-&gt;Run Configuations...". You should see a box with several options. Double-click on "C++ Application" and Eclipse will try to guess the configuration you want. 

<p align="left">
  <img src="images/400px-Eclipse_runconf.png" alt="framework image" height="400" width="400"/>
</p>

If you see something similar (or anything sensible, really), click on "Run" and you should see the same output as in the previous section. Now, go back into the Run Configurations dialog, select your "Basic Debug" configuration, and click on the "Arguments" tab. Here, you can specify the command-line arguments the simulator will receive using the "Program Arguments" box. SimMobility has two command-line paramaters, both optional: 

* The first parameter specifies the generic config file to use to set up the simulation. 
* The second parameter specifies the level specific config file for running mid-term or short-term.

Add the following two parameters to your Program Arguments tab and run the simulation again: 
```bash
data/simulation.xml data/simrun_<Short/Mid>Term.xml
``` 

<p align="left">
  <img src="images/400px-Eclipse_args.png" alt="framework image" height="400" width="400"/>
</p>

At this point, the simulation should run to completion. You will see much of the same output on the console, but you will also have a new file called out.txt which contains much more detailed output from the simulation. (If you do not have a file named out.txt anywhere, check your configuration file for a flag called "merge_log_files" and make sure it is set to "true".)

Have a look in the **data** folder inside the Basic project; it contains a lot of other configuration files you can try out. 