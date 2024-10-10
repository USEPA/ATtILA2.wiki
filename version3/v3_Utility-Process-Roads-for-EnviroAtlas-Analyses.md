# Process NAVTEQ for EnviroAtlas Analyses

## Summary

Processes roads data from **ESRI StreetMap**, **NAVTEQ 2019**, and **NAVTEQ 2011** structured geodatabases to produce three road feature classes used in the EnviroAtlas community-based metrics:  

- Walkable Roads  

- Roads for Intersection Density Analysis  

- Busy Roads - Interstates, Arterials, and Connectors 

## Usage

- ***NOTE**: Enabling the Parallel Processing Factor environment can improve computation time for several ATtILA tools, but we have detected, on rare occasions, doing so can lead to spurious results. As a precaution, ATtILA will disable the Parallel Processing Factor environment for this tool. We hope to return this choice to the user once the impact on operational speed and accuracy of swapping geoprocessing tools with their pairwise counterparts has been assessed.*  

- The **Version** must correspond to the selected **Roads geodatabase** type.  

- The **Roads geodatabase** must be an **ESRI StreetMap**, **NAVTEQ 2019**, or **NAVTEQ 2011** structured geodatabase.  

- For **ESRI StreetMap** the following feature classes must be present:  

  - .gdb\\Streets  
  
  - .gdb\\MapLandArea\MapLandArea  

- For **NAVTEQ 2019** the following feature classes must be present:  

  - .gdb\\RoutingApplication\Streets  
  
  - .gdb\\MapFacilityArea  
  
  - .gdb\\MapLanduseArea  
  
  - .gdb\\link  
  
- For **NAVTEQ 2011** the following feature classes must be present:  

  - .gdb\\Streets  
  
  - .gdb\\LandUseA  
  
  - .gdb\\LandUseB  

- In **Output workspace**, select the geodatabase or folder where the standard tool outputs are to be stored.

  - Standard outputs:
	
    - **\[Filename\_prefix\]\_RdsWalkable** - Polyline feature class of walkable roads using procedures and selections as described below.
	
	- **\[Filename\_prefix\]\_RdsIntDens** - Polyline feature class roads suitable for the [**Intersection Density**](<v3_Tool-Intersection-Density>) tool using procedures and selections as described below.
	
	- **\[Filename\_prefix\]\_RdsIAC** - Polyline feature class of interstates, arterials, and collectors (i.e., busy roads) using procedures and selections as described below.
	
	- ***WARNING:** This tool will ignore the geoprocessing's 'Allow geoprocessing tools to overwrite existing datasets' setting and overwrite generated outputs.*

    - ***NOTE**: The filename prefix for the standard outputs is obtained from the **Filename prefix** parameter.*

    - ***NOTE**: If the Output workspace is a file folder, new layers will be saved as shapefiles. If the Output workspace is a geodatabase, new layers will be saved as geodatabase feature classes.*

- In **Additional Options**, the user may elect to 'Record Process Steps Taken During Metric Calculation'.

  - Record Process Steps Taken During Metric Calculation
  
    - Choosing **LOGFILE** will generate a text file containing information on system setup, tool inputs, parameter selections, script operations, and any encountered error or warning messages.
	
	- Log files will be named, **[Output table]\_[date\_time].txt**, with the date represented as YYYYMMDD and time as hh\_mm\_ss.

    - Where the log file is saved is dependent on the Current Workspace environment setting:
	
	  - When the Current Workspace is a geodatabase, the log file will be located in the folder that contains that workspace.
	  
	  - When the Current Workspace is a folder, the log file will be located in that folder.
	  
	  - ***NOTE**: In ArcGIS Pro, the default value for the Current Workspace environments is the project default geodatabase.*
	
	  - ***NOTE**: ATtILA will report the name and location of the log file in the Tool Details' Messages section.*	  
  
