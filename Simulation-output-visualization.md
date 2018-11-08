# Installation
The SimMobility visualizer currently has a dependency on the SimMobility shared library. To install the SimMobility shared library:
* Install developer version of SimMobility
* Build and install SimMobility shared library:
```bash
cd simmobility/dev/Basic
mkdir Release
cd Release
cmake ../ -DCMAKE_BUILD_TYPE:STRING=Release -DBUILD_SHORT:BOOL=ON -DBUILD_MEDIUM:BOOL=ON -DBUILD_LONG=ON
make
sudo make install
```
(To speed up the build process, you could also run `make -j <NUMBER OF THREADS>`.)

The Visualizer is developed using Qt libraries, currently it is required to install the Qt SDK. To install:
* Download and install latest Qt from [Qt open source](https://www.qt.io/download-open-source/)
* Alternatively, you can install Qt using `apt-get` to install `qtcreator` and `qt5-default`. These are the only packages required to run the visualizer.
* Then, clone the visualizer code from repository [dynaVis](https://github.com/smart-fm/dynavis.git) and switch to branch `new-fileformat-mid` (**important**)
```bash
git clone https://github.com/smart-fm/dynavis.git
cd dynavis
git checkout new-fileformat-mid
```
* Open Qt creator and load the dynavis project. The project is `/visual/visual.pro`
<p align="center">
  <img src="images/open_prj_qt.png" alt="Open Qt creator and load project" />
</p>
<p align="center">
  <img src="images/pro_file_sel.png" alt="Run qmake and build" />
</p>
* Right click the project and select 'Run qmake' option, then select 'Build' option
* To run the visualizer click play button in Qt creator
<p align="center">
  <img src="images/proj_pane.png" alt="Run the visualizer" />
</p>

For a live demo of running and installing the visualizer, please refer to this [training video](https://www.dropbox.com/s/c7f5hegcbokd1v4/Part%208%20-%20Training%20on%20SimMobility%20GUI%20installation%20and%20running.mp4?dl=0).