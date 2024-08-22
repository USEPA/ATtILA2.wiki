# Values Window
The Values Window consists of three buttons and a table:

   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconAdd.png?raw=true> "Add value button") **Add Value** - *Enter new values into the table*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconRemove.png?raw=true> "Remove value button") **Remove Value** - *Remove values from the table*
   1. ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconExcluded.png?raw=true> "Remove exclusion button") **Deselect Exclusion** - *Remove all exclusions set*
  
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorValuesWindow.png?raw=true> "LCC Editor VALUES window with editing buttons")

## Add Value

Values are entered into the Values Table by pressing the Add Value button. Here, the user may then enter the following:

  * **Value** (required) - The integer value of the land cover class in the Land cover grid.
  * **Description** (required) - A text description of the land cover value.
  * **X** - A checkbox that determines whether the land cover value will be excluded from ATtILA metric calculations. This is frequently checked when the user elects to exclude open water and perennial snow/ice values out of calculations, but may be used on any value.
  * **IMPERVIOUS** - Numerical coefficient that estimates the percent of impervious surfaces that is generally found within the land cover type. This coefficient is frequently used with developed land cover types. ***NOTE**: The coefficient should be entered as a decimal value rather than a percentage.*
  * **NITROGEN** - Numerical coefficient that estimates the amount of nitrogen output (stream loading) in kilograms per hectare per year that is generally found within the land cover type. This coefficient is frequently used with developed and agricultural land cover types.
  * **PHOSPHORUS** - Numerical coefficient that estimates the amount of phosphorus output (stream loading) in kilograms per hectare per year that is generally found within the land cover type. This coefficient is frequently used with developed and agricultural land cover types.

The Add Row button may be clicked to add one or more additional values, if needed. Once the desired number of values have been added, they should be reviewed for accuracy. Edits may be made directly in the fields, or entire values may be deleted by clicking on the value to be deleted, then clicking the Remove Selected Row button. Once satisfied with the entries, click the OK button to add the new values to the Values table.

***NOTE**: Once in the Values table, the Value cannot be modified. However, the Description, e[X]clusion or Coefficients may be modified from the table.*

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorAddValueDialogPro.png?raw=true> "LCC Editor Add Value Dialog")

## Remove Value

To delete a single value from the Values table, click on the value to be deleted in the table, then click the Remove Value button. To remove multiple values, click the Remove Value button *without* selecting a value. The Remove Value dialog will appear. Select multiple values by holding the Shift key while selecting the values with the mouse, and then click OK to delete.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorRemoveValueDialogPro.png?raw=true> "LCC Editor Remove Value Dialog")

## Deselect Exclusion

To remove all exclusions set on the values in the Values table, click the Deselect Exclusions button. To reset exclusions, simply click the X checkbox for each value to be excluded.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") Land Cover Classification Editor][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Coefficients Window][Next]
***

[Page Top]: #values-window
[Previous]: <v3_Editor>
[Next]: <v3_Editor-Coefficients-Window>

