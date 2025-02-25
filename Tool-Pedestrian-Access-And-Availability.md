# Pedestrian Access and Availability

Available with Spatial Analyst license.

## Summary

Estimates the availability of parkland per person based on accessibility of parkland. Accessibility is determined using walkable routes along a cost surface raster and a user-specified maximum travel distance. The output is a raster. 

Optionally, park polygons which abut or overlap each other can be dissolved into a single unit if no physical barrier to movement is known to exist before determining accessibility and availability.

## Usage

Under development


## Syntax

PAAA (Park\_feature, {Dissolve\_parks}, Cost\_surface\_raster, Population\_raster\_or\_polygon\_feature, {Population\_field}, Maximum\_travel\_distance, Expand\_area\_served, Output\_raster, {Processing\_cell\_size}, {Snap\_raster}, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Park\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Dissolve\_parks (Optional) | Specifies whether park features that overlap or share a boundary should be dissolved into a single feature before calculating accessibility and availability.<br><br> <ul> <li>false - Park features that overlap or share a boundary will not be dissolved. This is the default.</li> <li>true - Park features that overlap or share a boundary will be dissolved into a single feature before calculating accessibility and availability.</li> </ul> | Boolean |
| Cost\_surface\_raster | A raster with weighted values that represent the relative walkability of each pixel. Users can provide their own cost surface raster or build one with the ATtILA Create Walkability Cost Raster Utility.<br><br> The input must be an integer raster layer. |   | Raster Layer |  
| Population\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that contains population data. | Feature Layer or Raster Layer |  
| Population\_field (Optional) | The field in the Population raster or polygon feature layer that contains population data.<br><br> The behavior of this parameter is dependent on the input for the Population or polygon feature:<br><br>  <ul> <li>The field selection dropdown is available when the input is a polygon feature.</li> <li>The field selection will default to 'Value' when the input is an integer grid.</li> <li>The field selection will be empty when the input is a non-integer grid.</li> </ul> | Field |  
| Maximum\_travel\_distance | The maximum accumulated distance along the cost surface raster that is within the user defined walking distance of the park feature.<br><br> The input must be an integer value. | Long |  
| Expand\_area\_served | The number of pixels the resulting service area will be expanded to produce the final park service area. This is useful to fill in gaps in service areas and to account for possible underestimation of length when measured from a lower resolution raster.<br><br> The service area will be expanded in all directions by this value regardless of the corresponding cost surface raster values or maximum travel distance values.<br><br> This value must be an integer greater than or equal to zero. | Long |  
| Output_raster | The output accessibility and availability raster.<br><br> It is always a floating point raster. | Raster Dataset |  
| Processing\_cell\_size (Optional) | The Processing cell size for the Output raster.<br><br> The default Processing cell size is the cell size of the input Cost surface raster. Optionally, the user may select a different cell size. | Analysis cell size |  
| Snap\_raster (Optional) | The raster that the cell alignment of the Output raster will be aligned to.<br><br> The default Snap raster is the Cost surface raster. | Raster Layer |  
| Select\_options | Tool options available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  


## Code Samples  

Pedestrian Access and Availability example 1 (Python window)

This example returns a raster. The options to retain the intermediate calculation products, and to record the process steps into a log file have also been selected.

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox("Installation Path\ATtILA v{#}.tbx")

Park_feature = "D:\\pyexamples\\data.gdb\\Parks"
Dissolve_parks = "false"
Cost_surface_raster = "D:\\pyexamples\\data.gdb\\Walkable_Cost_Surface"
Population_raster_or_polygon_feature = "D:\\pyexamples\\data.gdb\\DASY_Population"
Population_field = ""
Maximum_travel_distance = "800"
Expand_area_served = "8"
Output_raster = "D:\\pyexamples\\results.gdb\\ParksEval_PAAA"
Processing_cell_size = "10"
Snap_raster = "D:\\pyexamples\\data.gdb\\Walkable_Cost_Surface"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'LOGFILE  -  Record Process Steps Taken During Metric Calculation'" 

arcpy.ATtILA.PAAA(
                  Park_feature,
                  Dissolve_parks,
                  Cost_surface_raster,
                  Population_raster_or_polygon_feature,
                  Population_field,
                  Maximum_travel_distance,
                  Expand_area_served,
                  Output_raster,
                  Processing_cell_size,
                  Snap_raster,
                  Select_options
                  ) 

```

Pedestrian Access and Availability example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Created log file: workspace path\\filename
[YYYY-MM-DD hh:mm:ss] Setting up environment variables
Intermediates are stored in this directory: D:\pyexamples\results.gdb
[YYYY-MM-DD hh:mm:ss] Using Walkable_Cost_Surface's extent for geoprocessing steps.
[YYYY-MM-DD hh:mm:ss] Using Walkable_Cost_Surface's spatial reference for geoprocessing steps: Albers_Conical_Equal_Area
[YYYY-MM-DD hh:mm:ss] Creating temporary copy of Parks. Intermediate: paaa_Parks_0
[YYYY-MM-DD hh:mm:ss] Collecting id values from OBJECTID_1 for each park.
[YYYY-MM-DD hh:mm:ss] Calculating park area in square meters
[YYYY-MM-DD hh:mm:ss] Calculating access and availability for 20 areas.
[YYYY-MM-DD hh:mm:ss] The following steps will be performed for each park:
---
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 1) Select park by its ID value and create a feature layer.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 2) Create a buffer around the park extending 5% beyond the maximum travel distance.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 3) Create Cost Distance raster to the Maximum travel distance with the buffer extent as the processing extent.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 4) Designate the accessibility area by setting all cells to 1 for any cell in the Cost Distance raster >= 0.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 5) Expand the accessibility area if indicated by the Expand area served parameter.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 6) Determine Population within accessibility area.
[YYYY-MM-DD hh:mm:ss] [PER UNIT]   6a) If Population parameter input is a raster:
[YYYY-MM-DD hh:mm:ss] [PER UNIT]     a1) Set the geoprocessing snap raster and processing cell size environments to the population raster.
[YYYY-MM-DD hh:mm:ss] [PER UNIT]     a2) Use Zonal Statistics As Table with the SUM option to calculate the accessibility area population.
[YYYY-MM-DD hh:mm:ss] [PER UNIT]   6b) If Population parameter input is a polygon feature:
[YYYY-MM-DD hh:mm:ss] [PER UNIT]     b1) Convert the accessibility area raster to a polygon.
[YYYY-MM-DD hh:mm:ss] [PER UNIT]     b2) Use Tabulate Intersection with this polygon and the Population polygons to calculate the accessibility area population.
[YYYY-MM-DD hh:mm:ss] [PER UNIT] 7) Determine Availability (Cost distance value to park area divided by surrounding population)
---
[YYYY-MM-DD hh:mm:ss] Starting calculations per park...
2 out of 20 loops, 10.0% complete, 0:00:32 elapsed, est. 0:04:48 remaining, average time per loop: 0:00:16
4 out of 20 loops, 20.0% complete, 0:01:22 elapsed, est. 0:05:28 remaining, average time per loop: 0:00:20
6 out of 20 loops, 30.0% complete, 0:02:12 elapsed, est. 0:05:08 remaining, average time per loop: 0:00:22
8 out of 20 loops, 40.0% complete, 0:03:03 elapsed, est. 0:04:34 remaining, average time per loop: 0:00:22
10 out of 20 loops, 50.0% complete, 0:03:52 elapsed, est. 0:03:52 remaining, average time per loop: 0:00:23
12 out of 20 loops, 60.0% complete, 0:04:48 elapsed, est. 0:03:12 remaining, average time per loop: 0:00:24
14 out of 20 loops, 70.0% complete, 0:05:39 elapsed, est. 0:02:25 remaining, average time per loop: 0:00:24
16 out of 20 loops, 80.0% complete, 0:06:32 elapsed, est. 0:01:38 remaining, average time per loop: 0:00:24
18 out of 20 loops, 90.0% complete, 0:07:23 elapsed, est. 0:00:49 remaining, average time per loop: 0:00:24
20 out of 20 loops, 100.0% complete, 0:08:15 elapsed, est. 0:00:00 remaining, average time per loop: 0:00:24
[YYYY-MM-DD hh:mm:ss] Finished calculations for last park.
[YYYY-MM-DD hh:mm:ss] Merging 20 calculated park/population rasters. Output: ParksEval_PAAA.
[YYYY-MM-DD hh:mm:ss] Deleting 20 individual park rasters.
[YYYY-MM-DD hh:mm:ss] Individual park rasters deletion complete
Log file closed
Succeeded at Day, Month DD, YYYY hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Land Cover Coefficient Calculator][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Population Density Metrics][Next]
***

[Page Top]: #Pedestrian-Access-and-Availability
[Previous]: <Tool-Land-Cover-Coefficient-Calculator>
[Next]: <Tool-Population-Density-Metrics>


