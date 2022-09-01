# Facility Land Cover Views  

## Summary  

Counts the number of facilities in each reporting unit polygon that have less than a certain percentage of selected land cover classes within a given distance and creates an output table. The percentage threshold value and buffer distance are provided by the user.  


## Usage  

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit metric calculations to only selected reporting unit polygons is not supported in this release. 

- The **Reporting unit feature** is a zone dataset. 

   - A zone is defined as all areas in the input that have the same value. The areas do not have to be contiguous. The term "value" in this definition refers to the unique values in the **Reporting unit ID field**. Therefore, all polygons with the same reporting unit ID are treated as a single zone. 

  - When more than one polygon has the same reporting unit ID, the areas for each polygon are combined and metrics are reported as a single record in the **Output table**. 

  - ***NOTE**: Reporting units without overlapping data in the secondary inputs (e.g., land cover grid), may be excluded from the **Output table**.*  
  
- ***WARNING:** If a feature in the **Reporting unit feature** zone data does not overlap any cell centers of the **Land cover grid** class raster, those zones will not get converted to the internal zone raster. As a result, those zones will not be represented in the output.* 

- The tool buffers a copy of the points in the **Facility feature** and uses Tabulate Area to calculate the percentage of the buffer area that is a selected land cover class. Tabulate Area performs a vector to raster conversion of the buffer area to use as zones for its operation. Results may vary depending on the settings of the Raster Analysis Cell Size and Snap Raster Environment settings

  - To better control the vector to raster conversion, the tool defaults the Snap raster and the Processing cell size to that of the **Land cover grid**. These may be changed from within the tool. 

  - If a significant disparity exists between the extents of the **Reporting unit feature** and the **Land cover grid**, the user may wish to set the Extent in Environment Settings \> Processing Extent to the smaller of the two to avoid unnecessary processing. 

- The **Land cover classification scheme** must correspond to the Land cover grid. 

  - Schemes for common land cover datasets are included with ATtILA. Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD 2001 ALL vs. NLCD 2001 LAND). Schemes designated as "ALL" include all land cover classes in the metric calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded. More information about each of the classification schemes supplied with ATtILA may be found in [Supplied Land Cover Classification Schemas](<Supplied-Land-Cover-Classification-Schemas>) section of the [User Manual](<Home>). 

  - In addition to the common land cover schemes, the tool permits a user-defined land cover classification scheme to be used by specifying a **Land cover classification file** (.xml). Refer to [Land Cover Classification](<Land-Cover-Classification>) in the [User Manual](<Home>) for more information. 

  - ***NOTE**: When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. For example, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit.* 

- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table. 

  - ***NOTE**: For most consistent results, it is highly recommended that tool output be saved to a file geodatabase.* 

  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase. 

  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase. 

- In **Additional Options**, the user may elect to Retain Intermediate Layers Generated During Metric Processing. 

  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations: 

    - When output is saved as a File Geodatabase Table, intermediate products are placed in the same file geodatabase. 

    - When output is saved as a dBASE Table, a file geodatabase named "attilaScratchWorkspace" is automatically generated in the same output location specified for the Output table. Intermediate products are placed in the attilaScratchWorkspace file geodatabase. 

