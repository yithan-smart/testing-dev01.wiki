### Instructions for installing and executing SimMobility

Note: if you are not using a Linux machine, please refer to [this page on VM installation](https://github.com/yithan-smart/testing-dev01/wiki/Installing-Virtual-Machine) before proceeding:

The following instructions have been tested on Ubuntu 14.04 and 16.04. The pre-compiled executable may not always be the latest version. Therefore, in order to use the most current implementation OR to install a specific branch (e.g., freight) refer to the [New Developer's Guide][1] for instructions on building SimMobility from source and maintaining your installation.

1. Download the SimMobility [executable](https://drive.google.com/open?id=14y7MidUF4oODOstNIFoFSTOmqPLte_Ng).        

**NOTE**: Only the mid-term executable is provided for now. Rail transit implementation is not included in this executable since it is still under development. 
2. In a terminal, run the following command:  
   ```
   sudo apt-get install libtinyxml-dev libpq-dev xsdcxx liblua5.2-dev g++ cmake libcppunit-dev libjsoncpp-dev libglpk-dev libsoci-dev 
   ```
3. Obtain permission to run the binary. In the *simmobility* directory, run the following command in a terminal:     
   ```
   chmod +x ./Release/SimMobility_Medium
   ```
4. Run SimMobility from the *simmobility* directory:  
   ```
   ./Release/SimMobility_Medium data/simulation.xml data/simrun_MidTerm.xml
   ```
5. File any issues on the GitHub [issue tracker][2].  

[1]: https://github.com/yithan-smart/testing-dev01/wiki/New-Developers'-Guide
[2]: https://github.com/smart-fm/simmobility/issues

Library version for Ubuntu 16.04
--------------------------------
tinyxml: 2.6.2<br>
libboost: 1.58.0.1 <br>
libpq-dev: 9.5.12 <br>
libxerces-c-dev: 3.1.3<br>
libjsoncpp-dev: 1.7.2<br>
xsdcxx: 4.0.0<br>
liblua5.2-dev: 5.2.4<br>
g++: 4:5.3.1<br>
g++-5: 5.4.0<br>
git: 1:2.7.4<br>
qgit: 2.5<br>
cmake: 3.5.1<br>
libcppunit-dev: 1.13.2 <br>
doxygen: 1.8.11<br>
libglpk-dev: 4.57<br>
libssl-dev: 1.0.2<br>
libsoci-dev: 3.2.3<br>
postgresql: 9.1.24<br>
binutils: 2.26.1<br>
libproj-dev: 4.9.2<br>
gdal-bin: 1.11.3<br>
python: 2.7.12<br>
python-pip: 8.1.1<br>


Library version for Ubuntu 18.04
--------------------------------

libtinyxml-dev/bionic,now 2.6.2-4 amd64 [installed]<br>
libpq-dev/bionic-updates,now 10.4-0ubuntu0.18.04 amd64 [installed]<br>
libxerces-c-dev/bionic,now 3.2.0+debian-2 amd64 [installed]<br>
libjsoncpp-dev/bionic,now 1.7.4-3 amd64 [installed]<br>
xsdcxx/bionic,now 4.0.0-7build1 amd64 [installed]<br>
g++/bionic,now 4:7.3.0-3ubuntu2 amd64 [installed]<br>
g++-7/bionic,now 7.3.0-16ubuntu3 amd64 [installed,automatic]<br>
git/bionic-updates,bionic-security,now 1:2.17.1-1ubuntu0.1 amd64 [installed]<br>
qgit/bionic,now 2.7-2 amd64 [installed]<br>
cmake/bionic,now 3.10.2-1ubuntu2 amd64 [installed]<br>
libcppunit-dev/bionic,now 1.14.0-3 amd64 [installed]<br>
doxygen/bionic,now 1.8.13-10 amd64 [installed]<br>
libglpk-dev/bionic,now 4.65-1 amd64 [installed]<br>
libssl-dev/bionic-updates,bionic-security,now 1.1.0g-2ubuntu4.1 amd64 [installed]<br>
libsoci-dev/bionic,now 3.2.3-2ubuntu2 amd64 [installed]<br>
libsoci-postgresql3.2v5/bionic,now 3.2.3-2ubuntu2 amd64 [installed,automatic]<br>
binutils/bionic-updates,bionic-security,now 2.30-20ubuntu2 18.04 amd64 [installed]<br>
libproj-dev/bionic,now 4.9.3-2 amd64 [installed]<br>
gdal-bin/bionic,now 2.2.3+dfsg-2 amd64 [installed]<br>
libpython-all-dev/bionic,now 2.7.15 rc1-1 amd64 [installed,automatic]<br>
python-pip/bionic-updates,bionic-updates,now 9.0.1-2.3~ubuntu1 all [installed]<br>

Boost 1.67 must be compiled from source for it to work properly on ubuntu 18.04
1. Go to https://www.boost.org/ and download the latest verion source code (1.67 at time of writing)
2. Download boost_1_67_0.tar.bz2
3. cd /path/to/boost_1_58_0.tar.bz2
4. tar --bzip2 -xf boost_1_58_0.tar.bz2
5. cd boost_1_67_0/
6. bash bootstrap.sh
7. sudo ./b2 install




\
\
[< PREVIOUS PAGE (Introduction)](https://github.com/yithan-smart/testing-dev01/wiki/Introduction-to-SimMobility/) &nbsp; &nbsp; 
[ | OUTLINE | ](https://github.com/smart-fm/simmobility/wiki) &nbsp; &nbsp; [NEXT PAGE (In/Outputs)> ](https://github.com/yithan-smart/testing-dev01/wiki/Input-Output)