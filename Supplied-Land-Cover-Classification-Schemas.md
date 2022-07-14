## Introduction

An attempt has been made to standardize the land cover classification compiled metric fields among the C-CAP, MULC, NLCD (1992 Beta), NLCD, and WorldCover data sets. Slightly different land cover classification schemes were used for each of these, although in some cases the only real difference is in the nomenclature. For example, NLCD (1992 Beta) describes three urban classes as low density residential, high density residential, and commercial/industrial. Later NLCD outputs and C-CAP describe the three urban classes as low intensity developed, medium intensity developed, and high intensity developed. In the standard land cover classifications provided here, the latter terminology was adopted, primarily to aid the user in making comparisons among these data sets. The Developed metric for each consists of these three urban descriptions plus urban grasslands.

In a few cases, it was not possible to complete standardization. The NLCD (1992 Beta) data contains separate descriptions of natural and man-made barren lands, while the later NLCD and C-CAP data do not make this distinction. Therefore, the user must be cautious in making comparisons or drawing conclusions based on the barren metric.

Supplied schemes may be designated as either "ALL" or "LAND" (e.g. NLCD ALL vs. NLCD LAND). Schemes designated as "ALL" include all land cover classes in reporting unit area calculations, while those designated as "LAND" include only terrestrial land cover classes, with non-terrestrial land cover classes such as water and snow/ice excluded.

When a classification scheme with excluded land cover classes is selected, the areas of the excluded classes are disregarded in metric calculations. This means, when selecting a "LAND" classification scheme, the tool will process individual land cover classes and calculate metrics based on the total terrestrial area they occupy within the reporting unit, rather than the percent of the total area within the reporting unit. Thus, when using a "LAND" classification scheme, a calculated output value of 70% forest in say the Land Cover Proportions tool means that 70% of the land area in the reporting unit is covered by forest.

