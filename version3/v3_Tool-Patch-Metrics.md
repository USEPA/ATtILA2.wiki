# Patch Metrics

Available with Spatial Analyst license.

## Summary

Calculates the number of patches (NUM), largest patch size (LRG), average patch size (AVG), median patch size (MDN), the number of patches per square kilometer (DENS), and proportion of largest patch area to total patch area (PLGP) within each reporting unit for selected land cover classes and creates an output table. Minimum patch size and maximum patch separation are provided by the user. 

Optionally, Mean Distance to Closest Patch (MDCP) within each reporting unit for selected land cover classes may also be calculated.


## Usage

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit calculations to only selected reporting unit polygons is not supported in this release.  

- ***NOTE**: This tool is resource-intensive in terms of both processing time and disk space. Processing time varies depending on the extent and resolution of the input **Land cover grid**, the number of reporting units, and the number of classes selected for processing. To minimize processing time, consider creating a new **Reporting unit feature** layer that does not include unwanted reporting units. Also select only the land cover classes in the **Report metrics for these classes** parameter that are important for analysis. This tool creates multiple interim rasters and other data layers during processing which may consume considerable disk space in the Scratch Workspace. If the Scratch Workspace resides on a disk with limited disk space, the tool may fail during processing. To prevent this, consider changing the Scratch Workspace in Environments \> Workspace \> Scratch Workspace to a location with sufficient available disk space, or free up disk space on the disk in which the current Scratch Workspace resides to accommodate the interim datasets.*  

- ***NOTE**: For the most accurate results and shortest processing times, it is highly recommended that all input layers be in the same spatial reference.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*

- The **Reporting unit feature** is a zone dataset.  

  - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.  
  
  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.  
  
- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.  
  
  - To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.  
  
  - If the extent of the **Reporting unit feature** is smaller than that of the **Land cover grid**, the user may wish to check the **Reduce land cover grid to smallest recommended size** option. This creates a temporary land cover raster with the processing extent equal to that of the **Reporting unit feature** to avoid unnecessary processing.  
  
- If the **Reporting unit feature** has overlapping features, the zonal analysis will be performed for each individual feature.

- If a feature in the **Reporting unit feature** zone data does not overlap any cell centers in the secondary class rasters (e.g.,**Land cover grid**), those zones will not get converted to the internal zone raster. As a result, those zones will not be represented in the **Output table**. 

