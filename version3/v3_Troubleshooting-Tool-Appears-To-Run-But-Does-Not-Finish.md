# Tool appears to run but does not finish  

If one of ATtILA's tools 'hangs' (i.e., you enter all the necessary tool inputs and click OK, but the tool never finishes):

* Open Windows Task Manager and select the hung ArcGIS application in the Applications Tab - Click End Task
* Reopen the ArcGIS application where the problem occurred
* Right-click on the tool and open it's properties
* Check under the source tab to be sure that the 'Run Python script in process' box is checked

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ATtILAToolPropertiesSource.png?raw=true> "Screenshot of ArcGIS Desktop tool properties dialog box")

That should solve the problem.

To relaunch the tool with all it's previously set parameters, checkboxes, and options, do the following:

* Open the 'Not Run' shortcut menu in the Geoprocessing \> [Results Window](<http://resources.arcgis.com/en/help/main/10.1/index.html#//002100000013000000> "target=\"\_blank\"")
* Right-click on the tool execution that failed
* Select 'Re-Run'

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Invalid extent error][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Unable to Determine Conversion Factor][Next]
***

[Page Top]: #tool-appears-to-run-but-does-not-finish  
[Previous]: <v3_Troubleshooting-Invalid-Extent-Error>
[Next]: <v3_Troubleshooting-Unable-To-Determine-Conversion-Factor>
 