Five sets of land cover classification schemas supplied with ATtILA:

  * [**C-CAP ALL**](#c-cap-all)
  * [**C-CAP LAND**](#c-cap-land)

<br>

  * [**MULC Blended Levels ALL**](#mulc-blended-levels-all)
  * [**MULC Blended Levels LAND**](#mulc-blended-levels-land)

<br>

  * [**NLCD (1992 Beta) ALL**](#nlcd-1992-beta-all)
  * [**NLCD (1992 Beta) LAND**](#nlcd-1992-beta-land)

<br>

  * [**NLCD ALL**](#nlcd-all)
  * [**NLCD LAND**](#nlcd-land)

<br>

  * [**WorldCover 2020 ALL**](#worldcover-2020-all)
  * [**WorldCover 2020 LAND**](#worldcover-2020-land)

They are stored in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder (see [Installing ATtILA][Installing ATtILA]).

***
***

## C-CAP ALL

**Coastal Change Analysis Program ALL**

No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit).

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

For more information about the C-CAP dataset go to: https://coast.noaa.gov/digitalcoast/data/ccapregional.html

**C-CAP ALL - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 0 | Background | yes |  |  |  |  |
| 1 | Unclassified |  |  |  |  | UC |
| 2 | High Intensity Developed |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 3 | Medium Intensity Developed |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 4 | Low Intensity Developed |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 5 | Open Spaces Developed |  |  |  | 0.1 | UI, dev, devo |
| 6 | Cultivated Crop |  | 5.0 | 0.9 |  | UI, agr, agrc |
| 7 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 8 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 9 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 10 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 11 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 12 | Scrub/Shrub |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 13 | Palustrine Forested Wetland |  | 2.5 | 0.25 | 0.02 | NI, wtl, wtlw |
| 14 | Palustrine Scrub/Shrub Wetland |  | 0.4 | 0.04 | 0.02 | NI, wtl, wtlw |
| 15 | Palustrine Emergent Wetland |  | 0.3 | 0.06 | 0.02 | NI, wtl, wtle |
| 16 | Estuarine Forested Wetland |  | 2.5 | 0.25 | 0.02 | NI, wtl, wtlw |
| 17 | Estuarine Scrub/Shrub Wetland |  | 0.4 | 0.04 | 0.02 | NI, wtl, wtlw |
| 18 | Estuarine Emergent Wetland |  | 0.3 | 0.06 | 0.02 | NI, wtl, wtle |
| 19 | Unconsolidated Shore |  |  |  |  | NI, bar |
| 20 | Barren Land |  |  |  |  | NI, bar |
| 21 | Open Water |  |  |  |  | NI, wtr |
| 22 | Palustrine Aquatic Bed |  |  |  |  | NI, wtr |
| 23 | Estuarine Aquatic Bed |  |  |  |  | NI, wtr |
| 24 | Tundra |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 25 | Perennial Ice/Snow |  |  |  |  | NI, wtr |

<br>

**C-CAP ALL - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25 |
| Herbaceous | hrb | 8 |
| Forest | for | 9,10,11 |
| Shrubland | shb | 12 |
| Wetland | wtl | 13,14,15,16,17,18 |
| Woody Wetland | wtlw | 13,14,16,17 |
| Emergent Wetland | wtle | 15,18 |
| Barren | bar | 19,20 |
| Water | wtr | 21,22,23,25 |
| Tundra | tun | 24 |
| All Human Land Use | UI | 2,3,4,5,6,7 |
| Developed | dev | 2,3,4,5 |
| High Intensity Developed | devh | 2 |
| Medium Intensity Developed | devm | 3 |
| Low Intensity Developed | devl | 4 |
| Open Space Developed | devo | 5 |
| Agriculture | agr | 6,7 |
| Cultivated Crop | agrc | 6 |
| Pasture/Hay | agrp | 7 |
| Unclassified | UC | 1 |

<details><summary><b>View</b> C-CAP ALL XML</summary>
<p>

### C-CAP ALL XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>C-CAP ALL</name>
        <description>C-CAP ALL Land Cover Classification Schema. No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit). Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="Background" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="1" Name="Unclassified">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="2" Name="High Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="3" Name="Medium Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="4" Name="Low Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="5" Name="Open Space Developed">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="6" Name="Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="7" Name="Pasture/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="8" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="9" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="10" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="11" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="12" Name="Scrub/Shrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="13" Name="Palustrine Forested Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="14" Name="Palustrine Scrub/Shrub Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="15" Name="Palustrine Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="16" Name="Estuarine Forested Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="17" Name="Estuarine Scrub/Shrub Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="18" Name="Estuarine Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="19" Name="Unconsolidated Shore">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Barren Land">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Open Water">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="22" Name="Palustrine Aquatic Bed">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="23" Name="Estuarine Aquatic Bed">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="24" Name="Tundra">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="25" Name="Perennial Ice/Snow">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="8" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="9" />
                <value Id="10" />
                <value Id="11" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="12" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="13" />
                    <value Id="14" />
                    <value Id="16" />
                    <value Id="17" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="15" />
                    <value Id="18" />
                </class>
            </class>
            <class Id="bar" Name="Barren" filter="">
                <value Id="19" />
                <value Id="20" />
            </class>
            <class Id="wtr" Name="Water" filter="">
                <value Id="21" />
                <value Id="22" />
                <value Id="23" />
                <value Id="25" />
            </class>
            <class Id="tun" Name="Tundra" filter="">
                <value Id="24" />
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devh" Name="High Intensity Developed" filter="">
                    <value Id="2" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="3" />
                </class>
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="4" />
                </class>
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="5" />
                </class>
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="6" />
                </class>
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="7" />
                </class>
            </class>
        </class>
        <class Id="UC" Name="Unclassified" filter="">
            <value Id="1" />
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#c-cap-all)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## C-CAP LAND

**Coastal Change Analysis Program LAND**

Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area.

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

For more information about the C-CAP dataset go to: https://coast.noaa.gov/digitalcoast/data/ccapregional.html

**C-CAP LAND - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 0 | Background | yes |  |  |  |  |
| 1 | Unclassified | yes |  |  |  |  |
| 2 | High Intensity Developed |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 3 | Medium Intensity Developed |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 4 | Low Intensity Developed |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 5 | Open Spaces Developed |  |  |  | 0.1 | UI, dev, devo |
| 6 | Cultivated Crop |  | 5.0 | 0.9 |  | UI, agr, agrc |
| 7 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 8 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 9 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 10 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 11 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 12 | Scrub/Shrub |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 13 | Palustrine Forested Wetland |  | 2.5 | 0.25 | 0.02 | NI, wtl, wtlw |
| 14 | Palustrine Scrub/Shrub Wetland |  | 0.4 | 0.04 | 0.02 | NI, wtl, wtlw |
| 15 | Palustrine Emergent Wetland |  | 0.3 | 0.06 | 0.02 | NI, wtl, wtle |
| 16 | Estuarine Forested Wetland |  | 2.5 | 0.25 | 0.02 | NI, wtl, wtlw |
| 17 | Estuarine Scrub/Shrub Wetland |  | 0.4 | 0.04 | 0.02 | NI, wtl, wtlw |
| 18 | Estuarine Emergent Wetland |  | 0.3 | 0.06 | 0.02 | NI, wtl, wtle |
| 19 | Unconsolidated Shore |  |  |  |  | NI, bar |
| 20 | Barren Land |  |  |  |  | NI, bar |
| 21 | Open Water | yes |  |  |  |  |
| 22 | Palustrine Aquatic Bed | yes |  |  |  |  |
| 23 | Estuarine Aquatic Bed | yes |  |  |  |  |
| 24 | Tundra |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 25 | Perennial Ice/Snow | yes |  |  |  |  |

<br>

**C-CAP LAND - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All NIural Land Use | NI | 8,9,10,11,12,13,14,15,16,17,18,19,20,24 |
| Herbaceous | hrb | 8 |
| Forest | for | 9,10,11 |
| Shrubland | shb | 12 |
| Wetland | wtl | 13,14,15,16,17,18 |
| Woody Wetland | wtlw | 13,14,16,17 |
| Emergent Wetland | wtle | 15,18 |
| Barren | bar | 19,20 |
| Tundra | tun | 24 |
| All Human Land Use | UI | 2,3,4,5,6,7 |
| Developed | dev | 2,3,4,5 |
| High Intensity Developed | devh | 2 |
| Medium Intensity Developed | devm | 3 |
| Low Intensity Developed | devl | 4 |
| Open Space Developed | devo | 5 |
| Agriculture | agr | 6,7 |
| Cultivated Crop | agrc | 6 |
| Pasture/Hay | agrp | 7 |
| Unclassified | UC | 1 |

<details><summary><b>View</b> C-CAP LAND XML</summary>
<p>

### C-CAP LAND XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>C-CAP LAND</name>
        <description>C-CAP LAND Land Cover Classification Schema. Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area. Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="Background" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="1" Name="Unclassified" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="2" Name="High Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="3" Name="Medium Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="4" Name="Low Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="5" Name="Open Space Developed">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="6" Name="Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="7" Name="Pasture/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="8" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="9" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="10" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="11" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="12" Name="Scrub/Shrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="13" Name="Palustrine Forested Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="14" Name="Palustrine Scrub/Shrub Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="15" Name="Palustrine Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="16" Name="Estuarine Forested Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="17" Name="Estuarine Scrub/Shrub Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="18" Name="Estuarine Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="19" Name="Unconsolidated Shore">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Barren Land">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Open Water" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="22" Name="Palustrine Aquatic Bed" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="23" Name="Estuarine Aquatic Bed" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="24" Name="Tundra">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="25" Name="Perennial Ice/Snow" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="8" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="9" />
                <value Id="10" />
                <value Id="11" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="12" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="13" />
                    <value Id="14" />
                    <value Id="16" />
                    <value Id="17" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="15" />
                    <value Id="18" />
                </class>
            </class>
            <class Id="bar" Name="Barren" filter="">
                <value Id="19" />
                <value Id="20" />
            </class>
            <class Id="tun" Name="Tundra" filter="">
                <value Id="24" />
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devh" Name="High Intensity Developed" filter="">
                    <value Id="2" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="3" />
                </class>
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="4" />
                </class>
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="5" />
                </class>
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="6" />
                </class>
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="7" />
                </class>
            </class>
        </class>
        <class Id="UC" Name="Unclassified" filter="" />
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#c-cap-land)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## MULC Blended Levels ALL

**US EPA EnviroAtlas Meter-Scale Urban Land Cover ALL**

No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit).

No coefficient values for impervious area, nitrogen loading, or phosphorous loading calculations are provided.

For more information about the MULC Blended Levels dataset go to: https://www.mdpi.com/2072-4292/12/12/1909

For US EPA EnviroAtlas community specific MULC, you can access fact sheets from https://enviroatlas.epa.gov/enviroatlas/DataFactSheets/pdf/Supplemental/Landcover.pdf

**MULC Blended Levels ALL - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 10 | Water |  |  |  |  |  |
| 20 | Impervious Surface |  |  |  |  | imp |
| 30 | Soil and Barren |  |  |  |  | bar |
| 40 | Trees and Forest |  |  |  |  | green, veg, for, mfor |
| 52 | Shrubs |  |  |  |  | green, veg, shb |
| 70 | Grass and Herbaceous |  |  |  |  | green, veg, grs |
| 80 | Row Crops |  |  |  |  | green, ag, agrc |
| 82 | Orchards |  |  |  |  | green, ag, agor, veg, mfor |
| 91 | Woody Wetlands |  |  |  |  | green, veg, for, mfor, wet, wetw |
| 92 | Emergent Wetlands |  |  |  |  | green, veg, wet, wete |

<br>

**MULC Blended Levels ALL - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Vegetative Areas | green | 40,52,70,80,82,91,92 |
| Agriculture | ag | 80,82 |
| Row Crops | agrc | 80 |
| Orchards | agor | 82 |
| Natural Vegetation | veg | 40,52,70,82,91,92 |
| Trees/Forest, and Woody Wetlands | for | 40,91 |
| Trees/Forest, Orchards, and Woody Wetlands | mfor | 40,82,91 |
| Grass and Herbaceous | grs | 70 |
| Shrub | shb | 52 |
| Wetlands | wet | 91, 92 |
| Woody Wetlands | wetw | 91 |
| Emergent Wetlands | wete | 92 |
| Soil and Barren | bar | 30 |
| Impervious Surface | imp | 20 |
| Water | wtr | 10 |


<details><summary><b>View</b> MULC Blended Levels ALL XML</summary>
<p>

### MULC Blended Levels ALL XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>EnviroAtlas Meter-Scale Urban Land Cover LAND</name>
        <description>The EnviroAtlas One Meter-scale Urban Land Cover (MULC) Data were generated individually for each EnviroAtlas community. Source imagery varies by community. Land cover classes mapped also vary by community and include the following: water, impervious surfaces, soil and barren land, trees, shrub, grass and herbaceous, agriculture, orchards, woody wetlands, and emergent wetlands. No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit). Percentage metrics are based on the effective area of a reporting unit, not necessarily its total area.</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="10" Name="Water">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Impervious Surface">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="30" Name="Soil and Barren">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="40" Name="Trees and Forest">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="52" Name="Shrubs">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="70" Name="Grass and Herbaceous">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="80" Name="Row Crops">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="82" Name="Orchards">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="91" Name="Woody Wetlands">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="92" Name="Emergent Wetlands">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="green" Name="All Vegetative Areas" filter="">
            <class Id="ag" Name="Agriculture" filter="">
                <class Id="agrc" Name="Row Crops" filter="">
                    <value Id="80" />
                </class>
                <class Id="agor" Name="Orchards" filter="">
                    <value Id="82" />
                </class>
            </class>
            <class Id="veg" Name="Natural Vegetation" filter="">
                <class Id="for" Name="Trees/Forest, and Woody Wetlands" filter="">
                    <value Id="40" />
                    <value Id="91" />
                </class>
                <class Id="mfor" Name="Trees/Forest, Orchards, and Woody Wetlands" filter="">
                    <value Id="40" />
                    <value Id="82" />
                    <value Id="91" />
                </class>
                <class Id="grs" Name="Grass and Herbaceous" filter="">
                    <value Id="70" />
                </class>
                <class Id="shb" Name="Shrub" filter="">
                    <value Id="52" />
                </class>
                <class Id="wet" Name="Wetlands" filter="">
                    <class Id="wetw" Name="Woody Wetlands" filter="">
                        <value Id="91" />
                    </class>
                    <class Id="wete" Name="Emergent Wetlands" filter="">
                        <value Id="92" />
                    </class>
                </class>
            </class>
        </class>
        <class Id="bar" Name="Soil and Barren" filter="">
            <value Id="30" />
        </class>
        <class Id="imp" Name="Impervious Surface" filter="">
            <value Id="20" />
        </class>
        <class Id="wtr" Name="Water" filter="">
            <value Id="10" />
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#mulc-blended-levels-all)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## MULC Blended Levels LAND

**US EPA EnviroAtlas Meter-Scale Urban Land Cover LAND**

Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area.

No coefficient values for impervious area, nitrogen loading, or phosphorous loading calculations are provided.

For more information about the MULC Blended Levels dataset go to: https://www.mdpi.com/2072-4292/12/12/1909

For US EPA EnviroAtlas community specific MULC, you can access fact sheets from https://enviroatlas.epa.gov/enviroatlas/DataFactSheets/pdf/Supplemental/Landcover.pdf

**MULC Blended Levels LAND - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 10 | Water | yes |  |  |  |  |
| 20 | Impervious Surface |  |  |  |  | imp |
| 30 | Soil and Barren |  |  |  |  | bar |
| 40 | Trees and Forest |  |  |  |  | green, veg, for, mfor |
| 52 | Shrubs |  |  |  |  | green, veg, shb |
| 70 | Grass and Herbaceous |  |  |  |  | green, veg, grs |
| 80 | Row Crops |  |  |  |  | green, ag, agrc |
| 82 | Orchards |  |  |  |  | green, ag, agor, veg, mfor |
| 91 | Woody Wetlands |  |  |  |  | green, veg, for, mfor, wet, wetw |
| 92 | Emergent Wetlands |  |  |  |  | green, veg, wet, wete |

<br>

**MULC Blended Levels LAND - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Vegetative Areas | green | 40,52,70,80,82,91,92 |
| Agriculture | ag | 80,82 |
| Row Crops | agrc | 80 |
| Orchards | agor | 82 |
| Natural Vegetation | veg | 40,52,70,82,91,92 |
| Trees/Forest, and Woody Wetlands | for | 40,91 |
| Trees/Forest, Orchards, and Woody Wetlands | mfor | 40,82,91 |
| Grass and Herbaceous | grs | 70 |
| Shrub | shb | 52 |
| Wetlands | wet | 91, 92 |
| Woody Wetlands | wetw | 91 |
| Emergent Wetlands | wete | 92 |
| Soil and Barren | bar | 30 |
| Impervious Surface | imp | 20 |

<details><summary><b>View</b> MULC Blended Levels LAND XML</summary>
<p>

### MULC Blended Levels LAND XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>EnviroAtlas Meter-Scale Urban Land Cover LAND</name>
        <description>The EnviroAtlas One Meter-scale Urban Land Cover (MULC) Data were generated individually for each EnviroAtlas community. Source imagery varies by community. Land cover classes mapped also vary by community and include the following: water, impervious surfaces, soil and barren land, trees, shrub, grass and herbaceous, agriculture, orchards, woody wetlands, and emergent wetlands. Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not its total area.</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="10" Name="Water" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Impervious Surface">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="30" Name="Soil and Barren">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="40" Name="Trees and Forest">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="52" Name="Shrubs">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="70" Name="Grass and Herbaceous">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="80" Name="Row Crops">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="82" Name="Orchards">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="91" Name="Woody Wetlands">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="92" Name="Emergent Wetlands">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="green" Name="All Vegetative Areas" filter="">
            <class Id="ag" Name="Agriculture" filter="">
                <class Id="agrc" Name="Row Crops" filter="">
                    <value Id="80" />
                </class>
                <class Id="agor" Name="Orchards" filter="">
                    <value Id="82" />
                </class>
            </class>
            <class Id="veg" Name="Natural Vegetation" filter="">
                <class Id="for" Name="Trees/Forest, and Woody Wetlands" filter="">
                    <value Id="40" />
                    <value Id="91" />
                </class>
                <class Id="mfor" Name="Trees/Forest, Orchards, and Woody Wetlands" filter="">
                    <value Id="40" />
                    <value Id="82" />
                    <value Id="91" />
                </class>
                <class Id="grs" Name="Grass and Herbaceous" filter="">
                    <value Id="70" />
                </class>
                <class Id="shb" Name="Shrub" filter="">
                    <value Id="52" />
                </class>
                <class Id="wet" Name="Wetlands" filter="">
                    <class Id="wetw" Name="Woody Wetlands" filter="">
                        <value Id="91" />
                    </class>
                    <class Id="wete" Name="Emergent Wetlands" filter="">
                        <value Id="92" />
                    </class>
                </class>
            </class>
        </class>
        <class Id="bar" Name="Soil and Barren" filter="">
            <value Id="30" />
        </class>
        <class Id="imp" Name="Impervious Surface" filter="">
            <value Id="20" />
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#mulc-blended-levels-land)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## NLCD (1992 Beta) ALL

**National Land Cover Database (1992 Beta) ALL**

No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit).

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

Information for the 1992 version of the NLCD has been archived, but for general information about the National Land Cover Dataset go to:  http://www.mrlc.gov

**NLCD (1992 Beta) ALL - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 11 | Open Water |  |  |  |  | NI, wtr |
| 12 | Perennial Ice/Snow |  |  |  |  | NI, wtr |
| 21 | Low Intensity Developed (Residential) |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 22 | Medium Intensity Developed (Residential) |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 23 | High Intensity Developed (Commercial/Industrial/Transportation) |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 31 | Barren Land (Rock/Sand/Clay) |  |  |  |  | NI, bar |
| 32 | Quarry/Strip Mine/Gravel Pit |  |  |  |  | UI, mmb |
| 33 | Transitional |  |  |  |  | UI, mmb |
| 41 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 42 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 43 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 51 | Shrubland |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 61 | Orchard/Vineyard/Other Cultivated Crop |  | 6.0 | 0.8 |  | UI, agr, agrc |
| 71 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 81 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 82 | Row Crop |  | 8.5 | 2.3 |  | UI, agr, agrc |
| 83 | Small Grain |  | 6.0 | 0.8 |  | UI, agr, agrc |
| 84 | Fallow |  |  |  |  | UI, agr, agrc |
| 85 | Open Space Developed (Urban Grass/Recreational Grass) |  |  |  | 0.1 | UI, dev, devo |
| 91 | Woody Wetland |  |  |  | 0.02 | NI, wtl, wtlw |
| 92 | Emergent Wetland |  |  |  | 0.02 | NI, wtl, wtle |

<br>

**NLCD (1992 Beta) ALL - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 11,12,31,41,42,43,51,71,91,92 |
| Water | wtr | 11,12 |
| Barren | bar | 31 |
| Forest | for | 41,42,43 |
| Shrubland | shb | 51 |
| Herbaceous | hrb | 71 |
| Wetland | wtl | 91,92 |
| Woody Wetland | wtlw | 91 |
| Emergent Wetland | wtle | 92 |
| All Human Land Use | UI | 21,22,23,32,33,61,81,82,83,84,85 |
| Developed | dev | 21,22,23,85 |
| Man-Made Barren | mmb | 32,33 |
| Agriculture | agr | 61,81,82,83,84 |
| Pasture/Hay | agrp | 81 |
| Cultivated Crop | agrc | 61,82,83,84 |

<details><summary><b>View</b> NLCD (1992 Beta) ALL XML</summary>
<p>

### NLCD (1992 Beta) ALL XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>NLCD (1992 Beta) ALL</name>
        <description>National Land Cover Database (1992 Beta) ALL Land Cover Classification Schema. Only viable for the NLCD dataset produced in 1992. No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit). Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="11" Name="Open Water">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="12" Name="Perennial Ice/Snow">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Low Intensity Developed (Residential)">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="22" Name="Medium Intensity Developed (Residential)">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="23" Name="High Intensity Devloped (Commercial/Industrial/Transportation)">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="31" Name="Barren Land (Rock/Sand/Clay)">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="32" Name="Quarry/Strip Mine/Gravel Pit">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="33" Name="Transitional">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="41" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="42" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="43" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="51" Name="Shrubland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="61" Name="Orchard/Vineyard/Other Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="6.0" />
            <coefficient Id="PHOSPHORUS" value="0.8" />
        </value>
        <value Id="71" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="81" Name="Pature/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="82" Name="Row Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="8.5" />
            <coefficient Id="PHOSPHORUS" value="2.3" />
        </value>
        <value Id="83" Name="Small Grain">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="6.0" />
            <coefficient Id="PHOSPHORUS" value="0.8" />
        </value>
        <value Id="84" Name="Fallow">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="85" Name="Open Space Developed (Urban Grass/Recreational Grass)">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="91" Name="Woody Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="92" Name="Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="wtr" Name="Water" filter="">
                <value Id="11" />
                <value Id="12" />
            </class>
            <class Id="bar" Name="Barren" filter="">
                <value Id="31" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="41" />
                <value Id="42" />
                <value Id="43" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="51" />
            </class>
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="71" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="91" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="92" />
                </class>
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="21" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="22" />
                </class>
                <class Id="devh" Name="High Intensity Developed" filter="">
                    <value Id="23" />
                </class>
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="85" />
                </class>
            </class>
            <class Id="mmb" Name="Man-Made Barren" filter="">
                <value Id="32" />
                <value Id="33" />
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="81" />
                </class>
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="61" />
                    <value Id="82" />
                    <value Id="83" />
                    <value Id="84" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#nlcd-1992-beta-all)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## NLCD (1992 Beta) LAND

**National Land Cover Database (1992 Beta) LAND**

Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area.

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

Information for the 1992 version of the NLCD has been archived, but for general information about the National Land Cover Dataset go to:  http://www.mrlc.gov

**NLCD (1992 Beta) LAND - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 11 | Open Water | yes |  |  |  |  |
| 12 | Perennial Ice/Snow | yes |  |  |  |  |
| 21 | Low Intensity Developed (Residential) |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 22 | Medium Intensity Developed (Residential) |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 23 | High Intensity Developed (Commercial/Industrial/Transportation) |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 31 | Barren Land (Rock/Sand/Clay) |  |  |  |  | NI, bar |
| 32 | Quarry/Strip Mine/Gravel Pit |  |  |  |  | UI, mmb |
| 33 | Transitional |  |  |  |  | UI, mmb |
| 41 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 42 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 43 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 51 | Shrubland |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 61 | Orchard/Vineyard/Other Cultivated Crop |  | 6.0 | 0.8 |  | UI, agr, agrc |
| 71 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 81 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 82 | Row Crop |  | 8.5 | 2.3 |  | UI, agr, agrc |
| 83 | Small Grain |  | 6.0 | 0.8 |  | UI, agr, agrc |
| 84 | Fallow |  |  |  |  | UI, agr, agrc |
| 85 | Open Space Developed (Urban Grass/Recreational Grass) |  |  |  | 0.1 | UI, dev, devo |
| 91 | Woody Wetland |  |  |  | 0.02 | NI, wtl, wtlw |
| 92 | Emergent Wetland |  |  |  | 0.02 | NI, wtl, wtle |

<br>

**NLCD (1992 Beta) LAND - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 31,41,42,43,51,71,91,92 |
| Barren | bar | 31 |
| Forest | for | 41,42,43 |
| Shrubland | shb | 51 |
| Herbaceous | hrb | 71 |
| Wetland | wtl | 91,92 |
| Woody Wetland | wtlw | 91 |
| Emergent Wetland | wtle | 92 |
| All Human Land Use | UI | 21,22,23,32,33,61,81,82,83,84,85 |
| Developed | dev | 21,22,23,85 |
| Man-Made Barren | mmb | 32,33 |
| Agriculture | agr | 61,81,82,83,84 |
| Pasture/Hay | agrp | 81 |
| Cultivated Crop | agrc | 61,82,83,84 |

<details><summary><b>View</b> NLCD (1992 Beta) LAND XML</summary>
<p>

### NLCD (1992 Beta) LAND XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>NLCD (1992 Beta) LAND</name>
        <description>National Land Cover Database 1992 LAND Land Cover Classification Schema. Only viable for the NLCD dataset produced in 1992. Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area. Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="11" Name="Open Water" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="12" Name="Perennial Ice/Snow" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Low Intensity Developed (Residential)">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="22" Name="Medium Intensity Developed (Residential)">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="23" Name="High Intensity Devloped (Commercial/Industrial/Transportation)">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="31" Name="Barren Land (Rock/Sand/Clay)">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="32" Name="Quarry/Strip Mine/Gravel Pit">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="33" Name="Transitional">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="41" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="42" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="43" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="51" Name="Shrubland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="61" Name="Orchard/Vineyard/Other Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="6.0" />
            <coefficient Id="PHOSPHORUS" value="0.8" />
        </value>
        <value Id="71" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="81" Name="Pature/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="82" Name="Row Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="8.5" />
            <coefficient Id="PHOSPHORUS" value="2.3" />
        </value>
        <value Id="83" Name="Small Grain">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="6.0" />
            <coefficient Id="PHOSPHORUS" value="0.8" />
        </value>
        <value Id="84" Name="Fallow">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="85" Name="Open Space Developed (Urban Grass/Recreational Grass)">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="91" Name="Woody Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="92" Name="Emergent Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="bar" Name="Barren" filter="">
                <value Id="31" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="41" />
                <value Id="42" />
                <value Id="43" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="51" />
            </class>
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="71" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="91" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="92" />
                </class>
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="21" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="22" />
                </class>
                <class Id="devh" Name="High Intensity Developed" filter="">
                    <value Id="23" />
                </class>
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="85" />
                </class>
            </class>
            <class Id="mmb" Name="Man-Made Barren" filter="">
                <value Id="32" />
                <value Id="33" />
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="81" />
                </class>
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="61" />
                    <value Id="82" />
                    <value Id="83" />
                    <value Id="84" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#nlcd-1992-beta-land)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## NLCD ALL

**National Land Cover Database ALL**

No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit).

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

For more information about the National Land Cover Dataset go to: http://www.mrlc.gov

**NLCD ALL - Value Table**  

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 11 | Open Water |  |  |  |  | NI |
| 12 | Perennial Ice/Snow |  |  |  |  | NI |
| 21 | Open Space Developed |  |  |  | 0.1 | UI, dev, devo |
| 22 | Low Intensity Developed |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 23 | Medium Intensity Developed |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 24 | High Intensity Developed |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 31 | Barren Land (Rock/Sand/Clay) |  |  |  |  | NI, bar |
| 41 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 42 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 43 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 51 | Dwarf Scrub |  | 0.4 | 0.04 | 0.02 | NI, tun |
| 52 | Scrub/Shrub |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 71 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 72 | Sedge/Herbaceous |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 73 | Lichen |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 74 | Moss |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 81 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 82 | Cultivated Crop |  | 5.0 | 0.9 |  | UI, agr, agrc |
| 90 | Woody Wetland |  |  |  | 0.02 | NI, wtl, wtlw |
| 95 | Emergent Herbaceous Wetland |  |  |  | 0.02 | NI, wtl, wtle |

<br>

**NLCD ALL - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 11,12,31,41,42,43,51,52,71,72,73,74,90,95 |
| Water | wtr | 11,12 |
| Barren | bar | 31 |
| Forest | for | 41,42,43 |
| Tundra | tun | 51,72,73,74 |
| Shrubland | shb | 52 |
| Herbaceous | hrb | 71 |
| Wetland | wtl | 90,95 |
| Woody Wetland | wtlw | 90 |
| Emergent Wetland | wtle | 95 |
| All Human Land Use | UI | 21,22,23,24,81,82 |
| Developed | dev | 21,22,23,24 |
| Open Space Developed | devo | 21 |
| Low Intensity Developed | devl | 22 |
| Medium Intensity Developed | devm | 23 |
| High Intensity Developed | devh | 24 |
| Agriculture | agr | 81,82 |
| Pasture/Hay | agrp | 81 |
| Cultivated Crop | agrc | 82 |

<details><summary><b>View</b> NLCD ALL XML</summary>
<p>

### NLCD ALL XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>NLCD ALL</name>
        <description>National Land Cover Database ALL Land Cover Classification Schema. Viable for the NLCD datasets produced in 2001 or later. No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit). Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="Unclassified" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="11" Name="Open Water">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="12" Name="Perennial Ice/Snow">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Open Space Developed">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="22" Name="Low Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="23" Name="Medium Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="24" Name="High Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="31" Name="Barren Land (Rock/Sand/Clay)">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="41" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="42" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="43" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="51" Name="Dwarf Scrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="52" Name="Scrub/Shrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="71" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="72" Name="Sedge/Herbaceous">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="73" Name="Lichen">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="74" Name="Moss">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="81" Name="Pasture/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="82" Name="Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="90" Name="Woody Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="95" Name="Emergent Herbaceous Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="wtr" Name="Water" filter="">
                <value Id="11" />
                <value Id="12" />
            </class>
            <class Id="bar" Name="Barren" filter="">
                <value Id="31" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="41" />
                <value Id="42" />
                <value Id="43" />
            </class>
            <class Id="tun" Name="Tundra" filter="">
                <value Id="51" />
                <value Id="72" />
                <value Id="73" />
                <value Id="74" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="52" />
            </class>
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="71" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="90" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="95" />
                </class>
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="21" />
                </class>
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="22" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="23" />
                </class>
                <class Id="devh" Name="High Intensity Devloped" filter="">
                    <value Id="24" />
                </class>
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="81" />
                </class>
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="82" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#nlcd-all)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top] 

***
***

## NLCD LAND

**National Land Cover Database LAND**

Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area.

Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary.

For more information about the National Land Cover Dataset go to: http://www.mrlc.gov

**NLCD LAND - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 11 | Open Water | yes |  |  |  |  |
| 12 | Perennial Ice/Snow | yes |  |  |  |  |
| 21 | Open Space Developed |  |  |  | 0.1 | UI, dev, devo |
| 22 | Low Intensity Developed |  | 5.5 | 1.2 | 0.4 | UI, dev, devl |
| 23 | Medium Intensity Developed |  | 5.5 | 1.2 | 0.6 | UI, dev, devm |
| 24 | High Intensity Developed |  | 5.5 | 1.2 | 0.9 | UI, dev, devh |
| 31 | Barren Land (Rock/Sand/Clay) |  |  |  |  | NI, bar |
| 41 | Deciduous Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 42 | Evergreen Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 43 | Mixed Forest |  | 2.5 | 0.25 | 0.02 | NI, for |
| 51 | Dwarf Scrub |  | 0.4 | 0.04 | 0.02 | NI, tun |
| 52 | Scrub/Shrub |  | 0.4 | 0.04 | 0.02 | NI, shb |
| 71 | Grassland |  | 0.3 | 0.06 | 0.02 | NI, hrb |
| 72 | Sedge/Herbaceous |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 73 | Lichen |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 74 | Moss |  | 0.3 | 0.06 | 0.02 | NI, tun |
| 81 | Pasture/Hay |  | 5.0 | 0.9 |  | UI, agr, agrp |
| 82 | Cultivated Crop |  | 5.0 | 0.9 |  | UI, agr, agrc |
| 90 | Woody Wetland |  |  |  | 0.02 | NI, wtl, wtlw |
| 95 | Emergent Herbaceous Wetland |  |  |  | 0.02 | NI, wtl, wtle |

<br>

**NLCD LAND - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 31,41,42,43,51,52,71,72,73,74,90,95 |
| Barren | bar | 31 |
| Forest | for | 41,42,43 |
| Tundra | tun | 51,72,73,74 |
| Shrubland | shb | 52 |
| Herbaceous | hrb | 71 |
| Wetland | wtl | 90,95 |
| Woody Wetland | wtlw | 90 |
| Emergent Wetland | wtle | 95 |
| All Human Land Use | UI | 21,22,23,24,81,82 |
| Developed | dev | 21,22,23,24 |
| Open Space Developed | devo | 21 |
| Low Intensity Developed | devl | 22 |
| Medium Intensity Developed | devm | 23 |
| High Intensity Developed | devh | 24 |
| Agriculture | agr | 81,82 |
| Pasture/Hay | agrp | 81 |
| Cultivated Crop | agrc | 82 |

<details><summary><b>View</b> NLCD LAND XML</summary>
<p>

### NLCD LAND XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>NLCD LAND</name>
        <description>National Land Cover Database LAND Land Cover Classification Schema. Viable for the NLCD datasets produced in 2001 or later. Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area. Coefficient values for impervious area calculations are based on those reported in Caraco et al. (1998). Those supplied for the nitrogen loading and phosphorous loading estimates were obtained from Reckhow et al. (1980). As coefficient values can vary considerably for a given land cover type across locations, all provided values should be evaluated critically before use and altered when necessary. Complete literature citations are provided in the ATtILA online help (https://github.com/USEPA/ATtILA2/wiki).</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="Unclassified" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="11" Name="Open Water" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="12" Name="Perennial Ice/Snow" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="21" Name="Open Space Developed">
            <coefficient Id="IMPERVIOUS" value="0.1" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="22" Name="Low Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.4" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="23" Name="Medium Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.6" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="24" Name="High Intensity Developed">
            <coefficient Id="IMPERVIOUS" value="0.9" />
            <coefficient Id="NITROGEN" value="5.5" />
            <coefficient Id="PHOSPHORUS" value="1.2" />
        </value>
        <value Id="31" Name="Barren Land (Rock/Sand/Clay)">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="41" Name="Deciduous Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="42" Name="Evergreen Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="43" Name="Mixed Forest">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="2.5" />
            <coefficient Id="PHOSPHORUS" value="0.25" />
        </value>
        <value Id="51" Name="Dwarf Scrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="52" Name="Scrub/Shrub">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.4" />
            <coefficient Id="PHOSPHORUS" value="0.04" />
        </value>
        <value Id="71" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="72" Name="Sedge/Herbaceous">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="73" Name="Lichen">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="74" Name="Moss">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.3" />
            <coefficient Id="PHOSPHORUS" value="0.06" />
        </value>
        <value Id="81" Name="Pasture/Hay">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="82" Name="Cultivated Crop">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="5.0" />
            <coefficient Id="PHOSPHORUS" value="0.9" />
        </value>
        <value Id="90" Name="Woody Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="95" Name="Emergent Herbaceous Wetland">
            <coefficient Id="IMPERVIOUS" value="0.02" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="bar" Name="Barren" filter="">
                <value Id="31" />
            </class>
            <class Id="for" Name="Forest" filter="">
                <value Id="41" />
                <value Id="42" />
                <value Id="43" />
            </class>
            <class Id="tun" Name="Tundra" filter="">
                <value Id="51" />
                <value Id="72" />
                <value Id="73" />
                <value Id="74" />
            </class>
            <class Id="shb" Name="Shrubland" filter="">
                <value Id="52" />
            </class>
            <class Id="hrb" Name="Herbaceous" filter="">
                <value Id="71" />
            </class>
            <class Id="wtl" Name="Wetland" filter="">
                <class Id="wtlw" Name="Woody Wetland" filter="">
                    <value Id="90" />
                </class>
                <class Id="wtle" Name="Emergent Wetland" filter="">
                    <value Id="95" />
                </class>
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="dev" Name="Developed" filter="">
                <class Id="devo" Name="Open Space Developed" filter="">
                    <value Id="21" />
                </class>
                <class Id="devl" Name="Low Intensity Developed" filter="">
                    <value Id="22" />
                </class>
                <class Id="devm" Name="Medium Intensity Developed" filter="">
                    <value Id="23" />
                </class>
                <class Id="devh" Name="High Intensity Devloped" filter="">
                    <value Id="24" />
                </class>
            </class>
            <class Id="agr" Name="Agriculture" filter="">
                <class Id="agrp" Name="Pasture/Hay" filter="">
                    <value Id="81" />
                </class>
                <class Id="agrc" Name="Cultivated Crop" filter="">
                    <value Id="82" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#nlcd-land)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## WorldCover 2020 ALL

**European Space Agency WorldCover 2020 ALL**

No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit).

No coefficient values for impervious area, nitrogen loading, or phosphorous loading calculations are provided.

For more information about the WorldCover 2020 dataset go to: https://worldcover2020.esa.int/

**WorldCover 2020 ALL - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 0 | NODATA |  |  |  |  |  |
| 10 | Tree Cover |  |  |  |  | NI, veg, for, mfor |
| 20 | Shrubland |  |  |  |  | NI, veg, shb |
| 30 | Grassland |  |  |  |  | NI, veg, grs |
| 40 | Cropland |  |  |  |  | UI, ag, agrc |
| 50 | Built-up |  |  |  |  | UI, imp |
| 60 | Bare/Sparse Vegetation |  |  |  |  | NI, bar |
| 70 | Snow and Ice |  |  |  |  | NI, ice |
| 80 | Permanent Water Bodies |  |  |  |  |  |
| 90 | Herbaceous Wetland |  |  |  |  | NI, veg, wet, wete |
| 95 | Mangroves |  |  |  |  | NI, veg, mfor, wet, wetw |
| 100 | Moss and Lichen |  |  |  |  | NI, veg, tun |

<br>

**WorldCover 2020 ALL - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 10,20,30,60,70,90,95,100 |
| Natural Vegetation | veg | 10,20,30,90,95,100 |
| Trees/Forest | for | 10 |
| Trees/Forest, Orchards, and Woody Wetlands | mfor | 10,95 |
| Grass and Herbaceous | grs | 30 |
| Shrub | shb | 20 |
| Tundra | tun | 100 |
| Wetlands | wet | 90,95 |
| Woody Wetlands | wetw | 95 |
| Emergent Wetlands | wete | 90 |
| Soil and Barren | bar | 60 |
| Snow and Ice | ice | 70 |
| All Human Land Use | UI | 40,50 |
| Impervious Surface | imp | 50 |
| Agriculture | ag | 40 |
| Row Crops | agrc | 40 |

<details><summary><b>View</b> WorldCover 2020 ALL XML</summary>
<p>

### WorldCover 2020 ALL XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>WorldCover 2020 ALL</name>
        <description>WorldCover 2020 ALL Land Cover Classification Schema. WorldCover is a 10 m resolution 2020 global land cover product from the European Space Agency (ESA) based on both Sentinel-1 and Sentinel-2 data, containing 11 land cover classes. No raster values except those representing NODATA are excluded from the calculation of reporting unit effective area (i.e., effective area equals the total raster area within a reporting unit). Percentage metrics are based on the effective area of a reporting unit, not necessarily its total area.</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="NODATA" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="10" Name="Tree Cover">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Shrubland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="30" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="40" Name="Cropland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="50" Name="Built-up">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="60" Name="Bare/Sparse Vegetation">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="70" Name="Snow and Ice">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="80" Name="Permanent Water Bodies">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="90" Name="Herbaceous Wetland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="95" Name="Mangroves">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="100" Name="Moss and Lichen">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="veg" Name="Natural Vegetation" filter="">
                <class Id="for" Name="Trees/Forest" filter="">
                    <value Id="10" />
                </class>
                <class Id="mfor" Name="Trees/Forest, Orchards, and Woody Wetlands" filter="">
                    <value Id="10" />
                    <value Id="95" />
                </class>
                <class Id="grs" Name="Grass and Herbaceous" filter="">
                    <value Id="30" />
                </class>
                <class Id="shb" Name="Shrub" filter="">
                    <value Id="20" />
                </class>
                <class Id="tun" Name="Tundra" filter="">
                    <value Id="100" />
                </class>
                <class Id="wet" Name="Wetlands" filter="">
                    <class Id="wetw" Name="Woody Wetlands" filter="">
                        <value Id="95" />
                    </class>
                    <class Id="wete" Name="Emergent Wetlands" filter="">
                        <value Id="90" />
                    </class>
                </class>
            </class>
            <class Id="bar" Name="Soil and Barren" filter="">
                <value Id="60" />
            </class>
            <class Id="ice" Name="Snow and Ice" filter="">
                <value Id="70" />
            </class>
            <class Id="wtr" Name="Water" filter="">
                <value Id="80" />
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="imp" Name="Impervious Surface" filter="">
                <value Id="50" />
            </class>
            <class Id="ag" Name="Agriculture" filter="">
                <class Id="agrc" Name="Row Crops" filter="">
                    <value Id="40" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#worldcover-2020-all)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

***
***

## WorldCover 2020 LAND

**European Space Agency WorldCover 2020 LAND**

Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not the total area.

No coefficient values for impervious area, nitrogen loading, or phosphorous loading calculations are provided.

For more information about the WorldCover 2020 dataset go to: https://worldcover2020.esa.int/

**WorldCover 2020 LAND - Value Table**

| **Value** | **Description** | **Excluded** | **Nitrogen** | **Phosphorus** | **Impervious** | **Class(es)** |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| 0 | NODATA | yes |  |  |  |  |
| 10 | Tree Cover |  |  |  |  | NI, veg, for, mfor |
| 20 | Shrubland |  |  |  |  | NI, veg, shb |
| 30 | Grassland |  |  |  |  | NI, veg, grs |
| 40 | Cropland |  |  |  |  | UI, ag, agrc |
| 50 | Built-up |  |  |  |  | UI, imp |
| 60 | Bare/Sparse Vegetation |  |  |  |  | NI, bar |
| 70 | Snow and Ice |  |  |  |  | NI, ice |
| 80 | Permanent Water Bodies | yes |  |  |  |  |
| 90 | Herbaceous Wetland |  |  |  |  | NI, veg, wet, wete |
| 95 | Mangroves |  |  |  |  | NI, veg, mfor, wet, wetw |
| 100 | Moss and Lichen |  |  |  |  | NI, veg, tun |

<br>

**WorldCover 2020 LAND - Class Table**

| **Class Name** | **abbv** | **Value** |
| --- | --- | --- |
| All Natural Land Use | NI | 10,20,30,60,70,90,95,100 |
| Natural Vegetation | veg | 10,20,30,90,95,100 |
| Trees/Forest | for | 10 |
| Trees/Forest, Orchards, and Woody Wetlands | mfor | 10,95 |
| Grass and Herbaceous | grs | 30 |
| Shrub | shb | 20 |
| Tundra | tun | 100 |
| Wetlands | wet | 90,95 |
| Woody Wetlands | wetw | 95 |
| Emergent Wetlands | wete | 90 |
| Soil and Barren | bar | 60 |
| Snow and Ice | ice | 70 |
| All Human Land Use | UI | 40,50 |
| Impervious Surface | imp | 50 |
| Agriculture | ag | 40 |
| Row Crops | agrc | 40 |

<details><summary><b>View</b> WorldCover 2020 LAND XML</summary>
<p>

### WorldCover 2020 LAND XML

```xml
<?xml version='1.0' encoding='UTF-8'?>
<lccSchema xmlns="lcc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="lcc LCCSchema.xsd">
    <metadata>
        <name>WorldCover 2020 LAND</name>
        <description>WorldCover 2020 LAND Land Cover Classification Schema. Water-related raster values are tagged as EXCLUDED. Excluded values are ignored when calculating the effective area of a reporting unit. Percentage metrics are based on the effective area of a reporting unit, not its total area (i.e., class area / effective area * 100 = metric value).  WorldCover is a 10 m resolution 2020 global land cover product from the European Space Agency (ESA) based on both Sentinel-1 and Sentinel-2 data, containing 11 land cover classes.</description>
    </metadata>
    <!--  
        * The coefficients node contains coefficients to be assigned to values.
           
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier
        * Name - text, word or phrase describing coefficient
        * fieldName - text, name of field to be created for output
        *           - must conform to the field naming conventions dictated by the output database system
        * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
     -->
    <coefficients>
        <coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
        <coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
        <coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
    </coefficients>
    <!--  
        * The values node defines the full set of values that can exist in a land cover raster.
        
        * REQUIRED ATTRIBUTES
        * Id - integer, raster code
        *
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing value
        * excluded - boolean, "true" or "false" or "1" or "0"
        *          - used to exclude values from effective area calculations
        *          - excluded=false is the default 
        
        * A value element can optionally contain one or more coefficient elements

        * REQUIRED COEFFICIENT ATTRIBUTES
        * Id - text, must match an Id attribute from a coefficients node element
        * value - decimal, weighting/calculation factor
     -->
    <values>
        <value Id="0" Name="NODATA" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="10" Name="Tree Cover">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="20" Name="Shrubland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="30" Name="Grassland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="40" Name="Cropland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="50" Name="Built-up">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="60" Name="Bare/Sparse Vegetation">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="70" Name="Snow and Ice">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="80" Name="Permanent Water Bodies" excluded="true">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="90" Name="Herbaceous Wetland">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="95" Name="Mangroves">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
        <value Id="100" Name="Moss and Lichen">
            <coefficient Id="IMPERVIOUS" value="0.0" />
            <coefficient Id="NITROGEN" value="0.0" />
            <coefficient Id="PHOSPHORUS" value="0.0" />
        </value>
    </values>
    <!-- 
        * The classes node contains values from a land cover raster grouped into one or more classes.
    
        * REQUIRED ATTRIBUTES
        * Id - text, unique identifier, also used for automated generation of output field name
        *    - must conform to the field naming conventions dictated by the output database system
        
        * OPTIONAL ATTRIBUTES
        * Name - text, word or phrase describing class
        * filter - text, a string of one or more tool name abbreviations separated by a ";"
        *        - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
        *        - used to exclude the class from the selectable classes in the tool's GUI
        * xxxxField - text, overrides ATtILA-generated field name for output
        *           - where xxxx equals a tool name abbreviation
        *           - possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
        *           - a separate xxxxField attribute can exist for each tool
        *           - must conform to the field naming conventions dictated by the output database system

        * A class can contain either values or classes but not both types.
        * Value elements contain only an Id attribute which refers to a value in a raster.
        * Values tagged as excluded="true" in the values node should not be included in any class.
     -->
    <classes>
        <class Id="NI" Name="All Natural Land Use" filter="" lcpField="NINDEX">
            <class Id="veg" Name="Natural Vegetation" filter="">
                <class Id="for" Name="Trees/Forest" filter="">
                    <value Id="10" />
                </class>
                <class Id="mfor" Name="Trees/Forest, Orchards, and Woody Wetlands" filter="">
                    <value Id="10" />
                    <value Id="95" />
                </class>
                <class Id="grs" Name="Grass and Herbaceous" filter="">
                    <value Id="30" />
                </class>
                <class Id="shb" Name="Shrub" filter="">
                    <value Id="20" />
                </class>
                <class Id="tun" Name="Tundra" filter="">
                    <value Id="100" />
                </class>
                <class Id="wet" Name="Wetlands" filter="">
                    <class Id="wetw" Name="Woody Wetlands" filter="">
                        <value Id="95" />
                    </class>
                    <class Id="wete" Name="Emergent Wetlands" filter="">
                        <value Id="90" />
                    </class>
                </class>
            </class>
            <class Id="bar" Name="Soil and Barren" filter="">
                <value Id="60" />
            </class>
            <class Id="ice" Name="Snow and Ice" filter="">
                <value Id="70" />
            </class>
        </class>
        <class Id="UI" Name="All Human Land Use" filter="" lcpField="UINDEX">
            <class Id="imp" Name="Impervious Surface" filter="">
                <value Id="50" />
            </class>
            <class Id="ag" Name="Agriculture" filter="">
                <class Id="agrc" Name="Row Crops" filter="">
                    <value Id="40" />
                </class>
            </class>
        </class>
    </classes>
</lccSchema>
```
</p>
</details>

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#worldcover-2020-land)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")][Page Top][![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page][Page Top]

[Page Top]: #introduction
[Installing ATtILA]:https://github.com/USEPA/ATtILA2/wiki#installing-attila