- The **Land cover classification scheme** must correspond to the **Land cover grid**.  

  - Schemes for common land cover datasets are included with ATtILA. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA may be found in [Supplied Land Cover Classification Schemas](<v3_Supplied-Land-Cover-Classification-Schemas>).

  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file**. Refer to [Land Cover Classification](<v3_Land-Cover-Classification>) for more information on how ATtILA may be customized for user-specific needs.  
  
  - ***NOTE**: When a classification scheme with [excluded](<LCC-XML-Document-Values-Element#excluded-Attribute-optional>) land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. See [Values Element](<v3_LCC-XML-Document-Values-Element>) in [ATtILA's LCC XML Document](<v3_LCC-XML-Document>) and [Values Window](<v3_Editor-Values-Window>) in the [Land Cover Classification Editor](<v3_Editor>) for more information on excluded values.*  
  
- **Minimum patch size** sets the lower threshold of connected grid cells necessary to be considered a distinct patch. An eight-cell neighborhood is used to determine connectivity.  

- The **Maximum separation** is the maximum distance in raster cells for disjunct patches to be considered continuous. The default is zero, requiring all cells in a patch to be continuous.  

  - ***NOTE**: Due to the nature of the algorithm, the number entered is half the amount used in processing. For example, entering a 1 will result in patches 2 cells apart to be considered continuous.*  
  
- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.  

  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*  
  
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.  
  
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.  

- Field names in the **Output table** follow this naming scheme:   
  
    - **\[class Id\]\_PLGP** - proportion of largest patch area to total patch area for the selected class within the reporting unit (e.g. "for\_PLGP" is the name of the field for the proportion of largest forest patch area to all forest area within the reporting unit for the NLCD "Forest" class).  
	
    - **\[class Id\]\_NUM** - The number of distinct patches for the selected class within the reporting unit (e.g. "nat\_NUM" is the name of the field for the patch number metric for the NLCD "All natural land use" class).  
	
    - **\[class Id\]\_LRG** - The size in squared map units of the largest class patch within the reporting unit (e.g. "agr\_LRG" is the name of the field for the largest patch metric for the NLCD "All agriculture" class).  
	
    - **\[class Id\]\_AVG** - The average size in squared map units of all of the selected class patches within the reporting unit (e.g. "shb\_AVG" is the name of the field for the average patch metric for the NLCD "Shrubland" class).  
	
	- **\[class Id\]\_MDN** - The median size in squared map units of all of the selected class patches within the reporting unit (e.g. "for\_MDN" is the name of the field for the median patch metric for the NLCD "Forest" class).
	
    - **\[class Id\]\_DENS** - The density of the selected class patches within the reporting unit given as the number of patches per square kilometer (e.g. "wtl\_DENS" is the name of the field for the patch density metric for the NLCD "All wetland" class).   
	
    - ***NOTE**: Output field names can be altered by editing the **Land cover classification file** with the [Land Cover Classification Editor](<v3_Editor>) (Refer to [Classes Element](<v3_LCC-XML-Document-Classes-Element>) in [ATtILA's LCC XML Document](<v3_LCC-XML-Document>) for general information, or the individual **Land cover classification file** for details).*

    - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes**.* 
	
	- ***NOTE**: Only the **\[class Id\]\_PLGP** field name is presented in the **Report metrics for these classes**.* 
	
  - When the **MDCP** option is selected:  
  
    - **\[class Id\]\_MDCP** - measures the shortest edge-to-edge distance between distinct patches and calculates the mean value in the reporting unit.  
	
    - ***NOTE**: The **\[class Id\]\_MDCP** field will populated with a value of -9999 when no patches of \[class Id\] are located in the reporting unit.*  
  
- In **Additional Options**, the user may elect to 'Add Quality Assurance Fields', 'Retain Intermediate Layers Generated During Metric Processing', and/or 'Record Process Steps Taken During Metric Calculation'.  

  - Add Quality Assurance Fields
  
    - Choosing **QAFIELDS** adds a number of fields to the **Output table** to facilitate quality assurance checking. 
	  
	  - **PM\_OVER** - The percent overlap between the **Reporting unit feature** layer and the **Land cover grid** for each reporting unit.  

      - **PM\_TOTA** - The total raster zonal area for each reporting unit (zone) after the **Reporting unit feature** layer has been rasterized.  

      - **PM\_EFFA** - The effective raster area of each reporting unit (zone) after excluded classes have been removed.  

      - **PM\_EXCA** - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the **Land cover classification scheme**.  
	
  - Retain Intermediate Layers Generated During Metric Calculation
  
    - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the general order they are generated: 
	
	  - **pm\_\[class Id\]\_PatchRast\#** (raster) - Rasters created for each class selected in the **Report metrics for these classes** parameter of the tool with values corresponding to the following scheme: \-9999 = Excluded, 0 = Other, and 1 thru n = a numbered patch.

        - The processes involved in creating this raster are as follows:
 
          1. Reclass the input land cover grid so that cells representing the selected class = 3, cells with values marked as excluded = -9999, and all other land cover cells = 0.
          1. If a **Maximum separation** value is NOT provided: Assign unique values to each distinct clump of class cells by use of the regiongroup command using the eight neighbor rule to determine connectivity.
          1. If a **Maximum separation** value is provided: Create a single value class raster by setting to NULL cells in the reclassed raster with values less than 3. Use a euclidean distance operation on the class patch/NULL raster to buffer the classes out by the supplied maximum separation distance. Assign unique values to each distinct clump of class cells by use of the regiongroup command using the eight neighbor rule to determine connectivity. Trim the buffered regiongroup patches to the original boundaries of the patch clumps by use of the con statement and the reclass grid (if it's a patch in the reclass grid (i.e., its value = 3) assign it the regiongroup number, else leave the other values (-9999, 0) alone.
          1. If a **Minimum patch size** value is provided: Eliminate all patches below the **Minimum patch size** (i.e., any regiongroup patch with COUNT field entry less than the **Minimum patch size**, set its VALUE field entry to 0).
          1. Add the excluded class areas back to the raster if any are indicated.

      - **pm\_\[class Id\]\_PatchPoly\#** (vector) - A polygon feature class of all patches of \[class Id\] derived from the **pm\_\[class Id\]\_PatchRast\#** using the Raster to Polygon conversion operation. The Simplify polygons option was unchecked to force the polygon edges to conform to the cell boundaries of the input raster. The gridcode field contains the unique identifier for each distinct patch.

      - **pm\_\[class Id\]\_PatchPoly\_Diss\#** (vector) - A polygon feature class of all patches of \[class Id\] after performing a Dissolve on the **pm\_\[class Id\]\_PatchPoly\#** feature class using gridcode as the dissolve field. Gridcode is the unique identifier for each distinct patch.

        - ***NOTE**: Due to the complex pattern of some patches, the dissolve function may not create a single multipart polygon for each distinct patch. A quick check to see if duplicate values are found in the gridcode field by using either the Frequency tool or by the field Summarize... option.*  
  
      - **pm\_\[class Id\]\_PatchCentroids\#** (vector) - A point feature class depicting the cell centroids of cells delimiting patches in the **pm\_\[class Id\]\_PatchRast\#** raster with the unique patch identifier found in the grid\_code field.
	  
	  - ***NOTE**: To ensure unique filenames, intermediate filenames are typically generated using the CreateScratchName ArcPy function. This function provides a unique name for the intermediate product by appending a number to a filename prefix. The number starts at 0 and is incremented until a unique filename for the output workspace is found. The generated number is represented in this manual by the hashtag (#) symbol.*
	  
	  - ***NOTE**: The appended number may not be the same for all intermediate products saved during a tool run. Running a tool with different input options can result in different intermediate products being produced. If a tool is run more than once using the same output workspace, different number suffixes may be generated depending on the files already present in the output workspace.*

    - Intermediate products are saved to one of the following locations:
    
	  - When the **Output table** is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.
    
	  - When the **Output table** is saved as a dBASE Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.
	  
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

PM (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Minimum\_Patch\_Size, Maximum\_Separation, Output\_table, {MDCP}, {Processing\_cell\_size}, {Snap\_raster}, Select\_options, {Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which core and edge area metrics will be derived within each Reporting unit feature.<br><br> The class input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Minimum\_patch\_size | The minimum patch size, measured in number of grid cells, necessary to be considered a distinct patch.<br><br> Connectivity is defined within the immediate eight-cell neighborhood. Cells of the same class to the right, left, above, below, or diagonal to each other are considered as part of the same patch.<br><br> The input must be an integer value. | Long |
| Maximum\_separation | The maximum distance separating non-adjoining cells before those cells are considered a disctict patch. The value entered is in number of cells. The processing cell size determines the actual linear distance.<br><br> Non-adjoining cells are buffered by the maximum distance. If the buffers touch, the non-adjoining cells are considered to be one patch.<br><br> The input must be an integer value. | Long |
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |
| MDCP (Optional) | Specifies whether the mean distance to closest patch (MDCP) metric will be included in the output table.<br><br> <ul> <li>false - MDCP metric will not be included. This is the default</li> <li>true - MDCP metric will be included.</li> </ul> | Boolean |
| Processing\_cell\_size (Optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis cell size |
| Snap\_raster (Optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options | Tool options available to provide additional information:<br><br> <ul> <li>Add Quality Assurance Fields - Adds area fields to the Output table to facilitate quality assurance checking.</li> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  
| Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size (Optional) | Specifies whether the Land cover grid extent will be clipped to that of the Reporting unit feature layer during processing.<br><br> <ul> <li>false - The Land cover grid will not be clipped. This is the default.</li> <li>true - The Land cover grid will be clipped. This option may save processing time if the Land cover grid extent is larger than the extent of the Reporting unit feature layer.</li> </ul> | Boolean |  


## Code Samples  

Patch Metrics example 1 (Python window)

This example creates a table with the number of patches (NUM), largest patch size (LRG), average patch size (AVG), the number of patches per square kilometer (DENS), and proportion of largest patch area to total patch area (PLGP) within each reporting unit for the forest land cover class as defined in the 'NLCD LAND' land cover classification file. Patches needed to be clumps of four or more connected cells, but adjacent patches would be considered connected if they were within the maximum patch separation distance. The options to retain the intermediate calculation products, to record the process steps in a log file, and to generate the quality assurance fields have also been selected.

***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below. When using this technique, all variables are passed in as strings.*

***NOTE**: By running this script with local data in ArcGIS Pro's Python Window, all geoprocessing operations performed by this tool can be viewed in the History Pane.*

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v{#}.tbx")
from ATtILA2 import metric

toolPath = "D:\\Destination Folder\\ToolboxSource\\ATtILA2\\scripts\\PatchMetrics_ArcGIS.py"
Reporting_unit_feature = "D:\\pyexamples\\data.gdb\\Watersheds"
Reporting_unit_ID_field = "HUC_12"
Land_cover_grid = "D:\\pyexamples\\data.gdb\\NLCD_2016"
Land_cover_classification_scheme = "NLCD LAND"
Land_cover_classification_file = "D:\\Destination Folder\\ToolboxSource\\LandCoverClassifications\\NLCD LAND.xml"
Report_metrics_for_these_classes = "for  -  [for_PLGP]  Forest"
Minimum_patch_size = "4"
Maximum_separation = "2"
Output_table = "D:\\pyexamples\\results.gdb\\Watersheds_PM"
MDCP = "true"
Processing_cell_size = "30"
Snap_raster = "D:\\pyexamples\\data.gdb\\NLCD_2016"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'LOGFILE  -  Record Process Steps Taken During Metric Calculation';'QAFIELDS  -  Add Quality Assurance Fields'"
Reduce_land_cover_grid_to_smallest_recommended_size = "" 

metric.runPatchMetrics(
                       toolPath,
                       Reporting_unit_feature,
                       Reporting_unit_ID_field,
                       Land_cover_grid,
                       Land_cover_classification_scheme,
                       Land_cover_classification_file,
                       Report_metrics_for_these_classes,
                       Minimum_patch_size,
                       Maximum_separation,
                       Output_table,
                       MDCP,
                       Processing_cell_size,
                       Snap_raster,
                       Select_options,
                       Reduce_land_cover_grid_to_smallest_recommended_size
                       )

```

Patch Metrics example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Created log file: workspace path\Output table_YYYYMMDD_hh-mm-ss.txt
Started: YYYY-MM-DD hh:mm:ss Setting up initial environment variables
Intermediates are stored in this directory: D:\pyexamples\results.gdb
[YYYY-MM-DD hh:mm:ss] Constructing the ATtILA metric output table: Watersheds_PM
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: D:\pyexamples\results.gdb
[YYYY-MM-DD hh:mm:ss] Creating Patch Grid for Class:for
[YYYY-MM-DD hh:mm:ss] Reclassing land cover to Class:for = 3, Other = 0, and Excluded = -9999...
[YYYY-MM-DD hh:mm:ss] Connecting clusters of Class:for within maximum separation distance...
[YYYY-MM-DD hh:mm:ss] Assigning unique numbers to each unconnected cluster of Class:for...
[YYYY-MM-DD hh:mm:ss] Eliminating clusters below minimum patch size...
[YYYY-MM-DD hh:mm:ss] Patch Grid Completed for Class:for
[YYYY-MM-DD hh:mm:ss] Calculating Patch Numbers by Reporting Unit for Class:for
1 out of 4 loops, 25.0% complete, 0:00:05 elapsed, est. 0:00:15 remaining, average time per loop: 0:00:05
2 out of 4 loops, 50.0% complete, 0:00:10 elapsed, est. 0:00:10 remaining, average time per loop: 0:00:05
3 out of 4 loops, 75.0% complete, 0:00:15 elapsed, est. 0:00:05 remaining, average time per loop: 0:00:05
4 out of 4 loops, 100.0% complete, 0:00:20 elapsed, est. 0:00:00 remaining, average time per loop: 0:00:05
[YYYY-MM-DD hh:mm:ss] Patch analysis has been run for Class:for
[YYYY-MM-DD hh:mm:ss] Calculating MDCP for Class:for
[YYYY-MM-DD hh:mm:ss] Converting raster patches to polygons...
[YYYY-MM-DD hh:mm:ss] Dissolving patch polygons by value field...
[YYYY-MM-DD hh:mm:ss] Converting raster patch cells to centroid points...
[YYYY-MM-DD hh:mm:ss] Analyzing MDCP by reporting unit...
1 out of 4 loops, 25.0% complete, 0:00:05 elapsed, est. 0:00:15 remaining, average time per loop: 0:00:05
2 out of 4 loops, 50.0% complete, 0:00:10 elapsed, est. 0:00:10 remaining, average time per loop: 0:00:05
3 out of 4 loops, 75.0% complete, 0:00:16 elapsed, est. 0:00:05 remaining, average time per loop: 0:00:05
4 out of 4 loops, 100.0% complete, 0:00:21 elapsed, est. 0:00:00 remaining, average time per loop: 0:00:05
[YYYY-MM-DD hh:mm:ss] MDCP analysis has been run for Class:for
Summarizing the ATtILA metric output table to log file
Summary complete
Log file closed
Succeeded at Day, Month DD, YYYY hh:mm:ss AM/PM (Elapsed Time: ##.## units)

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
Time: YYYY-MM-DD hh:mm:ss Creating output table
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: D:\pyexamples\results.gdb
Time: YYYY-MM-DD hh:mm:ss Creating Patch Grid for Class:for
Time: YYYY-MM-DD hh:mm:ss Reclassing land cover to Class:for = 3, Other = 0, and Excluded = -9999...
Time: YYYY-MM-DD hh:mm:ss Connecting clusters of Class:for within maximum separation distance...
Time: YYYY-MM-DD hh:mm:ss Assigning unique numbers to each unconnected cluster of Class:for...
Time: YYYY-MM-DD hh:mm:ss Eliminating clusters below minimum patch size...
Time: YYYY-MM-DD hh:mm:ss Patch Grid Completed for Class:for
Time: YYYY-MM-DD hh:mm:ss Calculating Patch Numbers by Reporting Unit for Class:for
1 out of 4 loops, 25.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
2 out of 4 loops, 50.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
3 out of 4 loops, 75.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
4 out of 4 loops, 100.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
Time: YYYY-MM-DD hh:mm:ss Patch analysis has been run for Class:for
Time: YYYY-MM-DD hh:mm:ss Calculating MDCP for Class:for
Time: YYYY-MM-DD hh:mm:ss Converting raster patches to polygons...
Time: YYYY-MM-DD hh:mm:ss Dissolving patch polygons by value field...
Time: YYYY-MM-DD hh:mm:ss Converting raster patch cells to centroid points...
Time: YYYY-MM-DD hh:mm:ss Analyzing MDCP by reporting unit...
1 out of 4 loops, 25.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
2 out of 4 loops, 50.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
3 out of 4 loops, 75.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
4 out of 4 loops, 100.0% complete, hh:mm:ss elapsed, est. hh:mm:ss remaining, average time per loop: hh:mm:ss
Time: YYYY-MM-DD hh:mm:ss MDCP analysis has been run for Class:for
Succeeded at Day, Month DD, YYYY hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Neighborhood Proportions][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") People in the Landscape][Next]
***

[Page Top]: #patch-metrics
[Previous]: <v3_Tool-Neighborhood-Proportions>
[Next]: <v3_People-in-the-Landscape>