- Processing steps for **Walkable roads**:  

  - Process ESRI\_StreetMap.gdb\Streets  
  
    - select features where FuncClass < 3 or SpeedCat < 4 Or FerryType<> ‘H’ Or RestrictPedestrians = ‘Y’ Or Ramp = ‘Y’, Or ContrAcc = ‘Y’ Or Tollway = ‘Y’  

    - INVERT selection  

    - copy remaining selected features to [prefix]\_RdsWalkable  

  - Process Navteq\_2019.gdb  

    - select features where FuncClass < 3 or SpeedCat < 4 Or FerryType<> ‘H’ Or RestrictPedestrians = ‘Y’ Or Ramp = ‘Y’, Or ContrAcc = ‘Y’ Or Tollway = ‘Y’  

    - INVERT selection  

    - copy remaining selected features to [prefix]\_RdsWalkable  

  - Process Navteq\_2011.gdb  

    - select features where FUNC\_CLASS IN (‘1’, ‘2’) o Or SPEED\_CAT IN ('1', '2', '3') Or FERRY\_TYPE <> ‘H’ Or AR\_PEDEST = ‘N’ Or RAMP = ‘Y’, Or CONTRACC = ‘Y’ Or TOLLWAY = ‘Y’  

    - INVERT selection  

    - copy remaining selected features to [prefix]\_RdsWalkable  
	
- Processing steps for **Intersection density roads**:  

  - Process ESRI\_StreetMap.gdb\_2019  

    - select features where FuncClass < 3 or SpeedCat < 4 Or FerryType<> ‘H’ Or RestrictPedestrians = ‘Y’ Or Ramp = ‘Y’, Or ContrAcc = ‘Y’ Or Tollway = ‘Y’  

    - INVERT selection  

    - remove from the selection features where SpeedCat = 8  

    - assign ESRI\_StreetMap.gdb\MapLandArea codes to road segments  

    - trim unnecessary fields  

    - remove roads with no street names from these land use type areas: AIRPORT, AMUSEMENT PARK, BEACH, CEMETERY, HOSPITAL, INDUSTRIAL COMPLEX, MILITARY BASE, RAILYARD, SHOPPING CENTRE, or GOLF COURSE  

    - add a MergeClass field  

    - set MergeClass field value to an initial value of 1  

    - replace MergeClass field value to 0 where DIR\_TRAVEL = 'B'  

    - convert any multipart roads to singlepart  

    - merge divided roads to [prefix]\_RdsIntDens using the MergeClass field and a merge distance of '30 Meters'  

    - ***NOTE**: Only roads with the same value in the mergeField and within the mergeDistance will be merged. Roads with a MergeClass value equal to zero are locked and will not be merged. All non\-merged roads are retained.*  

  - Process Navteq.gdb\_2019  

    - select features where FuncClass < 3 or SpeedCat < 4 Or FerryType<> ‘H’ Or RestrictPedestrians = ‘Y’ Or Ramp = ‘Y’, Or ContrAcc = ‘Y’ Or Tollway = ‘Y’  

    - INVERT selection  

    - remove from the selection features where SpeedCat = 8  

    - assign Navteq\_2019.gdb\LandArea codes to road segments  

    - assign Navteq\_2019.gdb\FacilityArea codes to road segments  

    - trim unnecessary fields  

    - remove roads with no street names from these land use type areas: AIRPORT, AMUSEMENT PARK, BEACH, CEMETERY, HOSPITAL, INDUSTRIAL COMPLEX, MILITARY BASE, RAILYARD, SHOPPING CENTRE, or GOLF COURSE  

    - add a MergeClass field  

    - set MergeClass field value to an initial value of 1  

    - replace MergeClass field value to 0 where DIR\_TRAVEL = 'B'  

    - convert any multipart roads to singlepart  

    - merge divided roads to [prefix]\_RdsIntDens using the MergeClass field and a merge distance of '30 Meters'  

  - Process Navteq.gdb\_2011  

    - select features where FUNC\_CLASS IN (‘1’, ‘2’) Or SPEED\_CAT IN ('1', '2', '3') Or FERRY\_TYPE <> ‘H’ Or AR\_PEDEST = ‘N’ Or RAMP = ‘Y’, Or CONTRACC = ‘Y’ Or TOLLWAY = ‘Y’  

    - INVERT selection  

    - remove from the selection features where "SPEED\_CAT IN ('8')  

    - assign Navteq\_2011.gdb\landUseA codes to road segments  

    - assign Navteq\_2011.gdb\landUseB codes to road segments  

    - trim unnecessary fields  

    - remove roads with no street names from these land use type areas: AIRPORT, AMUSEMENT PARK, BEACH, CEMETERY, HOSPITAL, INDUSTRIAL COMPLEX, MILITARY BASE, RAILYARD, SHOPPING CENTRE, or GOLF COURSE  

    - add a MergeClass field  

    - set MergeClass field value to an initial value of 1  

    - replace MergeClass field value to 0 where DIR\_TRAVEL = 'B'  

    - convert any multipart roads to singlepart  

    - merge divided roads to [prefix]\_RdsIntDens using the MergeClass field and a merge distance of '30 Meters'  

