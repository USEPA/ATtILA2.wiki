# Floodplain Land Cover Proportions  

## Summary

Calculates the percentage of floodplain area within a reporting unit classified as selected land cover classes and creates an output table.  


## Usage  

To be edited.  


## Syntax  

FLCP (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Floodplain\_raster\_or\_polygon\_feature, Output\_table, \{Processing\_cell\_size\}, \{Snap\_raster\}, Select\_options, \{Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size\})  

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |  
| Land\_cover\_grid | The raster dataset representing land cover classes to be summarized within each Reporting unit feature.<br><br> The grid input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Floodplain\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that delineates floodplain areas.<br><br> Floodplains are defined as:<br><br> <ul> <li>Grid cells with value = 1 for raster datasets.</li> <li>Any polygon feature for polygon datasets.</li> </ul> | Feature Layer or Raster Layer |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Processing\_cell\_size (Optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis Cell Size |  
| Snap\_raster (Optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options | Three tool options are available to provide additional information:<br><br> <ul> <li>Add Quality Assurance Fields - Adds area fields to the Output table to facilitate quality assurance checking.</li> <li>Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected.</li> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete.</li> </ul> | Multiple Value |  
| Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size (Optional) | Specifies whether the Land cover grid extent will be clipped to that of the Reporting unit feature layer during processing.<br><br> <ul> <li>false - The Land cover grid will not be clipped. This is the default.</li> <li>true - The Land cover grid will be clipped. This option may save processing time if the Land cover grid extent is larger than the extent of the Reporting unit feature layer.</li> </ul> | Boolean |  


## Intermediate Files

- **flcp\_Landcover\#** (raster) - ... The final number in the file name is added when the raster is saved in order to give each raster a unique name when the tool is executed more than once with results saved to the same output location.

- **flcp\_TabArea\#** (table) - ... The final number in the file name is added when the table is saved in order to give each table a unique name when the tool is executed more than once with results saved to the same output location.

- **flcp\_TabAreaFP\#** (table) - ... The final number in the file name is added when the table is saved in order to give each table a unique name when the tool is executed more than once with results saved to the same output location.


## Quality Assurance Fields

- **FLCP\_OVER** - The percent raster overlap between the rasterized Reporting unit feature layer and the Land cover grid for each reporting unit when both are in the same coordinate system.

- **FLCP\_TOTA** - The total raster zonal area for each reporting unit (zone) after the Reporting unit feature layer has been rasterized.

- **FLCP\_EFFA** - The effective raster area of each reporting unit (zone) after excluded classes have been removed.

- **FLCP\_EXCA** - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the Land cover classification scheme.


## Area Fields

- Choosing **AREAFIELDS** adds area fields for all selected land cover classes. The field naming conventions is dependent on whether an flcpField is provided in the **Land cover classification file**:

- **\[flcpField\]\_A** - The area of the rasterized floodplain within the reporting unit occupied by the land use class.

- **f\[class Id\]\_A** - The area of the rasterized floodplain within the reporting unit occupied by the land cover class (e.g. "ffor\_A" is the name of the field for the metric representing the area of NLCD "Forest" class within the floodplain in the reporting unit).


## Code Samples  

Floodplain Land Cover Proportions example 1 (Python window)

This example returns a table with the following fields: the proportion of the floodplain in the reporting unit zone comprised of agriculture land cover, and the proportion of the floodplain in the reporting unit zone comprised of developed land cover. The options to retain the intermediate calculation products, to add the square area values for the selected land cover classes in the floodplain, and to generate the quality assurance fields have also been selected.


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
Report_metrics_for_these_classes = "'agr  -  [fagr]  Agriculture';'dev  -  [fdev]  Developed'"
Floodplain_raster_or_polygon_feature = r"D:\pyexamples\data.gdb\Floodplain_Raster"
Output_table = r"D:\pyexamples\results.gdb\Watersheds_FLCP"
Processing_cell_size = "30"
Snap_raster = r"D:\pyexamples\data.gdb\NLCD_2016"
Select_options = "'AREAFIELDS  -  Add Area Fields for All Land Cover Classes';'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'QAFIELDS  -  Add Quality Assurance Fields'"
Reduce_land_cover_grid_to_smallest_recommended_size = "false"

metric.runFloodplainLandCoverProportions(Reporting_unit_feature,
                                         Reporting_unit_ID_field,
                                         Land_cover_grid,
                                         Land_cover_classification_scheme,
                                         Land_cover_classification_file,
                                         Report_metrics_for_these_classes,
                                         Floodplain_raster_or_polygon_feature,
                                         Output_table,
                                         Processing_cell_size,
                                         Snap_raster,
                                         Select_options, 
                                         Reduce_land_cover_grid_to_smallest_recommended_size)

```

Floodplain Land Cover Proportions example 2 with raster floodplain input (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
Time: yyyy-mm-dd hh:mm:ss Generating land cover in floodplain grid...
Time: yyyy-mm-dd hh:mm:ss Save intermediate grid complete: flcp_Landcover0
Time: yyyy-mm-dd hh:mm:ss Tabulating the area of the flood plains within each reporting unit...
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



[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top] 

[Page Top]: #floodplain-land-cover-proportions   