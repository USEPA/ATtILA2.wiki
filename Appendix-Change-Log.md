### Version 3.1 (BETA)

**New\\Enhanced Features**  

- Changed the format for the ATtILA toolbox from the legacy .tbx version to the current .atbx style.

- Added code for all tools to check if the output table has the same number of rows as the input reporting unit feature. This is usually caused by lack of overlap between a reporting unit and other input data layers. Adjusted these output tables to contain rows for any missing reporting units. The data value for all metric fields within these rows is set to -99999.

- In [Patch Metrics](<Tool-Patch-Metrics>), if MDCP (Mean Distance to Closest Patch) is selected, the default value for when no patches are found in the reporting unit, but land cover data was present, was changed from -9999 to -88888.

-  Turned off the check for the Parallel Processing Factor. ATtILA will now allow the user to enable parallel processing.

- Replaced all Dissolve, Clip, and Erase operations with their Pairwise counterparts.

- Culled the deprecated Arcpy functions, FeatureClassToFeatureClass, TableToTable, CostDistance, and EucDistance, from ATtILA scripts, and replaced them with ExportFeatures, ExportTable, DistanceAccumulation, and DistanceAccumulation, respectively.


**Bug Fixes**

- Made changes to the Neighborhood Proportions tool to alleviated an issue which prevented newly calculated rasters from always being saved if the overwrite outputs checkbox was selected.

***
### Version 3.0

**New\\Enhanced Features**

- Added a new tool, [Pedestrian Access and Availability](<Tool-Pedestrian-Access-And-Availability>), that estimates the availability of parkland per person based on accessibility of parkland. Accessibility is determined using walkable routes along a cost surface raster and a user-specified maximum travel distance. The output is a raster.

- Added a new tool, [Population Within Zone Metrics](<Tool-Population-Within-Zone-Metrics>), that calculates percentage of total population living within or near a zone for each reporting unit polygon and creates an output table. Counts for the total population in the reporting unit and within the zone are also reported. 

- Added log file generation as an Optional selection for all tools in the Landscape Characteristics, People in the Landscape, and Riparian Characteristics toolsets. 

- Added a new utility, [Create Walkability Cost Raster](<Utility-Create-Walkability-Cost-Raster>), that will generate a cost surface raster for use in a new tool to evaluate the availability of park space to individuals.

- Added a new utility, [Select Zonal Statistics](<Utility-Select-Zonal-Statistics>), that will calculate select zonal statistics within reporting unit polygons, creating an output table, and, optionally, a log file.

- Added a new utility, [Process Roads for EnviroAtlas Analyses](<Utility-Process-Roads-for-EnviroAtlas-Analyses>), that processes a street geodatabase to optionally produced three road feature classes used in the EnviroAtlas community-based metrics: Walkable Roads, Roads for Intersection Density Analysis, and Busy Roads - Interstates, Arterials, and Connectors and one road feature class used in the Road Density metrics: All Roads. Supported street geodatabases include ESRI StreetMap, NAVTEQ circa 2019, and NAVTEQ circa 2011.

- Adjusted [Patch Metrics](<Tool-Patch-Metrics>) to include the median patch size in the output table and to be able to record higher numbers for all output metrics.

- Added 'Launch editor' string parameter to the [Create or Modify Land Cover Classification](<Utility-Create-or-Modify-Land-Cover-Classification>) utility with the default setting of, 'Click Run to continue' to make it more clear to the user how to launch the LCC Editor.


**Bug Fixes**

- Bug Fix. Changed default short field types to either double or long to allow larger numbers in count and sum type fields. Kept float default field type for percentage value fields. This fixed a bug where ATtILA would crash when very large calculated values were unable to be entered into an output table field with a short field type.

- Bug Fix. Placed checks in all tools that use a land cover grid to look for an attribute table and the presence of raster statistics for the land cover grid, and to automatically generate them if they are missing. This feature fixed an issue where the new release of NLCD rasters comes formatted as a tif files that lacks these components.

- Bug Fix. Needed to place a conditional operation in [Patch Metrics](<Tool-Patch-Metrics>) to check for the existence of an ATtILA generated field index in the Reporting unit feature's attribute table before attempting to delete it. The index could sometimes persist between Patch Metrics runs. The temporary field index is used to speed up patch selections.

- Bug Fix. Fixed issue where the [Patch Metrics](<Tool-Patch-Metrics>) MDCP option would fail when no land cover class patches existed after processing the input land cover grid to identify connected patches of a minimum size.

- Bug Fix. Fixed issue where [Patch Metrics](<Tool-Patch-Metrics>) would create the MDCP field when the option was not selected.

- Bug Fix. Needed to go to zoneValue >= 1 in the [Land Cover Proportions](<Tool-Land-Cover-Proportions>) tool's Per Capita calculations as dividing the amount of land cover in the reporting unit with values below 1 assigns more land cover to the individual than exists in the reporting unit. In addition, if the zoneValue is very, very small (e.g. 0.000009), the perValueCalc value can be so large that it will not fit in the output field and will cause the tool to fail. Reporting units with population counts below 1 now receive a value of -99999 in the Per Capita field.

- Bug Fix. Added a Spatial Analyst needed message in the metadata for the tools that need it. Place validation checks in the respective tool's GUI to prevent them from running if Spatial Analyst is not available. 

- Bug Fix. Fixed bug where there is no arcpy.mp.ArcGISProject("CURRENT") for [Neighborhood Proportions](<Tool-Neighborhood-Proportions>) and [Intersection Density](<Tool-Intersection-Density>) when running them on the High Performance Computer.

- Bug Fix. Placed a check in the scripts to see if ATtILA was running via ArcGISPro.exe before restoring environment settings via global variables. This fixed an issue when running multiple ATtILA tools consecutively using the High Performance Computer. 

- Bug Fix. Fixed bug where selecting QA Fields in the Additional Options caused the tool to crash for [Riparian Land Cover Proportions](<Tool-Riparian-Land-Cover-Proportions>), [Sample Point Land Cover Proportions](<Tool-Sample-Point-Land-Cover-Proportions>), and [Floodplain Land Cover Proportions](<Tool-Floodplain-Land-Cover-Proportions>).

- Bug Fix. Corrected bug in [Facility Land Cover Views](<Tool-Facility-Land-Cover-Views>) tool that occurred when the metric output table was being created. Any field in the additionalFields list needs to have 5 parameters to define it. Integer fields do not need the last parameter, but some ATtILA scripts will error out when it is missing.

- Bug Fix. Removed OID as a field choice for the Reporting unit ID field parameter for all applicable tools. Selecting an OID field as a **Reporting unit ID field** created a fatal error in the [Riparian Land Cover Proportions](<Tool-Riparian-Land-Cover-Proportions>) tool. To address this and possibly other problems, it was decided to remove OID as a selectable field type for any field parameter for all tools.

- Bug Fix. Altered the behavior of the [Population Land Cover Views](<Tool-Population-Land-Cover-Views>) tool when determining potential view areas. In earlier versions of the tool, if any cell within a cell's potential viewable area contained a NODATA value, that cell was categorized as 'not visible'. This became problematic when the view radius became large enough to extend beyond the extent of the input land cover grid. As a result, the potential view area for a reporting unit would be underrepresented if they contained cells whose distance from the edge was within the view radius.

- Bug Fix. Corrected bug in the [Population Density Metrics](<Tool-Population-Density-Metrics>) tool that caused the population count from the second input population feature class to be incorrectly calculated.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Appendix][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") LCCSchema.xsd][Next]
***

[Page Top]: #change-log  
[Previous]: <Appendix>
[Next]: <Appendix-Conversion-Factors>