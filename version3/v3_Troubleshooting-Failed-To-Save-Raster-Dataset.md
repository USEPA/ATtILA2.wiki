# Failed to save raster dataset  

This error has been detected when executing the [Neighborhood Proportions](<v3_Tool-Neighborhood-Proportions>) tool. Please report any additional instances of this error to: https://ecomments.epa.gov/enviroatlas/ and include “ATtILA” in the subject line.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToSaveRasterDataset.png?raw=true> "Example Failed to save raster dataset error screenshot")

This problem appears to occur when the **Overwrite existing outputs option** is toggled on or off between successive runs of the [Neighborhood Proportions](<v3_Tool-Neighborhood-Proportions>) tool, but may occur on its first run. Typically the 010240 error is caused when a raster with the same name or format already exists in the output workspace. While ATtILA checks for this condition during tool operation, a residual lock file may exist in the output workspace. 

This is an inconsistent error. Sometimes when the metric run is reattempted, using the exact same inputs, the metric run will finish. Another option is to select a new geodatabase as the output workspace. 

Finally, another option is to compact the geodatabase. For more information about compacting geodatabases, please see, ['Compact file geodatabases'](https://pro.arcgis.com/en/pro-app/2.9/help/data/geodatabases/manage-file-gdb/compact-file-and-personal-geodatabases.htm), in ArcGIS Pro's Online Help.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Failed to execute (TabulateArea)][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") {FIELD} already exists error][Next]
***

[Page Top]: #failed-to-save-raster-dataset 
[Previous]: <v3_Troubleshooting-Failed-To-Execute-TabulateArea>
[Next]: <v3_Troubleshooting-Field-Already-Exists-Error>

