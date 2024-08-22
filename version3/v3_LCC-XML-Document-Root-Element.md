# Root Element: lccSchema
*Basic structure of [ATtILA's Land Cover Classification schema XML document](<v3_LCC-XML-Document>): **Root element (lccSchema)**.*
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

The XSD file prepared for validating ATtILA's XML documents is named LCCSchema.xsd. It is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder ([see Installing ATtILA](<v3_Installing-ATtILA>)).

You can include the following line as your root element if you place your custom XML document in the same folder as the XSD file:

```xml
<lccSchema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="lcc" xsi:schemaLocation="lcc LCCSchema.xsd">
```

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") XML Declaration][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Metadata Element][Next]
***

[Page Top]: #root-element-lccschema
[Previous]: <v3_LCC-XML-Document-XML-Declaration>
[Next]: <v3_LCC-XML-Document-Metadata-Element>

