# Invalid extent error  

Most ATtILA tools involve processing two or more geospatial inputs. If at least one of these inputs does not overlap with the others, the tool operation will fail. The example below shows the error message reported when non-overlapping inputs for **Reporting unit feature** and **Population raster or polygon features** are used in the [Population in Floodplain Metrics](<v3_Tool-Population-In-Floodplain-Metrics>) tool. 

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorInvalidExtent.png?raw=true> "Example Field already exists error screenshot")

According to ArcGIS Pro Online Help, when ERROR 010568 is encountered:

*"Set the Output Extent environment to the extent you want to process. If this does not resolve the error, make sure your dataset extents overlap. To confirm that your dataset extents overlap, project them into the same spatial reference."*

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") {FIELD} does not exist within table error][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Tool appears to run but does not finish][Next]
***

[Page Top]: #Invalid-extent-error  
[Previous]: <v3_Troubleshooting-Field-Does-Not-Exist-Within-Table-Error>
[Next]: <v3_Troubleshooting-Tool-Appears-To-Run-But-Does-Not-Finish>
 