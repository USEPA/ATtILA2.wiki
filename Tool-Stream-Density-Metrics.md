# Stream Density Metrics

| [Summary](<Tool-Stream-Density-Metrics#Summary>) | [Usage](<Tool-Stream-Density-Metrics#USAGE>) | [Syntax](<Tool-Stream-Density-Metrics#Syntax>) | [Code Samples](<Tool-Stream-Density-Metrics#Code-Samples>) |

## Summary

Calculates density metrics based on input vector line dataset(s) for each reporting unit polygon and creates an output table. Default metrics include area of the reporting unit (km²), total length (km) and line density (km/km²) within the reporting unit.

In addition to the default metrics, length and density metrics can be calculated by stream order. Stream order is designated based on values in a specified field in the Stream feature layer.


## Usage

- This tool processes all polygons in the **Reporting unit feature** regardless of selections set. The ability to limit calculations to only selected reporting unit polygons is not supported in this release.  

- ***NOTE**: For the most accurate results and shortest processing times, it is highly recommended that all input layers be in the same spatial reference.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*

- This tool is designed to use a vector line dataset that represent streams, but any vector line dataset may be used. Caution should be exercised when interpreting results, particularly when using line datasets that do not represent streams.  

- The **Reporting unit feature** must be a polygon feature class or shapefile.  

- The optional **Stream order field** may be used to create density metrics for different classes of **Stream feature** lines. The **Stream order field** may be any field that differentiates classes of **Stream feature** lines and does not necessarily need to represent stream order.  

- Values in the **Stream order field** have restrictions. They may may not contain spaces or special characters such as hyphens, parentheses, brackets, and symbols such as #, $, %, and \&. Essentially, the values in this field are acceptable if they consist only of alphanumeric characters or an underscore. The values in these fields are used to create class-specific metric fields for the two metrics (aliases: STRMKM and STRMDENS) in the **Output table**. If any of the values in the **Stream order field** violate these character restrictions, consider using a different class field or creating a new one that corresponds to the restrictions.  

- If a **Stream order field** is specified, the tool creates the new field names by appending the **Stream order field** characters to the metric field names. Since field name length is dependent on the output table type (i.e., dBase, or geodatabase) care should be used so that the length of the final output field name does not exceed the maximum allowable field name limit for the desired output table. When the limit is exceeded, the **Stream order field** characters may replace the characters at the end of these field names.  

  - Example 1: The selected **Stream order field** uses an integer to designate the stream order, and contains only second- and third-order streams (field values "2" or "3"). When the tool is run, four output fields are created in the **Output table** which are named as follows (**Stream order field** characters in bold for emphasis):

    - **2**: STRMKM**2** (7 characters), STRMDENS**2** (9 characters)

    - **3**: STRMKM**3** (7 characters), STRMDENS**3** (9 characters)

  - Example 2: The selected **Stream order field** uses alphanumeric characters to designate stream feature types (field values "C6" or "F558"). When the tool is run, four output fields are created in the **Output table** which are named as follows (**Stream order field** characters in bold for emphasis):  

    - **C6**: STRMKM**C6** (10 characters), STRMDENS**C6** (10 characters)  

    - **F558**: STRMKM**F558** (10 characters), STRMDE**F558** (10 characters)  

  - ***NOTE**: If the **Stream order field** characters replace too many of the characters in the metric field names, duplicate field names will be created.*

- ***NOTE**: Do not use 'ORDER' as the **Stream order field** name as it is considered a reserved keyword in several database management systems, and its use may cause the Stream Density Metrics tool to fail.*

- Final output is written to the location specified in the **Output table** parameter. The **Output table** may be saved as a File Geodatabase Table, or a dBASE Table.  

  - ***NOTE**: For most consistent results, It is highly recommended that tool output be saved to a file geodatabase.*

  - When saving as a File Geodatabase Table, no extension is necessary for the **Output table** name. The output location must be a file geodatabase.  

  - When saving as a dBASE Table, include the .dbf extension in the **Output table** name. dBASE tables may not be saved in a file geodatabase.  

- Field names in the **Output table** follow this naming scheme:  

  - For default tool settings (e.g. no optional settings selected):  

    - **AREAKM2** - The area of the reporting unit in km².  

    - **STRMKM** - The total length of **Stream feature** lines in km within the reporting unit.  

    - **STRMDENS** - The density of **Stream feature** lines in km/km² within the reporting unit.  

  - When the option to report metrics by **Stream order field** is selected, separate fields are generated for each metric/order combination. The metric/order field naming convention is described above.
	
- In **Additional Options**, the user may elect to 'Retain Intermediate Layers Generated During Metric Processing', and/or 'Record Process Steps Taken During Metric Calculation'.

  - Retain Intermediate Layers Generated During Metric Calculation
  
    - Choosing **INTERMEDIATES** retains several of the key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output. By examining the intermediate products, the user can gain a better understanding how the metric is calculated. The following intermediate products are listed in the general order they are generated:
	
	  - **sdm\_\[Reporting unit feature\]\#** (vector) - A polygon feature class containing reporting units with a new area field in km².

      - **sdm\_StrByRU\#** (vector) - A line feature class with Stream features intersected with reporting units.
	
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

SDM (Reporting\_unit\_feature, Reporting\_unit\_ID\_field, Stream\_feature, Output\_table, {Stream\_order\_field}, {Select\_options})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Reporting\_unit\_feature | The vector polygon dataset that defines the reporting units. | Feature Layer |
| Reporting\_unit\_ID\_field | The field in the Reporting unit feature layer that contains the unique ID for each reporting unit.<br><br> It may be an integer or a string data type. | Field |
| Stream\_feature | The vector line dataset representing streams. | Feature Layer |
| Output\_table | The output reporting unit metrics table to be created.<br><br> It is recommended that the Output table be saved either within a file geodatabase. | Table |
| Stream\_order\_field (Optional) | The field in the Stream feature layer that contains the stream order for each feature.<br><br> It may be an integer or a string data type.<br><br> The values in this field must not contain spaces or special characters.<br><br> As order code values are appended to output field names, care should be taken not to exceed the limit for field name size set by output table type. | Field |
| Select\_options (Optional) | Tool options available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |


## Code Samples  

Stream Density Metrics example 1 (Python window)

This example returns a table with the following fields: the area of the reporting unit in square kilometers, the length of streams by stream order within the reporting unit in kilometers, and the density of streams by stream order within the reporting unit in km/km². The options to retain the intermediate calculation products, and to record the process steps into a log file have also been selected.

```PYTHON

import arcpy
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v{#}.tbx")

Reporting_unit_feature = "D:\\pyexamples\\data.gdb\\Watersheds"
Reporting_unit_ID_field = "HUC_12"
Road_feature = "D:\\pyexamples\\data.gdb\\Stream_Lines"
Output_table = "D:\\pyexamples\\results.gdb\\Watersheds_SDM"
Stream_order_field = "StreamOrde"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation';'LOGFILE  -  Record Process Steps Taken During Metric Calculation'" 

arcpy.ATtILA.SDM(
                 Reporting_unit_feature,
                 Reporting_unit_ID_field,
                 Road_feature,
                 Output_table,
                 Stream_order_field,
                 Select_options
                 )

```

Stream Density Metrics example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month DD, YYYY hh:mm:ss AM/PM
Created log file: workspace path\Output table_YYYYMMDD_hh-mm-ss.txt
Started: YYYY-MM-DD hh:mm:ss Setting up environment variables
Intermediates are stored in this directory: workspace path
|YYYY-MM-DD hh:mm:ss| Creating temporary copy of Watersheds
|YYYY-MM-DD hh:mm:ss| Calculating reporting unit area
|YYYY-MM-DD hh:mm:ss| Calculating feature density
Start Time: Friday, November 1, 2024 6:44:03 AM
Succeeded at Day, Month DD, YYYY hh:mm:ss AM/PM (Elapsed Time: ##.## units)
|YYYY-MM-DD hh:mm:ss| Compiling calculated values into output table
Summarizing the ATtILA metric output table to log file
Summary complete
Log file closed

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Sample Point Land Cover Proportions][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Utilities][Next]
***

[Page Top]: #stream-density-metrics
[Previous]: <Tool-Sample-Point-Land-Cover-Proportions>
[Next]: <Utilities>
 
