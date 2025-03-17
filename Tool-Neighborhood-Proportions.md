# Neighborhood Proportions

| [Summary](<Tool-Neighborhood-Proportions#Summary>) | [Usage](<Tool-Neighborhood-Proportions#USAGE>) | [Syntax](<Tool-Neighborhood-Proportions#Syntax>) | [Code Samples](<Tool-Neighborhood-Proportions#Code-Samples>) |

Available with Spatial Analyst license.

## Summary

Calculates the area percentage of selected land cover classes within a given neighborhood. The neighborhood is square in shape. Its size is provided by the user.  

An optional secondary raster can be created which reclassifies those values into percentage zones.  


## Usage

- ***NOTE**: It is highly recommended that the **Land cover grid** has an attribute table along with computed raster statistics before using it as an input to ATtILA. If the **Land cover grid** data source lacks these components, ATtILA will generate them automatically using the Build Raster Attribute Table tool and the Calculate Statistics tool using their default settings. This will alter the input data. If this is acceptable, no additional steps are necessary. If the default settings are not acceptable, it will be necessary for the user to build these components themselves before running the tool.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*

- The **Land cover classification scheme** must correspond to the **Land cover grid**.
  
  - Schemes for common land cover datasets are included with ATtILA. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA may be found in [Supplied Land Cover Classification Schemas](<Supplied-Land-Cover-Classification-Schemas>).
  
  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file**. Refer to [Land Cover Classification](<Land-Cover-Classification>) for more information on how ATtILA may be customized for user-specific needs.
  
  - ***NOTE**: When a classification scheme with [excluded](<LCC-XML-Document-Values-Element#excluded-Attribute-optional>) land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. See [Values Element](<LCC-XML-Document-Values-Element>) in [ATtILA's LCC XML Document](<LCC-XML-Document>) and [Values Window](<Editor-Values-Window>) in the [Land Cover Classification Editor](<Editor>) for more information on excluded values.*
  
- When the optional **Burn in areas of excluded values** selection is checked, the tool allows the user to select a **Burn in value** and a **Minimum patch size for burn in** to identify areas of excluded values in the output raster. Grid values are marked as excluded in the **Land cover classification scheme**.

  - ***NOTE**: If no excluded values are indicated in the **Land cover classification scheme**, the burn in operation will not be performed and ATtILA will alert the user with a warning message in the tool's View Details box and the Geoprocessing \> History window.*
  
  - **Burn in value** is restricted to a value not possible in the output raster. It can be any integer value outside the range of 0 - 100.

- When the optional **Create zone raster** selection is checked, the tool allows the user to select **Zone proportion bins**. This will produce a second output raster which is a reclassification of the output neighborhood proportions grid categorized into the **Zone proportion bins**. For example, if a **Zone proportion bins** of 20 is selected, the neighborhood proximity raster would be reclassed into bins of 0 - 20, 21 - 40, 41 - 60, 61 - 80, and 81 - 100. The respective attribute values for the optional zone raster would be 20, 40, 60, 80, and 100 and any **Burn in value** if provided. Possible zone bins to select are 5, 10, 20, 25, and 50.
  
- When the optional **Overwrite existing outputs** selection is checked, ATtILA will set the geoprocessing option to 'Allow geoprocessing tools to overwrite existing datasets' to TRUE and output rasters will be named using preset ATtILA defaults (i.e., output rasters will terminate with '\_Prox' and '\_ProxZone'). ATtILA will not use the CreateScratchName ArcPy function to generate unique output filename by appending a number to the end of the filename. The geoprocessing option to 'Allow geoprocessing tools to overwrite existing datasets' will be reset to its original setting upon tool completion.

- In **Output workspace**, select the geodatabase where the standard and optional tool outputs are to be stored.

  - Standard outputs:
	
    - **\[class Id\]\_\[neighborhood width\]\_Prox\#** (raster) - Rasters created for each class selected in the **Report metrics for these classes** parameter of the tool with values representing the proportion of the **Neighborhood width** x **Neighborhood width** rectangle around each grid cell that is \[class ID\]. The values can range from 0 percent to 100 percent plus the **Burn in value** if the **Burn in areas of excluded values** option was selected.
	
	- **\[class Id\]\_\[neighborhood width\]\_Zone\#** (raster) - A copy of the **\[class Id\]\_\[neighborhood width\]\_Prox\#** raster reclassified into the specified **Zone proportion bins**. If the **Burn in areas of excluded values** option was selected, the **Burn in value** is also included. This raster is only saved if the **Create zone raster** option is selected. 
	
	- ***NOTE**: To ensure unique filenames, output filenames are typically generated using the CreateScratchName ArcPy function. This function provides a unique name for the tool product by appending a number to a filename prefix. The number starts at 0 and is incremented until a unique filename for the output workspace is found. The generated number is represented in this manual by the hashtag (#) symbol.*

- In **Additional Options**, the user may elect to 'Retain Intermediate Layers Generated During Metric Processing', and/or 'Record Process Steps Taken During Metric Calculation'.

  - Retain Intermediate Layers Generated During Metric Calculation
  
    - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the general order they are generated:
	
	  - **np\_\[minimum patch size\]_BurnIn\#** (raster) - A reclassified version of the **Land cover grid** where patches of excluded areas (e.g., water bodies) equal to or greater than the **Minimum patch size for burn in** are coded with the **Burn in value**. All other areas are coded as 0. This raster is only saved if the **Burn in areas of excluded values** option is selected.
	  
	    - The processes involved in creating this raster are as follows:
 
          1. Reclass the **Land cover grid** so that cells representing excluded values = 1, and all other land cover cells = 0.
		  
          1. Perform a RegionGroup operation to calculate the size of excluded area patches with the reclassed raster as the in_raster, eight as the number_neighbors, WITHIN as the zone_connectivity, and add_link set to TRUE.
		  
		  1. Use a Con statement on the RegionGroup output to set any patches with a count greater than or equal to the **Minimum patch size for burn in** and a LINK value equal to one to the **Burn in value** and everywhere else set to zero.
	  
	  - **\[class Id\]\_\[neighborhood width\]\_Cnt\#** (raster) - Rasters created for each class selected in the **Report metrics for these classes** parameter of the tool with values representing the count of \[class ID\] cells within a **Neighborhood width** x **Neighborhood width** rectangle around each grid cell. The values can range from 0 to the square of the **Neighborhood width**. 
	  
	    - The processes involved in creating this raster are as follows:
 
          1. Reclass the **Land cover grid** so that cells representing the selected class = 1, and all other land cover cells = 0.
		  
          1. Perform a focal statistics sum on the reclassified raster using a rectangular neighborhood of **Neighborhood width** x **Neighborhood width**.
	  
	  - ***NOTE**: To ensure unique filenames, intermediate filenames are typically generated using the CreateScratchName ArcPy function. This function provides a unique name for the intermediate product by appending a number to a filename prefix. The number starts at 0 and is incremented until a unique filename for the output workspace is found. The generated number is represented in this manual by the hashtag (#) symbol.*
	  
	  - ***NOTE**: The appended number may not be the same for all intermediate products saved during a tool run. Running a tool with different input options can result in different intermediate products being produced. If a tool is run more than once using the same output workspace, different number suffixes may be generated depending on the files already present in the output workspace.*

      - ***NOTE**: The ending number for the output filenames is assigned only when the geoprocessing option 'Allow geoprocessing tools to overwrite existing datasets' setting is not selected and the tool option, **Overwrite existing outputs**, is also unselected.*
	  
	- Intermediate products are saved in the **Output workspace**.
	  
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
| Select\_options (Optional) | Tool options available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  


## Code Samples  

Neighborhood Proportions example 1 (Python window)

This example returns a raster with the area percentage of the 'All Natural Land Use' land cover class within a nine cell x nine cell neighborhood around each grid cell. Patches of excluded values designated in the 'NLCD LAND' land cover classification file which were larger than or equal to ten cells in size were given a value of -99999 in the output raster. The options to retain the intermediate calculation products, and to record the process steps into a log file were also selected.

***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below. When using this technique, all variables are passed in as strings.*

***NOTE**: By running scripts which launch an ATtILA tool via 'metric.run' within ArcGIS Pro's Python Window, all geoprocessing functions run by that tool can be viewed in the History Pane.*

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v{#}.tbx")
from ATtILA2 import metric

toolPath = "D:\\Destination Folder\\ToolboxSource\\ATtILA2\\scripts\\NeighborhoodProportions_ArcGIS.py"
Land_cover_grid = "D:\\pyexamples\\data.gdb\\NLCD_2016"
Land_cover_classification_scheme = "NLCD LAND"
Land_cover_classification_file = "D:\\Destination Folder\\ToolboxSource\\LandCoverClassifications\\NLCD LAND.xml"
Report_metrics_for_these_classes = "NI  -  [NI_Prox]  All Natural Land Use"
Neighborhood_width = "9"
Burn_in_areas_of_excluded_values = "true"
Burn_in_value = "-99999"
Minimum_visible_patch_size = "10"
Create_zone_raster = "false"
Zone_proportion_bins = ""
Overwrite_existing_outputs = "false"
Output_workspace = "D:\\pyexamples\\results.gdb"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'LOGFILE  -  Record Process Steps Taken During Metric Calculation'" 

metric.runNeighborhoodProportions(
                                  toolPath,
                                  Land_cover_grid,
                                  Land_cover_classification_scheme,
                                  Land_cover_classification_file,
                                  Report_metrics_for_these_classes,
                                  Neighborhood_width,
                                  Burn_in_areas_of_excluded_values,
                                  Burn_in_value,
                                  Minimum_visible_patch_size,
                                  Create_zone_raster,
                                  Zone_proportion_bins,
                                  Overwrite_existing_outputs,
                                  Output_workspace,
                                  Select_options
                                  )

```

Neighborhood Proportions example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Created log file: workspace path\Output table_YYYYMMDD_hh-mm-ss.txt
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
|YYYY-MM-DD hh:mm:ss| Processing BURN IN areas
|YYYY-MM-DD hh:mm:ss| Reclassing excluded values in land cover to 1. All other values = 0
|YYYY-MM-DD hh:mm:ss| Calculating size of excluded area patches
|YYYY-MM-DD hh:mm:ss| Assigning -99999 to excluded area patches >= 10 cells in size
|YYYY-MM-DD hh:mm:ss| Saving intermediate grid: np_10_BurnIn_0
|YYYY-MM-DD hh:mm:ss| Save intermediate grid complete: np_10_BurnIn_0
|YYYY-MM-DD hh:mm:ss| Processing neighborhood proportions grid for NI
|YYYY-MM-DD hh:mm:ss| Reclassifying selected NI land cover class to 1. All other values = 0
|YYYY-MM-DD hh:mm:ss| Performing focal SUM on reclassified raster using 9 x 9 cell neighborhood
|YYYY-MM-DD hh:mm:ss| Calculating the proportion of land cover class within 9 x 9 cell neighborhood
|YYYY-MM-DD hh:mm:ss| Burning excluded areas into proportions grid
|YYYY-MM-DD hh:mm:ss| Saving proportions grid: NI_9_Prox_0
|YYYY-MM-DD hh:mm:ss| Save proportions grid complete: NI_9_Prox_0
|YYYY-MM-DD hh:mm:ss| Saving intermediate grid: NI_9_Cnt_0
|YYYY-MM-DD hh:mm:ss| Save intermediate grid complete: NI_9_Cnt_0
Adding NI_9_Prox_0 to Map view
Log file closed
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use
There are no access and use limitations for this item.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Land Cover Proportions][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Patch Metrics][Next]
***

[Page Top]: #neighborhood-proportions
[Previous]: <Tool-Land-Cover-Proportions>
[Next]: <Tool-Patch-Metrics>


