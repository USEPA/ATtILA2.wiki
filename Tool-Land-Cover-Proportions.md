# Land Cover Proportions
## Summary
Calculates percentages of selected land cover types within reporting unit polygons and creates an output table.

Optionally, per capita area of selected land cover types within each reporting unit may also be reported (square meters of land cover class per person).

## Usage

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.

- The **Reporting unit feature** is a zone dataset.

  - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.
  
  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.

- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.
  
  - To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.
  
  - If a large size disparity exists between the extents of the **Reporting unit feature** and the **Land cover grid**, the user may wish to set the Extent in Environment Settings \> Processing Extent to the smaller of the two to avoid unnecessary processing.  

- If the **Reporting unit feature** has overlapping features, the zonal analysis will be performed for each individual feature.

- If a feature in the **Reporting unit feature** zone data does not overlap any cell centers in the secondary class rasters (e.g.,**Land cover grid**), those zones will not get converted to the internal zone raster. As a result, those zones will not be represented in the **Output table**. 

- The **Land cover classification scheme** must correspond to the **Land cover grid**.
  
  - Schemes for common land cover datasets are included with ATtILA for ArcGIS. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA for ArcGIS may be found in [Supplied Land Cover Classification Schemas](<SuppliedLandCoverClassificationS>).
  
  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file** (.xml). Refer to [Land Cover Classification](<Land-Cover-Classification>) for more information.
  
  - ***NOTE**: When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit.*

- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.
  
  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*
  
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.
  
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.
  
- When the optional **PER CAPITA** (square meters of land cover type per individual) is checked, the tool allows the user to select a **Population raster or polygon feature** and a corresponding **Population field**.  

  - The **Population raster or polygon feature** will allow you to choose either a raster, or a polygon feature.

    - When choosing a raster, this tool assumes the grid cell value to be the population count for the grid cell.

    - When choosing a polygon feature, this tool assumes that population is distributed evenly throughout each feature polygon. The tool apportions population by area weighting. For example, if 50% of a population polygon is within a reporting unit, the tool will assign 50% of the value in the polygon's **Population field** to that reporting unit. Caution should be exercised when population polygons do not have even population distributions as this could result in an overweighting or underweighting of population when the tool performs the apportionment. Generally, greater accuracy will be achieved if the population polygons are smaller than the smallest **Reporting unit feature** polygons.

    - ***NOTE**: The **Population field** dropdown is only available when the **Population raster or polygon feature** is a polygon feature.*

    - ***Note**: The **Population field** will default to 'Value' when the **Population raster or polygon feature** is an integer grid.* 

    - ***Note**: The **Population field** will be empty when the **Population raster or polygon feature** is a non-integer grid.*
  
- The user may elect to [Add Quality Assurance Fields](#quality-assurance-fields), [Add Area Fields](#area-fields) and/or [Retain Intermediate Layers Generated During Metric Processing](#intermediate-files).
  
  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:
    
	- When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.
    
	- When ouput is saved as a dBASE Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.

- Field names in the **Output table** follow this naming scheme: 

  - For default tool settings (e.g. no optional settings selected):
  
    - Output field names are taken from the class element's lcpField attribute in the specified **Land cover classification file**. If the lcpField attribute is not provided, the following naming scheme applies (Refer to ATtILA's [User Manual](<Home>) under [Classes Element](<LCC-XML-Document-Classes-Element>) in the [ATtILA's LCC XML Document](<LCC-XML-Document>) section for general information, or the individual **Land cover classification file** for details):  
	
	  - 'p'+\[class Id\] - The percent of the non-excluded reporting unit occupied by the land cover class.

      - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes**.*  
	  
	  - ***NOTE**: Output field names can be altered by editing the **Land cover classification file**.*
	  
	- When the **PER CAPITA** option is selected:  
	
	  - \[output field name\]+'\_PC' - The area (m²) per person of the land cover class by reporting unit. 

- Output field names are taken from the class element's lcpField attribute in the specified **Land cover classification file**. If the lcpField attribute is not provided, the following naming scheme applies (Refer to [Classes Element](<LCC-XML-Document-Classes-Element>) in [ATtILA's LCC XML Document](<LCC-XML-Document>) for general information, or the individual **Land cover classification file** for details):
  
  - 'p'+\[class Id\] - The percent of the non-excluded reporting unit occupied by the land cover class
  
  - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes.***
  
  - ***NOTE**: Output field names can be altered by [editing](<Utility-Create-or-Modify-Land-Cover-Classification>) the **Land cover classification file**.*

## Syntax

LCP (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Output\_table, {Processing\_cell\_size}, {Snap\_raster}, Select\_options)

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which core and edge area metrics will be derived within each Reporting unit feature.<br><br> The class input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Processing\_cell\_size (optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis cell size |  
| Snap\_raster (optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options | Three tool options are available to provide additional information:<br><br> <ul> <li>Add Quality Assurance Fields - Adds area fields to the Output table to facilitate quality assurance checking.</li> <li>Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected.</li> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete.</li> </ul> | Multiple Value |  

## Additional Options
- **Retain Intermediate Layers Generated During Metric Calculation**
  - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final too output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the order they are generated:
    - lcpTabArea\* table - A table of areas corresponding to the values in the Land cover raster within each reporting unit. The name of the intermediate table has the prefix "lcpTabArea" followed by a number (e.g. lcpTabArea0, lcpTabArea1, lcpTabArea2, etc.). The number suffix is added when the table is saved in order to give each successive table a unique name when the tool is executed more than once and results saved to the same output location.

- **Add Quality Assurance Fields**
  - LCP_OVER - The percent overlap between the Reporting unit feature layer and the Land cover grid for each reporting unit.
  - LCP_TOTA - The total raster zonal area for each reporting unit (zone) after the Reporting unit feature layer has been rasterized. 
  - LCP_EFFA - The effective raster area of each reporting unit (zone) after excluded classes have been removed. 
  - LCP_EXCA - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the Land cover classification scheme.  

- **Add Area Fields**
  - Choosing **AREAFIELDS** adds area fields for all selected land cover classes. The field naming conventions is dependent on whether an lcpField is provided in the :

    - \[lcpField\]\_A - The area of the rasterized reporting unit occupied by the land use class.

    - p\[class\]\_A - The area of the rasterized reporting unit occupied by the land cover class (e.g. "pfor_A" is the name of the field for the metric representing the area of NLCD "Forest" class within the reporting unit).

## Tool Messages (Example)

- Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
- Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
- Intermediates are stored in this directory: workspace path
- Time: yyyy-mm-dd hh:mm:ss Constructing the ATtILA metric output table
- Time: yyyy-mm-dd hh:mm:ss Generating a zonal tabulate area table
- Time: yyyy-mm-dd hh:mm:ss Calculating population within each reporting unit
- Time: yyyy-mm-dd hh:mm:ss Processing the tabulate area table and computing metric values
- Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#land-cover-proportions)

