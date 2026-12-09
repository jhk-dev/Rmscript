<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Charge-List.htm -->
# Charge List Function (Script)

This function displays each charge linked to the most recent reservation on the selected account within a specified date range. Each charge can be displayed on a separate line and shown as a string of one or more specified charge data fields.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Reservation | [Class().Reservation(ReservationCount - 1).ChargeList()]  Displays a list of charges found on the most recent reservation's Transaction tab. |

## Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ChargeList("FromDate","ToDate","Format")]

### FromDate

Specify the date on or after which to examine charges posted. If no date is specified, the function uses the beginning of time.

[ChargeList("1/1/2026")]

Displays the charges posted on or after January 1, 2026.

### ToDate

Specify the date on or before which to examine charges posted. If no date is specified, the function uses the end of time.

[ChargeList("","6/1/2026")]

Displays the charges posted on or before June 1, 2026.

### Format

List details of each posted charge using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the dates, descriptions, and amounts of the charges, separated by tabs:

"\t$_Date\t$_Description\t$_Amount\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the charge. |
| $_ChargeType | Displays the shortened charge type name. |
| $_Comment | Displays the Comment entered on the charge. |
| $_Date | Displays the date the charge was posted. |
| $_Description | Displays the text in the transaction’s Description field. |
| $_Reference | Displays the Reference entered on the transaction. |

ChargeList("","","\t$_Amount\t$_ChargeType\n")

Displays a new line with a customized list of the Amount and Charge Type for each charge.

## Script Examples

The following scripts show various ways the function can be used:

[Tenant().Reservation(ReservationCount - 2).ChargeList()]

Displays a list of charges found on the second most recent reservation's Transaction tab.

[Tenant().Reservation(ReservationCount - 1).ChargeList("","","\t$_Date\t$_Amount\t$_ChargeType\t$_Comment\n")]

Displays a new line with a customized list of the Date, Amount, Charge Type, and Comment for each charge on the most recent reservation's Transaction tab.

The output displays as shown below:
