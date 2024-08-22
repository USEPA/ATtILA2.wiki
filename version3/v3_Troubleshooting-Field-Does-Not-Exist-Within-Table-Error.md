# \{FIELD\} does not exist within table error  

When running the [Road Density Metrics](<v3_Tool-Road-Density-Metrics>) or the [Stream Density Metrics](<v3_Tool-Stream-Density-Metrics>) tool, an error may occur indicating that a field does not exists:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorOrderFieldNotFound.png?raw=true> "Example field does not exist error screenshot")

This error may be caused by problems with the field used to classify the different road or stream features (Road class field or Stream order field, respectively).

If an input feature layer contains a reserved keyword such as ORDER as a field name, that field name is altered slightly by ArcGIS when the input feature layer is copied. ATtILA copies several of the input feature layers while processing selected metrics. This can result in ATtILA being unable to located the specified field in the copied dataset. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") {FIELD} already exists error][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Invalid extent error][Next]
***

[Page Top]: #field-does-not-exist-within-table-error 
[Previous]: <v3_Troubleshooting-Field-Already-Exists-Error>
[Next]: <v3_Troubleshooting-Invalid-Extent-Error>
