# Compilation
### __GNUCCPREREQ
If you have the following error when you compile:
```
In file included from /usr/include/sched.h:42:0,
                 from /usr/include/pthread.h:23,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/x86_64-pc-linux-gnu/bits/gthr-default.h:35,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/x86_64-pc-linux-gnu/bits/gthr.h:148,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/ext/atomicity.h:35,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/bits/basic_string.h:39,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/string:52,
                 from /home/itslab/software/include/json/config.h:9,
                 from /home/itslab/software/include/json/forwards.h:10,
                 from /home/itslab/software/include/json/features.h:10,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/x86_64-pc-linux-gnu/bits/os_defines.h:39,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/x86_64-pc-linux-gnu/bits/c++config.h:495,
                 from /home/software/gcc/6.2.0/include/c++/6.2.0/cstddef:49,
                 from /cm/shared/engaging/boost/1.56.0/include/boost/config/select_stdlib_config.hpp:18,
                 from /cm/shared/engaging/boost/1.56.0/include/boost/config.hpp:44,
                 from /cm/shared/engaging/boost/1.56.0/include/boost/core/noncopyable.hpp:12,
                 from /cm/shared/engaging/boost/1.56.0/include/boost/noncopyable.hpp:15,
                 from /home/itslab/software/simmobility-master/dev/Basic/shared/behavioral/PredayLT_Logsum.hpp:7,
                 from /home/itslab/software/simmobility-master/dev/Basic/shared/behavioral/PredayLT_Logsum.cpp:5:
/usr/include/bits/sched.h:132:20: error: missing binary operator before token "("
 # if __GNUC_PREREQ (2, 91)
```

The problem has been detected in this [stackoverflow](https://stackoverflow.com/q/3042795/2110769) post. To solve it, you should make sure that, if the default include directory of your system is, for example, `/usr/include`, your json header files are not directly under the folder `/usr/include/json`. If it is the case, you can, for example, move those files into `/usr/include/jsoncpp/json` and cmake again.

### Base64
If the compiler complains that `Base64` is not defined, refer to [this issue](https://github.com/smart-fm/simmobility/issues/641)

### Deprecation
If during the `make` process you receive an error regarding deprecation of some command, do the following:
```
sudo apt install gcc-5
sudo apt install g++-5
```
In the `~/.bashrc` file, add the following 2 lines. These lines will point to the new default compiler.
```
export CC=/usr/bin/gcc-5
export CXX=/usr/bin/g++-5
```
And then run `cmake` again.

### Missing buckets.hpp
You may have an error like:
```
/home/itslab/software/simmobility-master/dev/Basic/shared/behavioral/WithindayHelper.cpp:13:46: fatal error: boost/unordered/detail/buckets.hpp: No such file or directory
```

It may be due to a version of boost. Try to use boost 1.61 Have a look at [this issue](https://github.com/smart-fm/simmobility/issues/645).

### LUA
If `cmake` error points to `Lua`:
```
wget https://www.lua.org/ftp/lua-5.3.4.tar.gz
tar xvf lua-5.3.4.tar.gz
cd lua-5.3.4
make linux
make test
sudo make local install
cd ..
sudo rm -r lua-5.3.4
```

### proj_api.h/proj4
If the following error appears:
```
/simmobility/dev/Basic/shared/util/Utils.cpp:17:22: fatal error: proj_api.h: No such file or directory
compilation terminated.
CMakeFiles/SimMob_Shared.dir/build.make:2921: recipe for target 'CMakeFiles/SimMob_Shared.dir/shared/util/Utils.cpp.o' failed
make[2]: *** [CMakeFiles/SimMob_Shared.dir/shared/util/Utils.cpp.o] Error 1
```
Download the tar.gz file from `http://proj4.org/download.html`, and do the following:
```
tar xvf proj-4.9.3.tar.gz
cd proj-4.9.3
./configure
make
sudo make install
cd ..
sudo rm -r proj-4.9.3
```

### doxygen
Errors with doxygen can come in different forms. Either by telling you that the package is not found, or by getting stuck in the process looking for it (you will see `Found Threads: TRUE`, but the `cmake` process gets stuck).
To solve the doxygen problem, let us do the following:
```
git clone https://github.com/doxygen/doxygen.git
cd doxygen
mkdir build
cd build
cmake -G "Unix Makefiles" ..
make
sudo make install
cd ..
cd ..
sudo rm -r doxygen
```

# Running Errors
## Mid-Term Preday Logsum
### TAZ not found
When the following error appears:
```
terminate called after throwing an instance of 'soci::soci_error'
  what():  Column 'taz' not found
```
Go to: `demand.taz_2012` (or any other TAZ table), add a column named `taz` and fill it by copying the content form any other TAZ column (such as `zone_id`).

### luabridge
If you get the following error:
```
terminate called after throwing an instance of 'luabridge::LuaException'
what():  attempt to call a nil value
```
You need t update your .lua file.
Go to the `tme.lua` file you are calling. Insert the function in the bottom:
```
function compute_logsum_tme(params,dbparams)
	computeUtilities(params,dbparams) 
	computeAvailabilities(params,dbparams)
	return compute_mnl_logsum(utility, availability)
end
```

### output -inf
When you get an output of `-inf` (negative infinity) for you `work`, `shop`, `other`, `dp_tour`, `dp_stop`, and `dp_binary`, there is a high chance this is happening because of appearance of TAZs without nodes. Simply truncate the `demand.taz_without_node` or `demand.taz_without_node_aditi` table that logsum is calling. In Virtual City, all TAZs have nodes. This table is essentially a list of all the TAZs that don't have any nodes in them.
The condition that checks which TAZs appear in the `demand.taz_without_node` table is in the file:
`shared/database/predaydao/ZoneCostSqlDao.cpp`, on line 105, in the function called `getZoneWithoutNode`.