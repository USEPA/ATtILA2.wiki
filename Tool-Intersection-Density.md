# Intersection Density  

## Summary  

Estimates the intersection density of roads within a given search radius for any pixel in the output raster. Intersections are defined as any point where three or more roads meet and density is calculated using kernel density, where closer intersections are weighted higher than further intersections.  

The kernel density operation uses the Planar option for calculations. For accurate results, the analysis should to be performed at a local scale with a projection that accurately maintains the correct distance and area.  


## Usage  

To be edited.


## Syntax  

ID (Road\_feature, \{Merge\_divided\_roads\}, \{Merge\_field\}, Merge\_distance, Output\_Coordinate\_System, Density\_raster\_cell\_size, Density\_raster\_search\_radius, Density\_raster\_area\_units, Output\_raster, \{Select\_options\})

| Parameter | Explanation | Data Type |
| --- | --- | --- |  
| Road\_feature | The vector line dataset representing roads or other linear features to be measured. | Feature Layer |  
| Merge\_divided\_roads (Optional) | Specifies whether to merge matched pairs of divided roads into single-line road features before calculating intersection points. Matched pairs of roads are merged if they are the same road class, trend generally parallel to one another, and are within the merge distance apart.<br><br>  <ul> <li>false - Divided roads will not be merged. This is the default.<br>  </li> <li>true - Divided roads will be merged before intersections are located.</li> </ul> | Boolean |  
| Merge\_field (Optional) | The field that contains road classification information. Only parallel, proximate roads of equal classification will be merged. A value of 0 (zero) locks a feature to prevent it from participating in merging.<br><br> This parameter may be left blank. If blank, all parallel roads within the specified distance will be merged. |  |  
| Merge\_distance | The minimum distance apart, in the specified units, for equal-class, relatively parallel road features to be merged. This distance must be greater than zero. | Linear Unit |  
| Output\_Coordinate\_System | The coordinate system used for the output data.<br><br> Its linear units are used to define the distance units in Merge distance, Density raster cell size, and Density raster search radius parameters. | Coordinate System |  
| Density\_raster\_cell\_size | The cell size of the output raster that will be created.<br><br> Units use the linear unit of the Output Coordinate System. | Double |  
| Density\_raster\_search\_radius | The search radius within which to calculate density. Units are based on the linear unit of the projection of the output spatial reference.<br><br> For example, if the units are meters—to include all features within a one-mile neighborhood—set the search radius equal to 1609.344 (1 mile = 1609.344 meters).<br><br> The default search radius is computed specifically for the input dataset using a spatial variant of Silverman's Rule of Thumb (Silverman, 1986) that is robust enough for spatial outliers (points that are far away from the rest of the points). See the usage tips for a description of the algorithm. | Double |  
| Density\_raster\_area\_units | The area units of the output density values. | String |  
| Output\_raster | The output intersection density raster.<br><br> It is always a floating point raster. | Raster Dataset |  
| Select\_options (Optional) | One tool option is available to provide additional information:<br><br>  <ul> <li>Retain Intermediate Layers Generated During Metric Calculation - Saves the intermediate data layers that are normally deleted after processing is complete.</li> </ul> | Multiple Value |  


## Tool Messages (Example)  


## Code Samples  

Intersection Density example (Python window)




***NOTE**: ATtILA tools that utilize the **Report metrics for these classes** parameter will clear all class selections when the tool is opened. This results in setting any variable set for that parameter to **None** when calling the tool from a script. Because of this, the standard scripting syntax (e.g. arcpy.ATtILA.LCP(variable 1, variable 2, variable 3, etc.) will fail. To overcome this idiosyncrasy, use the scripting example provided below.*

```PYTHON



```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.



[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]  

[Page Top]: #intersection-density  