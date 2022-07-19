## Introduction

Many ATtILA tools require a Land Cover Classification (LCC) file as one of their input parameters. The LCC file dictates how a tool processes the input Land cover grid. It:

  * Defines the text description of land cover classes based on the raster integer value.
  * Determines the inclusion or exclusion of specific land cover classes in metric calculations (e.g. limiting calculations to only terrestrial land cover types via the exclusion of water and ice/snow classes).
  * Allows for the grouping of classes (e.g. deciduous, coniferous, and mixed forest classes may be grouped into a single "forest" class).
  * Allows for the assignment of coefficients associated with specific land cover classes to calculate coefficient-based metrics (e.g. impervious percent, nitrogen loading, and phosphorous loading).


LCC files utilize XML formatting to define these properties for an associated Land cover grid. For the user's convenience, ATtILA includes LCC files for some commonly-used Land cover datasets including the National Land Cover Database (NLCD), the Coast Change Analysis Program (C-CAP), and the US EPA EnviroAtlas Meter-Scale Urban Land Cover (MULC). Descriptions of the LCC files that accompany ATtILA are in the [Supplied Land Cover Classification Schemas][LCC Schemas] section of this document. 

LCC files may be created or edited to allow users to customize the properties of the land cover classes to meet their objectives.
  
It is recommended that users create or edit LCC schema XML documents using the [Land Cover Classification Editor](#land-cover-classification-editor) (LCC Editor) that accompanies ATtILA to reduce the possibility of introducing errors. See [Create or Modify Land Cover Classification](<CreateorModifyLandCoverClassific>) for more information on this tool. No previous experience editing XML files is necessary to edit the XML using the LCC Editor, which provides an easy-to-use interface. 

LCC XML documents may also be created or edited using any standard text editor following the syntax guidelines provided in [ATtILA's LCC XML Document](#attilas-lcc-xml-document) section.

***
### LCC XML Document Storage

The [Supplied Land Cover Classification Schemas][LCC Schemas] that accompany ATtILA are stored in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder (see [Installing ATtILA][Installing ATtILA]). LCC XML documents stored here automatically populate the "Land cover classification scheme" dropdown in each ATtILA tool that requires a land cover classification file ([Core and Edge Metrics][CAEM], [Floodplain Land Cover Proportions][FLCP], [Facility Land Cover Views][FLCV], [Land Cover on Slopes Proportions][LCOSP], [Land Cover Proportions][LCP], [Neighborhood Proportions][NP], [Population Land Cover Views][PLCV], [Patch Metrics][PM], [Riparian Land Cover Proportions][RLCP], and [Sample Point Land Cover Proportions][SPLCP]).

Customized LCC XML documents can exist anywhere on a local or network computer. Each tool that requires an LCC XML document includes a parameter for navigating to the local or network path at which the XML file is stored. However, users may find it more convenient to access their customized LCC XML documents from the "Land cover classification scheme" dropdown in the ATtILA tools, particularly for frequently-used customized LCC XML documents. To facilitate this, store the customized XML files in the ToolboxSource \> LandCoverClassifications folder as indicated above.

***NOTE:** It is recommended that the LCC file contain entries for all values in the input Land cover grid. However, if the LCC file does not define properties for a Land cover grid value, ATtILA will alert the user by providing a warning message indicating that a value occurring in the Land cover grid was not defined in the LCC file.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#introduction)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***
***

## ATtILA's LCC XML Document

ATtILA Land Cover Classification (LCC) schema documents require a precise XML structure that consists of the following:

  * [XML declaration statement](#xml-declaration)
  * [Root element (lccSchema)](#root-element-lcc-schema)
  * [Metadata element](#metadata-element)
  * [Coefficients element](#coefficients-element)
  * [Values element](#values-element)
  * [Classes element](#classes-element)
  * [Comments](#comments-optional)

Detailed descriptions, applications, and possible restrictions for each element are provided their respective sections in this document. The [Supplied Land Cover Classification Schemas][LCC Schemas] that accompany ATtILA may be useful to review while reading through the following sections. What may initially appear to be complex, hard to decipher documents will become easier to interpret with the background information provided below.

*Basic structure of ATtILA's Land Cover Classification schema XML document: all required elements.*
```xml
<?xml version='1.0' encoding='utf-8'?>
<lccSchema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="lcc" xsi:schemaLocation="lcc XSD_FILE_PATH">
	<metadata>
		<name></name>
		<description></description>
	</metadata>
	<coefficients>
		<coefficient Id="" Name="" fieldName="" method="" />
	</coefficients>
	<values>
		<value Id="" Name="" excluded="">
			<coefficient Id="" value="" />
		</value>
	</values>
	<classes>
		<class Id="" Name="" filter="">
			<value Id="" />
		</class>
	</classes>
</lccSchema>
```

It is recommended that users create or edit LCC schema XML documents using the [Land Cover Classification Editor](#land-cover-classification-editor) that accompanies ATtILA to reduce the possibility of introducing errors. However, LCC XML documents may also be created or edited using any standard text editor and the syntax guidelines provided in each section.

Regardless of how a user chooses to create their LCC XML documents, it is strongly recommended that they first become acquainted with the details on LCC XML formatting. This will give the user a better understanding of how ATtILA interacts with the land cover grid and will provide a background for understanding how ATtILA may be customized for user-specific needs.

**XML Fundamentals**

An XML document is composed of text content marked up with tags describing the data. These tags look similar to HTML mark-up tags, but unlike HTML, the tags are customized to define what an item is (i.e., a book, a person, a telephone number, etc.) and particular attributes of each defined item (i.e. the book's title, a person's first and last name, whether the telephone number is for a home, business, or mobile device, etc.). In order for an application to correctly parse an XML document into its various pieces, the XML document must be "well-formed"; in other words, it must follow certain rules.

When using the [Land Cover Classification Editor](#land-cover-classification-editor) in ATtILA to modify or create an LCC XML document, the resulting output document will be well-formed with regard to the ATtILA application. When editing the LCC XML document with a text editor, these general XML rules must be observed:

  * Each start-tag (**\<tag\>**) must have a matching end-tag. The end-tag can be either a non-empty element, (**\</tag\>**), or an empty element (**/\>**).
  * Attribute values must be quoted.
  * Attribute names must be unique, and XML is case-sensitive: "**name**" is different from "**Name**" which is different from "**NAME**".
  * Comments and processing commands cannot appear inside tags.

When editing an LCC XML document with a text editor, it is important to check the document for formatting errors and, more importantly, for any violations to the rules and restrictions ATtILA places on document elements and attributes. The [XML Validation](#xml-validation) section of this document provides instructions for performing these checks.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#attilas-lcc-xml-document)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### XML Declaration
*Basic structure of ATtILA's Land Cover Classification schema XML document: **XML declaration**.*
```xml
<?xml version='1.0' encoding='utf-8'?>
```

The first line of the LCC XML document is an XML declaration statement. It is not required, but if it is included, it must be the first line of the document. No other character or blank space can precede the declaration statement. The declaration statement allows an XML parser to obtain a basic understanding about how the text document is encoded.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#xml-declaration)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Root Element: lccSchema
*Basic structure of ATtILA's Land Cover Classification schema XML document: **Root element (lccSchema)**.*
```xml
<lccSchema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="lcc" xsi:schemaLocation="lcc XSD_FILE_PATH">
    .  
    .
    .
</lccSchema>
```

The \<lccSchema\> tag is the root element of the LCC XML document. All other elements in the LCC XML document are contained within this element. XML documents are limited to one root element.

The XML root element can also contain information specific to the location and name of an XML Schema Document (XSD). The XSD document is used for validating the form and contents of the XML file. Information about the XSD document is optional.

The XSD information, if included, appears in the following form:


```xml
<lccSchema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="lcc" xsi:schemaLocation="lcc XSD_FILE_PATH">
```

where XSD\_FILE\_PATH is the relative or absolute path of the XML schema file. When the XML file is located in the same folder as the designated XSD file, the XSD\_FILE\_PATH is simply the name of the XSD file.

The XSD file prepared for validating ATtILA's XML documents is named LCCSchema.xsd. It is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder ([see Installing ATtILA][Installing ATtILA]).

You can include the following line as your root element if you place your custom XML document in the same folder as the XSD file:

```xml
<lccSchema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="lcc" xsi:schemaLocation="lcc LCCSchema.xsd">
```

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#root-element-lccschema)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Metadata Element
*Basic structure of ATtILA's Land Cover Classification schema XML document: **Metadata element**.*
```xml
<metadata>
	<name></name>
	<description></description>
</metadata>
```

The Metadata element contains the name of the coding schema along with a brief description. ATtILA requires the Metadata element to be present when it parses the the XML document, and it cannot be empty. The Metadata element must contain the following two elements:

  * **name** - text, land cover coding schema name
  * **description** - text, description of land cover coding schema

Example Metadata element:
```xml
<metadata>
	<name>NLCD</name>
	<description>National Land Cover Database</description>
</metadata>
```

The information contained in the Metadata element is for informational purposes only. It is displayed in the [Land Cover Classification Editor](#land-cover-classification-editor)'s Metadata window, and only there. The entries for the name and description attributes can be as long or as short as the user desires.

>***XML Note***  
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](#land-cover-classification-editor), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an *element*, and that the capitalization rule only applies to an element's *attributes*.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#metadata-element)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Coefficients Element
*Basic structure of ATtILA's Land Cover Classification schema XML document: **Coefficients element**.*
```xml
<coefficients>
	<coefficient Id="" Name="" fieldName="" method="" />
</coefficients>
```

The Coefficients element is used to identify and to parameterize the coefficient-based metrics available in the [Land Cover Coefficient Calculator][LCCC] tool. This element is required by ATtILA to parse the LCC XML document, but it can be empty (i.e., it does not have to contain any \<coefficient\> elements).


***NOTE:** If no \<coefficient\> element is in the XML document when the user attempts to use the [Land Cover Coefficient Calculator*][LCCC] tool, the tool dialog will not populate the "Report metrics for these coefficients" input box when a "Land cover classification scheme" is selected. Despite the missing information, the user is still able to click the OK button to begin the calculation run, but the run will result in an error.*

If any \<coefficient\> element is provided, it needs to contain the following attributes:

  * **Id** - text, unique identifier
  * **Name** - text, description of coefficient metric
  * **fieldName** - text, name of field to be created for output
  * **method** - text, either "P" or "A"

Example Coefficients element with three \<coefficient\> elements:
```xml
<coefficients>
	<coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
	<coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
	<coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
</coefficients>
```

Each coefficient represented by a \<coefficient\> element in the LCC XML document appears in the "Report metrics for these coefficients" parameter in the [Land Cover Coefficient Calculator][LCCC] tool dialog and is individually selectable (see below). The element's attributes are listed next to the check box as follows: **Id** - \[**fieldName**\] **Name**  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/AttilaLcccDialog.png?raw=true> "ATtILA Land Cover Coefficient Calculator metric selection dropdown menu")

***Id Attribute***  
**Id** is a text string of any length that supplies the short name for a coefficient. In this version of ATtILA, the text string is restricted to 'NITROGEN', 'PHOSPHORUS', or 'IMPERVIOUS'. In a future release, the user will be able to use any string for the **Id** attribute. See the **method** attribute discussion below for more details.

***Name Attribute***  
**Name** is a text string of any length used to supply a more detailed description of the coefficient and/or provide additional details regarding the metrics that result from tool calculations using the coefficient. It can also be an empty string (e.g., Name="").

***fieldName Attribute***  
**fieldName** is a text string used to customize the name of the coefficient in the output table field. The length of the text string is dependent on the output table type selected in the [Land Cover Coefficient Calculator][LCCC] tool as follows:

  * dBase table - field names are restricted to 10 characters in length.
  * geodatabase table - field names are restricted to 64 characters in length.

ATtILA will truncate field names that are longer than those allowed, and check to see if the truncated field name is already in the output table. If the truncated field name already exists, the text string is truncated further to allow a numerical value to be appended to the field name to create a unique field name. When this occurs, a warning message is added to the tool's View Details box and the Geoprocessing \> History window informing the user of the changes to the fieldName's text string in the output table.

In addition to size limitations, the **fieldName** attribute string must conform to the field naming conventions dictated by the different database systems (dBASE, or geodatabase). In general, try to restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore. Also, avoid using field names that contain words that are considered reserved keywords, such as date, day, month, order, table, text, user, when, where, year, and zone. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.

***method Attribute***  
***CAUTION:** In this version of ATtILA, the **method** attribute is dummy attribute, and exists only as a placeholder.*

In future releases, the **method** attribute will be used to pass an appropriate calculation routine for the coefficent to the [Land Cover Coefficient Calculator][LCCC] tool. When implemented, the method element will be restricted to two choices:

  * "A" - the tool will use a "Per Unit Area" calculation routine to calculate metrics associated with the coefficient.
  * "P" - the tool will use a "Percent Area" calculation routine to calculate metrics associated with the coefficient.

More information on the different calculation routines can be found on the [Land Cover Coefficient Calculator][LCCC] page.

>***XML Note***  
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](#land-cover-classification-editor), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an *element*, and that the capitalization rule only applies to an element's *attributes*.*  

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#coefficients-element)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Values Element
*Basic structure of ATtILA's Land Cover Classification schema XML document: **Values element***
```xml
<values>
	<value Id="" Name="" excluded="">
		<coefficient Id="" value="" />
	</value>
</values>
```

The Values element defines the set of values that can exist in a land cover raster. This element is required by ATtILA to parse the XML document, but it can be empty (i.e., it does not have to contain any \<value\> elements). Value elements are only necessary in two cases:

   1. if the user wants to exclude the area occupied by a given grid value when determining a reporting unit's effective area (e.g., basing metric calculations on the land area in a reporting unit vs. the total area of the reporting unit), or
   1. if the user is planning to calculate any metrics with the [Land Cover Coefficient Calculator][LCCC]. In this case \<value\> elements should be added where coefficient weights are known (e.g., the nitrogen loading coefficient for a particular agriculture type).

***NOTE:** Although values are not necessary in the XML document, if one is using the LCC Editor to construct an LCC XML document, you will be required to have value elements defined in order to assign values to a class element (see [Classes Element*](#classes-element)*).*

If any \<value\> element is provided, it must have the **Id** attribute. The attributes, ***Name*** and ***excluded***, are allowed, but are not necessary. Properties for the \<value\> element attributes are:

  * **Id** - integer
  * ***Name** - text (optional, can be the empty string, "")*
  * ***excluded** - boolean (optional, "true" or "false" or "1" or "0")*

Example Values element with two \<value\> elements:
```xml
<values> 
    <value Id="11" Name="Open Water" excluded="true" />
	<value Id="41" Name="Deciduous Forest" />
</values>
```

***Id Attribute***  
**Id** is an integer value representing a grid code that may be found in a land cover raster. Values included in the LCC XML document can span the range of expected values of a particular land cover dataset (e.g., NLCD, C-CAP, MULC), but all of the values provided in the document do not have to exist in the actual land cover layer. This is often the case when a national-level land cover coding schema is selected by the user, but the input land cover raster has been clipped to a regional study area.

A potentially more important issue is when all the values located in a land cover raster are not accounted for in the LCC XML document. ATtILA will examine all of the values provided in the LCC XML document from both the Values section of the document and those provided in the [Classes Element](#classes-element) section and compare them to those found in the land cover raster. Any values in the grid not found in the LCC XML document will be reported to the user with a warning message in the tool's View Details box and the Geoprocessing \> History window. The user can then determine if the reported values were accidentally omitted from the LCC XML document or incorrectly recorded. A report of missing values may also indicate that the wrong LCC Schema was selected for the input raster layer, or that the wrong raster layer was input for the selected LCC Schema.

***Name Attribute (optional)***  
**Name** is a text string of any length used to supply a more detailed description of the grid code and/or provide other useful information regarding the value. The **Name** attribute may be an empty string (e.g., Name="").

***excluded Attribute (optional)***  
The attribute, **excluded**, is used to identify grid codes whose area is to be excluded from the reporting unit's effective area calculation. Effective area can be thought of as the area of interest within a reporting unit that the user wishes to use for percentage based metric calculations. For example, the user may be interested in basing their metric calculations on just the land area in a reporting unit versus the overall total area of the reporting unit. To make the effective area equal to that of the land area, the user would set the **excluded** attribute of any water related grid value to "true".

The default setting for the **excluded** attribute is excluded="false" (i.e., if no **excluded** attribute is provided in the \<value\> element, the area associated with that grid value is not excluded from the reporting unit's effective area calculation). When all **excluded** attributes are tagged as 'false', the effective area is equal to the total overall area of the reporting unit.

***CAUTION:** any value tagged as **excluded** = "true", should not be used in any \<class\> element definition within the LCC XML document. The \<class\> element is discussed in the [Classes Element*](#classes-element) *section.*

<br>

#### Value Elements with Coefficient Elements  
A Value element can also contain one or more Coefficient elements. These Coefficient elements are optional unless the user is planning on generating metrics using the [Land Cover Coefficient Calculator][LCCC] tool. See the caution note below for more specifics on when \<coefficient\> elements must be supplied. If any \<coefficient\> element is provided, it needs to contain the following attributes:

  * **Id** - text (Either 'NITROGEN', 'PHOSPHORUS', or 'IMPERVIOUS').
  * **value** - decimal

Example Values element with one \<value\> element with two \<coefficient\> elements:  
```xml
<coefficients>
	<coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" apField="A" fieldName="N_Load" />
	<coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" apField="" fieldName="P_Load" />
</coefficients>

<values>
	<value Id="41" Name="Deciduous Forest">
		<coefficient Id="NITROGEN" value="2.447" />
		<coefficient Id="PHOSPHORUS" value="0.089" />
	</value>
</values>
```

***Coefficient Element: Id Attribute***  
**Id** is a text string used to reference a \<coefficient\> element within the LCC XML document's [Coefficients Element](#coefficients-element) section. This text string needs to match the **Id** attribute for that \<coefficient\> element exactly. At present, the text string for this attribute is restricted to equal either 'NITROGEN', 'PHOSPHORUS', or 'IMPERVIOUS'. In future releases of ATtILA, we plan to allow the user to use any string for the this element's **Id** attribute as long as it matches an **Id** attribute found in a corresponding \<coefficient\> element. See the discussion on the attribute, **method**, in [Coefficients Element](#coefficients-element) for more details on this.

***Coefficient Element: value Attribute***  
The attribute **value** is a decimal number representing the coefficient weighting factor assigned to a land cover/land use type. Values for NITROGEN and PHOSPHOROUS should be given in kg per hectare per year. Values for IMPERVIOUS should represent percentages.

***CAUTION:** For any coefficient-based metric the user selects to calculate when running the [Land Cover Coefficient Calculator][LCCC] tool, that coefficient \<element\> must be present in all of the \<value\> elements provided in the \<values\> element. Not all values in the input land cover raster need to be accounted for in the LCC XML document when using the [Land Cover Coefficient Calculator][LCCC] tool, but if a value is included, its \<value\> element must contain the corresponding \<coefficient\> element for the desired metric.*

>***XML Note***>
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](#land-cover-classification-editor), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an *element*, and that the capitalization rule only applies to an element's *attributes*.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#values-element)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Classes Element
*Basic structure of ATtILA's Land Cover Classification schema XML document: **Classes element**.*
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
  
  * ***filter** - text, a string of one or more tool name abbreviations ([caem][CAEM], [flcp][FLCP], [flcv][FLCV], [lcosp][LCOSP], [lcp][LCP], [np][NP], [plcv][PLCV], [pm][PM], [rlcp][RLCP], or [splcp][SPLCP]) separated by a ";" (optional, can be the empty string, "")*
  
  * ***xxxxField** - text, where xxxx equals a tool name abbreviation ([caem][CAEM], [flcp][FLCP], [flcv][FLCV], [lcosp][LCOSP], [lcp][LCP], [rlcp][RLCP], or [splcp][SPLCP]). A separate xxxxField attribute can exist for each tool (optional, can be the empty string, "")*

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

***NOTE:** When a \<class\> element (parent class) has additional \<class\> elements nested within it (child classes), the \<value\> elements from all child classes are combined to define the parent class. For example, if a class, "nat", contains two classes, "for" and "shrb", and "for" is comprised of values 41, 42, and 43 and "shrb" is defined as values 51 and 52, "nat" would be defined as having values 41, 42, 43, 51, and 52.*

***NOTE:** Empty \<class\> elements are ignored by ATtILA.*

***NOTE:** if a value is marked as excluded = "true" in the [Values Element](#values-element) section, but is included in a class definition, ATtILA will ignore the area of that excluded value when summing up the area of the selected class for metric calculations. If all values assigned to the class are tagged as excluded, the output metric is calculated as 0%.*

Each \<class\> element in the LCC XML document will appear as a selectable metric in the "Report metrics for these classes" or the "Generate output for these classes" input parameter area for tools that utilize the LCC XML document (i.e., [caem][CAEM], [flcp][FLCP], [flcv][FLCV], [lcosp][LCOSP], [lcp][LCP], [np][NP], [plcv][PLCV], [pm][PM], [rlcp][RLCP], and [splcp][SPLCP]). An example for [lcp][LCP] is shown below using the supplied land cover classification schema, [NLCD LAND][NLCD LAND].

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/AttilaLcpNlcdLandPro.png?raw=true> "Land Cover Proportions dialog's Report metrics for these classes selection dropdown menu")

In the above example, the \<class\> element's attributes are listed next to its check box in the following order and format:

  * **Id** - \[***xxxxField*** or auto-generated field name\] ***Name***

***Id Attribute***  
**Id** is a text string used to identify the defined set of raster grid values as a group (i.e., class) for analysis. In addition, the class **Id** attribute is used as a base to auto-generate output metric field names when no ***xxxxField*** class attribute is provided (see below) or if the ***xxxxField*** attribute is an empty string. Each ATtILA tool has a predefined prefix and/or suffix which it will use in conjunction with the **Id** attribute string to auto-generate field names. See the help section for each individual tool ([caem][CAEM], [flcp][FLCP], [flcv][FLCV], [lcosp][LCOSP], [lcp][LCP], [np][NP], [plcv][PLCV], [pm][PM], [rlcp][RLCP], and [splcp][SPLCP]) to learn more.

***xxxxField Attribute (optional)***  
The attribute, ***xxxxField***, where xxxx equals a tool name abbreviation, is a text string used as the default output field name. Only the tools [caem](<CoreAndEdgeMetrics.md>), [flcp](<FloodplainLandCoverProportions>), [flcv](<FacilityLandCoverViews.md>), [lcosp](<LandCoveronSlopeProportions.md>), [lcp](<LandCoverProportions.md>), [rlcp](<RiparianLandCoverProportions.md>), and [splcp](<SamplePointLandCoverProportions.md>) can make use of the ***xxxxField*** attribute. If no ***xxxxField*** attribute is provided or if the ***xxxxField*** attribute contains an empty string, ATtILA will auto-generate an output field name using the class **Id** attribute as a base (see above). A separate ***xxxxField*** attribute can exist in the \<class\> element for each applicable tool (e.g., \<class Id="nat" Name="All natural land use" filter="" lcpField="NINDEX" rlcpField="RNatural"\>).

***CAUTION:** The **Id** attribute, if used for output field naming, or the **xxxxField** attribute, if provided, must be unique among the different \<class\> elements or identical field names can be generated between classes. If duplicate field names are present, only one is added to the output table. During metric runs, all previous values calculated for that field will be overwritten by the last metric processed with the duplicate field name.*

***CAUTION**: Field name size is limited by the Output table type: dBASE table field names can be 10 characters in length, and File Geodatabase table field names can be 64 characters in length.*

  * *For **xxxxField** attribute strings: ATtILA will truncate strings that are longer than those allowed, and check to see if the truncated field name is already in the output table. If the truncated field name already exists, the text string will be truncated further to allow a numerical value to be appended to the field name to create a unique entity. A warning message will then be added to the tool's View Details box and the Geoprocessing \> History window informing the user of what the provided **xxxxField** attribute text string was changed to for the output table.*
  * *For auto-generated field names: If the auto-generated field name is longer than what is allowed, ATtILA will truncate the field name base (i.e., the class **Id** attribute string), keeping the metric's predefined prefix and/or suffix intact, to shorten the field name. If the truncated field name already exists in the output table, the base string will be truncated further to allow a numerical value to be appended to it to create a unique entity. A warning message will then be added to the tool's View Details box and the Geoprocessing \> History window informing the user of what the auto-generated field name was changed to before adding it to the output table.*

***CAUTION:** In addition to size limitations, the **Id** attribute, if used for output field naming, or the **xxxxField** attribute, if provided, must conform to the field naming conventions dictated by the different database systems (dBASE, or geodatabase). In general, try to restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore. Also, avoid using field names that contain words that are considered reserved keywords, such as date, day, month, order, table, text, user, when, where, year, and zone. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.*

***CAUTION:** If an invalid field name is provided in the **xxxxField** attribute, such as a string of spaces, the metric run will fail during execution, and an "Invalid field name" error message will appear in the tool's View Details box and the Geoprocessing \> History window.*

***Name Attribute (optional)***  
***Name***, is a text string of any length used to supply a more detailed description of the class and/or provide other useful information regarding it. The ***Name*** attribute may be an empty string (e.g., Name=""). The ***Name*** attribute is not used in metric calculations or output field naming routines.

***filter Attribute (optional)***  
The ***filter*** attribute is a string of one or more tool name abbreviations ([caem][CAEM], [flcp][FLCP], [flcv][FLCV], [lcosp][LCOSP], [lcp][LCP], [np][NP], [plcv][PLCV], [pm][PM], [rlcp][RLCP], or [splcp][SPLCP]) separated by a semi-colon. It is used to exclude a class from a tool's list of selectable classes in the "Report metrics for these classes" or the "Generate output for these classes" input parameter area. This can be done to reduce clutter within a tool's GUI (e.g., dropping all classes except those related to agriculture for the Land Cover on Slopes Proportions tool) or to prevent classes incongruous for the analysis from being selected (e.g., \<class Id="wetl" Name="All wetland land cover" filter="lcosp"\> will eliminate the wetl class from the Land Cover on Slopes Proportions tool).

***Value element: Id Attribute***  
The \<value\> element attribute, **Id**, is an integer value representing a grid code that may be found in a land cover raster. Groupings of \<value\> elements within a \<class\> element is dictated solely by the research needs of the user.

>***XML Note***  
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](#land-cover-classification-editor), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an *element*, and that the capitalization rule only applies to an element's *attributes*.*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#classes-element)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Comments (optional)
XML documents can contain commented characters for notes and brief descriptions of sections. Comments are delimited by \<\!-- and end with the first occurrence of --\>.

The [Supplied Land Cover Classification schemas][LCC Schemas] that come with ATtILA come with a standardized set of comments (see below). They provide information to the user regarding the contents of the following elements: \<coefficients\>, \<values\>, and \<classes\>. These standardized comments are also inserted when LCC XML documents are created with the [Land Cover Classification Editor](#land-cover-classification-editor). Although comments are supplied by the program, they are unnecessary for the functioning of the XML document, and can be deleted. Any LCC XML document created by the user outside of the [Land Cover Classification Editor](#land-cover-classification-editor) can omit comments.

```xml
<\!--
	* The coefficients node contains coefficients to be assigned to values.

	* REQUIRED ATTRIBUTES
	* Id - text, unique identifier
	* Name - text, word or phrase describing coefficient
	* fieldName - text, name of field to be created for output
	*	- must conform to the field naming conventions dictated by the output database system
	* apMethod - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
--\>
```

<br>

```xml
<\!-- 
	* The values node defines the full set of values that can exist in a land cover raster.
	* REQUIRED ATTRIBUTES
	* Id - integer, raster code
	* 
	* OPTIONAL ATTRIBUTES
	* Name - text, word or phrase describing value
	* excluded - boolean, "true" or "false" or "1" or "0"
	*	- used to exclude values from effective area calculations
	*	- excluded=false is the default
	
	* A value element can optionally contain one or more coefficient elements
	
	* REQUIRED COEFFICIENT ATTRIBUTES
	* Id - text, must match an Id attribute from a coefficients node element
	* value - decimal, weighting/calculation factor
--\>
```

<br>

```xml
<\!--
	* The classes node contains values from a land cover raster grouped into one or more classes.
	
	* REQUIRED ATTRIBUTES
	* Id - text, unique identifier, also used for automated generation of output field name
	*	- must conform to the field naming conventions dictated by the output database system
	
	* OPTIONAL ATTRIBUTES
	* Name - text, word or phrase describing class
	* filter - text, a string of one or more tool name abbreviations separated by a ";"
	*	- possible abbreviations are: caem, flcp, flcv, lcosp, lcp, np, plcv, pm, rlcp, and splcp
	*	- used to exclude the class from the selectable classes in the tool's GUI
	* xxxxField - text, overrides ATtILA-generated field name for output
	*	- where xxxx equals a tool name abbreviation
	*	- possible abbreviations are: caem, flcp, flcv, lcosp, lcp, rlcp, and splcp
	*	- a separate xxxxField attribute can exist for each tool
	*	- must conform to the field naming conventions dictated by the output database system
	
	* A class can contain either values or classes but not both types.
	* Value elements contain only an Id attribute which refers to a value in a raster.
	* Values tagged as excluded="true" in the values node should not be included in any class. 
--\>
```

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#comments-optional)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### XML Validation

Validation ensures that any self-edited LCC XML document is both properly formatted as an XML document, and that all elements necessary for ATtILA are present and correctly populated.

Validation is not necessary for any LCC XML documents created with the [LCC Editor](#land-cover-classification-editor) or for any of the [Supplied Land Cover Classification Schemas][LCC Schemas] that came with ATtILA . If you have used the [LCC Editor](#land-cover-classification-editor) to create your LCC XML document, you may skip this section.

**Validation is only recommended for LCC XML documents constructed outside of the [LCC Editor](#land-cover-classification-editor)**. If you have created a self-edited LCC XML file, please continue reading.

To perform validations, it is necessary to have either an XML editor/validator installed on your computer or by having access to the Internet and to one of several websites that provide validation service. If you do not currently have access to an XML program, an internet search using the phrase, "validation of XML", will locate several options.

While many programs/websites are available, the procedure for conducting syntax checks and validations are similar between them. We will describe the steps used within the Notepad++ v7.8.9 free source code editor. Notepad++ is available for download from [https://notepad-plus-plus.org](<https://notepad-plus-plus.org/> "target=\"\_blank\"").

To use Notepad++ for validation, the XML plugin must be installed. To install the plugin, select 'Plugins Admin...' from the Plugins dropdown menu.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginsMenu.png?raw=true> "Screenshot of the Notepad++ application window with the Plugins Admin selection highlighted")

Once the Plugin Manager dialog box opens, select the Available tab and then click on XML Tools. Select Install. Notepad++ will typically ask to close and restart to finish the installation. If not, after installation is complete, close the Plugin Manager dialog.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginManager.png?raw=true> "Screenshot of the Plugins Admin manager dialog in Notepad++")

The XML Tools item will now be available from the Plugins dropdown menu.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginsMenuXmlAddedPro.png?raw=true> "Example of Plugins Menu for Notepad++ with XML Tools added")

#### XML Validation - Step One

Validation is typically a two step process. The first step ensures that the XML document follows standard formatting rules. Some standard rules include:

  * Each start-tag (**\<tag\>**) must have a matching end-tag. The end-tag can be either a non-empty element, (**\</tag\>**), or an empty element (**/\>**).
  * Attribute values must be quoted.
  * Attribute names must be unique, but XML is case-sensitive so "name" is different from "Name" which is different from "NAME".
  * Comments and processing commands cannot appear inside tags.

Checking of XML syntax rules is rather straightforward. Once your XML LCC documented is loaded into Notepad++, select "Check XML syntax now" from the XML Tools plugin menu.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppXmlToolsDropdown.png?raw=true> "Screenshot of XML Tools menu options")

If all is correct, a message similar to the one below should appear indicating that no errors were detected, and you can proceed to step two.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlNoSyntaxError.png?raw=true> "Screenshot of XML Tools' No syntax error detected notice")

If an error does exist, an error dialog will appear, and the error must be located and corrected before continuing. A couple examples of error messages are provided below.

  Example: End tag error. 
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsEndTagError.png?raw=true> "Screenshot of an XML end tag validation error")  
  On line four, in the metadata element, the end-tag for the \<name\> attribute is missing a backslash. Each start-tag (e.g., **\<name\>**) must have a matching end-tag. The end-tag can be either a non-empty element, (e.g., **\</name\>**), or an empty element (**/\>**).

  Example: Mismatched tags error
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsMismatchedTagsError.png?raw=true> "Screenshot of an XML mismatched tags validation error")  
  On line 45, the end-tag is \</Value\> while the start tag on line 41 was \<value\>. This causes an error because XML is case-sensitive. This error can be corrected by changing the end-tag from \</Value\> to \</value\>.  

  Example: Unquoted attribute error  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsUnquotedAttributeError.png?raw=true> "Screenshot of XML unquoted attribute validation error")  
  On line 174, the value for the Id attribute is missing quotation marks. Attribute values must be quoted. This error can be correct by changing the attribute assignment from, Id=for, to Id="for".
  
  Example: Misquoted attribute error  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsMisquotedAttributeError.png?raw=true> "Screenshot of XML misquoted attribute validation error")  
  On line 174, the error is caused by not closing the quotations for the Id attribute value. The value assignment of 'for' is missing its end-quote. Correct this error by changing the attribute assignment from, Id="for, to Id="for".
  
  Example: Missing bracket error  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSharpBracketError.png?raw=true> "Screenshot of XML missing bracket validation error")  
  On line 175, an XML Parsing error occurred. This error may be more difficult to troubleshoot than previous examples. It is caused by the class start-tag on line 174 missing its closing sharp bracket. The correct start-tag phrasing for this example is: <class Id="for" Name="Forest" filter=""**>**.  

Using the information from the error message will often quickly lead to the problem area in the text, but in certain cases, such as in our last example error message, locating and correcting the cause of the error requires a careful examination of the entire XML document. If the errors are not readily apparent, forgo manually editing your LCC XML document, and perform your final edits in the [LCC Editor](#land-cover-classification-editor).

Once all syntax errors have been corrected, you can proceed to step two.

#### XML Validation - Step Two

The second step of the validation process is ensuring that all XML elements necessary for ATtILA are present and correctly populated. ATtILA requires several customized elements and attributes to also be in the XML document (see [ATtILA's LCC XML Document](#attilas-lcc-xml-document)). If these items are missing or their content rules are not followed, ATtILA may fail to operate or, worse yet, produce incorrect results.

To assist with this step of the validation, an XML Schema Definition (XSD) file has been provided for the ATtILA user. An XSD is a type of file that is used to formally describe the elements of an XML document, and to constrain and verify their contents. The XSD provided for ATtILA specifically controls which elements and attributes are permitted in the LCC XML document, the contents of those items, their order, and whether or not the items are required or optional.

ATtILA's XSD file is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder ([see Installing ATtILA][Installing ATtILA]). It is named, "LCCSchema.xsd". A copy of its contents can be found [here](#xml-schema-definition-xsd-file).

You perform the validation step in much the same way as checking the XML's syntax, but you select "Validate now" from the XML Tools plugin menu instead.

If you have placed a reference to the XSD file in the [root element of the LCC XML document](#root-element-lccschema), the XML editor should be able to locate the XSD file and perform the validation checks. If the XSD file is not found in the referenced location or if there is an error in the [root element](#root-element-lccschema), the following error message may appear:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaNotFound.png?raw=true> "XSD file not found error message")

If the LCC XML document does not contain a reference to an XSD file in its [root element](<RootElementlccSchema.md>), Notepad++ will open a "Select file..." dialog allowing you to locate the XSD file yourself.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XMLToolsSelectXSDPro.png?raw=true> "XSD file selection dialog box")

Again, the ATtILA XSD file is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder ([see Installing ATtILA][Installing ATtILA]. It is named, "LCCSchema.xsd", and a copy of its contents can be found [here](#xml-schema-definition-xsd-file).

If all goes well, a "No error detected" statement will appear.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlNoSyntaxError.png?raw=true> "No error detected dialog box")

If any problems are encountered, Notepad++ will alert you with an Information dialog describing the problem. The descriptions tend to be detailed, but, depending on your validation application, the exact location of the troublesome element in the LCC XML document may or may not be difficult to locate (see example errors below).

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError1.png?raw=true> "Example missing attribute XSD validation error screenshot")  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError2.png?raw=true> "Example undefined attribute XSD validation error screenshot")  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError3.png?raw=true> "Example undefined attribute XSD validation error screenshot")  
  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError4.png?raw=true> "Example invalid data content attribute XSD validation error screenshot")  

Once validation steps one and two are performed without error reports, your LCC XML document should be ready for use with ATtILA. If any problems do occur during tool execution, please reread the section, [ATtILA's LCC XML Document](#attilas-lcc-xml-document), and amend your file as necessary. As mentioned above, if the errors are not readily apparent, forgo manually editing your LCC XML document, and perform your final edits in the [LCC Editor](#land-cover-classification-editor).

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#xml-validation)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### XML Schema Definition (XSD) File
An XML Schema Definition (XSD) file is a type of file used to define the structure and content of an XML file. The supplied file, LCCSchema.xsd, located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder (see [Installing ATtILA][Installing ATtILA]), is provided to the user to help verify that any Land Cover Classification Schema XML file created outside of the LCCEditor application contains the necessary XML elements needed by ATtILA. How to use the XSD to validate a custom XML file is described in the [XML Validation](#xml-validation) section of this document.

A copy of LCCSchema.xsd is supplied below:

```xml
<?xml version="1.0" encoding="utf-8"?>
<xs:schema attributeFormDefault="unqualified" elementFormDefault="qualified" xmlns:xs="http://www.w3.org/2001/XMLSchema"
           targetNamespace="lcc" xmlns="lcc" xmlns:k="lcc">
  <xs:element name="lccSchema">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="metadata">
          <xs:complexType>
            <xs:sequence>
              <xs:element type="xs:string" name="name"/>
              <xs:element type="xs:string" name="description"/>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
        <xs:element name="coefficients">
          <xs:annotation>
            <xs:documentation>
			  * The coefficients node contains coefficients to be assigned to values.
			   
			  * REQUIRED ATTRIBUTES
			  * Id - text, unique identifier
			  * Name - text, word or phrase describing coefficient
			  * fieldName - text, name of field to be created for output
			  *           - must conform to the field naming conventions dictated by the output database system
			  * method - text, "P" or "A", designates "P"ercentage or per unit "A"rea calculation routine
            </xs:documentation>
          </xs:annotation>
          <xs:complexType>
            <xs:sequence>
              <xs:element name="coefficient" maxOccurs="unbounded" minOccurs="0">
                <xs:complexType>
                      <xs:attribute name="Id" use="required">
                        <xs:simpleType>
                          <xs:restriction base="xs:string">
                            <xs:enumeration value="NITROGEN"/>
                            <xs:enumeration value="PHOSPHORUS"/>
                            <xs:enumeration value="IMPERVIOUS"/>
                          </xs:restriction>
                        </xs:simpleType>
                      </xs:attribute>
                      <xs:attribute type="xs:string" name="Name" use="required"/>
                      <xs:attribute name="method" use="required">
                        <xs:simpleType>
                          <xs:restriction base="xs:string">
                            <xs:enumeration value="A"/>
                            <xs:enumeration value="P"/>
                          </xs:restriction>
                        </xs:simpleType>
                      </xs:attribute>
                      <xs:attribute name="fieldName" use="required">
                        <xs:simpleType>
                          <xs:restriction base="xs:string">
                            <xs:minLength value="1"/>
                          </xs:restriction>
                        </xs:simpleType>
                      </xs:attribute>
                </xs:complexType>
              </xs:element>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
        <xs:element name="values">
          <xs:annotation>
            <xs:documentation>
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
            </xs:documentation>
          </xs:annotation>
          <xs:complexType>
            <xs:sequence>
              <xs:element name="value" maxOccurs="unbounded" minOccurs="0">
                <xs:complexType>
                  <xs:sequence>
                    <xs:element name="coefficient" maxOccurs="unbounded" minOccurs="0">
                      <xs:complexType>
                        <xs:simpleContent>
                          <xs:extension base="xs:string">
                            <xs:attribute name="Id" use="required"/>
                            <xs:attribute type="xs:decimal" name="value" use="required"/>
                          </xs:extension>
                        </xs:simpleContent>
                      </xs:complexType>
                    </xs:element>
                  </xs:sequence>
                  <xs:attribute type="xs:int" name="Id" use="required"/>
                  <xs:attribute type="xs:string" name="Name" use="optional"/>
                  <xs:attribute type="xs:boolean" name="excluded" use="optional"/>
                </xs:complexType>
                <xs:unique name="uniqueCoefficient">
                  <xs:selector xpath="coefficient"/>
                  <xs:field xpath="@Id"/>
                </xs:unique>
              </xs:element>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
        <xs:element name="classes">
          <xs:annotation>
            <xs:documentation>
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
            </xs:documentation>
          </xs:annotation>
          <xs:complexType>
            <xs:sequence>
              <xs:element name="class" maxOccurs="unbounded" minOccurs="1" type="classType"/>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
    <!--<xs:key name="coefficientKey">
      <xs:selector xpath="k:coefficients/k:coefficient"/>
      <xs:field xpath="@Id"/>
    </xs:key>
    <xs:keyref name="coefficientKeyRef" refer="k:coefficientKey">
      <xs:selector xpath="k:values/k:value/k:coefficient"/>
      <xs:field xpath="@Id"/>
    </xs:keyref>-->
  </xs:element>
  <xs:complexType name="classType">
    <xs:sequence>
      <xs:choice minOccurs="1" maxOccurs="1">
        <xs:element name="class" maxOccurs="unbounded" minOccurs="0" type="classType"/>
        <xs:element name="value" maxOccurs="unbounded" minOccurs="0">
            <xs:complexType>
              <xs:simpleContent>
                <xs:extension base="xs:string">
                  <xs:attribute type="xs:int" name="Id" use="required"/>
                </xs:extension>
              </xs:simpleContent>
            </xs:complexType>
          </xs:element>
      </xs:choice>
    </xs:sequence>
	<xs:attribute name="Id" use="required">
		<xs:simpleType>
			<xs:restriction base="xs:string">
				<xs:pattern value="([a-zA-Z0-9_])*"/>
			</xs:restriction>
		</xs:simpleType>
	</xs:attribute>
    <xs:attribute type="xs:string" name="Name" use="optional"/>
	<xs:attribute type="xs:string" name="caemField" use="optional"/>
	<xs:attribute type="xs:string" name="flcpField" use="optional"/>
	<xs:attribute type="xs:string" name="flcvField" use="optional"/>
    <xs:attribute type="xs:string" name="lcpField" use="optional"/>
    <xs:attribute type="xs:string" name="rlcpField" use="optional"/>
    <xs:attribute type="xs:string" name="lcospField" use="optional"/>
    <xs:attribute type="xs:string" name="splcpField" use="optional"/>
    <xs:attribute type="xs:string" name="filter" use="optional"/>
  </xs:complexType>
</xs:schema>
```

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#xml-schema-definition-xsd-file)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***
***

## Land Cover Classification Editor
The Land Cover Classification Editor provides a user-friendly interface to create or edit a Land Cover Classification XML file for use in ATtILA.

To start editing, click the Create or Modify Land Cover Classification (.xml) tool in the ATtILA Toolbox.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ModifyLccPro.png?raw=true> "Create or Modify Land Cover Classification utility selection")

The tool will open with the message "No Parameters." Simply click "Run" to open the LCC Editor graphical user interface.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ModifyLCC2Pro.png?raw=true> "Run Create or Modify Land Cover Classification utility")

***NOTE:*** *The Land Cover Classification Editor can also be opened directly by launching its executable file, LCCEditor.exe, located in the ToolboxSource \> ATtILA2 \> scripts \> bin folder in the ATtILA toolbox destination folder (see [Installing ATtILA][Installing ATtILA]).*

### Land Cover Classification Editor Interface
The LCC Editor consists of four windows ([VALUES](#values-window), [COEFFICIENTS](#coefficients-window), [METADATA](#metadata-window), and [CLASSES](#classes-window)), with buttons to edit information within the windows. In addition, the Editor contains menu dropdowns with commands to manipulate the LCC XML file and the appearance of the LCC Editor, and an icon toolbar below the menu dropdowns that also controls the Editor's appearance.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditor1Pro.png?raw=true> "Create or Modify Land Cover Classification graphical user interface")

### Menu Items
**File**

The File menu contains file utilities necessary for manipulation of the XML files:
 
  * **New** - *Clears the Editor for a new file or for a clean start.*
  * **Open** - *Opens an existing XML file.*
  * **Open Recent** - *Allows for quick navigation to the five most recent XML files viewed.*
  * **Restore AutoSave** - *Restores an auto-saved version of the current work. AutoSave occurs every five seconds; select to restore the last saved version of the file.*
  * **Save** - *Saves the existing work in the LCC editor to a new XML file if none exists, or to the opened file name.*
  * **Save As** - *Saves the existing work in the LCC editor with a new file name.*
  * **Quit** - *Closes the Editor*

**View**

The View menu allows the user to turn on or off the three dockable windows on the left side of the tool: Values, Coefficients, and Metadata.

  * **Show/Hide Values Window Dock** - *Toggles the Values Window on or off.*
  * **Show/Hide Coefficients Window Dock** - *Toggles the Coefficients Window on or off.*
  * **Show/Hide Metadata Window Dock** - *Toggles the Metadata Window on or off.*

The Icon Toolbar provides the same functionality.

The windows may also be viewed as tabs by clicking on the title bar of a window, holding the mouse button and dragging the window onto another window, then releasing the mouse button. To untab, click the title bar of the window and drag to an open location (the other windows will "move" out of the way).

Double-clicking on the title bar of a window will pop it out from the editor.

**Import**

Reserved for future use.

**Help**

The Help menu provides access to the ATtILA help document and provides information about the editor.
 
  * **LCCEditor Help** - *Opens the ATtILA help document.*
  * **About LCCEditor** - *Provides system information about the editor.*

### Icon Toolbar
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorIconToolbarPro.png?raw=true> "Land Cover Classification editor toolbar")

The Icon Toolbar provides the same functionality as View.

  * ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideValues.png?raw=true> "Values window button") **Show/Hide Values** - *Toggles the [VALUES Window](<ValuesWindow.md>) on or off.*
  * ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideMetadata.png?raw=true> "Metadata window button") **Show/Hide Metadata** - *Toggles the [METADATA Window](<MetadataWindow.md>) on or off.*
  * ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideCoefficients.png?raw=true> "Coefficients window button") **Show/Hide Coefficients** - *Toggles the [COEFFICIENTS Window](<CoefficientsWindow.md>) on or off.*

### Entering and Editing Data
Information is entered into the [VALUES Window](#values-window), the [METADATA Window](#metadata-window) and the [CLASSES Window](#classes-window). In this version of ATtILA, the [COEFFICIENTS Window](#coefficients-window) is uneditable. Future versions will allow for editing within the [COEFFICIENTS Window](#coefficients-window).

The general workflow is as follows with additional detail in the specific table sections:

   1. Raster values, their descriptions, and their properties (exclusion and coefficient values) are entered in the Values table.
   1. Classes are created in the Classes tree. Classes may be comprised of a single land cover type, multiple land cover types grouped together, or groups of groups.
   1. Items from the Values table are added to the appropriate categories(s) in the Classes tree.
   1. Metadata containing the name and description of the Land Cover Classification schema are added to the Metadata section.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#land-cover-classification-editor)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Values Window
The Values Window consists of three buttons and a table:

   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconAdd.png?raw=true> "Add value button") **Add Value** - *Enter new values into the table*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconRemove.png?raw=true> "Remove value button") **Remove Value** - *Remove values from the table*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconExcluded.png?raw=true> "Remove exclusion button") **Deselect Exclusion** - *Remove all exclusions set*
  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorValuesWindow.png?raw=true> "LCC Editor VALUES window with editing buttons")

**Add Value**

Values are entered into the Values Table by pressing the Add Value button. Here, the user may then enter the following:

  * **Value** (required) - The integer value of the land cover class in the Land cover grid.
  * **Description** (required) - A text description of the land cover value.
  * **X** - A checkbox that determines whether the land cover value will be excluded from ATtILA metric calculations. This is frequently checked when the user elects to exclude open water and perennial snow/ice values out of calculations, but may be used on any value.
  * **IMPERVIOUS** - Numerical coefficient that estimates the percent of impervious surfaces that is generally found within the land cover type. This coefficient is frequently used with developed land cover types. ***NOTE:** The coefficient should be entered as a decimal value rather than a percentage.*
  * **NITROGEN** - Numerical coefficient that estimates the amount of nitrogen output (stream loading) in kilograms per hectare per year that is generally found within the land cover type. This coefficient is frequently used with developed and agricultural land cover types.
  * **PHOSPHORUS** - Numerical coefficient that estimates the amount of phosphorus output (stream loading) in kilograms per hectare per year that is generally found within the land cover type. This coefficient is frequently used with developed and agricultural land cover types.

The Add Row button may be clicked to add one or more additional values, if needed. Once the desired number of values have been added, they should be reviewed for accuracy. Edits may be made directly in the fields, or entire values may be deleted by clicking on the value to be deleted, then clicking the Remove Selected Row button. Once satisfied with the entries, click the OK button to add the new values to the Values table.

***NOTE:** Once in the Values table, the Value cannot be modified. However, the Description, e[X]clusion or Coefficients may be modified from the table.*

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorAddValueDialogPro.png?raw=true> "LCC Editor Add Value Dialog")

**Remove Value**

To delete a single value from the Values table, click on the value to be deleted in the table, then click the Remove Value button. To remove multiple values, click the Remove Value button *without* selecting a value. The Remove Value dialog will appear. Select multiple values by holding the Shift key while selecting the values with the mouse, and then click OK to delete.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorRemoveValueDialogPro.png?raw=true> "LCC Editor Remove Value Dialog")

**Deselect Exclusion**

To remove all exclusions set on the values in the Values table, click the Deselect Exclusions button. To reset exclusions, simply click the X checkbox for each value to be excluded.

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#values-window)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Coefficients Window
The Coefficients Window lists the three coefficients that are utilized in this version of ATtILA. These are not editable. Future versions of ATtILA will provide users the opportunity to add coefficients.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorCoefficientsWindowPro.png?raw=true> "LCC Editor COEFFICIENTS window")

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#coefficients-window)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Metadata Window
The Land Cover Classification name and description are entered in these fields. To minimize errors, it is recommended that the Name be consistent with the name of the LCC XML file.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorMetadataWindowPro.png?raw=true> "LCC Editor METADATA window")

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#metadata-window)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Classes Window
The Classes Window provides an expandable and collapsible view of the classes, class groups, and the land cover values that belong to the classes. This window is used to start, edit, and view the Classes tree with the following buttons:

   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconStartAddSiblingClass.png?raw=true> "Start/Add Sibling Class button") **Start Tree/Add Sibling Class** - *Start a Classes tree or add a sibling class to the Classes tree*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconAddChildClass.png?raw=true> "Add Child Class button") **Add Child Class** - *Add a child class to the Classes tree*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconEditClass.png?raw=true> "Edit Class button") **Edit Class** - *Edit a class*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconInsertValues.png?raw=true> "Insert Values button") **Insert Values** - *Insert values into the Classes tree*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconRemoveClassValue.png?raw=true> "Remove Class/Value button") **Remove Class/Value** - *Remove class or value from Classes tree*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconExpandTree.png?raw=true> "Expand Tree button") / ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconCollapseTree.png?raw=true> "Collapse Tree button") **Expand/Collapse** - *Expand or collapse the entire Classes tree*

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorClassesWindowPro.png?raw=true> "LCC Editor CLASSES window")

