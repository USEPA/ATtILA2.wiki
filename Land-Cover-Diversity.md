### Summary
Calculates land cover diversity within each reporting unit and creates an output table. Metrics include Shannon-Weiner index, standardized Shannon-Weiner index, Simpson's index, and simple diversity.

Diversity metrics quantify landscape composition. These metrics are influenced by two components - richness, the number of different patch types present, and evenness, the distribution of area among the patch types. The four diversity metrics calculated in this tool are:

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

### Usage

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

### Syntax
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

### Credits
Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal, 27*, 379-423.
Simpson, E. H. (1949). Measurement of diversity. *Nature,* 163, 4148, 688-688.

### Environments
Current Workspace, Scratch Workspace, Output Coordinates same as input, Processing extent min of inputs,

### Intermediate File Retained
* **lcd\_TabArea\* table** - A table of areas corresponding to the values in the Land cover raster within each reporting unit. The name of the intermediate table has the prefix "lcd\_TabArea" followed by a number (e.g. lcd\_TabArea0, lcd\_TabArea1, lcd\_TabArea2, etc.). The number suffix is added when the table is saved in order to give each successive table a unique name when the tool is executed more than once and results saved to the same output location.

### Fields Added
* **LCD\_OVER** - The percent overlap between the Reporting unit feature layer and the Land cover grid for each reporting unit.


[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#summary)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#summary)

***
