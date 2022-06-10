ATtILA for ArcGIS metrics are measurements of a component or components within the landscape, derived from combinations or overlays of data, which are used to characterize the composition and spatial configuration of those components in the landscape.&nbsp; A seminal work on metrics, which may be considered the genesis of ATtILA for ArcGIS, can be found in "*An Ecological Assessment of the United States Mid-Atlantic Region:&nbsp; A Landscape Atlas*" (Jones et al,1997). Many of the metrics originally conceived and developed for the atlas are included in ATtILA for ArcGIS.

There are four toolsets in the ATtILA for ArcGIS toolbox: 
* [**People in the Landscape**](#people-in-the-landscape)
* [**Landscape Characteristics**](#landscape-characteristics)
* [**Riparian Characteristics**](#riparian-characteristics)
* [**Utilities**](#utilities) 

Each toolset is comprised of several tools for calculating metrics. Input data varies depending on the tool being used, and the dialog box for each tool guides the user, step by step, through the acceptable input data types and formats. Help is available from within each tool's dialog box by clicking the Tool Help button. Additionally, each required dataset is described in detail in the tool-specific sections of this manual.

ATtILA for ArcGIS tools are extremely flexible and accept a wide range of data as input. Users are responsible for choosing data appropriate for their application or assessment.&nbsp; Spatial datasets are available from many sources, with a broad range of scales and spatial and thematic accuracy. There are numerous online clearinghouses that distribute many types of spatial data. Good places to start include the [Esri Data](<http://www.esri.com/data/data-maps/> "target=\"\_blank\"") Web site, the [Federal Geographic Data Committee's (FGDC) Geoplatform](<http://www.geoplatform.gov/resources> "target=\"\_blank\"") or the United States Geological Survey's (USGS) [National Map Viewer](<http://viewer.nationalmap.gov/> "target=\"\_blank\"").&nbsp; EPA's spatial data repository may be accessed through the [Geospatial Program](<www.epa.gov/geospatial/data.html> "target=\"\_blank\"") website. Datasets that cover the conterminous United States are available for download free of charge from these and other Internet sites. They are suitable for regional to national scale assessments. For local studies, higher resolution data is recommended, if available.

ATtILA for ArcGIS tools are not restricted to use of particular datasets, but can be run with any input dataset that matches the required dataset type as defined in the tool-specific sections of this manual.&nbsp; Again, ***it is the responsibility of the user to select datasets of the appropriate type, format, and resolution for the metric analysis being performed***.

## People in the Landscape

New text needed?

Human land uses and associated changes to land cover are one source of environmental stressors. For example, agriculture usually produces higher levels of nutrients like nitrogen and phosphorus than natural land cover. Excess export of nitrogen and phosphorus to streams leads to eutrophication of streams, lakes, bays, and other water bodies. Most of these nutrients come from non−point sources like animal waste from livestock operations and fertilizer applications on agricultural fields, golf courses, and residential lawns. Urban land uses increase the amount of impervious surfaces (roads, rooftops, parking lots, etc.), which increases the volume and force of precipitation runoff. Increased runoff leads to higher risk of flooding and also carries larger amounts of pollutants and sediment into surface waters.

Population density and change can be used to assess the potential magnitude of human impacts on the environment. Population growth can contribute to changes to land cover and landscape patterns, such as forest fragmentation, loss of interior forest, and increased impervious surface, which can put pressures on ecosystems. Looking at population change can be helpful in identifying reporting units experiencing high rates of growth, making them vulnerable to adverse impacts, or to analyze the history of land use changes in a region.

Roads are another type of human-related stressor.  Density of roads may be a surrogate for population density.  Roads near streams or other water bodies increase the potential for pollution from runoff.  Bridges or other stream crossing may alter the flow hydrology of streams as well as provide access points for dumping.

The Human Stressors toolset includes three metrics:

[Land Cover Coefficient Calculator](https://github.com/USEPA/ATtILA2/wiki/LandCoverCoefficientCalculator.md) encompasses the nutrient (nitrogen and phosphorus) loading and the impervious surface estimate metrics contained in an earlier release of ATtILA. For nitrogen (N), phosphorus (P), and impervious surface, coefficients for various land cover classes are applied (multiplied) to a grid of land cover.  Coefficient values based on literature reviews are included as default values for the default land cover classification schemes, but the user is free to alter these values to suit his/her individual assessment needs.  The user may also use a land cover classification other than the ones supplied with this release of ATtILA, which then requires the user to enter their own custom coefficients.  The land cover coefficient calculator may also be used for other custom purposes beyond land cover.  The only required input datasets are a grid with discrete values and a polygon theme of reporting units.  Custom coefficient values are also required if the default values are not to be used.
[Population Density Metrics](https://github.com/USEPA/ATtILA2/wiki/PopulationDensityMetrics.md) calculates the population count and density by reporting unit; it can also be used to calculate population change. Population density is reported as number of people per km2. Population change is reported as percentage change in population by reporting unit. The population change tool is quite versatile, like many of the metrics in ATtILA, and can be used beyond its stated purpose. For example, instead of selecting population counts from different time periods, the user could select fields containing counts of male and female members of a population at a given time. The POPCHG metric could then be used to show the percentage difference between the number of males and females for the given reporting unit. Another possible application would be to use ATtILA for ArcGIS to calculate the total area of a land cover class in a reporting unit for two different time periods. Using these two themes as inputs into the POPCHG metric, the user could then calculate the percentage change in the land cover type over the given time period.
[Road Density Metrics](https://github.com/USEPA/ATtILA2/wiki/RoadDensityMetrics.md) includes road density, roads crossing streams, and roads near streams metrics. The road density metrics require only an input reporting unit polygon theme and a line theme of roads, although any other line theme could be substituted. To calculate roads near streams and roads crossing streams in addition to road density, a line theme of streams is also required as an input.  Again, any line theme which makes sense for the analysis could be substituted.  For example, this metric could be used to assess the density of power lines or to determine the frequency of railroad tracks crossing roads.

## Landscape Characteristics

Natural land cover and anthropogenic land use have a profound effect on landscapes and environmental stressors.&nbsp; For example, cutting down forests reduces uptakes of nitrogen and other nutrients, disrupts habitats for various fauna, and exposes soils to increased runoff.&nbsp; Erosion may be further accelerated if the exposed area is on a slope.&nbsp; The proportions of various land cover/use types within a watershed can provide information about the expected condition of surface waters and aquatic habitats within that watershed.

The Landscape Characteristics toolset consists of four metric tools:

  * [**Core and Edge Metrics**](<https://github.com/USEPA/ATtILA2/wiki/Landscape-Characteristics#core-and-edge-metrics>) requires a reporting unit polygon layer and a land cover raster with an accompanying land cover classification scheme. Core and edge area metrics are commonly generated for forest cover (providing an indication of forest health) and for habitat suitability studies, but may be calculated for any land cover class or group of classes.&nbsp;
  * [**Land Cover Diversity**](https://github.com/USEPA/ATtILA2/wiki/Landscape-Characteristics#land-cover-diversity) requires a reporting unit polygon layer and a land cover raster. Diversity is an indicator of landscape composition and fragmentation. These indicators are influenced by two components − richness (number of different patch types present) and evenness (distribution of area among patch types). There are four diversity metrics available. H and H' are Shannon−Weiner diversity and Standardized Shannon−Weiner diversity, respectively, C is the Simpson index and S is simple diversity. More information on these, including the algorithms, is provided in the tool-specific section of this manual.
  * [**Land Cover on Slope Proportions**](https://github.com/USEPA/ATtILA2/wiki/Landscape-Characteristics#land-cover-on-slope-proportions) requires a reporting unit polygon layer, a land cover raster with an accompanying land cover classification scheme, and a slope raster. This tool produces a table of the percent of specified land cover types on slopes within each reporting unit. The slope raster may contain values in either percent or degrees. This tool is commonly used to calculate the amount of agriculture on steep slopes as an indicator of water quality. Steep slopes lead to higher runoff of water, soil and fertilizer and are susceptible to erosion.
  * [**Land Cover Proportions**] requires a reporting unit polygon layer and a land cover raster with an accompanying land cover classification scheme. This tool produces a table of the percent of specified land cover types within each reporting unit. This metric is the foundation for many landscape analyses, including assessment of condition.

***
***

### Core and Edge Metrics
#### Summary
Calculates the edge-to-area ratio within each reporting unit for selected land cover classes and creates an output table. Edge width is provided by the user.
#### Usage

* This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.
- ***NOTE:** This tool is resource-intensive in terms of both processing time and disk space#8202;**.** Processing time varies depending on the extent and resolution of the input* **Land cover grid**#8202;*, the number of reporting units, and the number of classes selected for processing. To minimize processing time, consider creating a new* **Reporting unit feature** *layer that does not include unwanted reporting units. Also select only the land cover classes in the* **Report metrics for these classes** *parameter that are important for analysis. This tool creates multiple interim rasters during processing which may consume considerable disk space in the Scratch Workspace. If the Scratch Workspace resides on a disk with limited disk space, the tool may fail during processing. To prevent this, consider changing the Scratch Workspace in Environments \> Workspace \> Scratch Workspace to a location with sufficient available disk space, or free up disk space on the disk in which the current Scratch Workspace resides to accommodate the interim rasters.*
* ***NOTE:** To ensure desired results, the* **Land cover grid** *must be in a projected coordinate systems with linear units of measure. *
* The **Reporting unit feature** is a zone dataset.&nbsp;
  * A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.&nbsp;
  * When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.
- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.
  * The **Reporting unit feature** must not contain overlapping polygons. When overlapping polygons exist, the vector to raster conversion assigns the value of the top-most polygon to any overlapping area, thereby erasing the areas of underlying zones and resulting in flawed metric calculations.
  * Use the [Identify Overlapping Polygons](<IdentifyOverlappingPolygons.md>) utility to determine if overlapping polygons exist and parse the reporting unit feature layer into two or more feature classes or shapefiles in which no features overlap.
  * To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.
  * If the extent of the **Reporting unit feature** is smaller than that of the **Land cover grid**, the user may wish to check the **Reduce land cover grid to smallest recommended size** option. This creates a temporary land cover raster with the processing extent equal to that of the **Reporting unit feature** to avoid unnecessary processing.
- The **Land cover classification scheme** must correspond to the **Land cover grid**.&nbsp;
  - Schemes for common land cover datasets are included with ATtILA for ArcGIS. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA for ArcGIS may be found in [Supplied Land Cover Classification Schemas](<SuppliedLandCoverClassificationS.md>).
  * In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file** (.xml). Refer to [Land Cover Classification](<Land Cover Classification>) for more information.
  * ***NOTE:** When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. *
- **Edge width** must be an integer value measuring the number of grid cells. For example, if the **Land cover grid** is at 30-meter cell resolution, an **Edge width** of five (5) would result in a width of (30 X 5) = 150 meters.
* Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, a dBASE Table, or an INFO Table.
  - ***NOTE:** For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.
  - When saving as an INFO Table, no extension is necessary for the **Output table** name. INFO tables may not be saved in a file geodatabase. A new directory in the output directory called "info" is automatically created in which the INFO tables are stored. INFO tables have limited portability, so it is recommended that output not be saved as an INFO Table if data sharing is important.
- The user may elect to [Add Quality Assurance Fields](<CoreandEdgeMetrics2.md>) and/or [Retain Intermediate Layers Generated During Metric Processing](<CoreandEdgeMetrics1.md>).
  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:
    * When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.
    * When ouput is saved as a dBASE Table or an INFO Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.
* Output field names are taken from the class element's caemField attribute in the specified **Land cover classification file**. If the caemField attribute is not provided, the following naming scheme applies (Refer to [Classes Element](<ClassesElement.md>) in [ATtILA's LCC XML Document](<ATtILAsLCCXMLDocument.md>) for general information, or the individual **Land cover classification file** for details):&nbsp;
  * \[class\]\_E2A\[edge width\] - The edge-to-area ratio for the land cover class within the reporting unit (e.g. "for\_E2A5" is the name of the field for the edge-to-area ratio metric for the NLCD "Forest" class when a five-cell edge width is used).
  * ***NOTE:** The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes.***
  * ***NOTE:** Output field names can be altered by [editing*](<CreateorModifyLandCoverClassific.md>) *the **Land cover classification file**.*
* To describe the amounts of core and edge within each reporting unit for each selected land cover class, two ancillary fields are provided in the **Output table**. These field names follow a naming scheme which involves class abbreviations. Refer to the Classes section of [ATtILA's LCC XML Document](<ATtILAsLCCXMLDocument.md>) for general information, or the individual **Land cover classification file** for details. The ancillary field names in this **Output table** are as follows:
  * \[class\]\_COR\[edge width\] - The percent of the reporting unit comprised of core cells for the land cover class (e.g. "nat\_COR7" is the name of the field for the percent core metric for the NLCD "All natural land use" class when a seven-cell edge width is used).
  * \[class\]\_EDG\[edge width\] - The percent of the reporting unit comprised of edge cells for the land cover class (e.g. "hrbt\_EDG3" is the name of the field for the percent edge metric for the NLCD "All Herbaceous" class when a three-cell edge width is used).

#### Syntax
CAEM (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Edge\_width, Output\_table, {Processing\_cell\_size}, {Snap\_raster}, Select\_options, {Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size})&nbsp;

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.&nbsp; It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which core and edge area metrics will be derived within each Reporting unit feature. The class input must be an integer raster layer. | Raster Layer |
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option. The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA: {DATASET NAME} ALL - includes all land cover types in the grid with no exclusions. {DATASET NAME} LAND - excludes non-terrestrial land cover types. | String |
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes. Pathname is automatically filled when a default scheme is selected. | File |
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing. Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | String |
| Edge\_width | The width of the edge, measured in number of grid cells.&nbsp; The input must be an integer value. | Long |
| Output\_table | The output reporting unit metrics table to be created. It is recommended that the Output table be saved within a file geodatabase. | Table |
| Processing\_cell\_size (optional) | The Processing cell size for the zonal operation. The default Processing cell size is the cell size of the input raster land cover data.&nbsp; Optionally, the user may select a different cell size. | Analysis cell size |
| Snap\_raster (optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing. The default Snap raster is the Land cover grid. | Raster Layer |
| Select\_options | Three tool options are available to provide additional information: Add Quality Assurance Fields -&nbsp; Adds area fields to the Output table to facilitate quality assurance checking. Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected. Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete. | Multiple Value |
| Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size (optional) | Specifies whether the Land cover grid extent will be clipped to that of the Reporting unit feature layer during processing. false - The Land cover grid will not be clipped. This is the default. true - The Land cover grid will be clipped. This option may save processing time if the Land cover grid extent is larger than the extent of the Reporting unit feature layer. | Boolean |

#### Intermediate Files Retained
* **caem\_Raster\[class name\]\[edge width\]\* raster** - Rasters created for each class selected in the "Report metrics for these classes" parameter of the tool, with reclassed values corresponding to the following scheme: 1 - Excluded, 2 - Other, 3 - Edge, 4 - Core. The names of the intermediate rasters have the prefix "caem\_Raster" followed by the land cover class abbreviation, the edge width, and another number (e.g. caem\_Rasterfor30, caem\_Rasterwtlt30, caem\_Rasterfor31, etc.). The final number in the file name is added when the raster is saved in order to give each raster a unique name when the tool is executed more than once with results saved to the same output location.
* **caem\_TabArea\[class name\]\[edge width\]\* table** - A table of areas corresponding to the values in the caem\_Raster\* within each reporting unit. The name of the intermediate table has the prefix "caem\_TabArea" followed by the land cover class abbreviation, the edge width, and another number (e.g. caem\_TabAreafor30, caem\_TabAreawtlt30, caem\_TabAreafor31, etc.). The suffix corresponds to the suffix in the caem\_Raster\*, and, like the raster suffix, is added to give each table a unique name when multiple classes are selected in the tool and when the tool is executed more than once with results saved to the same output location.

#### Fields Added

* **CAEM\_OVER** - The percent raster overlap between the rasterized Reporting unit feature layer and the Land cover grid for each reporting unit when both are in the same coordinate system.
* **CAEM\_TOTA** - The total raster zonal area for each reporting unit (zone) after the Reporting unit feature layer has been rasterized.&nbsp;
* **CAEM\_EFFA** - The effective raster area of each reporting unit (zone) after excluded classes have been removed.&nbsp;
* **CAEM\_EXCA** - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the Land cover classification scheme.

### Land Cover Diversity
#### Summary
Calculates land cover diversity within each reporting unit and creates an output table. Metrics include Shannon-Weiner index, standardized Shannon-Weiner index, Simpson's index, and simple diversity.

Diversity metrics quantify landscape composition. These metrics are influenced by two components − richness, the number of different patch types present, and evenness, the distribution of area among the patch types. The four diversity metrics calculated in this tool are:

  * Shannon-Weiner index (H) - a measure of the diversity of land cover types throughout the reporting unit. The index value increases with the number of land cover types in the reporting unit.

    ![LCD_Formula_H](https://user-images.githubusercontent.com/35736294/172373993-7a32c361-e5f6-4cb2-983d-b6622d64714b.png)

  * Standardized Shannon-Weiner index (H') - standardizes the Shannon-Weiner index to account for the variety of distinct land cover classes present in the reporting unit.

    ![LCD_Formula_HPrime](https://user-images.githubusercontent.com/35736294/172378340-f897762f-4827-4465-83c4-be5a2ac1c7e6.png)

  * Simpson's index (C) - a measure of the evenness of the distribution of land cover classes throughout the reporting unit. Simpson's index is most sensitive to the presence of common land cover types. Simpson's index values range from 0 to 1, with 1 representing perfect evenness of all land cover types.

    ![LCD_Formula_C](https://user-images.githubusercontent.com/35736294/172378759-af10d090-eb55-4d9d-89e8-6cc7160c26b4.png)

  * Simple diversity (S) - a count of the number of distinct land cover classes present in the reporting unit.

    ![LCD_Formula_S](https://user-images.githubusercontent.com/35736294/172378655-82bd5c12-940d-42cc-b7c0-d8d591322b24.png)

  * For all of the above,
    * *m* = the number of different land cover types in the reporting unit
    * P*i* = the proportion of the reporting unit comprised of land cover type *i*

#### Usage

* This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.
- The **Reporting unit feature** is a zone dataset.
  - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.&nbsp;
  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.
* As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.
  - The **Reporting unit feature** must not contain overlapping polygons. When overlapping polygons exist, the vector to raster conversion assigns the value of the top-most polygon to any overlapping area, thereby erasing the areas of underlying zones and resulting in flawed metric calculations.
  - Use the [Identify Overlapping Polygons](<IdentifyOverlappingPolygons.md>) utility to determine if overlapping polygons exist and parse the reporting unit feature layer into two or more feature classes or shapefiles in which no features overlap.
  - To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.
  - If a disparity exists between the extents of the **Reporting unit feature** and the **Land cover grid**, the user may wish to set the Extent in Environment Settings \> Processing Extent to the smaller of the two to avoid unnecessary processing.
- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, a dBASE Table, or an INFO Table.
  * ***NOTE:** For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*
  * When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.
  * When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.
  * When saving as an INFO Table, no extension is necessary for the **Output table** name. INFO tables may not be saved in a file geodatabase. A new directory in the output directory called "info" is automatically created in which the INFO tables are stored. INFO tables have limited portability, so it is recommended that output not be saved as an INFO Table if data sharing is important.
* The user may elect to [Add Quality Assurance Fields](<LandCoverDiversity2.md>)&nbsp; and/or [Retain Intermediate Layers Generated During Metric Processing](<LandCoverDiversity1.md>).
  * Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:
    - When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.
    - When ouput is saved as a dBASE Table or an INFO Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.
- Field names in the **Output table** are as follows:
  - H - The Shannon-Weiner index metric for the reporting unit.
  - H\_Prime - The Standardized Shannon-Weiner index metric for the reporting unit.
  - C - The Simpson's index metric for the reporting unit.
  - S - The simple diversity metric for the reporting unit.

#### Syntax
LCD (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Output\_table, {Processing\_cell\_size}, {Snap\_raster}, Select\_options)

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.&nbsp; It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes upon which diversity metrics will be derived within each Reporting unit feature. The class input must be an integer raster layer. | Raster Layer |
| Output\_table | The output reporting unit metrics table to be created. It is recommended that the Output table be saved within a file geodatabase. | Table |
| Processing\_cell\_size (optional) | The Processing cell size for the zonal operation. The default Processing cell size is the cell size of the input raster land cover data.&nbsp; Optionally, the user may select a different cell size. | Analysis Cell Size |
| Snap\_raster (optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing. The default Snap raster is the Land cover grid. | Raster Layer |
| Select\_options | Two tool options are available to provide additional information: Add Quality Assurance Fields -&nbsp; Adds area fields to the Output table to facilitate quality assurance checking. Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete. | Multiple Value |

#### Credits
Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal, 27*, 379-423.
Simpson, E. H. (1949). Measurement of diversity. *Nature,* 163, 4148, 688-688.

#### Environments
Current Workspace, Scratch Workspace, Output Coordinates same as input, Processing extent min of inputs,

#### Intermediate File Retained
* **lcd\_TabArea\* table** - A table of areas corresponding to the values in the Land cover raster within each reporting unit. The name of the intermediate table has the prefix "lcd\_TabArea" followed by a number (e.g. lcd\_TabArea0, lcd\_TabArea1, lcd\_TabArea2, etc.). The number suffix is added when the table is saved in order to give each successive table a unique name when the tool is executed more than once and results saved to the same output location.

#### Fields Added
* **LCD\_OVER** - The percent overlap between the Reporting unit feature layer and the Land cover grid for each reporting unit.

### Land Cover on Slope Proportions
#### Summary
Calculates percentages of land cover types on slopes greater than a specified threshold value within reporting unit polygons and creates an output table.

#### Usage
* This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit land cover calculations to only selected reporting unit polygons is not supported in this release.
* ***NOTE:** To ensure desired results, the* **Land cover grid** *must be in a projected coordinate systems with linear units of measure. *
* The **Reporting unit feature** is a zone dataset.&nbsp;
  * A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone.&nbsp;
  * When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**.
- As the **Reporting unit feature** is a vector dataset, ArcGIS will perform a vector to raster conversion during processing.
  * The **Reporting unit feature** must not contain overlapping polygons. When overlapping polygons exist, the vector to raster conversion assigns the value of the top-most polygon to any overlapping area, thereby erasing the areas of underlying zones and resulting in flawed metric calculations.
  * Use the [Identify Overlapping Polygons](<IdentifyOverlappingPolygons.md>) utility to determine if overlapping polygons exist and parse the reporting unit feature layer into two or more feature classes or shapefiles in which no features overlap.
  * To better control the vector to raster conversion, the tool defaults the **Snap raster** and the **Processing cell size** to that of the **Land cover grid**. These may be changed from within the tool.
  * If the extent of the **Reporting unit feature** is smaller than that of the **Land cover grid**, the user may wish to check the **Reduce land cover grid to smallest recommended size** option. This creates a temporary land cover raster with the processing extent equal to that of the **Reporting unit feature** to avoid unnecessary processing.
* The **Land cover classification scheme** must correspond to the **Land cover grid**.&nbsp;
  * Schemes for common land cover datasets are included with ATtILA for ArcGIS. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA for ArcGIS may be found in [Supplied Land Cover Classification Schemas](<SuppliedLandCoverClassificationS.md>).
  * In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file** (.xml). Refer to [Land Cover Classification](<LandCoverClassification.md>) for more information.
  * ***NOTE:** When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. *
* The **Slope grid** may contain slope values measured in either percent or degrees. Enter the **Slope threshold** value in the same units of measure as the **Slope grid** to analyze land cover proportions on slopes equal to or greater than the threshold value.
* Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, a dBASE Table, or an INFO Table.
  - ***NOTE:** For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.*
  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.
  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.
  - When saving as an INFO Table, no extension is necessary for the **Output table** name. INFO tables may not be saved in a file geodatabase. A new directory in the output directory called "info" is automatically created in which the INFO tables are stored. INFO tables have limited portability, so it is recommended that output not be saved as an INFO Table if data sharing is important.
- The user may elect to [Add Quality Assurance Fields](<LandCoveronSlopeProportions2.md>), [Add Area Fields](<LandCoveronSlopeProportions3.md>) and/or [Retain Intermediate Layers Generated During Metric Processing](<LandCoveronSlopeProportions1.md>).
  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations:
    * When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase.
    * When ouput is saved as a dBASE Table or an INFO Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the **Output table.** Intermediate products are placed in the attilaScratchWorkspace file geodatabase.
* Output field names are taken from the class element's lcspField attribute in the specified **Land cover classification file**. If the lcspField attribute is not provided, the following naming scheme applies (Refer to [Classes Element](<ClassesElement.md>) in [ATtILA's LCC XML Document](<ATtILAsLCCXMLDocument.md>) for general information, or the individual **Land cover classification file** for details):&nbsp;
  * \[class\]SL\[slope threshold\] - The percent of the reporting unit occupied by the land cover class on slopes that are equal to or exceed the Slope threshold (e.g. "forSL9" is the name of the field for the metric representing the percent of NLCD "Forest" class on land at or above a threshold slope value of 9 within the reporting unit).
  * ***NOTE:** The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes.***
  * ***NOTE:** Output field names can be altered by [editing*](<CreateorModifyLandCoverClassific.md>) *the **Land cover classification file**.*

#### Syntax
LCOSP (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Slope\_grid, Slope\_threshold, Output\_table, {Processing\_cell\_size}, {Snap\_raster}, Select\_options, {Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size})&nbsp;

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.&nbsp; It may be an integer or a string data type. | Field |
| Land\_cover\_grid | The raster dataset representing land cover classes to be summarized within each Reporting unit feature. The grid input must be an integer raster layer. | Raster Layer |
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option. The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA: {DATASET NAME} ALL - includes all land cover types in the grid with no exclusions. {DATASET NAME} LAND - excludes non-terrestrial land cover types. | String |
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes. Pathname is automatically filled when a default scheme is selected. | File |
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing. Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | String |
| Slope\_grid | The raster dataset representing slope. The value units may be in either percent or degrees. | Raster layer |
| Slope\_threshold | The slope value at or above which land cover proportion metrics are to be derived. Threshold value must be in the same units of measure as the Slope grid. | Double |
| Output\_table | The output reporting unit metrics table to be created. It is recommended that the Output table be saved within a file geodatabase. | Table |
| Processing\_cell\_size (optional) | The Processing cell size for the zonal operation. The default Processing cell size is the cell size of the input raster land cover data.&nbsp; Optionally, the user may select a different cell size. | Analysis cell size |
| Snap\_raster (optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing. The default Snap raster is the Land cover grid. | Raster Layer |
| Select\_options | Three tool options are available to provide additional information: Add Quality Assurance Fields -&nbsp; Adds area fields to the Output table to facilitate quality assurance checking. Add Area Fields for All Land Cover Classes - Adds fields to the Output table that includes the areas of each land cover class and combination class selected. Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate table and/or raster that is normally deleted after processing is complete. | Multiple Value |
| Reduce\_land\_cover\_grid\_to\_smallest\_recommended\_size (optional) | Specifies whether the Land cover grid extent will be clipped to that of the Reporting unit feature layer during processing. false - The Land cover grid will not be clipped. This is the default. true - The Land cover grid will be clipped. This option may save processing time if the Land cover grid extent is larger than the extent of the Reporting unit feature layer. | Boolean |

#### Credits
There are no credits for this item.

#### Environments
Current Workspace, Scratch Workspace, Output Coordinates same as input, Processing extent min of inputs,

#### Intermediate Files Retained
* **lcosp\_\[Land cover grid name\]\* raster** - A land cover raster that is the result of checking the "Reduce land cover grid to smallest recommended size" optional checkbox in the tool dialog. This raster is created by limiting the Land cover grid to the extent of the Reporting unit feature layer. The name of the intermediate raster has the prefix "lcosp\_" followed by the name of the Land cover grid, then appended with a number (e.g. lcosp\_NLCD060, lcosp\_FLAGAP0, lcosp\_CCAP1, etc.). The number at the end of the intermediate raster name is added when the raster is saved in order to give each successive raster a unique name when the tool is executed more than once and the results are saved to the same output location.
* **lcosp\_RasterSL\[slope threshold\]\* raster** - A land cover raster resulting from the overlay between all Land cover grid cells and Slope grid cells that do not meet the Slope threshold. Land cover cells in overlay areas are reclassed with a new value that is outside of the range of valid class values as recognized by the Land cover classification file. The processes involved in creating this raster are as follows:
1) &nbsp;
   1) Examine the values in both the Land cover grid and the Land cover classification file to determine which has the highest high value.
   1) Calculate a new value by adding one (1) to the higher of the two high values. For example, if the high value in the input grid is 95 and the high value in the classification file is 99, the calculated value for cells meeting the Slope threshold is (99+1) = 100 in the new intermediate raster.
   1) Create a new raster that assigns this new value to all cells that are below the slope threshold. Retain all other land cover cell values.
   1) Name the intermediate raster "lcosp\_RasterSL\[slope threshold\]\*" where "\[slope threshold\]" is the input slope threshold and " \* " is a sequential number added when the raster is saved in order to give each successive raster a unique name when the tool is executed more than once and results saved to the same output location (e.g. lcospRaster0SL7, lcospRaster1SL7, lcospRaster0SL9, etc.).

The purpose of this intermediate raster product in the Land Cover on Slope Proportions tool is to exclude land cover cells that do not meet the threshold slope from metric calculations. The tool uses this raster to calculate the proportion of each reporting unit that is covered by each valid land cover type on slopes that meet or exceed the threshold slope.

* **lcospTabArea\* table** - A table of areas corresponding to the values in the intermediate raster within each reporting unit. Areas with reclassed values that do not meet the Slope threshold are included. The name of the intermediate table has the prefix "lcospTabArea" followed by a number (e.g. lcospTabArea0, lcospTabArea1, lcospTabArea2, etc.). As with the intermediate raster, the number at the end of the intermediate table name is added when saving to create a unique name.

#### Fields Added

* **LCOSP\_OVER** - The percent overlap between the Reporting unit feature layer and the Land cover grid for each reporting unit.
* **LCOSP\_TOTA** - The total raster zonal area for each reporting unit (zone) after the Reporting unit feature layer has been rasterized.&nbsp;
* **LCOSP\_EFFA** - The effective raster area of each reporting unit (zone) after excluded classes have been removed.&nbsp;
* **LCOSP\_EXCA** - The raster area of the excluded classes within each reporting unit (zone) based on exclusions in the Land cover classification scheme.

* **\[class\]SL\[slope threshold\]\_A** - The area of the rasterized reporting unit occupied by the land cover class on slopes that are equal to or exceed the Slope threshold (e.g. "forSL9\_A" is the name of the field for the metric representing the area of NLCD "Forest" class on land at or above a threshold slope value of 9 within the reporting unit).


## Riparian Characteristics

Riparian zones, i.e., the areas adjacent to streams and associated waterbodies, provide critical habitat areas and play an important role in determining or preserving surface water quality.&nbsp; While all of the land area within a watershed may contribute pollutants via runoff, the effect of more distant (from stream) areas may be mitigated along the transport path. However, there is little or no mitigation of nutrient or soil runoff from stream side areas.&nbsp; Thus these buffer areas along streams may have a greater impact upon water quality.&nbsp; Conversely, conservation of riparian buffers may help to preserve good water quality.

The Riparian Characteristics toolset consists of three metrics. Two of the metrics in this toolset are directly related to riparian characteristics:

  * [**Riparian Land Cover Proportions**](<RiparianLandCoverProportions.md>) is similar to the Land Cover Proportions metric in the Landscape Characteristics toolset except that the results are calculated only for the buffer area around streams instead of over the whole reporting unit.&nbsp; Required inputs include a polygon reporting unit feature, a land cover grid, and one or more vector/polygon stream features.&nbsp; The width of the buffer is defined by the user; typical values include a distance equal to the land cover grid cell size (or a multiple thereof) or a value from a legal definition of riparian zone.&nbsp; A land cover classification scheme is also required; several popular classification schemes are supplied (see section Supplied Land Cover Classification Schemes) or, optionally, the user may define a custom classification scheme.
  * [**Stream Density Metrics**](<StreamDensityMetrics.md>) produces an output table, calculated as total stream length divided by total reporting unit area, with an option to calculate density separately by stream order.&nbsp; Required inputs are a polygon reporting unit feature and a vector stream feature.


The third metric contained in this toolset is not designed exclusively for riparian characteristics, but is included here as it uses the buffer concept employed in the Riparian Land Cover Proportions metric:

  * [**Sample Point Land Cover Proportions**](<SamplePointLandCoverProportions.md>) produces an output table of the land cover proportions within a user-specified distance around a point or set of points.&nbsp; Required inputs include a polygon reporting unit feature, a land cover grid, and feature containing the point(s) of interest.&nbsp; Other required inputs include a buffer distance and a land cover classification scheme, as described above. One use of this metric is to determine the land cover proportions within the immediate area surrounding a sampling point.&nbsp; For example, using this metric on a set of water quality sampling station locations and a reporting unit consisting of the catchment areas to those sampling points will provide an output of land cover proportions within an upslope "wedge" of the sampling points; the downslope remainder of the buffer circle is eliminated because it falls outside the reporting unit.

## Utilities