**Entering a Class**

The first step to creating a land classification scheme is to start the Classes tree. Click the Start Tree/Add Sibling Class button. If there are no entries in the Classes Window, this will be the only button active. The Add Sibling Dialog opens. Here, the user may enter the following:

  * **Class** (required) - The alphanumeric value to assign to the class. It is recommended that this be a recognizable short (three to five characters) abbreviation of the class description.
  * **Description** (required) - A text description of the class.
  * **flcpField** - The abbreviation assigned to the field(s) that represent metrics for the class in the Floodplain Land Cover Proportions output table. If left blank, the same abbreviation entered in the Class field is used.
  * **lcospField** - The abbreviation assigned to the field(s) that represent metrics for the class in the Land Cover on Slope Proportions output table. If left blank, the same abbreviation entered in the Class field is used.
  * **lcpField** - The abbreviation assigned to the field(s) that represent metrics for the class in the Land Cover Proportions output table. If left blank, the same abbreviation entered in the Class field is used.
  * **rlcpField** - The abbreviation assigned to the field(s) that represent metrics for the class in the Riparian Land Cover Proportions output table. If left blank, the same abbreviation entered in the Class field is used.
  * **splcpField** - The abbreviation assigned to the field(s) that represent metrics for the class in the Sample Point Land Cover Proportions output table. If left blank, the same abbreviation entered in the Class field is used.

