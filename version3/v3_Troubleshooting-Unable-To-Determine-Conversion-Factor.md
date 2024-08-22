# Unable to Determine Conversion Factor  

This error is triggered when ATtILA is unable to determine the conversion factor necessary to convert output linear units to metric units. The following two possible scenario's have been identified when this may occur.

1. Output Coordinates are not set to a system defined with angular units of Decimal Degrees.  

    Please be sure that the Environment Settings \> Output Coordinates are not set to a system defined with angular units of Decimal Degrees. If an Environment Settings \> Output Coordinates is not set, please be sure to select an 'Input reporting unit feature' that does not have a spatial reference defined with angular units of decimal degrees.

2. Output Coordinates unit name is not found in the look up tables used by ATtILA for metric conversions  

    It is also possible for this error to occur if the linear units name defined in the Output Coordinates, if one is set, or the linear units property of the 'Input reporting unit feature', if an Output Coordinates is not set, is not found in ATtILA's look up table for metric conversion factors. Please compare your linear units with those found in the list of [Conversion Factors](<v3_Appendix-Conversion-Factors>) located in the appendix. If the linear units name is not found, it will be necessary to change the Output Coordinates in the Environment Settings to one found in the look table or to project the 'Input reporting unit feature' to a projection with a linear units property known to ATtILA.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Tool appears to run but does not finish][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Undefined Values in LCC XML Document][Next]
***

[Page Top]: #unable-to-determine-conversion-factor  
[Previous]: <v3_Troubleshooting-Tool-Appears-To-Run-But-Does-Not-Finish>
[Next]: <v3_Troubleshooting-Undefined-Values-In-Lcc-Xml-Document>

