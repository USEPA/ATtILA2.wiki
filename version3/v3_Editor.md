# Land Cover Classification Editor
The Land Cover Classification Editor provides a user-friendly interface to create or edit a Land Cover Classification XML file for use in ATtILA.

To start editing, click the Create or Modify Land Cover Classification (.xml) tool in the ATtILA Toolbox.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ModifyLccPro.png?raw=true> "Create or Modify Land Cover Classification utility selection")

The tool will open with the message "No Parameters." Simply click "Run" to open the LCC Editor graphical user interface.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/ModifyLCC2Pro.png?raw=true> "Run Create or Modify Land Cover Classification utility")

***NOTE**: The Land Cover Classification Editor can also be opened directly by launching its executable file, LCCEditor.exe, located in the ToolboxSource \> ATtILA2 \> scripts \> bin folder in the ATtILA toolbox destination folder (see [Installing ATtILA](<v3_Installing-ATtILA>)).*

## Land Cover Classification Editor Interface
The LCC Editor consists of four windows ([VALUES](<v3_Editor-Values-Window>), [COEFFICIENTS](<v3_Editor-Coefficients-Window>), [METADATA](<v3_Editor-Metadata-Window>), and [CLASSES](<v3_Editor-Classes-Window>), with buttons to edit information within the windows. In addition, the Editor contains menu dropdowns with commands to manipulate the LCC XML file and the appearance of the LCC Editor, and an icon toolbar below the menu dropdowns that also controls the Editor's appearance.

  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditor1Pro.png?raw=true> "Create or Modify Land Cover Classification graphical user interface")

## Menu Items
**File**

The File menu contains file utilities necessary for manipulation of the XML files:
 
  - **New** - *Clears the Editor for a new file or for a clean start.*
  - **Open** - *Opens an existing XML file.*
  - **Open Recent** - *Allows for quick navigation to the five most recent XML files viewed.*
  - **Restore AutoSave** - *Restores an auto-saved version of the current work. AutoSave occurs every five seconds; select to restore the last saved version of the file.*
  - **Save** - *Saves the existing work in the LCC editor to a new XML file if none exists, or to the opened file name.*
  - **Save As** - *Saves the existing work in the LCC editor with a new file name.*
  - **Quit** - *Closes the Editor*

**View**

The View menu allows the user to turn on or off the three dockable windows on the left side of the tool: Values, Coefficients, and Metadata.

  - **Show/Hide Values Window Dock** - *Toggles the Values Window on or off.*
  - **Show/Hide Coefficients Window Dock** - *Toggles the Coefficients Window on or off.*
  - **Show/Hide Metadata Window Dock** - *Toggles the Metadata Window on or off.*

The Icon Toolbar provides the same functionality.

The windows may also be viewed as tabs by clicking on the title bar of a window, holding the mouse button and dragging the window onto another window, then releasing the mouse button. To untab, click the title bar of the window and drag to an open location (the other windows will "move" out of the way).

Double-clicking on the title bar of a window will pop it out from the editor.

**Import**

Reserved for future use.

**Help**

The Help menu provides access to the ATtILA help document and provides information about the editor.
 
  - **LCCEditor Help** - *Opens the ATtILA help document.*
  - **About LCCEditor** - *Provides system information about the editor.*

## Icon Toolbar
  ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/LccEditorIconToolbarPro.png?raw=true> "Land Cover Classification editor toolbar")

The Icon Toolbar provides the same functionality as View.

  - ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideValues.png?raw=true> "Values window button") **Show/Hide Values** - *Toggles the [VALUES Window](<v3_Editor-Values-Window>) on or off.*
  - ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideMetadata.png?raw=true> "Metadata window button") **Show/Hide Metadata** - *Toggles the [METADATA Window](<v3_Editor-Metadata-Window>) on or off.*
  - ![Image](</USEPA/ATtILA2/wiki/ATtILA2help/lib/IconShowHideCoefficients.png?raw=true> "Coefficients window button") **Show/Hide Coefficients** - *Toggles the [COEFFICIENTS Window](<v3_Editor-Coefficients-Window>) on or off.*

## Entering and Editing Data
Information is entered into the [VALUES Window](<v3_Editor-Values-Window>), the [METADATA Window](<v3_Editor-Metadata-Window>) and the [CLASSES Window](<v3_Editor-Classes-Window>). In this version of ATtILA, the [COEFFICIENTS Window](<v3_Editor-Coefficients-Window>) is uneditable. Future versions will allow for editing within the [COEFFICIENTS Window](<v3_Editor-Coefficients-Window>).

The general workflow is as follows with additional detail in the specific table sections:

   1. Raster values, their descriptions, and their properties (exclusion and coefficient values) are entered in the Values table.
   1. Classes are created in the Classes tree. Classes may be comprised of a single land cover type, multiple land cover types grouped together, or groups of groups.
   1. Items from the Values table are added to the appropriate categories(s) in the Classes tree.
   1. Metadata containing the name and description of the Land Cover Classification schema are added to the Metadata section.

***
[![arrow_up](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_up.png "Top of the page") Top of the page][Page Top] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_left](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_left.png "Previous page") XML Validation][Previous] &nbsp; &nbsp; | &nbsp; &nbsp; [![arrow_right](/USEPA/ATtILA2/wiki/ATtILA2help/lib/arrow_right.png "Next page") Values Window][Next]
***

[Page Top]: #land-cover-classification-editor
[Previous]: <v3_LCC-XML-Document-XML-Validation>
[Next]: <v3_Editor-Values-Window>
 

