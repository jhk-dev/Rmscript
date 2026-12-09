<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Current-User.htm -->
# Current User Class (Script)

This class examines the user currently logged in to Rent Manager. It is preceded by the system class and can be followed by a scripting function associated with the user.

|  |  |
| --- | --- |
| Example | [System.CurrentUser.UserName] |
| Result | Displays the username of the user currently logged in to Rent Manager. |

|  |  |
| --- | --- |
| Example | [System.CurrentUser.UserDefinedField()] |
| Result | Displays the value of the specified user defined field for the user currently logged in to Rent Manager. |

## Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Image User Defined Field | [CurrentUser.ImageUserDefinedField()]  Displays the image in the specified image UDF for the current user. |
| User Defined Field | [System.CurrentUser.UserDefinedField()]  Displays the value of the user defined field (UDF) for the user currently logged in to Rent Manager. The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| User Full Name | [System.CurrentUser.UserFullName]  Displays the first and last name of the user currently logged in to Rent Manager. |
| User Name | [System.CurrentUser.UserName]  Displays the username of the user currently logged in to Rent Manager. |
