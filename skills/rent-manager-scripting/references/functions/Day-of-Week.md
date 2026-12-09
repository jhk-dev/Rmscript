<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Day-of-Week.htm -->
# Day of Week Function (Script)

This function displays the name of the day based on the value provided. Values 1–7 (where 1 is Sunday) are accepted.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.DayOfWeek()] |

## Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DayOfWeek("Value")]

### Value

Displays the name of the day based on the value provided.

[DayOfWeek("2")]

The word Monday displays.

## Script Examples

The following scripts show various ways the function can be used:

[System.DayofWeek("4")]

Displays Wednesday.

[System.DayofWeek("7")]

Displays Saturday.