Once a class is entered into the Classes tree, a new class may be added by selecting a class and clicking either the Start Tree/Add Sibling Class or Add Child Class buttons. A "sibling" is a class at the same level as the selected class, while a "child" is a subclass that has membership within the upper-level class. The fields for entry are the same as described above. Once the entry is complete, click OK to accept the class. The class will now be visible in the Classes tree.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorAddSiblingDialogPro.png?raw=true> "LCC Editor Add Sibling Class Dialog")

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorAddChildClassDialogPro.png?raw=true> "LCC Editor Add Child Class Dialog")

**Editing a Class**

To edit a class, click the Edit Class button. The Edit Class Dialog pop-up will appear, allowing modifications in each of the fields. Press OK to accept the modifications.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorEditClassDialogPro.png?raw=true> "LCC Editor Edit Class Dialog")

**Inserting Values into the Classes Tree**

The Classes tree is populated with items from the Values table in one of three ways:

  * Drag a value from the Values table - Click and hold the mouse cursor on the desired value and drag it to the appropriate class in the Classes Table.
  * Insert a value using the Insert Values button - Select the class in the Classes Table in which the value is to be inserted. Click Insert Values, which will display the Add Value to Class Tree Dialog. Select the value or values to be inserted and click OK.
  * Right click on the class and select Insert Value - Right-click on the class in which the value is to be inserted. Click Insert Values, which will display the Add Value to Class Tree Dialog. Select the value or values to be inserted and click OK.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorAddValueToClassTreeDialogPro.png?raw=true> "LCC Editor Add Value to Class Dialog")

