# Classes Element
*Basic structure of [ATtILA's Land Cover Classification schema XML document](<v3_LCC-XML-Document>): **Classes element**.*
```xml
<classes>
	<class Id="" Name="" filter="">
		<value Id="" />
	</class>
</classes>
```

The \<classes\> element contains values from a land cover raster grouped into one or more \<class\> elements. The \<classes\> element is required by ATtILA to parse the XML document, and it must contain at least one \<class\> element. Any provided \<class\> element needs to contain an **Id** attribute. The attributes, ***Name***, ***filter***, and ***xxxField*** (where ***xxxx*** equals a tool name abbreviation), are allowed, but are not necessary. Properties for the \<class\> element attributes are:

  * **Id** - text, unique identifier
  
  * ***Name** - text (optional, can be the empty string, "")*
  
  * ***filter** - text, a string of one or more tool name abbreviations ([caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<v3_Tool-Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [np](<v3_Tool-Neighborhood-Proportions>), [plcv](<v3_Tool-Population-Land-Cover-Views>), [pm](<v3_Tool-Population-Land-Cover-Views>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), or [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>)) separated by a ";" (optional, can be the empty string, "")*
  
  * ***xxxxField** - text, where xxxx equals a tool name abbreviation ([caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<v3_Tool-Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), or [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>)). A separate xxxxField attribute can exist for each tool (optional, can be the empty string, "")*

A \<class\> element can contain either \<value\> elements or additional \<class\> elements but not both types. A \<class\> element contained within another \<class\> element is known as a child class. The containing \<class\> element is the parent class. A \<value\> element within a \<class\> element has only one attribute:

  * **Id** - integer, corresponds to a land cover/land use grid value

Example Classes element with one \<class\> element:
```xml
<classes>
	<class Id="nat" Name="All natural land use" filter="" lcpField="NINDEX">
		<value Id="41" />
		<value Id="42" />
		<value Id="43" />
		<value Id="51" />
		<value Id="52" />
	</class>
</classes>
```


Example Classes element with one parent \<class\> element and two child classes:
```xml
<classes>
	<class Id="nat" Name="All natural land use" lcpField="NINDEX">
		<class Id="for" Name="Forest">
			<value Id="41" />
			<value Id="42" />
			<value Id="43" />
		</class>
		<class Id="shrb" Name="Shrubland">
			<value Id="51" />
			<value Id="52" />
		</class>
	</class>
</classes>
```

***NOTE**: When a \<class\> element (parent class) has additional \<class\> elements nested within it (child classes), the \<value\> elements from all child classes are combined to define the parent class. For example, if a class, "nat", contains two classes, "for" and "shrb", and "for" is comprised of values 41, 42, and 43 and "shrb" is defined as values 51 and 52, "nat" would be defined as having values 41, 42, 43, 51, and 52.*

***NOTE**: Empty \<class\> elements are ignored by ATtILA.*

***NOTE**: if a value is marked as excluded = "true" in the [Values Element](<v3_LCC-XML-Document-Values-Element>) section, but is included in a class definition, ATtILA will ignore the area of that excluded value when summing up the area of the selected class for metric calculations. If all values assigned to the class are tagged as excluded, the output metric is calculated as 0%.*

Each \<class\> element in the LCC XML document will appear as a selectable metric in the "Report metrics for these classes" or the "Generate output for these classes" input parameter area for tools that utilize the LCC XML document (i.e., [caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<v3_Tool-Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [np](<v3_Tool-Neighborhood-Proportions>), [plcv](<v3_Tool-Population-Land-Cover-Views>), [pm](<v3_Tool-Population-Land-Cover-Views>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), and [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>)). An example for [lcp](<v3_Tool-Land-Cover-Proportions>) is shown below using the supplied land cover classification schema, [NLCD LAND](<v3_LCC-NLCD-LAND>).

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/AttilaLcpNlcdLandPro.png?raw=true> "Land Cover Proportions dialog's Report metrics for these classes selection dropdown menu")

In the above example, the \<class\> element's attributes are listed next to its check box in the following order and format:

  * **Id** - \[***xxxxField*** or auto-generated field name\] ***Name***

## Id Attribute 
**Id** is a text string used to identify the defined set of raster grid values as a group (i.e., class) for analysis. In addition, the class **Id** attribute is used as a base to auto-generate output metric field names when no ***xxxxField*** class attribute is provided (see below) or if the ***xxxxField*** attribute is an empty string. Each ATtILA tool has a predefined prefix and/or suffix which it will use in conjunction with the **Id** attribute string to auto-generate field names. See the help section for each individual tool ([caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<v3_Tool-Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [np](<v3_Tool-Neighborhood-Proportions>), [plcv](<v3_Tool-Population-Land-Cover-Views>), [pm](<v3_Tool-Population-Land-Cover-Views>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), and [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>)) to learn more.

## xxxxField Attribute (optional)  
The attribute, ***xxxxField***, where xxxx equals a tool name abbreviation, is a text string used as the default output field name. Only the tools [caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), and [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>) can make use of the ***xxxxField*** attribute. If no ***xxxxField*** attribute is provided or if the ***xxxxField*** attribute contains an empty string, ATtILA will auto-generate an output field name using the class **Id** attribute as a base (see above). A separate ***xxxxField*** attribute can exist in the \<class\> element for each applicable tool (e.g., \<class Id="nat" Name="All natural land use" filter="" lcpField="NINDEX" rlcpField="RNatural"\>).

***CAUTION:** The **Id** attribute, if used for output field naming, or the **xxxxField** attribute, if provided, must be unique among the different \<class\> elements or identical field names can be generated between classes. If duplicate field names are present, only one is added to the output table. During metric runs, all previous values calculated for that field will be overwritten by the last metric processed with the duplicate field name.*

***CAUTION**: Field name size is limited by the Output table type: dBASE table field names can be 10 characters in length, and File Geodatabase table field names can be 64 characters in length.*

  * *For **xxxxField** attribute strings: ATtILA will truncate strings that are longer than those allowed, and check to see if the truncated field name is already in the output table. If the truncated field name already exists, the text string will be truncated further to allow a numerical value to be appended to the field name to create a unique entity. A warning message will then be added to the tool's View Details box and the Geoprocessing \> History window informing the user of what the provided **xxxxField** attribute text string was changed to for the output table.*
  * *For auto-generated field names: If the auto-generated field name is longer than what is allowed, ATtILA will truncate the field name base (i.e., the class **Id** attribute string), keeping the metric's predefined prefix and/or suffix intact, to shorten the field name. If the truncated field name already exists in the output table, the base string will be truncated further to allow a numerical value to be appended to it to create a unique entity. A warning message will then be added to the tool's View Details box and the Geoprocessing \> History window informing the user of what the auto-generated field name was changed to before adding it to the output table.*

***CAUTION:** In addition to size limitations, the **Id** attribute, if used for output field naming, or the **xxxxField** attribute, if provided, must conform to the field naming conventions dictated by the different database systems (dBASE, or geodatabase). In general, try to restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore. Also, avoid using field names that contain words that are considered reserved keywords, such as date, day, month, order, table, text, user, when, where, year, and zone. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.*

***CAUTION:** If an invalid field name is provided in the **xxxxField** attribute, such as a string of spaces, the metric run will fail during execution, and an "Invalid field name" error message will appear in the tool's View Details box and the Geoprocessing \> History window.*

## Name Attribute (optional)  
***Name***, is a text string of any length used to supply a more detailed description of the class and/or provide other useful information regarding it. The ***Name*** attribute may be an empty string (e.g., Name=""). The ***Name*** attribute is not used in metric calculations or output field naming routines.

## filter Attribute (optional)  
The ***filter*** attribute is a string of one or more tool name abbreviations ([caem](<v3_Tool-Core-and-Edge-Metrics>), [flcp](<v3_Tool-Floodplain-Land-Cover-Proportions>), [flcv](<v3_Tool-Facility-Land-Cover-Views>), [lcosp](<v3_Tool-Land-Cover-on-Slope-Proportions>), [lcp](<v3_Tool-Land-Cover-Proportions>), [np](<v3_Tool-Neighborhood-Proportions>), [plcv](<v3_Tool-Population-Land-Cover-Views>), [pm](<v3_Tool-Population-Land-Cover-Views>), [rlcp](<v3_Tool-Riparian-Land-Cover-Proportions>), or [splcp](<v3_Tool-Sample-Point-Land-Cover-Proportions>)) separated by a semi-colon. It is used to exclude a class from a tool's list of selectable classes in the "Report metrics for these classes" or the "Generate output for these classes" input parameter area. This can be done to reduce clutter within a tool's GUI (e.g., dropping all classes except those related to agriculture for the Land Cover on Slopes Proportions tool) or to prevent classes incongruous for the analysis from being selected (e.g., \<class Id="wetl" Name="All wetland land cover" filter="lcosp"\> will eliminate the wetl class from the Land Cover on Slopes Proportions tool).

## Value element: Id Attribute  
The \<value\> element attribute, **Id**, is an integer value representing a grid code that may be found in a land cover raster. Groupings of \<value\> elements within a \<class\> element is dictated solely by the research needs of the user.

>***XML Note***  
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](<v3_Editor>), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an **element**, and that the capitalization rule only applies to an element's *attributes*.*

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Values Element][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Comments (optional)][Next]
***

[Page Top]: #classes-element
[Previous]: <v3_LCC-XML-Document-Values-Element>
[Next]: <v3_LCC-XML-Document-Comments>
  
 
