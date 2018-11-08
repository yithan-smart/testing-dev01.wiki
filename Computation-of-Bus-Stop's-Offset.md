Objective: Get the distance/offset of the bus stops from the starting of bus stop's segment (in meters)

<a href="images/busstop_offset.png"><img src="images/busstop_offset.png" height="300" width="300"></a>

The followings are the steps to compute bus stop's offset in QGIS. 
Data required:
* segment shapefile
* bus stop shapefile (had correct data of nearest segment id)


1. Make the segments (which have bus stops) into points wth interval 0.5 meters (lower value, higher accuracy of bus stop's offset). By using QGIS plugin "Locate points along lines", located points along the segments and saved the result as new point shapefile. In result, each point segment stores information of "segment_id" and "distance/offset from the starting of segment". 

<a href="images/locatepointsalongline.png"><img src="images/locatepointsalongline.png" height="194" width="343"></a>

2. By using Distance Matric, find the nearest point_segment from each bus stop. (Input: Bus stop; Target: point_segment)
From this matching, each bus stop able to obtain "distance/offset from the starting of segment" from nearest point_segment. 

<a href="images/bussstoptopointseg.png"><img src="images/busstoptopointseg.png" height="323" width="246"></a>

