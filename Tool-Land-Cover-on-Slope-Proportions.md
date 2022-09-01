# Land Cover on Slope Proportions

## Summary

Calculates percentages of land cover types on slopes greater than a specified threshold value within reporting unit polygons and creates an output table.


## Usage
- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.  

- The **Reporting unit feature** is a zone dataset.  

  - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.  
  
  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.  
  
- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.  
  
  - To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.  
  
  - If the extent of the **Reporting unit feature** is smaller than that of the **Land cover grid**, the user may wish to check the **Reduce land cover grid to smallest recommended size** option. This creates a temporary land cover raster with the processing extent equal to that of the **Reporting unit feature** to avoid unnecessary processing.  
  
- If the **Reporting unit feature** has overlapping features, the zonal analysis will be performed for each individual feature.

- If a feature in the **Reporting unit feature** zone data does not overlap any cell centers in the secondary class rasters (e.g.,**Land cover grid**), those zones will not get converted to the internal zone raster. As a result, those zones will not be represented in the **Output table**. 

- The **Land cover classification scheme** must correspond to the **Land cover grid**.  

  - Schemes for common land cover datasets are included with ATtILA. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA may be found in [Supplied Land Cover Classification Schemas](<Supplied-Land-Cover-Classification-Schemas>).  
  
  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file** (.xml). Refer to [Land Cover Classification](<Land-Cover-Classification>) for more information.  
  
  - ***NOTE**: When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit.*  
  
- The **Slope grid** may contain slope values measured in either percent or degrees. Enter the **Slope threshold** value in the same units of measure as the **Slope grid** to analyze land cover proportions on slopes equal to or greater than the threshold value.  

- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.  

  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*  
  
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.  
  
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.  
  
- The user may elect to [Add Quality Assurance Fields](#quality-assurance-fields), [Add Area Fields](#area-fields) and/or [Retain Intermediate Layers Generated During Metric Processing](#intermediate-files).  

  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:  
  
    - When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.  
	
    - When ouput is saved as a dBASE Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.  
	
- Output field names are taken from the class element's lcspField attribute in the specified **Land cover classification file**. If the lcspField attribute is not provided, the following naming scheme applies (Refer to [Classes Element](<LCC-XML-Document-Classes-Element>) in [ATtILA's LCC XML Document](<LCC-XML-Document>) for general information, or the individual **Land cover classification file** for details):  

  - \[class\]SL\[slope threshold\] - The percent of the reporting unit occupied by the land cover class on slopes that are equal to or exceed the Slope threshold (e.g. "forSL9" is the name of the field for the metric representing the percent of NLCD "Forest" class on land at or above a threshold slope value of 9 within the reporting unit).  
  
  - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes**.*  
  
  - ***NOTE**: Output field names can be altered by [editing](<Utility-Create-or-Modify-Land-Cover-Classification>) the **Land cover classification file**.*  


## Syntax
LCOSP (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Slope\_grid, Slope\_threshold, Output\_table, {Processing\_cell\_size}, {Snap\_raster}, Select\_options, {Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which core and edge area metrics will be derived within each Reporting unit feature.<br><br> The class input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Slope\_grid | The raster dataset representing slope.<br><br> The value units may be in either percent or degrees. | Raster layer |  
| Slope\_threshold | The slope value at or above which land cover proportion metrics are to be derived.<br><br> Threshold value must be in the same units of measure as the Slope grid. | Double |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Processing\_cell\_size (Optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis cell size |  
| Snap\_raster (Optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options | Three tool options are available to provide additional information:<br><br> <ul> <li>Add Quality Assurance Fields - Adds area fields to the Output table to facilitate quality assurance checking.</li> <li>Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected.</li> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete.</li> </ul> | Multiple Value |  
| Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size (Optional) | Specifies whether the Land cover grid extent will be clipped to that of the Reporting unit feature layer during processing.<br><br> <ul> <li>false - The Land cover grid will not be clipped. This is the default.</li> <li>true - The Land cover grid will be clipped. This option may save processing time if the Land cover grid extent is larger than the extent of the Reporting unit feature layer.</li> </ul> | Boolean |  


## Intermediate Files

- **lcosp\_Raster\_SL\[slope threshold\]\_\#** (raster) - A land cover raster resulting from the overlay between all Land cover grid cells and Slope grid cells that do not meet the Slope threshold. Land cover cells in overlay areas are reclassed with a new value that is outside of the range of valid class values as recognized by the Land cover classification file. The processes involved in creating this raster are as follows:
 
   1) Examine the values in both the Land cover grid and the Land cover classification file to determine which has the highest high value.
   1) Calculate a new value by adding one (1) to the higher of the two high values. For example, if the high value in the input grid is 95 and the high value in the classification file is 99, the calculated value for cells meeting the Slope threshold is (99+1) = 100 in the new intermediate raster.
   1) Create a new raster that assigns this new value to all cells that are below the slope threshold. Retain all other land cover cell values.
   1) Name the intermediate raster "lcosp\_RasterSL\[slope threshold\]\*" where "\[slope threshold\]" is the input slope threshold and " \* " is a sequential number added when the raster is saved in order to give each successive raster a unique name when the tool is executed more than once and results saved to the same output location (e.g. lcospRaster0SL7, lcospRaster1SL7, lcospRaster0SL9, etc.).

