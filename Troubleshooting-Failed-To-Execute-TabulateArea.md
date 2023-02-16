# Failed to execute (TabulateArea)  

When running a tool that uses a Land cover grid ([Core and Edge Metrics](<Tool-Core-and-Edge-Metrics>), [Floodplain Land Cover Proportions](<Tool-Floodplain-Land-Cover-Proportions>), [Facility Land Cover Views](<Tool-Facility-Land-Cover-Views>), [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficient-Calculator>), [Land Cover Diversity](<Tool-Land-Cover-Diversity>), [Land Cover on Slope Proportions](<Tool-Land-Cover-on-Slope-Proportions>), [Land Cover Proportions](<Tool-Land-Cover-Proportions>), [Population Land Cover Views](<Tool-Population-Land-Cover-Views>), [Patch Metrics](<Tool-Patch-Metrics>), [Riparian Land Cover Proportions](<Tool-Riparian-Land-Cover-Proportions>), and [Sample Point Land Cover Proportions](<Tool-Sample-Point-Land-Cover-Proportions>)), an error may occur indicating that TabulateArea failed to execute:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteTabulateArea.png?raw=true> "Example TabulateArea failure screenshot")

The issue is that raster geoprocessing tools convert other formats to GRID format internally, then perform the analysis, then re-convert the GRID back out to the desired format. The limit is reached at the conversion to the GRID format; GRID's have an upper limit of 2.1 billion cells in their INFO table. The only workaround for this is breaking your data down into smaller chunks before running the tabulate area tool or by selecting a larger processing cell size. The larger processing cell size may allow the process to finish, but the output results will be of a more generalized nature.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Failed to execute (Intersect)][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Failed to save raster dataset][Next]
***

[Page Top]: #failed-to-execute-tabulatearea
[Previous]: <Troubleshooting-Failed-To-Execute-Intersect>
[Next]: <Troubleshooting-Failed-To-Save-Raster-Dataset>

