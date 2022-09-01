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


## Intermediate Files

- **id\_\[Road\_feature\]\_Prj\_#** -

- **id\_\[Road\_feature\]\_SglPrt\_#** -

- **id\_\[Road\_feature\]\_Merged\_#** -

- **id\_\[Road\_feature\]\_UnSplit\_#** -

- **id\_\[Road\_feature\]\_Intersections\_#** -



## Code Samples  

Intersection Density example 1 (Python window)

This example returns a raster with an estimate of the number of road intersections per square kilometer for every cell in the output raster. The option to merge roads of the same class in close proximity to each other was not selected. The option to retain the intermediate calculation products was selected.

```PYTHON

import arcpy
arcpy.ImportToolbox(r"D:\Destination Folder\ATtILA v2.tbx")

Road_feature = r"D:\pyexamples\data.gdb\Roads"
Merge_divided_roads = False
Merge_field = None
Merge_distance = None
Output_Coordinate_System =  'PROJCS["Albers_Conical_Equal_Area",GEOGCS["GCS_North_American_1983",DATUM["D_North_American_1983",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Albers"],PARAMETER["false_easting",0.0],PARAMETER["false_northing",0.0],PARAMETER["central_meridian",-96.0],PARAMETER["standard_parallel_1",29.5],PARAMETER["standard_parallel_2",45.5],PARAMETER["latitude_of_origin",23.0],UNIT["Meter",1.0]]'
Density_raster_cell_size = 10
Density_raster_search_radius = 750
Density_raster_area_units = "SQUARE KILOMETERS"
Output_raster = r"D:\pyexamples\results.gdb\Road_Intersection_Hotspots2"
Select_options = "'INTERMEDIATES  -  Retain Intermediate Layers Generated During Metric Calculation'"

arcpy.ATtILA.ID(Road_feature,
                Merge_divided_roads,
                Merge_field,
                Merge_distance,
                Output_Coordinate_System,
                Density_raster_cell_size,
                Density_raster_search_radius,
                Density_raster_area_units,
                Output_raster,
                Select_options)

```

Intersection Density example 2 (Tool Details Messages)

This is a sample capture of the geoprocessing messages generated during a typical tool run. It is provided here to assist in the understanding of the tool's processing steps.

```

Start Time: Day, Month dd, yyyy hh:mm:ss AM/PM
Started: yyyy-mm-dd hh:mm:ss Setting up environment variables
Using Roads's extent for geoprocessing steps.
Time: yyyy-mm-dd hh:mm:ss Projecting Roads to Albers_Conical_Equal_Area. Intermediate: id_Roads_Prj_0
Time: yyyy-mm-dd hh:mm:ss Converting Multipart features to Singlepart. Intermediary output: id_Roads_SglPrt_0
Time: yyyy-mm-dd hh:mm:ss Merging divided road features. Intermediary output: id_Roads_Merged_0
Time: yyyy-mm-dd hh:mm:ss Unsplitting id_Roads_Merged_0. Intermediate: id_Roads_UnSplit_0
Time: yyyy-mm-dd hh:mm:ss Finding intersections. Intermediate: id_Roads_Intersections_0.
Time: yyyy-mm-dd hh:mm:ss Deleting identical intersections...
Time: yyyy-mm-dd hh:mm:ss Performing kernel density: Result saved as Road_Intersection_Hotspots2.
Adding output raster to Map view
Cleaning up intermediate datasets
Succeeded at Day, Month dd, yyyy hh:mm:ss AM/PM (Elapsed Time: ##.## units)

```


## Tags

There are no tags for this item.


## Credits  

There are no credits for this item.


## Use Limitations

There are no access and use limitations for this item.



[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]  

[Page Top]: #intersection-density  