# Coefficients Element
*Basic structure of [ATtILA's Land Cover Classification schema XML document](<v3_LCC-XML-Document>): **Coefficients element**.*
```xml
<coefficients>
	<coefficient Id="" Name="" fieldName="" method="" />
</coefficients>
```

The Coefficients element is used to identify and to parameterize the coefficient-based metrics available in the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) tool. This element is required by ATtILA to parse the LCC XML document, but it can be empty (i.e., it does not have to contain any \<coefficient\> elements).


***NOTE**: If no \<coefficient\> element is in the XML document when the user attempts to use the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) tool, the tool dialog will not populate the "Report metrics for these coefficients" input box when a "Land cover classification scheme" is selected. Despite the missing information, the user is still able to click the OK button to begin the calculation run, but the run will result in an error.*

If any \<coefficient\> element is provided, it needs to contain the following attributes:

  - **Id** - text, unique identifier
  - **Name** - text, description of coefficient metric
  - **fieldName** - text, name of field to be created for output
  - **method** - text, either "P" or "A"

Example Coefficients element with three \<coefficient\> elements:
```xml
<coefficients>
	<coefficient Id="IMPERVIOUS" Name="Percent Cover Total Impervious Area" fieldName="PCTIA" method="P" />
	<coefficient Id="NITROGEN" Name="Estimated Nitrogen Loading Based on Land Cover" fieldName="N_Load" method="A" />
	<coefficient Id="PHOSPHORUS" Name="Estimated Phosphorus Loading Based on Land Cover" fieldName="P_Load" method="A" />
</coefficients>
```

Each coefficient represented by a \<coefficient\> element in the LCC XML document appears in the "Report metrics for these coefficients" parameter in the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) tool dialog and is individually selectable (see below). The element's attributes are listed next to the check box as follows: **Id** - \[**fieldName**\] **Name**  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/AttilaLcccDialog.png?raw=true> "ATtILA Land Cover Coefficient Calculator metric selection dropdown menu")

## Id Attribute  
**Id** is a text string of any length that supplies the short name for a coefficient. In this version of ATtILA, the text string is restricted to 'NITROGEN', 'PHOSPHORUS', or 'IMPERVIOUS'. In a future release, the user will be able to use any string for the **Id** attribute. See the **method** attribute discussion below for more details.

## Name Attribute  
**Name** is a text string of any length used to supply a more detailed description of the coefficient and/or provide additional details regarding the metrics that result from tool calculations using the coefficient. It can also be an empty string (e.g., Name="").

## fieldName Attribute  
**fieldName** is a text string used to customize the name of the coefficient in the output table field. The length of the text string is dependent on the output table type selected in the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) tool as follows:

  - dBase table - field names are restricted to 10 characters in length.
  - geodatabase table - field names are restricted to 64 characters in length.

ATtILA will truncate field names that are longer than those allowed, and check to see if the truncated field name is already in the output table. If the truncated field name already exists, the text string is truncated further to allow a numerical value to be appended to the field name to create a unique field name. When this occurs, a warning message is added to the tool's View Details box and the Geoprocessing \> History window informing the user of the changes to the fieldName's text string in the output table.

In addition to size limitations, the **fieldName** attribute string must conform to the field naming conventions dictated by the different database systems (dBASE, or geodatabase). In general, try to restrict field names to just alphanumeric characters and underscores. Use of spaces and special characters should be avoided, as well as beginning a field name with a number or an underscore. Also, avoid using field names that contain words that are considered reserved keywords, such as date, day, month, order, table, text, user, when, where, year, and zone. For more guidelines on the naming of fields, search on "Fundamentals of adding and deleting fields" in the ArcGIS help documentation.

## method Attribute  
***CAUTION:** In this version of ATtILA, the **method** attribute is dummy attribute, and exists only as a placeholder.*

In future releases, the **method** attribute will be used to pass an appropriate calculation routine for the coefficent to the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) tool. When implemented, the method element will be restricted to two choices:

  - "A" - the tool will use a "Per Unit Area" calculation routine to calculate metrics associated with the coefficient.
  - "P" - the tool will use a "Percent Area" calculation routine to calculate metrics associated with the coefficient.

More information on the different calculation routines can be found on the [Land Cover Coefficient Calculator](<Tool-Land-Cover-Coefficients-Calculator>) page.

>***XML Note***  
> - *XML is case-sensitive and care should be used when editing the LCC XML documents using a text editor. Wherever possible, element and attribute names for the document have been defined using lowercase characters. The only current exceptions are the attributes "**Id**" and "**Name**" in the Coefficients, Values, and Classes elements. If editing an LCC XML document outside of the [Land Cover Classification Editor](<v3_Editor>), these attributes should be capitalized wherever they appear.*
>
> - *You may notice that in the Metadata element, the \<name\> element is lowercase. The distinction here is that "name" in the Metadata element pertains to an **element**, and that the capitalization rule only applies to an element's *attributes*.*  

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Metadata Element][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Values Element][Next]
***

[Page Top]: #coefficients-element
[Previous]: <v3_LCC-XML-Document-Metadata-Element>
[Next]: <v3_LCC-XML-Document-Values-Element>
  
