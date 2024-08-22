# Failed to execute (TabulateArea)  

When running a tool that uses a Land cover grid ([Core and Edge Metrics](<v3_Tool-Core-and-Edge-Metrics>), [Floodplain Land Cover Proportions](<v3_Tool-Floodplain-Land-Cover-Proportions>), [Facility Land Cover Views](<v3_Tool-Facility-Land-Cover-Views>), [Land Cover Coefficient Calculator](<v3_Tool-Land-Cover-Coefficient-Calculator>), [Land Cover Diversity](<v3_Tool-Land-Cover-Diversity>), [Land Cover on Slope Proportions](<v3_Tool-Land-Cover-on-Slope-Proportions>), [Land Cover Proportions](<v3_Tool-Land-Cover-Proportions>), [Population Land Cover Views](<v3_Tool-Population-Land-Cover-Views>), [Patch Metrics](<v3_Tool-Patch-Metrics>), [Riparian Land Cover Proportions](<v3_Tool-Riparian-Land-Cover-Proportions>), and [Sample Point Land Cover Proportions](<v3_Tool-Sample-Point-Land-Cover-Proportions>)), an error may occur indicating that TabulateArea failed to execute:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteTabulateArea.png?raw=true> "Example TabulateArea failure screenshot")

The issue is that raster geoprocessing tools convert other formats to GRID format internally, then perform the analysis, then re-convert the GRID back out to the desired format. The limit is reached at the conversion to the GRID format; GRID's have an upper limit of 2.1 billion cells in their INFO table. The only workaround for this is breaking your data down into smaller chunks before running the tabulate area tool or by selecting a larger processing cell size. The larger processing cell size may allow the process to finish, but the output results will be of a more generalized nature.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Failed to execute (Intersect)][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Failed to save raster dataset][Next]
***

[Page Top]: #failed-to-execute-tabulatearea
[Previous]: <v3_Troubleshooting-Failed-To-Execute-Intersect>
[Next]: <v3_Troubleshooting-Failed-To-Save-Raster-Dataset>