**Removing a Class or a Value from the Classes Tree**

Classes or values may be removed from the classes tree in one of two ways:

  * Remove Class/Value button - Select the class or value to be removed and click the Remove Class/Value button ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconRemoveClassValue.png?raw=true> "Remove Class/Value button").
  * Right click on the class and select Remove - Right-click on the class or value to be removed and click Remove.

***CAUTION:** This action will erase all child classes and values in the tree below the selected class. This action cannot be undone.*

***NOTE**: An alternative way to exclude classes from ATtILA metric calculations is to utilize the exclusion checkboxes in the Values table. This removes all occurrences of the selected values from the Classes tree and therefore should be used with caution. The values may be restored in the Classes tree by unchecking the checkboxes.*

**Expanding or Collapsing the Class Tree**

To expand or collapse the Classes tree, click the Expand/Collapse Tree button. This will expand or collapse the entire tree. To expand or collapse an individual group, click the plus or minus sign next to the class name or double-click the class description.

   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconExpandTree.png?raw=true> "Expand classes button") **Expand** - *Expand all classes in the Classes tree*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconCollapseTree.png?raw=true> "Collapse classes button") **Collapse** - *Collapse all classes in the Classes tree*

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#classes-window)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)

***

### Shortcut Keys

| **Action** | **Ctrl** | **Function** | **Alt** |
| --- | --- | --- | --- |
| **Menu Items:** |  |  |  |
|  New | Ctrl+N |  |  |
|  Open | Ctrl+O |  |  |
|  Restore AutoSave | Ctrl+R |  |  |
|  Save | Ctrl+S |  |  |
|  SaveAs |  | F12 |  |
|  Quit | Ctrl+Q |  |  |
|  Help |  | F1 |  |
|  |  |  |  |
| **Buttons:** |  |  |  |
| **ValueTable** |  |  |  |
|  Add Value | Ctrl+A |  |  |
|  Remove Values(s) | Ctrl+D |  |  |
|  Remove Exclusion | Ctrl+I |  |  |
|  |  |  |  |
| **Class Tree** |  |  |  |
|  Start Tree/Add Sibling |  |  | Alt+S |
|  Add Child |  |  | Alt+C |
|  Edit Class |  |  | Alt+E |
|  Insert Value |  |  | Alt+I |
|  Remove Value |  |  | Alt+D |
|  Expend/Collapse Tree |  |  | Alt+T |

[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the section") Section](#shortcut-keys)
&nbsp;&nbsp;&nbsp;&nbsp;
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page")](#introduction)[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Page](#introduction)




[Installing ATtILA]:https://github.com/USEPA/ATtILA2/wiki#installing-attila
[LCC Schemas]:https://github.com/USEPA/ATtILA2/wiki/Supplied-Land-Cover-Classification-Schemas
[NLCD LAND]:https://github.com/USEPA/ATtILA2/wiki/Supplied-Land-Cover-Classification-Schemas#nlcd-land
[CAEM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#core-and-edge-metrics
[FLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#floodplain-land-cover-proportions
[FLCV]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#facility-land-cover-views
[LCCC]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-coefficients-calculator
[LCOSP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-on-slope-proportions
[LCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#land-cover-proportions
[NP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#neighborhood-proportions
[PLCV]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#population-land-cover-views
[PM]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#patch-metrics
[RLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#riparian-land-cover-proportions
[SPLCP]:https://github.com/USEPA/ATtILA2/wiki/ATtILA-Metrics#sample-point-land-cover-proportions