The purpose of this intermediate raster product in the Land Cover on Slope Proportions tool is to exclude land cover cells that do not meet the threshold slope from metric calculations. The tool uses this raster to calculate the proportion of each reporting unit that is covered by each valid land cover type on slopes that meet or exceed the threshold slope.

- **lcospTabArea\#** (table) - A table of areas corresponding to the values in the intermediate raster within each reporting unit. Areas with reclassed values that do not meet the Slope threshold are included. The name of the intermediate table has the prefix "lcospTabArea" followed by a number (e.g. lcospTabArea0, lcospTabArea1, lcospTabArea2, etc.). As with the intermediate raster, the number at the end of the intermediate table name is added when saving to create a unique name.


## Quality Assurance Fields

- **LCOSP\_OVER** - The percent overlap between the Reporting unit feature layer and the Land cover grid for each reporting unit.  

- **LCOSP\_TOTA** - The total raster zonal area for each reporting unit (zone) after the Reporting unit feature layer has been rasterized.  

- **LCOSP\_EFFA** - The effective raster area of each reporting unit (zone) after excluded classes have been removed.  

- **LCOSP\_EXCA** - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the Land cover classification scheme.


## Area Fields

- **\[class\]SL\[slope threshold\]\_A** - The area of the rasterized reporting unit occupied by the land cover class on slopes that are equal to or exceed the Slope threshold (e.g. "forSL9\_A" is the name of the field for the metric representing the area of NLCD "Forest" class on land at or above a threshold slope value of 9 within the reporting unit).


## Code Samples  

Land Cover on Slope Proportions example 1 (Python window)

The example outputs a table with the percent of the reporting unit occupied by agriculture and pasture land cover classes on slopes that are equal to or exceed the Slope threshold of 6 percent. No other options were selected.

***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below. When using this technique, all variables are passed in as strings.*

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v2.tbx")
from ATtILA2 import metric

Reporting_unit_feature = r"D:\pyexamples\data.gdb\Watersheds"
Reporting_unit_ID_field = "HUC_12"
Land_cover_grid = r"D:\pyexamples\data.gdb\NLCD_2016"
Land_cover_classification_scheme = "NLCD LAND"
Land_cover_classification_file = r"D:\Destination Folder\ToolboxSource\LandCoverClassifications\NLCD LAND.xml"
Report_metrics_for_these_classes = "'agr  -  [agr_SL]  Agriculture';'agrc  -  [agrc_SL]  Cultivated Crop'"
Slope_grid = r"D:\pyexamples\data.gdb\Slope"
Slope_threshold = "6"
Output_table = r"D:\pyexamples\results.gdb\Watersheds_LCOSP"
Processing_cell_size = "30"
Snap_raster = r"D:\pyexamples\data.gdb\NLCD_2016"
Select_options = ""
Reduce_land_cover_grid_to_smallest_recommended_size = "false"

metric.runLandCoverOnSlopeProportions(Reporting_unit_feature,
                                      Reporting_unit_ID_field,
                                      Land_cover_grid,
                                      Land_cover_classification_scheme,
                                      Land_cover_classification_file,
                                      Report_metrics_for_these_classes,
                                      Slope_grid,
                                      Slope_threshold,
                                      Output_table,
                                      Processing_cell_size,
                                      Snap_raster,
                                      Select_options, 
                                      Reduce_land_cover_grid_to_smallest_recommended_size)

```

Land Cover on Slope Proportions 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
Time: yyyy-mm-dd hh:mm:ss Generating land cover above slope threshold grid...
Time: yyyy-mm-dd hh:mm:ss Inserting EXCLUDED values into areas below slope threshold...
Time: yyyy-mm-dd hh:mm:ss Save intermediate grid complete: lcosp_Raster_SL6_0
Time: yyyy-mm-dd hh:mm:ss Constructing the ATtILA metric output table
Time: yyyy-mm-dd hh:mm:ss Generating a zonal tabulate area table
Time: yyyy-mm-dd hh:mm:ss Processing the tabulate area table and computing metric values
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#land-cover-on-slope-proportions)