- Generated intermediate layers produced are:

  - flcv\_Facility - Copy of the **Facility feature** with all but the OBJECTID and Shape fields removed.

  - flcv\_FacilityRUID - Copy of the flcv\_Facility feature with the overlying **Reporting unit feature**'s ID attached via Identity. A facility point that occurs in overlapping **Reporting Unit feature** areas will produce a separate output feature for each of the Reporting unit features it occurs in.

  - flcv\_ViewBuffer - flcv\_FacilityRUID feature buffered to the **View radius**. The attribute table will contain fields for the **Reporting unit feature** ID, the buffer distance (**View radius**), and a field named, 'ORIG\_FID'. The ORIG\_FID is used as a unique identifier for future operations to tag each facility/reporting unit combination.

  - flcv\_TabArea - Tabulate Area output table using flcv\_ViewBuffer's ORIG\_FID field as the zone identifier and the **Land cover grid** as the raster to be summarized.

  - flcv\_ViewLCP - Table containing the percentage of each facility's view buffer area composed of selected land cover classes. Additional fields in the attribute table include FLCV\_TOTA, FLCV\_EFFA, FLCV\_EXCA, and a separate field for each selected land cover class named, \[class\]\_Below.

    - FLCV\_TOTA is the sum of the **Land cover grid** cell areas within the **View radius**.

    - FLCV\_EFFA is the sum of the **Land cover grid** cell areas within the **View radius** that are not marked as "Excluded' in the **Land cover classification scheme** XML file.

    - FLCV\_EXCA is the sum of the **Land cover grid** cell areas within the **View radius** that are marked as "Excluded' in the **Land cover classification scheme** XML file.

    - \[class\]\_Below is a binary field where land cover class percentage below **View threshold** = 1, and land cover class percentage at or above **View threshold** = 0.

  - flcv\_ViewLCP\_RUID - The flcv\_ViewLCP table with the **Reporting unit feature ID field** attached. The ID was obtained by a join with the flcv\_FacilityRUID table and the common 'ORIG\_FID' field.

  - flcv\_ViewStats - Summary Statistics output table where each \[class\]\_Below field in the flcv\_ViewLCP\_RUID table is summed by Reporting unit feature ID.

  ***NOTE**: All filenames, with the exception of flcv\_TabArea, will  end in the string, '###\_X', where ### is the supplied **View radius**, and X is a generated incremental number to provide a unique filename. Flcv\_TabArea will not have the **View radius** in its filename.*

- Field names in the **Output table** follow this naming scheme: 

  - [class]\_Low[view threshold] - The number of facilities in the reporting unit with percentages of the selected land cover class below the **View threshold** value in facility's buffer area. For example, values in a field named "for\_25" would represent the number of facilities in the reporting unit that have less than 25 percent of land occupied by the NLCD "Forest" class within their view buffers. 

  - ***NOTE**: The output field name for each class is shown as the second item next to the class's check box in **Report metrics for these classes**.* 

  - ***NOTE**: Output field names can be altered by editing the **Land cover classification file**.*

- FAC\_Count will be included in the **Output table** as an ancillary field. It reports the total number of facilities in the reporting unit.  


## Syntax  

FLCV (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Land\_cover\_grid, Land\_cover\_classification\_scheme, Land\_cover\_classification\_file, Report\_metrics\_for\_these\_classes, Facility\_feature, View\_radius, View\_threshold, Output\_table, \{Processing\_cell\_size\}, \{Snap\_raster\}, \{Select\_options\})

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |  
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |  
| Land\_cover\_grid | The raster dataset representing land cover classes to be summarized within each Reporting unit feature.<br><br> The grid input must be an integer raster layer. | Raster Layer |  
| Land\_cover\_classification\_scheme | The land cover classification schemes included in ATtILA and a User Defined option.<br><br> The default schemes correspond to common input land cover datasets. Two schemes are supplied for each dataset included in ATtILA:<br><br>  <ul> <li>\{DATASET NAME\} ALL - includes all land cover types in the grid with no exclusions.</li> <li>\{DATASET NAME\} LAND - excludes non-terrestrial land cover types.</li> </ul> | String |  
| Land\_cover\_classification\_file | The full pathname to the user-defined .xml file for custom or non-standard land cover classification schemes.<br><br> Pathname is automatically filled when a default scheme is selected. | File |  
| Report\_metrics\_for\_these\_classes | A list of the land cover classes and metric combinations for processing.<br><br> Check the box to calculate metrics for each land cover class and/or combination class desired within the reporting units. | Multiple Value |  
| Facility\_feature | The vector point dataset that provides the basis for the buffer zones.<br><br> Land cover proportions are calculated for the area within the buffer zones. | Feature Layer |  
| View\_radius | The distance around the Facility point features which comprises the buffer zones.<br><br> The value must be an integer.<br><br> If the distance linear units are not specified or are entered as Unknown, the linear unit of the input features' spatial reference is used. | Linear Unit |  
| View\_threshold | The percentage value below which a land cover class's presence in the buffer zone is identified as low. | Double |  
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved within a file geodatabase. | Table |  
| Processing\_cell\_size (Optional) | The Processing cell size for the zonal operation.<br><br> The default Processing cell size is the cell size of the input raster land cover data. Optionally, the user may select a different cell size. | Analysis Cell Size |  
| Snap\_raster (Optional) | The raster that the cell alignment of the Land cover grid and rasterized Reporting unit feature layer will be matched to during processing.<br><br> The default Snap raster is the Land cover grid. | Raster Layer |  
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br>  <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate data layers that are normally deleted after processing is complete.</li> </ul> | Multiple Value |  