- Processing steps for **Interstates, arterials, and collectors**:  

  - Process ESRI\_StreetMap.gdb  

    - select features where FuncClass <=4  

    - remove from the selection features where FERRY\_TYPE <> H  

    - copy remaining selected features to [prefix]\_RdsIAC  

    - add field, LANES, to [prefix]\_RdsIAC. Calculating its value as TO\_LANES + FROM\_LANES  

    - replace LANES field value to 2 for features where LANES field = 0  

    - ***NOTE**: The user can locate and change these records with the following query: TO\_LANES = 0 And FROM\_LANES = 0*  

  - Process Navteq\_2019.gdb  

    - select features where FuncClass <=4  

    - remove from the selection features where FERRY\_TYPE <> H  

    - copy remaining selected features to [prefix]\_RdsIAC  

    - add field, LANES, to [prefix]\_RdsIAC. Calculating its value as TO\_LANES + FROM\_LANES  

    - replace LANES field value to 2 for features where LANES field = 0  

  - Process Navteq\_2011.gdb  

    - select features where FUNC\_CLASS = 1, 2, 3, or 4  

    - remove from the selection features where FERRY\_TYPE <> H  

    - copy remaining selected features to [prefix]\_RdsIAC  

    - add field, LANES, to [prefix]\_RdsIAC. Calculating its value as TO\_LANES + FROM\_LANES  

    - replace LANES field value to 2 for features where LANES field = 0  

## Syntax  
 
PRFEA (Version, Roads\_geodatabase, \{Walkable\_roads\}, \{Intersection\_density\_roads\}, \{Interstates\_arterials\_and\_collectors\}, Output\_workspace, Filename\_prefix, \{Select\_options\})

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Version | The version of the Roads geodatabase selected for processing. Must correspond to the selected Roads geodatabase. <br><br>For ESRI StreetMap the following feature classes must be present:<br> <ul> <li>.gdb\Streets</li> <li>.gdb\MapLandArea\MapLandArea</li></ul> For NAVTEQ 2019 the following feature classes must be present: <br> <ul><li>.gdb\RoutingApplication\Streets </li><li>.gdb\MapFacilityArea </li><li>.gdb\MapLanduseArea </li><li>.gdb\link </li></ul> For NAVTEQ 2011 the following feature classes must be present: <br> <ul><li>.gdb\Streets</li><li>,gdb\LandUseA </li><li>.gdb\LandUseB </li></ul> | String |
| Roads\_geodatabase | The path to the geodatabase. | Workspace |  
| Walkable\_roads (Optional) | Specifies whether the Walkable Roads feature class will be generated.<br>  <ul> <li>false - Walkable Roads feature class will not be output. This is the default.</li> <li>true - Walkable Roads feature class will be output. | Boolean |  
| Intersection\_density\_roads (Optional) | Specifies whether the Intersection Density Roads feature class will be generated.<br><br>  <ul> <li>false - Intersection Density Roads feature class will not be output. This is the default.<br>  </li> <li>true - Intersection Density Roads feature class will be output.</li> </ul> | Boolean |  
| Interstates,\_arterials,\_and\_collectors (Optional) | Specifies whether the Interstate, Arterial, and Collector Roads feature class will be generated.<br><br>  <ul> <li>false - Interstate, Arterial, and Collector Roads feature class will not be output. This is the default.</li> <li>true - Interstate, Arterial, and Collector Roads feature class will be output.</li> </ul> | Boolean |  
| Output\_workspace | The path to the Output workspace.<br><br> If the Output workspace is a file folder, new layers will be saved as shapefiles. If the Output workspace is a geodatabase, new layers will be saved as geodatabase feature classes. | Workspace |  
| Filename\_prefix | A character string used as the file name prefix for all output feature classes. | String |  
| Select\_options (Optional) | Tool options available to provide additional information:<br><br> <ul> <li>Record Process Steps Taken During Metric Calculation - Saves a log file containing information on tool inputs, selections, and operations.</li> </ul> | Multiple Value |  

## Credits

## Use limitations

There are no access and use limitations for this item.  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Process NHD for EnviroAtlas Analyses][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Process NHD for EnviroAtlas Analyses][Next]
***

[Page Top]: #process-navteq-for-enviroatlas-analyses
[Previous]: <v3_Utility-Identify-Overlapping-Polygons>
[Next]: <v3_Utility-Process-NHD-for-EnviroAtlas-Analyses>
