# Neighborhood Proportions

## Summary

Calculates the area percentage of selected land cover classes within a given neighborhood. The neighborhood is square in shape. Its size is provided by the user.  

An optional secondary raster can be created which reclassifies those values into percentage zones.  


## Usage

To be edited.


## Syntax

NP (Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Generate\_output\_for\_these\_classes, Neighborhood\_width, {Burn\_in\_areas\_of\_excluded\_values}, Burn\_in\_value, Minimum\_patch\_size\_for\_burn\_in, {Create\_zone\_raster}, Zone\_proportion\_bins, {Overwrite\_existing\_outputs}, Output\_workspace, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which core and edge area metrics will be derived within each Reporting unit feature.<br><br> The class input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Generate\_output\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to generate proximity percentage zone rasters for each land cover class and/or combination class desired. | Multiple Value |  
| Neighborhood\_width | The width of the neighborhood, measured in number of grid cells. The neighborhood is square in shape.<br><br> The input must be an integer value. | Long |  
| Burn\_in\_areas\_of\_excluded\_values (Optional) | Specifies whether areas where excluded values occur in the land cover grid will be burned into the output raster.<br><br> <ul> <li>false - Excluded values will not be burned in.</li> <li>true - Excluded values will be burned in. This is the default.</li> </ul> <br><br> Grid values are marked as excluded in the land cover classification scheme. | Boolean |
| Burn\_in\_value | Value to identify areas where excluded values occur in the land cover grid. The default is -99999.<br><br> Values between 0 and 100 are not permitted.<br><br> The input must be an integer value. | Long |  
| Minimum\_patch\_size\_for\_burn\_in | Minimum number of connected land cover grid cells with excluded values to be considered a patch.<br><br> Cells are considered connected if they share a side or are diagonally adjacent.<br><br> The input must be an integer value. | Long |  
| Create\_zone\_raster (Optional) | Create secondary output raster that reclassifies the neighborhood proportions raster into percentage zones.<br><br> <ul> <li>false - Percentage zone raster will not be created. This is the default.</li> <li>true - Percentage zone raster will be created.</li> </ul> | Boolean |  
| Zone\_proportion\_bins | The size of the percentage bins to define output zones. Neighborhood analyses will be reclassed into these zones.<br><br> For example, if a Zone percentage bin of 20 is selected, the output raster will contain a minimum of five values: 20, 40, 60, 80, and 100. If the burn in option is selected, the supplied burn in value will also be included. | Long |  
| Overwrite\_existing\_outputs (Optional) | Controls whether this tool can overwrite existing files when run.<br><br> <ul> <li>false - Existing files will not be overwritten. This is the default.</li> <li>true - Existing files will be overwritten.</li> </ul> <br><br> CAUTION: Selecting to overwrite existing outputs will ignore existing settings in the project's geoprocessing options. If the project currently does not allow overwriting existing files, the 'Geoprocessing > Allow geoprocessing tools to overwrite existing datasets option' will be set to TRUE while the tool is running. Upon completion, the user is urged to confirm that the original setting has been restored in the geoprocessing options.<br><br> Overwrite existing outputs will name output rasters using preset ATtILA defaults.<br><br> If Overwrite existing outputs is not selected, a number will be appended to the preset default filename to make it unique in the workspace. The number starts at 0 and is incremented until it is unique. | Boolean |  
| Output\_workspace | The path to the geodatabase. | Workspace |  
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br>  <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate data layers that are normally deleted after processing is complete.</li> </ul> | Multiple Value |  


## Intermediate Files


## Tool Messages (Example)  


## Code Samples  

Neighborhood Proportions example (Python window)




***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below.*

```PYTHON



```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use
There are no access and use limitations for this item.

 Limitations


[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#neighborhood-proportions)

