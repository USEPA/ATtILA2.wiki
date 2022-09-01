# Population Land Cover Views  

## Summary  

Estimates the percentage of the population in each reporting unit that have potential views of selected land cover classes within a given distance from their location and creates an output table. A land cover class is visible if it is found within the neighborhood defined by the View radius and in a group of cells larger than or equal to the Minimum visible patch size. The Minimum visible patch size and View radius are provided by the user.  

Additional fields for total population count within the reporting unit, the total population count in the reporting unit with potential views, the total population count in the reporting unit without potential views, and the percentage of the total population in the reporting unit without potential views are also output.  

## Usage  

To be edited.

## Syntax  

PLCV (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, View\_radius, Minimum\_visible\_patch\_size, Population\_raster, Output\_table, \{Processing\_cell\_size\}, \{Snap\_raster\}, Select\_options)

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |  
| Land\_cover\_grid | The raster dataset representing land cover classes to be summarized within each Reporting unit feature.<br><br> The grid input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| View\_radius | The radius of the view neighborhood, measured in number of grid cells.<br><br> The input must be an integer value. | Long |  
| Minimum\_visible\_patch\_size | The minimum patch size, measured in number of grid cells, necessary to be considered a visible patch.<br><br> Connectivity is defined within the immediate eight-cell neighborhood. Cells of the same class to the right, left, above, below, or diagonal to each other are considered as part of the same patch.<br><br> The input must be an integer value. | Long |  
| Population\_raster | The raster dataset that contains population data.<br><br> The grid input can be either an integer or floating-point raster layer. | Raster Layer |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br>  <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate data layers that are normally deleted after processing is complete.</li> </ul> | Multiple Value |  


## Code Samples  

Population Land Cover Views example (Python window)




***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below. When using this technique, all variables are passed in as strings.*

```PYTHON



```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

 

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top] 

[Page Top]: #population-land-cover-views   