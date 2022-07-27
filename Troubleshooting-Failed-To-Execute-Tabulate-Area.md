## Failed to execute (TabulateArea)  

When running a tool that uses a Land cover grid ([Core and Edge Metrics][CAEM], [Floodplain Land Cover Proportions][FLCP], [Facility Land Cover Views][FLCV], [Land Cover Coefficient Calculator][LCCC], [Land Cover Diversity][LCD] [Land Cover on Slope Proportions][LCOSP], [Land Cover Proportions][LCP], [Population Land Cover Views][PLCV], [Patch Metrics][PM], [Riparian Land Cover Proportions][RLCP], and [Sample Point Land Cover Proportions][SPLCP]), an error may occur indicating that TabulateArea failed to execute:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ErrorFailedToExecuteTabulateArea.png?raw=true> "Example TabulateArea failure screenshot")

The issue is that raster geoprocessing tools convert other formats to GRID format internally, then perform the analysis, then re-convert the GRID back out to the desired format. The limit is reached at the conversion to the GRID format; GRID's have an upper limit of 2.1 billion cells in their INFO table. The only workaround for this is breaking your data down into smaller chunks before running the tabulate area tool or by selecting a larger processing cell size. The larger processing cell size may allow the process to finish, but the output results will be of a more generalized nature.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]  

[Page Top]: #failed-to-execute-tabulate-area  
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
