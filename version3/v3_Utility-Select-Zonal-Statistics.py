# Select Zonal Statistics

## Summary

Calculates select zonal statistics within reporting unit polygons and creates an output table.

## Usage

* ***NOTE**: Processing time for this tool varies depending on the number of polygons in the **Input polygon features** layer. To minimize processing time, consider creating a new **Input polygon features** layer that does not include unwanted polygons. This tool may create multiple polygon layers which will consume disk space in the **Output workspace**. If the **Output workspace** resides on a disk with limited disk space, the tool may fail during processing. To prevent this, consider changing the **Output workspace** to a location with sufficient available disk space, or free up disk space on the disk in which the current **Output workspace** resides to accommodate the new polygon layers.*
* This tool processes all polygons in the **Input polygon features** layer regardless of selections set. The ability to limit discovery of overlaps to only selected polygons is not supported in this release.
* When overlapping polygons are discovered in the **Input polygon features** layer, the tool creates new polygon layers. The number of new layers is based on the maximum number of overlaps for any individual polygon. For example, when one or more polygons in the **Input polygon features** layer are overlapped by, at most, one other polygon, the tool produces two new non-overlapping polygon layers. When one or more polygons are overlapped by two other polygons, the tool produces three new non-overlapping polygons layers, etc.
* When the **Check for overlaps only** option is enabled, no new layers are created. Therefore, the **Output workspace** is grayed out.

## Syntax

SZS (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, In\_value\_raster, Statistics\_type, Output\_table, Field\_prefix, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field| The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| In\_value\_raster |  | Raster Layer |
| Statistics\_type |   | Multiple Value |
| Output\_table | The output reporting unit statistics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Field\_prefix | A character string used as the field name prefix for all output statistics. | String |  
| Select\_options | Tool options available to provide additional information:<br><br> <ul> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  

## Credits

## Use limitations

There are no access and use limitations for this item.  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Create or Modify Land Cover Classification][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Process NAVTEQ for EnviroAtlas Analysis][Next]
***

[Page Top]: #select-zonal-statistics
[Previous]: <v3_Utility-Create-Walkability-Cost-Raster>
[Next]: <v3_Utility-Process-NHD-for-EnviroAtlas-Analyses>
 