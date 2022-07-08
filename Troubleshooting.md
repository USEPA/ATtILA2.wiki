## Introduction

When ATtILA for ArcGIS encounters a potential problem or an unexpected occurrence during the execution of one of its tools, it will attempt to relay that information to the user via the tool's View Details box and the Geoprocessing \> History window. Depending on the situation, ATtILA for ArcGIS may provide potential solutions, possible consequences, or some other piece of information deigned useful to the user. In most cases, the message provided in the tool's View Details box and the Geoprocessing \> History window will be sufficient to inform the user fully of the situation. In other cases, a more detailed explanation than what can be readily expressed is necessary and a referral to this document is provided.

***NOTE:** The errors listed below have been encountered over the lifetime of ATtILA's development. While several of them may not still be an issue with the current iteration of ATtILA for ArcGIS Pro, they are included here as a precaution.*

Errors encountered:

* [**Background Processing error**](#background-processing-error)  

* [**Excluded Values in Class Definitions**](#excluded-values-in-class-definitions)  

* [**Failed to execute (AddField)**](#failed-to-execute-add-field)  

* [**Failed to execute (TabulateArea)**](#failed-to-execute-tabulate-area)  

* [**Failed to execute (Intersect)**](#failed-to-execute-intersect)  

* [**\{FIELD\} already exists error**](#field-already-exists-error)  

* [**\{FIELD\} does not exist within table error**](#field-does-not-exist-within-table-error)  

* [**CHM Help document does not display content**](#chm-help-document-does-not-display-content)  

* [**Tool appears to run but does not finish**](#tool-appears-to-run-but-does-not-finish)  

* [**Unable to Determine Conversion Factor**](#unable-to-determine-conversion-factor)  

* [**Undefined Values in LCC XML Document**](#undefined-values-in-lcc-xml-document)  

***

## Background Processing error  

When running a tool in which the output and intermediate files are directed to be saved to a file geodatabase, the following Background Processing error may occur:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorBackgroundProcessing.png> "Background Processing error dialog")

This error may be due to an incompletely deleted file geodatabase, such as the attilaScratchWorkspace.gdb. This occurs periodically when the attilaScratchWorkspace.gdb is deleted using ArcCatalog. While the geodatabase may be successfully deleted and no longer appear in the ArcCatalog interface, some folders and files may linger.

To correct this, simply open Windows Explorer, navigate to the disk location where the file geodatabase formerly resided, and delete the lingering geodatabase folder and its contents.

***NOTE:** ArcGIS Pro will report 'ERROR 999999: Something unexpected caused the tool to fail.' when ATtILA attempts to write to a corrupted geodatabase. The solution is the same.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#background-processing-error)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***
  
## Excluded Values in Class Definitions  

This warning message is triggered when a value is marked as excluded = "true" in the [Values Element][Values Element] section of the LCC XML document, but is also included in one or more class definitions in the [Classes Element][Classes Element] section. The warning message will also provide the class name that contains the value tagged as excluded.

Example: 
> LCC XML file: excluded value(s) [23] in class DEV definition - Please refer to the ATtILA documentation regarding excluded values.

The value attribute, ***excluded,*** (see [Values Element][Values Element] in [ATtILA's LCC XML Document][LccXmlDocument]) is used to identify grid codes whose area is to be excluded from the reporting unit's effective area calculation. Effective area can be thought of as the area of interest within a reporting unit that the user wishes to use for percentage based metric calculations. For example, the user may be interested in basing their metric calculations on just the land area in a reporting unit versus the overall total area of the reporting unit. To make the effective area equal to that of the land area, the user would set the ***excluded*** attribute of any water related grid value to "true".

Values attributed as excluded = "true" included in any class definition in the [Classes Element][Classes Element] section of the LCC XML document create an ambiguous situation for ATtILA for ArcGIS. When this occurs, ATtILA for ArcGIS will ignore the area of that excluded value when summing up the area of the selected class for metric calculations, as well as ignoring its area in the calculation of the effective area.

The following example illustrates the point.

Assume a land cover raster layer contains four land cover types, values 1, 2, 3, and 4 with value 1 attributed as excluded = "true". Only one class has been defined named "Forest", and consists of values 1 and 2. For our example, the different land cover types have the following areas within a reporting unit:

value 1 = 100 square meters

value 2 = 200 square meters

value 3 = 300 square meters

value 4 = 400 square meters

If the [Land Cover Proportions][LCP] tool is run, the output for pForest will be calculated as follows:

pForest = (Area of Forest / Effective Area of Reporting Unit) \* 100

If value 1 was not attributed as excluded = "true", then the calculations would be as follows:

pForest = ((Area of value 1 + Area of value 2) / (Area of value 1 +Area of value 2 + Area of value 3 + Area of value 4))

pForest = ((100 sq m + 200 sq m) / (100 sq m + 200 sq m + 300 sq m + 400 sq m)) \* 100

pForest = (300 sq m / 1000 sq m) \* 100

pForest = 30

But if value 1 is attributed as excluded = "true", then the calculations will adjust to the following:

pForest = ((Area of value 2) / (Area of value 2 + Area of value 3 + Area of value 4))

pForest = ((200 sq m) / (200 sq m + 300 sq m + 400 sq m)) \* 100

pForest = (200 sq m / 900 sq m) \* 100

pForest = 22.22

***NOTE:** If all values assigned to the class are tagged as excluded, the output metric is calculated as 0%.*


[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#excluded-values-in-class-definitions)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Failed to execute (AddField)

A field name generated by ATtILA was either too large for the output metric table or did not conform to the naming conventions dictated by the different database systems (dBASE, or geodatabase).

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteAddField.png> "Example Add Field failure screenshot")

This error can largely be avoided by directing the output table to be placed inside of a geodatabase where the field name size limitation is 64 characters. An output table created as a .dbf table is limited to 10 characters in length.

The error can also be addressed by editing the selected Land Cover Classification scheme XML file (see [Classes Element][Classes Element] in the [Land Cover Classification XML Document][LccXmlDocument]) and shortening either the xxxxField Attribute or the Id Attribute if the xxxxField Attribute is unused.

If field name size is not the problem, restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore. Also, avoid using field names that contain words that are considered reserved keywords, such as date, day, month, order, table, text, user, when, where, year, and zone. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#failed-to-execute-add-field)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Failed to execute (TabulateArea)  

When running a tool that uses a Land cover grid ([Core and Edge Metrics][CAEM], [Floodplain Land Cover Proportions][FLCP], [Facility Land Cover Views][FLCV], [Land Cover Coefficient Calculator][LCCC], [Land Cover Diversity][LCD] [Land Cover on Slope Proportions][LCOSP], [Land Cover Proportions][LCP], [Population Land Cover Views][PLCV], [Patch Metrics][PM], [Riparian Land Cover Proportions][RLCP], and [Sample Point Land Cover Proportions][SPLCP]), an error may occur indicating that TabulateArea failed to execute:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteTabulateArea.png> "Example TabulateArea failure screenshot")

The issue is that raster geoprocessing tools convert other formats to GRID format internally, then perform the analysis, then re-convert the GRID back out to the desired format. The limit is reached at the conversion to the GRID format; GRID's have an upper limit of 2.1 billion cells in their INFO table. The only workaround for this is breaking your data down into smaller chunks before running the tabulate area tool or by selecting a larger processing cell size. The larger processing cell size may allow the process to finish, but the output results will be of a more generalized nature.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#failed-to-execute-tabulate-area)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Failed to execute (Intersect)  

This error has been detected when executing the [Riparian Land Cover Proportions][RLCP] tool. Please report any additional instances of this error to: https://www.epa.gov/enviroatlas/forms/contact-us-about-enviroatlas and include “ATtILA” in the subject line.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteIntersect.png> "Example Intersect failure screenshot")

This problem appears to occur when the input reporting unit feature consists of a large number of reporting units and/or covers a large geographic area. When the ArcGIS software tries to tile the data to process the dataset, the tiling process appears to fails, usually during the reassembly stage. This is an inconsistent error. Sometimes when the metric run is reattempted, using the exact same inputs, the metric run will finish.

If the metric run fails a second or third time, we recommend using the selection tool and selecting approximately half of the input reporting unit features, exporting the selected reporting units into a new dataset, and reattempting the metric run with the new dataset as the input reporting unit theme. 

Continue the reduction process until the metric run runs to completion or until a single reporting unit remains.

If the metric run fails with only one reporting unit feature as the input reporting unit theme, it is likely that there is an error in one of the other input datasets within the confines of the recalcitrant reporting unit. Close inspection of the other input datasets in this area may reveal the problem (e.g. poor digitization of input data as in nodes not being used at line intersections).

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#failed-to-execute-intersect)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## \{FIELD\} already exists error  
When running the [Road Density Metrics][RDM] or the [Stream Density Metrics][SDM] tool, an error may occur indicating that a field already exists:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFieldAlreadyExistsPro.png> "Example Field already exists error screenshot")

This error may be caused by problems with the field used to classify the different road or stream features (Road class field or Stream order field, respectively). Specific rules for the length of the fields and the characters contained within the fields are found in each tool's help section.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#field-already-exists-error)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## \{FIELD\} does not exist within table error  

When running the Road Density Metrics or the Stream Density Metrics tool, an error may occur indicating that a field does not exists:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorOrderFieldNotFound.png> "Example field does not exist error screenshot")

This error may be caused by problems with the field used to classify the different road or stream features (Road class field or Stream order field, respectively).

If an input feature layer contains a reserved keyword such as ORDER as a field name, that field name is altered slightly by ArcGIS when the input feature layer is copied. ATtILA for ArcGIS copies several of the input feature layers while processing selected metrics. This can result in ATtILA for ArcGIS being unable to located the specified field in the copied dataset. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#field-does-not-exist-within-table-error)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## CHM Help document does not display content  

When opening ATtILA for ArcGIS"s CHM Help file, one of the following screenshots is displayed:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorChmFailsOnNetwork.png> "CHM Help Document failure to launch screenshot")
  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorChmEmptyContent.png> "CHM Help Document empty content screenshot")

This error often occurs when the CHM Help file is located on a network drive. To resolve, copy the file onto a local drive and reopen.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#chm-help-document-does-not-display-content)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Tool appears to run but does not finish  

If one of ATtILA for ArcGIS's tools 'hangs' (i.e., you enter all the necessary tool inputs and click OK, but the tool never finishes):

* Open Windows Task Manager and select the hung ArcGIS application in the Applications Tab - Click End Task
* Reopen the ArcGIS application where the problem occurred
* Right-click on the tool and open it's properties
* Check under the source tab to be sure that the 'Run Python script in process' box is checked

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ATtILAToolPropertiesSource.png>)

That should solve the problem.

To relaunch the tool with all it's previously set parameters, checkboxes, and options, do the following:

* Open the 'Not Run' shortcut menu in the Geoprocessing \> [Results Window](<http://resources.arcgis.com/en/help/main/10.1/index.html#//002100000013000000> "target=\"\_blank\"")
* Right-click on the tool execution that failed
* Select 'Re-Run'

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#tool-appears-to-run-but-does-not-finish)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Unable to Determine Conversion Factor  

This error is triggered when ATtILA for ArcGIS is unable to determine the conversion factor necessary to convert output linear units to metric units. The following two possible scenario's have been identified when this may occur.

1. Output Coordinates are not set to a system defined with angular units of Decimal Degrees.  

    Please be sure that the Environment Settings \> Output Coordinates are not set to a system defined with angular units of Decimal Degrees. If an Environment Settings \> Output Coordinates is not set, please be sure to select an 'Input reporting unit feature' that does not have a spatial reference defined with angular units of decimal degrees.

2. Output Coordinates unit name is not found in the look up tables used by ATtILA for ArcGIS for metric conversions  

    It is also possible for this error to occur if the linear units name defined in the Output Coordinates, if one is set, or the linear units property of the 'Input reporting unit feature', if an Output Coordinates is not set, is not found in ATtILA for ArcGIS's look up table for metric conversion factors. Please compare your linear units with those found in the list of [Conversion Factors][ConversionFactors] located in the appendix. If the linear units name is not found, it will be necessary to change the Output Coordinates in the Environment Settings to one found in the look table or to project the 'Input reporting unit feature' to a projection with a linear units property known to ATtILA for ArcGIS.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#unable-to-determine-conversion-factor)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

## Undefined Values in LCC XML Document  

For tools in ATtILA for ArcGIS that utilize an [LCC XML document][LccXmlDocument], (i.e., tools that utilize a land cover raster input) ATtILA for ArcGIS will examine all of the values found in that tool's selected land cover raster and compare them to those values supplied in the LCC XML document. The values in the LCC XML document are gathered from both the [Values Element][Values Element] section of the document and the [Classes Element][Classes Element] section. Any values found in the grid but not found in the LCC XML document will be reported to the user with a warning message is added to the tool's View Details box and the Geoprocessing \> History window. The user can then determine if the reported values were either accidentally or purposely omitted from the LCC XML document or were possibly incorrectly transcribed. A report of missing values may also indicate that the wrong LCC Schema was selected for the input raster layer, or that the wrong raster layer was input for the selected LCC Schema.

Example:
>LCC XML file: grid value(s) [31, 41, 42, 43, 52, 71, 81, 82, 90, 95] undefined in LCC XML file - Please refer to the ATtILA documentation regarding undefined values.

***NOTE: Not all values found in the land cover grid need to be included in the LCC XML document.** Only land cover values that are of interest to the user (e.g., values for forest or agriculture land cover types) need to be accounted for. If this is the case, and the LCC XML document was constructed to analyze only a subset of land cover classes from the land cover raster, then the warning message from ATtILA from ArcGIS is superfluous and can be ignored.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#undefined-values-in-lcc-xml-document)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)



[Values Element]:https://github.com/USEPA/ATtILA2/wiki/Land-Cover-Classification#values-element  

[Classes Element]:https://github.com/USEPA/ATtILA2/wiki/Land-Cover-Classification#classes-element  

[LccXmlDocument]:https://github.com/USEPA/ATtILA2/wiki/Land-Cover-Classification#attilas-lcc-xml-document  

[CAEM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#core-and-edge-metrics  

[FLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#floodplain-land-cover-proportions  

[FLCV]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#facility-land-cover-views  

[LCCC]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-coefficients-calculator  

[LCD]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-diversity  

[LCOSP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-on-slope-proportions  

[LCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-proportions  

[NP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#neighborhood-proportions  

[PLCV]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#population-land-cover-views  

[PM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#patch-metrics  

[RDM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#road-density-metrics  

[RLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#riparian-land-cover-proportions  

[SDM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#stream-density-metrics  

[SPLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#sample-point-land-cover-proportions  

[ConversionFactors]:https://github.com/USEPA/ATtILA2/wiki/Appendix#conversion-factors  

