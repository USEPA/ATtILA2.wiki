# Population Density Metrics

## Summary

Calculates population count and density (people per km²) for each reporting unit polygon and creates an output table.

In addition to the default metrics, the tool optionally calculates population change over time.


## Usage

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.  

- The **Reporting unit feature** must be a polygon feature class or shapefile.  

- This tool assumes that population is distributed evenly throughout each **Census feature** polygon. The tool apportions population by area weighting. For example, if 50% of a **Census feature** polygon is within a reporting unit, the tool will assign 50% of the value in the polygon's **Population field** to that reporting unit. Caution should be exercised when **Census feature** polygons do not have even population distributions as this could result in an overweighting or underweighting of population when the tool performs the apportionment. Generally, greater accuracy will be achieved if the **Census feature** polygons are smaller than the smallest **Reporting unit feature** polygons.  

- When the optional **POPCHG** (population change) is checked, the tool allows the user to select a **Census T2 feature** and a corresponding **Population T2 field**.  

  - For best results, the **Census T2 feature** should contain polygons at a similar scale to that of the **Census feature** (e.g. if **Census feature** represents census block groups, then **Census T2 feature** should also represent census block groups rather than census tracts or some other census geography).  
  
  - **Census T2 feature** may be the same feature layer as used for **Census feature**.  
  
- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.  
 
  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*  
  
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.  
  
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.  
  
- The user may elect to [Retain Intermediate Layers Generated During Metric Processing](#intermediate-files).  

  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:  
  
    - When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.  
	
    - When ouput is saved as a dBASE Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.  
	
- Field names in the **Output table** follow this naming scheme:  

  - For default tool settings (e.g. no optional settings selected):  
  
    - AREAKM2 - The area of the reporting unit in km².  
	
    - popCount (ALIAS: SUM\_intPop) - The estimated total population within the reporting unit derived by area weighting the population values within each **Census feature** polygon that intersects with the reporting unit and summing the area-weighted values.  
	
    - POPDENS - The estimated population density in persons per km² within the reporting unit derived by dividing popCount by AREAKM2.  
	
  - When the **POPCHG** option is selected:  
  
    - popCount\_1 (ALIAS: SUM\_intPop) - The estimated total population within the reporting unit derived by area weighting the population values within each **Census feature** polygon (Time 1) that intersects with the reporting unit and summing the area-weighted values.  
	
    - POPDENS\_1 - The estimated population density in persons per km² within the reporting unit derived by dividing popCount\_1 by AREAKM2.  
	
    - popCount\_2 (ALIAS: SUM\_intPop) - The estimated total population within the reporting unit derived by area weighting the population values within each **Census T2 feature** polygon (Time 2) that intersects with the reporting unit and summing the area-weighted values.  
	
    - POPDENS\_2 - The estimated population density in persons per km² within the reporting unit derived by dividing popCount\_2 by AREAKM2.  
	
    - POPCHG - The estimate percent change in population from Time 1 to Time 2.


## Syntax

PDM (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Census\_feature, Population\_field, Output\_table, {POPCHG}, Census\_T2\_feature, Population\_T2\_field, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| Census\_feature | The vector polygon dataset that contains population data. | Feature Layer |
| Population\_field | The field in the Census feature layer that contains population data. | Field |
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |
| POPCHG (Optional) | Specifies whether population change over time (POPCHG) metrics will be included in the output table.<br><br> <ul> <li>false - No POPCHG metrics will not be included. This is the default.</li> <li>true - POPCHG metrics will be included.</li> </ul> | Boolean |
| Census\_T2\_feature | The optional vector polygon dataset (Census time 2) that contains population data for the comparison date.<br><br> It may be the same feature layer as Census feature. | Feature Layer |
| Population\_T2\_field | The field in the Census feature layer that contains population data for the comparison date. | Field |
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete.</li> </ul> | Multiple Value |


## Intermediate Files

- **pdm\_\[Reporting unit feature\]\#** (vector) - A polygon feature class containing reporting units with a new area field in km². The name of the intermediate feature class has the prefix "pdm\_" followed by a the name of the Reporting unit feature, then followed by a number (e.g. pdm\_WI\_Counties0, pdm\_HUC120, pdm\_HUC121, etc.). The number is appended when the feature class is saved in order to give each successive feature class a unique name when the tool is executed more than once and the results saved to the same output location.  

- **pdm\_\[Census feature\]\#** (vector) - A polygon feature class of all census polygons with fields containing population, polygon area, and population density within the census polygons. The name of the intermediate feature class has the prefix "pdm\_" followed by the name of the Census feature, then followed by a number (e.g. pdm\_AK\_2000\_tracts0, pdm\_census20100, pdm\_census 2010\_10, etc.). The number suffix is added when the feature class is saved in order to give each successive feature class a unique name when the tool is executed more than once and the results saved to the same output location.  

- **pdm\_intersectOutput\#** (vector) - A polygon feature class with Census features intersected with reporting units. The name of the intermediate feature class has the prefix "pdm\_intersectOutput" followed by a number (e.g. pdm\_intersectOutput0, pdm\_intersectOutput\_10, pdm\_intersectOutput\_20, etc.). The number suffix is added when the feature class is saved in order to give each successive feature class a unique name when the tool is executed more than once and the results saved to the same output location.  

- **pdm\_summaryTable\#** (table) - A table of the number of intersected Census feature polygons and the sums of the area-weighted population counts within each reporting unit. The name of the intermediate table has the prefix "pdm\_summaryTable" followed by a number (e.g. pdm\_summaryTable0, pdm\_summaryTable\_10, pdm\_summaryTable\_20, etc.). The number suffix is added when the table is saved in order to give each successive table a unique name when the tool is executed more than once and results saved to the same output location.


## Code Samples  

Population Density Metrics example 1 (Python window)

This example returns a table with the population density of the reporting unit zone in capita per square kilometer along with the reporting unit's total population count and square kilometer area calculation. The option to retain the intermediate calculation products is also selected.

```PYTHON

import arcpy
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v2.tbx")

Reporting_unit_feature = r"D:\pyexamples\data.gdb\Watersheds"
Reporting_unit_ID_field = "HUC_12"
Census_feature = r"D:\pyexamples\data.gdb\Census2010"
Population_field = "TOTALPOP"
Output_table = r"D:\pyexamples\results.gdb\Watersheds_PDM"
POPCHG = "false"
Census_T2_feature = ""
Population_T2_field = ""
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation'"

arcpy.ATtILA.PDM(Reporting_unit_feature,
                 Reporting_unit_ID_field,
                 Census_feature,
                 Population_field,
                 Output_table,
                 POPCHG,
                 Census_T2_feature,
                 Population_T2_field,
                 Select_options)

```

Population Density Metrics example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
Time: yyyy-mm-dd hh:mm:ss Creating temporary copy of Watersheds
Time: yyyy-mm-dd hh:mm:ss Creating output table
Time: yyyy-mm-dd hh:mm:ss Calculating population density
Time: yyyy-mm-dd hh:mm:ss Calculating population density for second feature class
Time: yyyy-mm-dd hh:mm:ss Calculating population change
Time: yyyy-mm-dd hh:mm:ss Calculation complete
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item. 

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#population-density-metrics)
