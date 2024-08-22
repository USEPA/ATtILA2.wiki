# Failed to execute (Intersect)  

This error has been detected when executing the [Riparian Land Cover Proportions](<v3_Tool-Riparian-Land-Cover-Proportions>) tool. Please report any additional instances of this error to: https://ecomments.epa.gov/enviroatlas/ and include “ATtILA” in the subject line.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteIntersect.png?raw=true> "Example Intersect failure screenshot")

This problem appears to occur when the input reporting unit feature consists of a large number of reporting units and/or covers a large geographic area. When the ArcGIS software tries to tile the data to process the dataset, the tiling process appears to fails, usually during the reassembly stage. This is an inconsistent error. Sometimes when the metric run is reattempted, using the exact same inputs, the metric run will finish.

If the metric run fails a second or third time, we recommend using the selection tool and selecting approximately half of the input reporting unit features, exporting the selected reporting units into a new dataset, and reattempting the metric run with the new dataset as the input reporting unit theme. 

Continue the reduction process until the metric run runs to completion or until a single reporting unit remains.

If the metric run fails with only one reporting unit feature as the input reporting unit theme, it is likely that there is an error in one of the other input datasets within the confines of the recalcitrant reporting unit. Close inspection of the other input datasets in this area may reveal the problem (e.g. poor digitization of input data as in nodes not being used at line intersections).

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Failed to execute (AddField)][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Failed to execute (TabulateArea)][Next]
***

[Page Top]: #failed-to-execute-intersect
[Previous]: <v3_Troubleshooting-Failed-To-Execute-AddField>
[Next]: <v3_Troubleshooting-Failed-To-Execute-TabulateArea>
  
