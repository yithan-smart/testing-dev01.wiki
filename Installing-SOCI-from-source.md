### Installing SOCI
Unfortunately, SOCI will be slightly more complicated. SOCI is no longer bundled with Ubuntu for some reason. Previously, we've been pulling packages from natty and lucid, but both of those options are now infeasible. Moreover, there does not appear to be a viable PPA for SOCI. We recommend building and installing SOCI from source, as you will get all the latest updates and will avoid a nasty bug in older versions of the software. 

Note that you **only** have to follow one of the following sections ("From Source" or "From Updates"), **NOT** both.

#### From Source
First, make sure you've installed **libpq-dev** (this should have already been done in the previous section)  ---you need this to enable PostgreSQL support. Next, make sure that **cmake** is installed (this is covered further down in the New Developer's Guide). Finally, retrieve the source from [the SOCI website](http://sourceforge.net/projects/soci/files/). You can download the latest version [here](http://sourceforge.net/projects/soci/files/latest/download?source=files).

Now, unzip the file you downloaded, open a terminal, and change to that directory:
```bash
cd ~/Downloads
unzip soci-3.2.1.zip
cd soci-3.2.1
```
Now we create a build directory and run cmake:
```bash
mkdir build
cd build
cmake ../
```
You should see the text "Build files have been written to:..." when the build is complete. You should ''also'' look above that line and make sure that you see "SOCI_POSTGRESQL = ON" in the console output. Once that's done, just build the library and install it:
```bash
make
sudo make install
```

#### Equivs
Try to skip this section first. If you see that you have problems, come back and execute these operations. Otherwise, simply ignore them.
At this point, Sim Mobility will build correctly. However, **apt-get** will not know that you installed SOCI, so you may run into problems later when trying to install the GUI. To solve this, we can create a fake package using '''equivs'''. Note that you can skip this step if you intend to build the GUI from source.
```bash
sudo apt-get install equivs
```
Now, tell equivs to make three packages. You can execute this command in any directory; we choose "Downloads".
```bash
cd ~/Downloads
equivs-control libsoci-core-gcc-dev
equivs-control libsoci-core-gcc
equivs-control libsoci-postgresql-gcc
```
You should now have three new files in that directory. Open them one-by-one in **gedit** and change them to look like so:
**libsoci-core-gcc-dev**
```bash
Section: misc
Priority: optional
Standards-Version: 3.9.2

Package: libsoci-core-gcc-dev
Version: 3.2.1
Maintainer: Your Name <yourname@example.com>
Description: Fake package for SOCI
 Fake package for SOCI.
```

**libsoci-core-gcc**
```bash
Section: misc
Priority: optional
Standards-Version: 3.9.2

Package: libsoci-core-gcc
Version: 3.2.1
Maintainer: Your Name <yourname@example.com>
Description: Fake package for SOCI
 Fake package for SOCI.
```

**libsoci-postgresql-gcc**
```bash
Section: misc
Priority: optional
Standards-Version: 3.9.2

Package: libsoci-postgresql-gcc
Version: 3.2.1
Maintainer: Your Name <yourname@example.com>
Description: Fake package for SOCI
 Fake package for SOCI.
```
Now build these packages, making sure that you see "The package has been created." each time.
```bash
equivs-build libsoci-core-gcc-dev
equivs-build libsoci-core-gcc
equivs-build libsoci-postgresql-gcc
```
Finally, install them:
```bash
sudo dpkg -i libsoci*.deb
```
That's it! Just remember that these are fake packages; the real SOCI source is in "/usr/local".