# Population in Floodplain Metrics  

## Summary  

Calculates percentage of total population living in floodplain areas for each reporting unit polygon and creates an output table. 

Counts for the total population in the reporting unit and within the floodplain area are also reported.  


## Usage  

To be edited.


## Syntax  

PIFM (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Population\_raster\_or\_polygon\_feature, \{Population\_field\}, Floodplain\_raster\_or\_polygon\_feature, Output\_table, \{Select\_options\})

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |  
| Population\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that contains population data. | Feature Layer or Raster Layer |  
| Population\_field (Optional) | The field in the Population raster or polygon feature layer that contains population data.<br><br> The behavior of this parameter is dependent on the input for the Population or polygon feature:<br><br>  <ul> <li>The field selection dropdown is available when the input is a polygon feature.</li> <li>The field selection will default to 'Value' when the input is an integer grid.</li> <li>The field selection will be empty when the input is a non-integer grid.</li> </ul> | Field |  
| Floodplain\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that delineates floodplain areas.<br><br> Floodplains are defined as:<br><br> <ul> <li>Grid cells with value = 1 for raster datasets.</li> <li>Any polygon feature for polygon datasets.</li> </ul> | Feature Layer or Raster Layer |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br>  <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate data layers that are normally deleted after processing is complete.</li> </ul> | Multiple Value |   


## Code Samples  

Population in Floodplain Metrics example (Python window)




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

[Page Top]: #population-in-floodplain-metrics   