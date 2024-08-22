# Create Walkability Cost Raster

## Summary

Insert Text


## Usage

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit calculations to only selected reporting unit polygons is not supported in this release.

- ***NOTE**: For the most accurate results and shortest processing times, it is highly recommended that all input layers be in the same spatial reference.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*

- The **Reporting unit feature** is a zone dataset.

  - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.
  
  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.

- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.
  
  - To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.
  
  - If a large size disparity exists between the extents of the **Reporting unit feature** and the **Land cover grid**, the user may wish to set the Extent in Environment Settings \> Processing Extent to the smaller of the two to avoid unnecessary processing.  

- If the **Reporting unit feature** has overlapping features, the zonal analysis will be performed for each individual feature.

- If a feature in the **Reporting unit feature** zone data does not overlap any cell centers in the secondary class rasters (e.g.,**Land cover grid**), those zones will not get converted to the internal zone raster. As a result, those zones will not be represented in the **Output table**. 

- The **Land cover classification scheme** must correspond to the **Land cover grid**.
  
  - Schemes for common land cover datasets are included with ATtILA. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA may be found in [Supplied Land Cover Classification Schemas](<v3_Supplied-Land-Cover-Classification-Schemas>).
  
  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file**. Refer to [Land Cover Classification](<v3_Land-Cover-Classification>) for more information on how ATtILA may be customized for user-specific needs.
  
  - ***NOTE**: When a classification scheme with [excluded](<LCC-XML-Document-Values-Element#excluded-Attribute-optional>) land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. See [Values Element](<v3_LCC-XML-Document-Values-Element>) in [ATtILA's LCC XML Document](<v3_LCC-XML-Document>) and [Values Window](<v3_Editor-Values-Window>) in the [Land Cover Classification Editor](<v3_Editor>) for more information on excluded values.*

- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.
  
  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*
  
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.
  
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.
  
- When the optional **PER CAPITA** (square meters of land cover type per individual) selection is checked, the tool allows the user to select a **Population raster or polygon feature** and a corresponding **Population field**.  

  - The **Population raster or polygon feature** will allow you to choose either a raster, or a polygon feature.

    - When choosing a raster, this tool assumes the grid cell value to be the population count for the grid cell.

    - When choosing a polygon feature, this tool assumes that population is distributed evenly throughout each feature polygon. The tool apportions population by area weighting. For example, if 50% of a population polygon is within a reporting unit, the tool will assign 50% of the value in the polygon's **Population field** to that reporting unit. Caution should be exercised when population polygons do not have even population distributions as this could result in an overweighting or underweighting of population when the tool performs the apportionment. Generally, greater accuracy will be achieved if the population polygons are smaller than the smallest **Reporting unit feature** polygons.

    - ***NOTE**: The **Population field** dropdown is only available when the **Population raster or polygon feature** is a polygon feature.*

    - ***NOTE**: The **Population field** will default to 'Value' when the **Population raster or polygon feature** is an integer grid.* 

    - ***NOTE**: The **Population field** will be empty when the **Population raster or polygon feature** is a non-integer grid.*
  
- Field names in the **Output table** follow this naming scheme:  

  - **\[class lcpField\]** or **p\[class Id\]** - The percent of the non-excluded reporting unit occupied by the land cover class.
  
    - **\[class lcpField\]** is used if an lcpField attribute is provided in the class's element in the selected **Land cover classification file**.
	
	  - (e.g., **NINDEX** for \<class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX"\>)  
	
    - **p\[class Id\]** - is used if an lcpField attribute is not provided. 
	
	  - (e.g., **pNI** for \<class Id="NI" Name="All Natural Land Use" filter=""\>)  
	  
  - When the **PER CAPITA** option is selected:  
	
	  - **\[class lcpField\]\_PC** or **p\[class Id\]\_PC** - The area (m²) per person of the land cover class by reporting unit.  

  - ***NOTE**: Output field names can be altered by editing the **Land cover classification file** with the [Land Cover Classification Editor](<v3_Editor>) (Refer to [Classes Element](<v3_LCC-XML-Document-Classes-Element>) in [ATtILA's LCC XML Document](<v3_LCC-XML-Document>) for general information, or the individual **Land cover classification file** for details).*

  - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes**.*

- In **Additional Options**, the user may elect to 'Retain Intermediate Layers Generated During Metric Processing', and/or 'Record Process Steps Taken During Metric Calculation'.  
	
  - Retain Intermediate Layers Generated During Metric Calculation
  
    - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the general order they are generated:
	  
	  - **cwcr\_Walk\_Line\_Merge\_#** (vector) - Only if more than one line feature layers are input into **Walkable features**.
	  
	  - **cwcr\_Walk\_Raster\_Line\_\#** (raster) - Only if one or more line feature layers are provided in **Walkable features**. 
	  
	  - **cwcr_Walk_Poly_Merge_#** (vector) - Only if more than one polygon feature layers are provided in **Walkable features**.
	  
	  - **cwcr_Walk_Raster_Polygon_#** (raster) - Only if one or more polygon feature layers are provided in the **Walkable features**. The vector converted to raster is either the single input polygon layer or the merged polygon layer
	  
	  - **cwcr\_Walk\_Raster\_#** (raster) -
	  
	  - **cwcr\_Impass\_Line\_Merge\_#** (vector) - Only if more than one line feature layers are input into the Impassable features
	  
	  - **cwcr\_Impass\_Raster\_Line\_#** (raster) - Only if one or more impassable line features are supplied
	  
	  - **cwcr_Impass_Poly_Merge_#** (vector) - Only if more than one impassable polygon feature layers are supplied
	  
	  - **cwcr\_Impass\_Raster\_Polygon\_#** (raster) - Only if a polygon impassable feature layer is supplied
	  
	  - **cwcr\_Impass\_Raster\_#** (raster) -
	  
	  
	  - **lcp\_TabArea\#** (table) - A table of areas corresponding to the values in the **Land cover grid** within each reporting unit. The name of the intermediate table has the prefix "lcpTabArea" followed by a number (e.g. lcpTabArea0, lcpTabArea1, lcpTabArea2, etc.). The number suffix is added when the table is saved in order to give each successive table a unique name when the tool is executed more than once and results saved to the same output location. A copy of the **Population raster or polygon feature** with all but its the **Population field** removed. A tmpClass field is added to the attribute table and populated with a value of 1 to facilitate reporting unit population calculations. This feature class is only produced when the optional **PER CAPITA** selection is checked and the **Population raster or polygon feature** is a polygon feature.
	
	  - **lcp\_populationCnt\#** (table) - A table with the population count within each reporting unit. It is produced only when the optional **PER CAPITA** selection is checked. 
	  
	    - If the **Population raster or polygon feature** is a polygon feature, the table is generated by performing a Tabulate Intersection operation using the **Reporting unit feature** as the Input Zone Feature, the **Reporting unit ID field** as the Zone Field, and the **lcp\_[Population polygon feature\]\#** as the Input Class Features. 
		
		- If the **Population raster or polygon feature** is a raster, the table is generated by performing a Zonal Statistics as Table operation using the **Reporting unit feature** as the Input raster or feature zone data, the **Reporting unit ID field** as the Zone field, and the **Population raster or polygon feature** as the Input value raster. The statistics type is "Sum" and the Ignore NoData in calculations is checked.
	  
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

PAM (Park\_feature, {Dissolve\_parks}, Cost\_surface\_raster, Population\_raster\_or\_polygon\_feature, {Population\_field}, Maximum\_travel\_distance, Expand\_area\_served, Output\_raster, {Processing\_cell\_size}, {Snap\_raster}, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Park\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Dissolve\_parks (Optional) | Specifies whether the per capita value for each land cover class and/or combination class desired within the reporting units will be added to the output table.<br><br> <ul> <li>false - The per capita value(s) will not be included. This is the default.</li> <li>true - The per capita value(s) will be included. These values report the area (m²) per person of selected land cover class within the reporting unit.</li> </ul> | Boolean |
| Cost\_surface\_raster | The raster dataset representing ...<br><br> The input must be an integer raster layer. | Raster Layer |  
| Population\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that contains population data. | Feature Layer or Raster Layer |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| PER\_CAPITA (Optional) | Specifies whether the per capita value for each land cover class and/or combination class desired within the reporting units will be added to the output table.<br><br> <ul> <li>false - The per capita value(s) will not be included. This is the default.</li> <li>true - The per capita value(s) will be included. These values report the area (m²) per person of selected land cover class within the reporting unit.</li> </ul> | Boolean |  
| Population\_raster\_or\_polygon\_feature | The raster or vector polygon dataset that contains population data. | Feature Layer or Raster Layer |  
| Population\_field (Optional) | The field in the Population raster or polygon feature that contains population data.<br><br> The behavior of this parameter is dependent on the input for the Population or polygon feature:<br><br> <ul> <li>The field selection dropdown is available when the input is a polygon feature.</li> <li>The field selection will default to 'Value' when the input is an integer grid.</li> <li>The field selection will be empty when the input is a non-integer grid.</li> </ul> | Field |  
| Processing\_cell\_size (Optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis cell size |  
| Snap\_raster (Optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options | Tool options available to provide additional information:<br><br> <ul> <li>Add Quality Assurance Fields - Adds area fields to the Output table to facilitate quality assurance checking.</li> <li>Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected.</li> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  


## Code Samples  

Create Walkability Cost Raster example 1 (Python window)

This example generates a cost surface raster where the cell values represent that cell's resistance to movement (1 = easy, 10 = resistant, and 80 = impassable). One line feature layer was entered as input for walkable pathways, while barriers to movement were represented by two line and one polygon feature layers.

```PYTHON

import arcpy
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v{#}.tbx")

Walkable_features = r"D:\pyexamples\data.gdb\Roads_Walkable"
Impassable_features = r"D:\pyexamples\data.gdb\Roads_NonWalkable;D:\pyexamples\data.gdb\Water_Lines;D:\pyexamples\data.gdb\Water_Polygons"
Maximum_travel_distance = 800
Walk_value = 1
Base_value = 10
Output_cost_raster = r"D:\pyexamples\results.gdb\Walkable_Cost_Surface"
Processing_cell_size = 10
Snap_raster = r"D:\pyexamples\data.gdb\NLCD_2016"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation','LOGFILE  -  Record Process Steps Taken During Metric Calculation'"

arcpy.ATtILA.CWCR(Walkable_features,
                  Impassable_features,
		    	  Maximum_travel_distance,
			      Walk_value,
				  Base_value,
				  Output_cost_raster,
				  Processing_cell_size,
				  Snap_raster,
				  Select_options)

```

Create Walkability Cost Raster example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Created log file: workspace path\\filename
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
[yyyy-mm-dd hh:mm:ss] Using NLCD_2016's extent for geoprocessing steps.
[yyyy-mm-dd hh:mm:ss] Using NLCD_2016's spatial reference for geoprocessing steps: Albers_Conical_Equal_Area
[yyyy-mm-dd hh:mm:ss] Processing Walkability features
[yyyy-mm-dd hh:mm:ss] Converting Roads_Walkable to raster: cwcr_Walk_Raster_Line_0
[yyyy-mm-dd hh:mm:ss] Setting converted raster cell values to 1 where features exist. Everywhere else will be set to 10: cwcr_Walk_Raster_0
[yyyy-mm-dd hh:mm:ss] Impass Value = 80. Calculated as (Maximum walking distance / Processing cell size) rounded up to the nearest integer
[yyyy-mm-dd hh:mm:ss] Processing Impassable features
[yyyy-mm-dd hh:mm:ss] Merging line features from all input features: cwcr_Impass_Line_Merge_0
[yyyy-mm-dd hh:mm:ss] Converting cwcr_Impass_Line_Merge_0 to raster: cwcr_Impass_Raster_Line_0
[yyyy-mm-dd hh:mm:ss] Converting Water_Polygons to raster: cwcr_Impass_Raster_Polygon_0
[yyyy-mm-dd hh:mm:ss] Combining converted rasters and setting output cell values to 80 where features exist. Everywhere else will be set to 10: cwcr_Impass_Raster_0
[yyyy-mm-dd hh:mm:ss] Combining the Walkable raster with the Impassable raster
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Land Cover on Slope Proportions][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Neighborhood Proportions][Next]
***

[Page Top]: #create-walkability-cost-raster
[Previous]: <v3_Utility-Create-or-Modify-Land-Cover-Classification>
[Next]: <v3_Utility-Identify-Overlapping-Polygons>


