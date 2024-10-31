# Intersection Density  

Available with Spatial Analyst license.

## Summary  

Estimates the intersection density of roads within a given search radius for any pixel in the output raster. Intersections are defined as any point where three or more roads meet and density is calculated using kernel density, where closer intersections are weighted higher than further intersections.  

The kernel density operation uses the Planar option for calculations. For accurate results, the analysis should to be performed at a local scale with a projection that accurately maintains the correct distance and area.  

Optionally, divided roads (i.e., roads of the same classification that run parallel for a significant distance) in the input feature class can be merged into single center lines before determining the number and location of intersections.


## Usage  

- This tool is designed to use a vector line dataset that represent roads, but any vector line dataset may be used. Caution should be exercised when interpreting results, particularly when using line datasets that do not represent roads.  

- ***NOTE:** To ensure desired results, the **Road feature** must be in a projected coordinate system with linear units of measure.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*

-  If no specific geoprocessing environment extent is set, ATtILA will temporarily set it to match the **Road feature**. It will be reset when the tool finishes.

- When the optional **Merge divided roads** selection is checked, the tool allows the user to select a **Merge field** and a **Merge distance** to merge road segments that are close to and run parallel to each other into one center line. Merging close, parallel road segments may be desirable if the user wishes to count instances of a road crossing a feature such as a divided highway or boulevard as a single intersection instead of multiple ones. For more information about Merge Divided Roads, search on "How Merge Divided Roads works" in the ArcGIS help documentation.

  - **Merge field** is the field in the **Road feature** attribute table that contains road classification values. Only roads with the same classification value are available to be merged. A road segment with a classification of 0 in the **Merge field** is locked and will not be merged regardless of the presence of any neighboring, parallel segments.

  - If no **Merge field** is supplied, all parallel roads within the specified **Merge distance** will be merged.
  
  - **Merge distance** is the maximum separation distance for two parallel road segments of the same classification to be merged.

  - ***NOTE**: If the input feature class for **Road feature** is the [prefix]_RdsIntDens feature class produced by ATtILA's [Process NAVTEQ for EnviroAtlas Analyses](<v3_Utility-Process-NAVTEQ-for-EnviroAtlas-Analyses>) utility, the road features have already been merged.* 

- The parameters **Output Coordinate System**, **Density raster cell size**, **Density raster search radius**, and **Density raster area units** are used to control the Spatial Analyst Kernel Density function for generating the final **Output raster**. For more information about the Kernel Density operation, search on "How Kernel Density works" in the ArcGIS help documentation.

  - ***NOTE**: The default values for **Density raster cell size** (10) and **Density raster search radius** (750) are the values used in EnviroAtlas's community-level 'Estimated Intersection Density of Walkable Roads' ([Fact Sheet](https://enviroatlas.epa.gov/enviroatlas/DataFactSheets/pdf/Supplemental/Estimatedintersectiondensityofwalkableroads.pdf)).*

- Final output is written to the location specified in the **Output raster** parameter. The **Output raster** may be saved in a file folder or a geodatabase.  

  - ***NOTE**: For most consistent results, It is highly recommended that tool output be saved to a file geodatabase.*

  - When saving in a File Geodatabase, no extension is permitted for the **Output raster** name.

  - When saving in a file folder, the following extensions are allowed for the **Output raster** name:
  
    - .img for ERDAS IMAGINE

    - .tif for TIFF
  
    - No extension for Esri Grid

