<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Hard-Close-Date.htm -->
# Last Hard Close Date Function (Script)

This function displays the accounting close date for the previous period.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().LastHardCloseDate()]  Displays information found on a property's details page at > Accounting Close. If Use System is selected on the pop-up, the information is found in system preferences. |

## Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastHardCloseDate("Type")]

Type

For a property with the Split Accounting close for AR, AP, Journals/Adjustments accounting close option selected, this parameter allows you to select which accounting close date to display.

Available values for this parameter include:

| Value | Description |
| --- | --- |
| AP | [NextHardCloseDate("AP")]  Displays the accounting close date set for your accounts payable ledger, including checks, bills, and credit card transactions. |
| AR | [NextHardCloseDate("AR")]  Displays the accounting close date set for your accounts receivable ledger, including tenant charges and payments. |
| Journals | [NextHardCloseDate("Journals")]  Displays the accounting close date set for journal entries. |

If the property has separately configured accounting close dates and no Type parameter value is defined, the latest of the three dates displays.

[LastHardCloseDate("AR")]

Displays the accounting close date for the previous period that is associated with accounts receivable transactions.

## Script Examples

The following scripts show various ways the function can be used:

[Property().LastHardCloseDate()]

Displays the accounting close date for the previous period for the selected property.

[Property().LastHardCloseDate("AP")]

Displays the accounting close date set for accounts payable transactions for the previous period for the selected property. The property must have Split Accounting Close for AR, AP, Journals/Adjustments selected.
