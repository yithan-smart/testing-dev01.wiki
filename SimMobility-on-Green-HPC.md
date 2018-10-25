To connect to the HPC, first Slack your public key to John. When he says you're ready to go:
```
ssh -i <your-private-key> itslab@eofe7.mit.edu
```

All of the following steps should complete without error.

First, create a working directory for yourself.
```
cd ~
cp -r workdir $YOURNAME
```

SimMobility is cloned to `~/$YOURNAME/simmobility`. If you want to run CMake, use the custom script:
```
cd ~/$YOURNAME
./simmobility-cmake.sh
```

(As a convenience, you can clean `dev/Basic/Debug` with the `simmobility-clean.sh` script in the same folder.)

If you want to `git pull`, make sure that you have a GitHub token that you can provide when `git pull` asks you for a password. If you need to create a token, follow the steps [here](https://help.github.com/articles/creating-a-personal-access-token-for-the-command-line/).

When you build your own branch of SimMobility on the HPC, you need to first apply a set of HPC-specific changes. I will merge these changes into the master branch ASAP, but until then, you need to `git cherry-pick` them onto your branch.

```
cd ~/$YOURNAME/simmobility
git pull --ff-only origin <your-branch>   # fetch changes from GitHub (the --ff-only prevents accidental merging)
git checkout <your-branch>                # go to your branch
git checkout -b my-hpc-test               # make a copy of your branch
git cherry-pick hpc-hack                  # apply the changes necessary for SimMobility to compile on the HPC
```

Make SimMobility the usual way:

```
cd ~/$YOURNAME/simmobility/dev/Basic/Debug
make -j16
```

Run SimMobility by submitting a job to the [SLURM](https://slurm.schedmd.com/) job queue:
```
cd ~/$YOURNAME
sbatch simmobility-medium.slurm
```
Use `squeue -u itslab` to see the job's ID and state while it is pending. The `NODELIST(REASON)` field will either show a node ID, or a reason why the job is waiting. The job will disappear from the list when it is complete.

Use `scontrol show jobid -dd <jobId>` to see detailed information about a job.

The job writes logs to `~/cpi_nse-<jobId>.out`.

Use `scancel <jobId>` to cancel a job.

Read [here](https://www1.psfc.mit.edu/computers/cluster/) for more information about this cluster.

Notes for installing library dependencies
===

**This section is not necessary for running your own copy of SimMobility. Everybody working in the ITS account on this HPC uses the same libraries, and they are already installed.**

Please use these notes as a high-level reference with a grain of salt; our exact shell commands when we were installing them may have been different.

(Note: your shell session on `eofe7.mit.edu` should have custom values of the `LIBRARY_PATH` and `LD_LIBRARY_PATH` environment variables. This should happen automatically because these variables are exported in `~/.bash_profile`.)

```
module load engaging/boost/1.56.0
module load engaging/lua/5.3.2
module load engaging/cmake/3.5.2
module load engaging/bzip2/2-1.0.6

mkdir -p ~/software
export SW=/home/itslab/software
cd $SW

## SOCI INSTALLATION
wget https://downloads.sourceforge.net/project/soci/soci/soci-3.2.3/soci-3.2.3.tar.gz?r=https%3A%2F%2Fsourceforge.net%2Fprojects%2Fsoci%2Ffiles%2Fsoci%2Fsoci-3.2.3%2F&ts=1491507273&use_mirror=superb-dca2
mv soci-3.2.3.tar.gz\?r\=https\:%2F%2Fsourceforge.net%2Fprojects%2Fsoci%2Ffiles%2Fsoci%2Fsoci-3.2.3%2F soci.tar.gz
tar xvf soci.tar.gz
cd soci-3.2.3
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=$HOME/software  ..
make
make install


## POSTGRESQL
cd ~/software
wget https://ftp.postgresql.org/pub/source/v9.4.13/postgresql-9.4.13.tar.gz
tar xvf postgresql-9.4.13.tar.gz
 cd postgresql-9.4.13
./configure --prefix=$SW
make
make install

## GLPK
cd ~/software
wget http://ftp.gnu.org/gnu/glpk/glpk-4.61.tar.gz
tar xvf glpk-4.61.tar.gz
cd glpk-4.61
./configure --prefix=$SW
make
make install

## JSON_CPP
cd ~/software
git clone https://github.com/open-source-parsers/jsoncpp.git
cd jsoncpp/
# sed -i 's/nullprt/NULL/g' $HOME/software/jsoncpp-master/src/lib_json/json_value.cpp
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=$HOME/software  ..
make
make install
mkdir $HOME/software/include/jsoncpp
mv $HOME/software/include/json $HOME/software/include/jsoncpp

## XSD
(inspired by [codesynthesis](http://www.codesynthesis.com/projects/xsd/extras/build-unix.xhtml))
wget http://www.codesynthesis.com/download/build/0.3/build-0.3.10.tar.bz2
bzip2 -d build-0.3.10.tar.bz2
tar xf build-0.3.10.tar
cd build-0.3.10/
export MAKEFLAGS=-I$SW/include
make install install_prefix=$SW

cd $SW
wget http://www.codesynthesis.com/download/libcutl/1.10/libcutl-1.10.0.tar.gz
tar xvfz libcutl-1.10.0.tar.gz 
cd libcutl-1.10.0/
./configure --prefix=$SW
make # Answer the questions as suggested by [codesynthesis](http://www.codesynthesis.com/projects/xsd/extras/build-unix.xhtml) in Sec. Libcutl
make install

cd $SW

# Answer the questions as suggested in Sec. Libxsd-frontend except:
#   - Answer  "y" to "Would you like to configure dependency on the installed version of 'libcutl' as opposed to the development build?
#   - Answer "-I<your $SW folder>/include" to "Please enter any extra C++ preprocessor options."

PRRRRROOOOOOOOOOBLEM: Here it complains about undefined references. Wait: do we really need xsd?







wget http://www.codesynthesis.com/download/xsd/4.0/xsd-4.0.0+dep.tar.bz2
bzip2 -d xsd-4.0.0+dep.tar.bz2
tar xf xsd-4.0.0+dep.tar
cd xsd-4.0.0+dep
make CPPFLAGS=-I../xerces-c-3.1.4/src LDFLAGS=-L../xerces-c-3.1.4/src/.libs




wget http://www.codesynthesis.com/download/xsd/4.0/linux-gnu/x86_64/xsd-4.0.0-x86_64-linux-gnu.tar.bz2
tar xvf xsd-4.0.0-x86_64-linux-gnu.tar.bz2


## DOXYGEN
cd ~/software/
git clone https://github.com/doxygen/doxygen.git
cd doxygen/
mkdir Build
cd Build/
cmake -G "Unix Makefiles" -DCMAKE_INSTALL_PREFIX=$HOME/software  ..
make
make install

## LUA INCLUDE FILES
cd ~/software/
wget https://www.lua.org/ftp/lua-5.3.4.tar.gz
tar xvf lua-5.3.4.tar.gz
cd lua-5.3.4
make linux


## BOOST
cd $SW
wget https://sourceforge.net/projects/boost/files/boost/1.61.0/boost_1_61_0.tar.gz/download
mv download boost_1_61_0.tar.gz
tar xvf tar xvf boost_1_61_0.tar.gz
cd boost_1_61_0/
./bootstrap.sh
./b2





## BUILD SIMMOBILITY
cd $SMFOLDER
mkdir Debug
cd Debug
#sed -i 's/c++11/c++0x/g' ../CMakeLists.txt
#sed -i 's/gnu++11/c++0x/g' ../CMakeLists.txt
#sed -i 's/-static-libstdc++/ /g' ../CMakeLists.txt
export CC=/home/software/gcc/6.2.0/bin/gcc
export CXX=/home/software/gcc/6.2.0/bin/g++
cmake -DCMAKE_BUILD_TYPE=Debug -DBOOST_ROOT=$SW/boost_1_61_0 -DSOCI_LIBRARIES=$SW/soci-3.2.3/build/lib -DSOCI_INCLUDE_DIRS=$SW/include/soci -DSOCIPOSTGRESQL_LIBRARIES=$SW/lib64 -DSOCIPOSTGRESQL_INCLUDE_DIRS=$SW/include/soci/postgresql -DPostgreSQL_LIBRARIES=$SW/lib/postgresql -DPostgreSQL_INCLUDE_DIRS=$SW/include/postgresql -DGLPK_INCLUDE_DIR=$SW/include -DJSONCPP_INCLUDE_DIR=$SW/include/jsoncpp -DJSONCPP_LIBRARY=$SW/lib64 -DXERCESC_INCLUDE_DIR=$SW/include/xercesc -DXERCESC_LIBRARIES=$SW/lib -DDOXYGEN_EXECUTABLE=$SW/doxygen/Build/bin/doxygen -DLUA_INCLUDE_DIRS=$SW/lua-5.3.4/src -DLUA_LIBRARIES=$SW/lua-5.3.4/src ..

PRRRRROOOOOOOOOOBLEM: -- PostgreSQL was not found. 

make
```

Look at one of my latest stackoverflow post.

Refer to [Troubleshooting](Troubleshooting)