- In **Additional Options**, the user may elect to 'Retain Intermediate Layers Generated During Metric Processing', and/or 'Record Process Steps Taken During Metric Calculation'.

  - Retain Intermediate Layers Generated During Metric Calculation
  
    - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the general order they are generated:
	
	  - **id\_\[Road\_feature\]\_Prj\_#** - A copy of the **Road feature** projected into the **Output Coordinate System**. This feature class is only produced if the coordinate system for the **Road feature** is different than the **Output Coordinate System**.

      - **id\_\[Road\_feature\]\_SglPrt\_#** - A copy of the **Road feature** or **id\_\[Road\_feature\]\_Prj\_#** feature class with any multipart features separated into singlepart features. This feature class is only produced when the optional **Merge divided roads** selection is checked.

      - **id\_\[Road\_feature\]\_Merged\_#** - A copy of **id\_\[Road\_feature\]\_SglPrt\_#** where matched pairs of divided road lanes within the **Merge distance** are combined into single-line road features. If a **Merge field** was supplied, only parallel, proximate roads of equal classification were merged. Road features with a value of 0 (zero) in the **Merge field** are locked, and were not merged. If the **Merge field** parameter was left blank, all parallel roads within the specified distance were merged. This feature class is only produced when the optional **Merge divided roads** selection is checked.

      - **id\_\[Road\_feature\]\_UnSplit\_#** - A feature class where input line features with coincident endpoints are aggregated into a single unsplit line. Depending on the tool options selected, the input line source is one of the following: **Road feature**, **id\_\[Road\_feature\]\_Prj\_#**, or **id\_\[Road\_feature\]\_Merged\_#**.

      - **id\_\[Road\_feature\]\_Intersections\_#** - A point feature class showing locations of all road intersections. This feature class is produced by performing an Intersect operation on  **id\_\[Road\_feature\]\_UnSplit\_#** with itself, and then deleting all identical points based on the "Shape" field.
	
	  - ***NOTE**: To ensure unique filenames, intermediate filenames are typically generated using the CreateScratchName ArcPy function. This function provides a unique name for the intermediate product by appending a number to a filename prefix. The number starts at 0 and is incremented until a unique filename for the output workspace is found. The generated number is represented in this manual by the hashtag (#) symbol.*
	  
	  - ***NOTE**: The appended number may not be the same for all intermediate products saved during a tool run. Running a tool with different input options can result in different intermediate products being produced. If a tool is run more than once using the same output workspace, different number suffixes may be generated depending on the files already present in the output workspace.*
  
    - Intermediate products are saved to one of the following locations:
    
	  - When the **Output raster** is saved in a File Geodatabase, intermediate products are placed in the same file geodatabase.
    
	  - When the **Output raster** is saved in a file folder, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output raster**. Intermediate products are placed in the attilaScratchWorkspace file geodatabase.
	  
	  - ***NOTE**: ATtILA will report the location of the saved intermediate products in the Tool Details' Messages section.*

  - Record Process Steps Taken During Metric Calculation
  
    - Choosing **LOGFILE** will generate a text file containing information on system setup, tool inputs, parameter selections, script operations, and any encountered error or warning messages.
	
	- Log files will be named, **[Output table]\_[date\_time].txt**, with the date represented as YYYYMMDD and time as hh\_mm\_ss.

    - Where the log file is saved is dependent on the Current Workspace environment setting:
	
	  - When the Current Workspace is a geodatabase, the log file will be located in the folder that contains that workspace.
	  
	  - When the Current Workspace is a folder, the log file will be located in that folder.
	  
	  - ***NOTE**: In ArcGIS Pro, the default value for the Current Workspace environments is the project default geodatabase.*
	
	  - ***NOTE**: ATtILA will report the name and location of the log file in the Tool Details' Messages section.*	


## Syntax  

ID (Road\_feature, \{Merge\_divided\_roads\}, \{Merge\_field\}, Merge\_distance, Output\_Coordinate\_System, Density\_raster\_cell\_size, Density\_raster\_search\_radius, Density\_raster\_area\_units, Output\_raster, \{Select\_options\})

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Road\_feature | The vector line dataset representing roads or other linear features to be measured. | Feature Layer |  
| Merge\_divided\_roads (Optional) | Specifies whether to merge matched pairs of divided roads into single-line road features before calculating intersection points. Matched pairs of roads are merged if they are the same road class, trend generally parallel to one another, and are within the merge distance apart.<br><br>  <ul> <li>false - Divided roads will not be merged. This is the default.<br>  </li> <li>true - Divided roads will be merged before intersections are located.</li> </ul> | Boolean |  
| Merge\_field (Optional) | The field that contains road classification information. Only parallel, proximate roads of equal classification will be merged. A value of 0 (zero) locks a feature to prevent it from participating in merging.<br><br> This parameter may be left blank. If blank, all parallel roads within the specified distance will be merged. |  |  
| Merge\_distance | The minimum distance apart, in the specified units, for equal-class, relatively parallel road features to be merged. This distance must be greater than zero. | Linear Unit |  
| Output\_Coordinate\_System | The coordinate system used for the output data.<br><br> Its linear units are used to define the distance units in Merge distance, Density raster cell size, and Density raster search radius parameters. | Coordinate System |  
| Density\_raster\_cell\_size | The cell size of the output raster that will be created.<br><br> Units use the linear unit of the Output Coordinate System. | Double |  
| Density\_raster\_search\_radius | The search radius within which to calculate density. Units are based on the linear unit of the projection of the output spatial reference.<br><br> For example, if the units are meters—to include all features within a one-mile neighborhood—set the search radius equal to 1609.344 (1 mile = 1609.344 meters).<br><br> The default search radius is computed specifically for the input dataset using a spatial variant of Silverman's Rule of Thumb (Silverman, 1986) that is robust enough for spatial outliers (points that are far away from the rest of the points). See the usage tips for a description of the algorithm. | Double |  
| Density\_raster\_area\_units | The area units of the output density values. | String |  
| Output\_raster | The output intersection density raster.<br><br> It is always a floating point raster. | Raster Dataset |  
| Select\_options (Optional) | Tool options available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |    


## Code Samples  

Intersection Density example 1 (Python window)

This example returns a raster with an estimate of the number of road intersections per square kilometer for every cell in the output raster. The option to merge roads of the same class in close proximity to each other was not selected. The options to retain the intermediate calculation products, and to record the process steps in a log file have also been selected.

***NOTE**: By running scripts which launch an ATtILA tool via 'metric.run' within ArcGIS Pro's Python Window, all geoprocessing functions run by that tool can be viewed in the History Pane.*

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v{#}.tbx")

Road_feature = "D:\\pyexamples\\data.gdb\\Roads"
Merge_divided_roads = ""
Merge_field = ""
Merge_distance = ""
Output_Coordinate_System = "PROJCS['Albers_Conical_Equal_Area',GEOGCS['GCS_North_American_1983',DATUM['D_North_American_1983',SPHEROID['GRS_1980',6378137.0,298.257222101]],PRIMEM['Greenwich',0.0],UNIT['Degree',0.0174532925199433]],PROJECTION['Albers'],PARAMETER['false_easting',0.0],PARAMETER['false_northing',0.0],PARAMETER['central_meridian',-96.0],PARAMETER['standard_parallel_1',29.5],PARAMETER['standard_parallel_2',45.5],PARAMETER['latitude_of_origin',23.0],UNIT['Meter',1.0]]"
Density_raster_cell_size = "10"
Density_raster_search_radius = "750"
Density_raster_area_units = "SQUARE KILOMETERS"
Output_raster = "D:\\pyexamples\\results.gdb\\Road_Intersection_Hotspots"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'LOGFILE  -  Record Process Steps Taken During Metric Calculation'" 

arcpy.ATtILA.ID(
                Road_feature,
                Merge_divided_roads,
                Merge_field,
                Merge_distance,
                Output_Coordinate_System,
                Density_raster_cell_size,
                Density_raster_search_radius,
                Density_raster_area_units,
                Output_raster,
                Select_options
                ) 

```

Intersection Density example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Created log file: workspace path\Output table_YYYYMMDD_hh-mm-ss.txt
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: D:\pyexamples\results.gdb
[YYYY-MM-DD hh:mm:ss] Using Roads's extent for geoprocessing steps.
[YYYY-MM-DD hh:mm:ss] Unsplitting Roads. Intermediate: id_Roads_UnSplit_0
[YYYY-MM-DD hh:mm:ss] Finding intersections. Intermediate: id_Roads_Intersections_0.
[YYYY-MM-DD hh:mm:ss] Deleting identical intersections...
[YYYY-MM-DD hh:mm:ss] Performing kernel density: Result saved as Road_Intersection_Hotspots.
Adding Road_Intersection_Hotspots to Map view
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
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Facility Land Cover Views][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Land Cover Coefficient Calculator][Next]
***

[Page Top]: #intersection-density
[Previous]: <v3_Tool-Facility-Land-Cover-Views>
[Next]: <v3_Tool-Land-Cover-Coefficient-Calculator>
