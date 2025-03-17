# Process NHD for EnviroAtlas Analysis  

| [Summary](<Utility-Process-NHD-for-EnviroAtlas-Analyses#Summary>) | [Usage](<Utility-Process-NHD-for-EnviroAtlas-Analyses#USAGE>) | [Syntax](<Utility-Process-NHD-for-EnviroAtlas-Analyses#Syntax>) |

## Summary  

Process the National Hydrography Dataset's (NHD) Flowline, Waterbody, and Area features to produced the linear and areal stream features used in producing EnviroAtlas metrics such as the Percent Forest and Woody Wetlands in Stream Buffer metric ([Fact Sheet](https://enviroatlas.epa.gov/enviroatlas/DataFactSheets/pdf/ESN/Percentforestandwoodywetlandsinstreambuffer.pdf)).

The tool allows you to process either a single or multiple geodatabases, as well as a single or multiple folders of shapefiles.

**NOTE**: The NHD High Resolution (NHD), NHDPlus High Resolution (NHDPlus HR) datasets are available from https://www.usgs.gov/national-hydrography/access-national-hydrography-products.

**NOTE**: The NHDPlus Version 2 datasets are available at [https://nhdplus.com/NHDPlus/NHDPlusV2\_home.php](https://nhdplus.com/NHDPlus/NHDPlusV2_home.php).

## Usage  

- ***WARNING:** This tool will ignore the geoprocessing's 'Allow geoprocessing tools to overwrite existing datasets' setting and overwrite generated outputs.*

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*
	
- A list of one or more NHD workspaces to process will be generated depending on the selection in the **Process single or multiple files** and its enabled secondary parameters:

  - Single geodatabase
    - The NHD workspace list will consist of the name of the selected geodatabase file in the **Single geodatabase file** parameter.
	- The geodatabase must have a Hydrography feature dataset containing the feature classes, NHDFlowline, NHDWaterbody, and NHDArea.
  - Multiple geodatases
    - The NHD workspace list will consist of each name of the geodatabases in the **Geodatabase folder** where a Hydrography feature dataset with the feature classes, NHDFlowline, NHDWaterbody, and NHDArea are found. The search is limited to geodatabases in the **Geodatabase folder** that match the expression in the **Geodatabase file filter**.
  - Single shapefile
    - The NHD workspace list will consist of the name of the folder selected in **Single shapefile folder**. The files, NHDFlowline.shp, NHDWaterbody.shp, and NHDArea.shp can exist either in that folder or one of its subfolders.
	- ***WARNING:** If more than one subfolder exists with the NHD files in the **Single shapefile folder**, all of the subfolders will be processed, but the outputs will be overwritten with each successive iteration.* 
  - Multiple shapefiles
    - The NHD workspace list will consist of the name of each child subfolder in the **Multiple shapefiles folder** where the files, NHDFlowline.shp, NHDWaterbody.shp, and NHDArea.shp are found either in the child subfolder or within one of their subfolders. The search is limited to the child subfolders in the **Multiple shapefiles folder** that match the expression in the **Shapefile folder filter**.
	
- Three generated layers are produced for each entry in the NHD workspace list:

  - \[NHD Workspace Name\]\_strmLinesNAP - NHDFlowline layer features with ftypes equal to StreamRiver or Connector. NAP stands for 'No Artificial Paths'.  
  
  - \[NHD Workspace Name\]\_strmLines - NHDFlowline layer features with ftypes equal to StreamRiver, Connector, or Artificial Paths.
  
  - \[NHD Workspace Name\]\_strmAreal - StreamsRivers, Rapids, Lock Chambers from the NHDArea layer. Washes from the NHDArea layer that are within 1 meter of the derived strmLine layer. Reservoir, LakePond, and Ice Mass features from the NHDWaterbody layer that are within 1 meter of the derived strmLines or within 1 meter of the derived strmLine end nodes.  

- For each entry in the NHD workspace list, the following operations are performed:

  - Create layer for NHDFlowline.  
  - Select from NHDFlowline layer features with ftypes equal to StreamRiver or Connector.  
  - Copy selected features to output feature class. The suffix, "\_strmLineNAP", will be appended to the filename.
  - Add NHDFlowline features with ArtificialPath ftype to the selected StreamRiver and Connector features.    
  - Copy selected NHDFlowline features to output feature class. The suffix, "\_strmLine", will be appended to the filename.  
  - Find line ends for selected NHDFlowline features.  
  - Use NEAR to calculate distances between line ends.  
  - Select nodes where the NEAR\_DIST value <> 0. These are the terminal nodes.  
  - Copy terminal nodes to intermediate output feature class. The suffix, "\_strmEnds", will be appended to the filename.  
  - Create layer for NHDArea.  
  - Select from NHDArea layer features where the ftype = Wash.  
  - Reduce the selected Washes to just those that are within 1 Meter of selected NHDflowlines.  
  - Add NHDArea features with ftypes equal to StreamRiver, Rapids, or Lock Chamber features to the selected Washes.  
  - Create layer for NHDWaterbody.  
  - Select from NHDWaterbody layer features with ftype equal to Reservoir, LakePond, or Ice Mass.  
  - Reduce the selected NHDWaterbody features to just those that are within 1 Meter of selected NHDflowlines.  
  - Merge the selected NHDArea features with the selected NHDWaterbody features.  
  - Add field, "tmp\_diss", to the merged feature class attribute table and set its value to 1.  
  - Dissolve the merged feature class using the "tmp\_diss" field.  
  - Perform a second dissolve on the dissolved feature class using the "tmp\_diss" field.  
  - Create layer for the merged and dissolved areal feature class.  
  - Select from the merged and dissolved areal feature class, features that are within 1 Meter of derived terminal nodes.  
  - Add to those features any additional merged and dissolved areal features that intersect the selected NHDFlowlines.  
  - Copy selected merged and dissolved areal features to output feature class. The suffix, "\_strmAreal", will be appended to the filename.  

- In **Additional Options**, the user may elect to Retain Intermediate Layers Generated During Metric Processing.  

  - Choosing to Retain Intermediate Layers saves the intermediate products to one of the following locations: 

    - When **Output workspace** is a geodatabase, intermediate products are placed in the same file geodatabase. 

    - When **Output workspace** is a file folder, intermediate products are placed in the same file folder. 

- Generated intermediate layers produced are:

  - \[NHD Workspace Name\]\_strmEnds - Terminal nodes (i.e., nodes touching only one line segment) for each stream in *\[NHD Workspace Name\]\_strmLine*. All of the attributes of the adjacent stream segment are available.

## Syntax

PNHD (Single\_or\_multiple\_files, Geodatabase\_file, Geodatabase\_folder, Geodatase\_file\_filter, Single\_shapefile\_folder, Multiple\_shapefiles\_folder, Shapefile\_folder\_filter, Output\_workspace, \{Select\_options\})  

| Parameter | Explanation | Data Type |  
| --- | --- | --- |  
| Single\_or\_multiple\_files | Type and quantity of input NHD feature datasets to process: single or multiple, shapefiles or geodatabases. | String |  
| Geodatabase\_file | The path to the NHD geodatabase.<br><br> The geodatabase must have a Hydrography feature dataset containing the feature classes, NHDFlowline, NHDWaterbody, and NHDArea. | Workspace |  
| Geodatabase\_folder | The path to the folder containing multiple NHD geodatabases.<br><br> Geodatabases within this folder that contain a Hydrography feature dataset with the feature classes: NHDFlowline, NHDWaterbody, and NHDArea, will be identified as NHD workspaces and their names will be used as output filename bases.<br><br> The optional wildcard expression in the Geodatabase file filter parameter can be used to limit the geodatabases searched in the Geodatabase folder. | Workspace |  
| Geodatabase\_file\_filter | Wildcard expression used to limit searched geodatabases within the Geodatabase folder for NHD workspaces.<br><br> Use a single asterisk character (*) to search all geodatabases. | String |  
| Single\_shapefile\_folder | The path to the NHD shapefile folder.<br><br> The folder name will be used as the output filename base. The files, NHDFlowline.shp, NHDWaterbody.shp, and NHDArea.shp, can exist in this folder or one of its subfolders. | Workspace |  
| Multiple\_shapefiles\_folder | The path to the folder containing one or more NHD shapefile folders.<br><br> Folders within this folder that contain the files: NHDFlowline.shp, NHDWaterbody.shp, and NHDArea.shp, directly or in one of their subfolders, will be identified as NHD workspaces and their names will be used as output filename bases.<br><br> The optional wildcard expression in the Shapefile folder filter parameter can be used to limit the subfolders searched in the Multiple shapefiles folder. | Workspace |  
| Shapefile\_folder\_filter | Wildcard expression used to limit searched subfolders within the Multiple shapefiles folder for NHD workspaces.<br><br> Use a single asterisk character (*) to search all subfolders. | String |  
| Output\_workspace | The path to the Output workspace.<br><br> If the Output workspace is a file folder, new layers will be saved as shapefiles. If the Output workspace is a geodatabase, new layers will be saved as geodatabase feature classes. | Workspace |  
| Select\_options (Optional) | Tool options available to provide additional information:<br><br> <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves key intermediate products (e.g., rasters, feature classes, tables) used to generate the final tool output.</li> </ul> | Multiple Value |  

## Credits

## Use limitations

There are no access and use limitations for this item.  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Identify Overlapping Polygons][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Process Roads for EnviroAtlas Analyses][Next]
***

[Page Top]: #process-nhd-for-enviroatlas-analysis
[Previous]: <Utility-Identify-Overlapping-Polygons>
[Next]: <Utility-Process-Roads-for-EnviroAtlas-Analyses>
  
