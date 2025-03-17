# Identify Overlapping Polygons

| [Summary](<Utility-Identify-Overlapping-Polygons#Summary>) | [Usage](<Utility-Identify-Overlapping-Polygons#USAGE>) | [Syntax](<Utility-Identify-Overlapping-Polygons#Syntax>) |

## Summary

Determines whether an input polygon feature layer contains overlapping polygons, and creates new non-overlapping feature layers.

## Usage

* ***NOTE**: Processing time for this tool varies depending on the number of polygons in the **Input polygon features** layer. To minimize processing time, consider creating a new **Input polygon features** layer that does not include unwanted polygons. This tool may create multiple polygon layers which will consume disk space in the **Output workspace**. If the **Output workspace** resides on a disk with limited disk space, the tool may fail during processing. To prevent this, consider changing the **Output workspace** to a location with sufficient available disk space, or free up disk space on the disk in which the current **Output workspace** resides to accommodate the new polygon layers.*
* This tool processes all polygons in the **Input polygon features** layer regardless of selections set. The ability to limit discovery of overlaps to only selected polygons is not supported in this release.
* When overlapping polygons are discovered in the **Input polygon features** layer, the tool creates new polygon layers. The number of new layers is based on the maximum number of overlaps for any individual polygon. For example, when one or more polygons in the **Input polygon features** layer are overlapped by, at most, one other polygon, the tool produces two new non-overlapping polygon layers. When one or more polygons are overlapped by two other polygons, the tool produces three new non-overlapping polygons layers, etc.
* When the **Check for overlaps only** option is enabled, no new layers are created. Therefore, the **Output workspace** is grayed out.

## Syntax

IOP (Input\_polygon\_features, Output\_workspace, Check\_for\_overlaps\_only)

| Parameter | Explanation | Data Type |
| --- | --- | --- |
| Input\_polygon\_features | The vector polygon dataset upon which the overlapping polygon check will be performed. | Feature Layer |
| Output\_workspace | The output location in which new polygon layers will be saved if overlapping polygons are present in the Input polygon features.<br><br> If the Output workspace is a file folder, new layers will be saved as shapefiles. If the Output workspace is a geodatabase, new layers will be saved as geodatabase feature classes. | Workspace |
| Check\_for\_overlaps\_only (Optional) | Specifies whether the process will result in new non-overlapping polygon layers.<br><br>  <ul> <li>false - Non-overlapping polygon layers will be produced. This is the default.</li> <li>true - Non-overlapping polygon layers will not be produced. Instead, the tool will simply determine whether overlapping polygons exist in the Input polygon features layer, and, if so, the number of overlaps present. These results are reported in the tool results box.</li> </ul> | Boolean |

## Credits

## Use limitations

There are no access and use limitations for this item.  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Create Walkability Cost Raster][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Process NHD for EnviroAtlas Analysis][Next]
***

[Page Top]: #identify-overlapping-polygons
[Previous]: <Utility-Create-Walkability-Cost-Raster>
[Next]: <Utility-Process-NHD-for-EnviroAtlas-Analyses>
 