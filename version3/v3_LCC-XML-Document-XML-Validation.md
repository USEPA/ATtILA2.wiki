# XML Validation

Validation ensures that any self-edited LCC XML document is both properly formatted as an XML document, and that all elements necessary for ATtILA are present and correctly populated.

Validation is not necessary for any LCC XML documents created with the [Land Cover Classification Editor](<v3_Editor>) or for any of the [Supplied Land Cover Classification Schemas](<v3_Supplied-Land-Cover-Classification-Schemas>) that came with ATtILA . If you have used the [Land Cover Classification Editor](<v3_Editor>) to create your LCC XML document, you may skip this section.

**Validation is only recommended for LCC XML documents constructed outside of the [Land Cover Classification Editor](<v3_Editor>)**. If you have created a self-edited LCC XML file, please continue reading.

To perform validations, it is necessary to have either an XML editor/validator installed on your computer or by having access to the Internet and to one of several websites that provide validation service. If you do not currently have access to an XML program, an internet search using the phrase, "validation of XML", will locate several options.

While many programs/websites are available, the procedure for conducting syntax checks and validations are similar between them. We will describe the steps used within the Notepad++ v7.8.9 free source code editor. Notepad++ is available for download from [https://notepad-plus-plus.org](<https://notepad-plus-plus.org/> "target=\"\_blank\"").

To use Notepad++ for validation, the XML plugin must be installed. To install the plugin, select 'Plugins Admin...' from the Plugins dropdown menu.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginsMenu.png?raw=true> "Screenshot of the Notepad++ application window with the Plugins Admin selection highlighted")

Once the Plugin Manager dialog box opens, select the Available tab and then click on XML Tools. Select Install. Notepad++ will typically ask to close and restart to finish the installation. If not, after installation is complete, close the Plugin Manager dialog.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginManager.png?raw=true> "Screenshot of the Plugins Admin manager dialog in Notepad++")

The XML Tools item will now be available from the Plugins dropdown menu.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/NppPluginsMenuXmlAddedPro.png?raw=true> "Example of Plugins Menu for Notepad++ with XML Tools added")

## XML Validation - Step One

Validation is typically a two step process. The first step ensures that the XML document follows standard formatting rules. Some standard rules include:

  - Each start-tag (**\<tag\>**) must have a matching end-tag. The end-tag can be either a non-empty element, (**\</tag\>**), or an empty element (**/\>**).
  - Attribute values must be quoted.
  - Attribute names must be unique, but XML is case-sensitive so "name" is different from "Name" which is different from "NAME".
  - Comments and processing commands cannot appear inside tags.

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

Using the information from the error message will often quickly lead to the problem area in the text, but in certain cases, such as in our last example error message, locating and correcting the cause of the error requires a careful examination of the entire XML document. If the errors are not readily apparent, forgo manually editing your LCC XML document, and perform your final edits in the [Land Cover Classification Editor](<v3_Editor>).

Once all syntax errors have been corrected, you can proceed to step two.

## XML Validation - Step Two

The second step of the validation process is ensuring that all XML elements necessary for ATtILA are present and correctly populated. ATtILA requires several customized elements and attributes to also be in the XML document (see [ATtILA's LCC XML Document](<v3_LCC-XML-Document>)). If these items are missing or their content rules are not followed, ATtILA may fail to operate or, worse yet, produce incorrect results.

To assist with this step of the validation, an XML Schema Definition (XSD) file has been provided for the ATtILA user. An XSD is a type of file that is used to formally describe the elements of an XML document, and to constrain and verify their contents. The XSD provided for ATtILA specifically controls which elements and attributes are permitted in the LCC XML document, the contents of those items, their order, and whether or not the items are required or optional.

ATtILA's XSD file is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder (see [Installing ATtILA](<v3_Installing-ATtILA>)). It is named, "LCCSchema.xsd". A copy of its contents can be found [here](<v3_Appendix-LCCSchema-XSD>).

You perform the validation step in much the same way as checking the XML's syntax, but you select "Validate now" from the XML Tools plugin menu instead.

If you have placed a reference to the XSD file in the [root element of the LCC XML document](<v3_LCC-XML-Document-Root-Element>), the XML editor should be able to locate the XSD file and perform the validation checks. If the XSD file is not found in the referenced location or if there is an error in the [root element](<v3_LCC-XML-Document-Root-Element>), the following error message may appear:

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaNotFound.png?raw=true> "XSD file not found error message")

If the LCC XML document does not contain a reference to an XSD file in its [root element](<v3_LCC-XML-Document-Root-Element>), Notepad++ will open a "Select file..." dialog allowing you to locate the XSD file yourself.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XMLToolsSelectXSDPro.png?raw=true> "XSD file selection dialog box")

Again, the ATtILA XSD file is located in the ToolboxSource \> LandCoverClassifications folder in the ATtILA toolbox destination folder (see [Installing ATtILA](<v3_Installing-ATtILA>). It is named, "LCCSchema.xsd", and a copy of its contents can be found [here](<v3_Appendix-LCCSchema-XSD>).

If all goes well, a "No error detected" statement will appear.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlNoSyntaxError.png?raw=true> "No error detected dialog box")

If any problems are encountered, Notepad++ will alert you with an Information dialog describing the problem. The descriptions tend to be detailed, but, depending on your validation application, the exact location of the troublesome element in the LCC XML document may or may not be difficult to locate (see example errors below).

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError1.png?raw=true> "Example missing attribute XSD validation error screenshot")  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError2.png?raw=true> "Example undefined attribute XSD validation error screenshot")  

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError3.png?raw=true> "Example undefined attribute XSD validation error screenshot")  
  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/XmlToolsSchemaError4.png?raw=true> "Example invalid data content attribute XSD validation error screenshot")  

Once validation steps one and two are performed without error reports, your LCC XML document should be ready for use with ATtILA. If any problems do occur during tool execution, please reread the section, [ATtILA's LCC XML Document](<v3_LCC-XML-Document>), and amend your file as necessary. As mentioned above, if the errors are not readily apparent, forgo manually editing your LCC XML document, and perform your final edits in the [Land Cover Classification Editor](<v3_Editor>).

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Comments (optional)][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Land Cover Classification Editor][Next]
***

[Page Top]: #xml-validation
[Previous]: <v3_LCC-XML-Document-Comments>
[Next]: <v3_Editor>
 