## Intermediate Files

- **flcv\_Facility\[view radius\]\_\#** (vector) -

- **flcv\_FacilityRUID\[view radius\]\_\#** (vector) -

- **flcv\_ViewBuffer\[view radius\]\_\#** (vector) -

- **flcv\_TabArea\#** (table) -

- **flcv\_ViewLCP\[view radius\]\_\#** (table) -

- **flcv\_ViewLCP\_RUID\[view radius\]\_\#** (table) -

- **flcv\_ViewStats\[view radius\]\_\#** (table) -


## Code Samples  

Facility Land Cover Views example 1 (Python window)

This example returns a table with number of daycares in the reporting unit and the number of daycares in the reporting unit with less than 10 percent coverage of natural land cover within 250 meters of the facility. No **Additional options** were selected.

***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below. When using this technique, all variables are passed in as strings.*

```PYTHON

import arcpy
from arcpy.sa import *
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v2.tbx")
from ATtILA2 import metric

Reporting_unit_feature = r"D:\pyexamples\data.gdb\Watersheds"
Reporting_unit_ID_field = "HUC_12"
Land_cover_grid = r"D:\pyexamples\data.gdb\NLCD_2016"
Land_cover_classification_scheme = "NLCD LAND"
Land_cover_classification_file = r"D:\Destination Folder\ToolboxSource\LandCoverClassifications\NLCD LAND.xml"
Report_metrics_for_these_classes = "'NI  -  [NI_Low]  All Natural Land Use'"
Facility_feature = r"D:\pyexamples\data.gdb\Daycares"
View_radius = "250 Meters"
View_threshold = "10"
Output_table = r"D:\pyexamples\results.gdb\Watersheds_FLCV"
Processing_cell_size = "30"
Snap_raster = r"D:\pyexamples\data.gdb\NLCD_2016"
Select_options = ""

metric.runFacilityLandCoverViews(Reporting_unit_feature,
                                 Reporting_unit_ID_field,
                                 Land_cover_grid,
                                 Land_cover_classification_scheme,
                                 Land_cover_classification_file,
                                 Report_metrics_for_these_classes,
                                 Facility_feature,
                                 View_radius,
                                 View_threshold,
                                 Output_table,
                                 Processing_cell_size,
                                 Snap_raster,
                                 Select_options)

```

Facility Land Cover Views example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Time: yyyy-mm-dd hh:mm:ss Creating a copy of the Facility feature...
Time: yyyy-mm-dd hh:mm:ss Deleting unnecessary fields from copied Facility feature...
Time: yyyy-mm-dd hh:mm:ss Assigning reporting unit ID to copied Facility feature...
Time: yyyy-mm-dd hh:mm:ss Generating buffer zones around copied Facility features...
Time: yyyy-mm-dd hh:mm:ss Constructing facility buffer land cover proportions table
Time: yyyy-mm-dd hh:mm:ss Constructing the ATtILA metric output table
Time: yyyy-mm-dd hh:mm:ss Generating a zonal tabulate area table for view buffer areas
Time: yyyy-mm-dd hh:mm:ss Processing the tabulate area table and computing metric values
Finding facilities with views below threshold limit for selected class(es)...
Summarizing facilities with low views by Reporting Unit...
Cleaning up intermediate datasets
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.



[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]  

[Page Top]: #facility-land-cover-views  