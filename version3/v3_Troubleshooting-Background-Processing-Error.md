# Background Processing error  

When running a tool in which the output and intermediate files are directed to be saved to a file geodatabase, the following Background Processing error may occur:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorBackgroundProcessing.png?raw=true> "Background Processing error dialog")

This error may be due to an incompletely deleted file geodatabase, such as the attilaScratchWorkspace.gdb. This occurs periodically when the attilaScratchWorkspace.gdb is deleted using ArcCatalog. While the geodatabase may be successfully deleted and no longer appear in the ArcCatalog interface, some folders and files may linger.

To correct this, simply open Windows Explorer, navigate to the disk location where the file geodatabase formerly resided, and delete the lingering geodatabase folder and its contents.

***NOTE**: ArcGIS Pro will report 'ERROR 999999: Something unexpected caused the tool to fail.' when ATtILA attempts to write to a corrupted geodatabase. The solution is the same.*

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Troubleshooting][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Excluded Values in Class Definitions][Next]
***

[Page Top]: #background-processing-error
[Previous]: <v3_Troubleshooting>
[Next]: <v3_Troubleshooting-Excluded-Values-In-Class-Definitions>

