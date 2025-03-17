# Select Zonal Statistics

| [Summary](<Utility-Select-Zonal-Statistics#Summary>) | [Usage](<Utility-Select-Zonal-Statistics#USAGE>) | [Syntax](<Utility-Select-Zonal-Statistics#Syntax>) | [Code Samples](<Utility-Select-Zonal-Statistics#Code-Samples>) |

Available with Spatial Analyst license.

## Summary

Calculates select zonal statistics within reporting unit polygons and creates an output table.


## Usage

- This tool processes all polygons in the **Reporting unit feature** layer regardless of selections set. The ability to limit calculations to only selected reporting unit polygons is not supported in this release.  

- The list of selectable statistics is dependent on the **Input value raster** type.

    - For integer grids, supported statistics are: **MIN**, **MAX**, **RANGE**, **MEAN**, **STD**, **SUM**, **VARIETY**, **MAJORITY**, **MAJORITY_COUNT**, **MAJORITY_PERCENT**, **MINORITY**, **MINORITY_COUNT**, **MINORITY_PERCENT**, **MEDIAN**, **PCT90**.
    
    - For floating point grids, supported statistics are: **MIN**, **MAX**, **RANGE**, **MEAN**, **MEDIAN**, **STD**, **SUM**, **PCT90**.

- Field names in the **Output table** follow this naming scheme:

  - **Field\_prefix**\_[**selected statistic**]
  
    - (e.g., **SLOPE_MEAN** for a **Field\_prefix** of "SLOPE" and a selected statistic of "MEAN")
  
    - The string combination of **Field\_prefix** and [**selected statistic**] must conform to the field naming conventions dictated by the output database system.
    
      - In general, try to restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore.  For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.
      
      - Field names in a geodatabase tables are restricted to 64 characters in length while field names in a dBase table are restricted to 10 characters in length.

- An **AREA\_OVER** field is automatically generated and added to the **Output table** for quality assurance purposes. It measures the percent overlap between the **Reporting unit feature** and the **Input value raster** for each reporting unit.

  - ***NOTE**: The area of the **Reporting unit feature** vector polygon and the zonal area calculated from the **Input value raster** are rarely the same even when there is complete overlap between the two. Because of this, values slightly above or below 100 in the **AREA\_OVER** field are to be expected. Values noticeably below 100 indicate a possible problem area where data from the **Input value raster** may not extend throughout the reporting unit feature.*


- In **Additional Options**, the user may elect to 'Record Process Steps Taken During Metric Calculation'.

  - Choosing **LOGFILE  -  Record Process Steps Taken During Metric Calculation** will generate a text file containing information on system setup, tool inputs, parameter selections, script operations, and any encountered error or warning messages.

  - Log files will be named, **[Output table]\_[date\_time].txt**, with the date represented as YYYYMMDD and time as hh\_mm\_ss.

  - Where the log file is saved is dependent on the Current Workspace environment setting:

    - When the Current Workspace is a geodatabase, the log file will be located in the folder that contains that workspace.

    - When the Current Workspace is a folder, the log file will be located in that folder.

    - ***NOTE**: In ArcGIS Pro, the default value for the Current Workspace environments is the project default geodatabase.*

    - ***NOTE**: ATtILA will report the name and location of the log file in the Tool Details' Messages section.*	

## Syntax

SZS (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, In\_value\_raster, Statistics\_type, Output\_table, Field\_prefix, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field| The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| In\_value\_raster | The raster that contains the values for which a statistic will be calculated.<br><br> Takes integer or floating point raster type. | Raster Layer |
| Statistics\_type | Specifies the statistic type to be calculated.<br><br> <ul> <li>ALL—All of the statistics will be calculated. This is the default.</li> <li>MIN—The smallest value of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MAX—The largest value of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>RANGE—The difference between the largest and smallest value of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MEAN—The average of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>STD—The standard deviation of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>SUM—The total value of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>VARIETY—The number of unique values for all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MAJORITY—The value that occurs most often for all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MAJORITY_COUNT—The frequency of all cells that contain the majority value in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MAJORITY_PERCENT—The percentage of cells that contain the majority value in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MINORITY—The value that occurs least often for all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MINORITY_COUNT—The frequency of all cells that contain the minority value in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MINORITY_PERCENT—The percentage of cells that contain the minority value in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>MEDIAN—The median value of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> <li>PCT90—The 90th percentile of all cells in the value raster that belong to the same zone as the output cell will be calculated.</li> </ul> | Multiple Value |
| Output\_table | The output reporting unit statistics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Field\_prefix | A character string used as the field name prefix for all output statistics. | String |  
| Select\_options | Tool options available to provide additional information:<br><br> <ul> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  


## Code Samples  

Select Zonal Statistics example 1 (Python window)

This example returns a table with a SLOPE raster's MAX, MEAN, and MEDIAN value for each WATERSHED reporting unit zone. The option to record the process steps into a log file has also been selected.

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r**D:\Destination Folder\ATtILA v{#}.tbx**)

Reporting_unit_feature = **D:\\pyexamples\\data.gdb\\Watersheds**
Reporting_unit_ID_field = **HUC12**
Input_value_raster = **D:\\pyexamples\\data.gdb\\Slope**
Statistics_type = **MAX;MEAN;MEDIAN**
Output_table = **D:\\pyexamples\\results.gdb\\Watersheds_SZS**
Field_prefix = **SLOPE**
Select_options = **'LOGFILE  -  Record Process Steps Taken During Metric Calculation'** 

arcpy.ATtILA.SZS(
                 Reporting_unit_feature,
                 Reporting_unit_ID_field,
                 Input_value_raster,
                 Statistics_type,
                 Output_table,
                 Field_prefix,
                 Select_options
                 )
 
 ```

## Credits

## Use limitations

There are no access and use limitations for this item.  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Process Roads for EnviroAtlas Analyses][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Land Cover Classification][Next]
***

[Page Top]: #select-zonal-statistics
[Previous]: <Utility-Process-Roads-for-EnviroAtlas-Analyses>
[Next]: <Land-Cover-Classification>
 