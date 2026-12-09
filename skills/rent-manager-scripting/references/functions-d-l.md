# Rent Manager Script Functions (D–L)

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Date Add Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Date-Add.htm

This function adjusts a date by adding or subtracting a specified interval of time.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.DateAdd()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DateAdd("Period","Count","Date")]

#### Period

This is the interval of time to add or subtract from a date value.

| Parameter Value | Description |
| --- | --- |
| y or yyyy | [DateAdd("y","2")]  Displays the date two years after today's date. |
| q | [DateAdd("q","3")]  Displays the date three quarters after today's date. |
| m | [DateAdd("m","7")]  Displays the date seven months after today's date. |
| d | [DateAdd("d","3")]  Displays the date three days after today's date. |
| w | [DateAdd("w","10")]  Displays the date ten weekdays after today's date. |
| ww | [DateAdd("ww","12")]  Displays the date twelve weeks after today's date. |
| h | [DateAdd("h","72")]  Displays the date seventy-two hours after today's date. |
| n | [DateAdd("n","525600")]  Displays the date 525,600 minutes after today's date. |
| s | [DateAdd("s","500")]  Displays the date 500 seconds after today's date. |

#### Count

This is the numeric value to add or subtract from the date value using the selected period.

[DateAdd("ww","3")]

This displays the date three weeks after today's date.

#### Date

Specify the date to adjust. By default, the function uses today's date if no date is added.

[DateAdd("d","5","6/20/2026")]

Displays the date five days after June 20, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[System.DateAdd("m","7")]

Displays the date seven months after today’s date.

[System.DateAdd("d","-30")]

Displays the date thirty days before today’s date.

[System.DateAdd("m","1",Lease.MoveInDate)]

Displays the date one month after the tenant's Move In Date.

[System.DateAdd("d","5","01/09/2026")]

Displays the date five days after January 9, 2026.

[$Date=DateAdd("d","3",System.Date);  
If(Format($Date, "ddd")=="Sun",$Date=DateAdd("d","1",$Date),  
If(Format($Date, "ddd")=="Sat", $Date=DateAdd("d","2",$Date),""));  
$Date]

Displays the date three work days from today's date. For example, running this script on a Friday displays the date for the following Wednesday. For more information on If statements, refer to If Function (Script).

---

## Date Compare Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Date-Compare.htm

This function compares two dates. It returns 0 if the dates are equal, -1 if Date1 is less than Date2, and 1 if Date1 is greater than Date2.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.DateCompare()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DateCompare("Date1","Date2")]

#### Date1

This is the first date in the comparison.

[DateCompare("3/19/2026","3/19/2026")]

Displays the value 0.

#### Date2

This is the second date in the comparison.

[DateCompare("3/19/2026","3/27/2026")]

Displays the value -1.

### Script Examples

The following scripts show various ways the function can be used:

[System.DateCompare("1/13/2026","1/13/2026")]

Displays a value of 0.

[System.DateCompare("1/30/2026","1/20/2026")]

Displays a value of 1.

[System.DateCompare("1/20/2026","1/30/2026")]

Displays a value of -1.

---

## Date Difference Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Date-Difference.htm

This function calculates the difference between two dates as measured in the specified period and displays the number of periods that Date2 is greater than or less than Date1.

The return value is rounded down to the nearest whole number, so fractional differences are not represented.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.DateDifference()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DateDifference("Period","Date1","Date2")]

#### Period

Specify the interval the function uses when calculating the difference between the following two dates.

| Parameter Value | Description |
| --- | --- |
| y or yyyy | [DateDifference("y","1/1/2016","10/3/2026")]  Displays the number of years between January 1, 2016 and October 3, 2026. |
| q | [DateDifference("q","3/1/2020","1/3/2026")]  Displays the number of quarters between March 1, 2020 and January 3, 2026. |
| m | [DateDifference("m","1/1/2026","8/31/2026")]  Displays the number of months between January 1 and August 31 in the year 2026. |
| d | [DateDifference("d","1/1/2026","1/3/2026")]  Displays the number of days between January 1 and January 3 in the year 2026. |
| w | [DateDifference("w","1/1/2026","2/23/2026")]  Displays the number of weekdays between January 1 and February 23 in the year 2026. |
| ww | [DateDifference("ww","4/1/2026","7/8/2026")]  Displays the number of weeks between April 1 and July 8 in the year 2026. |
| h | [DateDifference("h","11/1/2026","11/3/2026")]  Displays the number of hours between November 1 and November 3 in the year 2026. |
| n | [DateDifference("n","1/1/2026","1/2/2026")]  Displays the number of minutes between January 1 and January 2 in the year 2026. |
| s | [DateDifference("s","12/11/2026","12/13/2026")]  Displays the number of seconds between December 11 and December 13 in the year 2026. |

#### Date1

Specify the starting date (or script function that produces a date).

[DateDifference("d","4/1/2026","4/30/2026")]

Displays the number of days between April 1 and April 30 in the year 2026.

#### Date2

Specify the date (or script function that produces a date) that is compared to Date1.

If Date2 is greater than (comes after) Date1, the difference is a positive number. If Date2 is less than (comes before) Date1, the difference is a negative number.

[DateDifference("d","3/1/2026","3/30/2026")]

Displays the number of days between March 1 and March 30 in the year 2026.

### Script Examples

The following scripts show various ways the function can be used:

[System.DateDifference("d","1/1/2026","1/3/2026")]

Displays a value of 2.

[System.DateDifference("m","1/5/2026","2/1/2026")]

Displays a value of 0 since the difference is less than one month, and the fraction is rounded down.

[System.DateDifference("d",System.Date,Tenant.Lease.LeaseEndDate)]

Displays the number of days between today's date and the lease-end date of the current tenant's default lease.

[System.DateDifference("d",Tenant.Lease.LeaseStartDate,Tenant.Lease.LeaseEndDate)]

Displays the number of days between the lease-start date and lease-end date of the current tenant's default lease.

---

## Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Date.htm

This function displays date information for the system or selected violation in the specified format.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| System | [System.Date()] |
| Stage | [Violation().Stage().Date]  Displays information found in the Violation Details tile of a violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Date("Format")]

Warning

The parameter listed below applies to this function only when used with the System class. If using this function with the Stage class, there are no available parameters.

#### Format

Enter combinations of these options to specify the format of the Date. You may also include the following literal (static) characters:

- forward slash /
- hyphen –
- comma ,
- period .

By default, the system date formats as m/d/yyyy.

| Parameter Value | Description |
| --- | --- |
| d | Day, numeric, no leading zero |
| dd | Day, numeric, with leading zero |
| ddd | Day of the week, three-character abbreviation |
| dddd | Day of the week, full name |
| m | Month, numeric, no leading zero |
| mm | Month, numeric, with leading zero |
| mmm | Month, three-character abbreviation |
| mmmm | Month, full name |
| yy | Year, two-digit number |
| yyyy | Year, four-digit number |

[Date("mmmm d, yyyy")]

This displays the date as December 7, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Violation().Stage().Date]

Displays the Violation Date of the selected violation.

[System.Date()]

Displays the date in system default m/d/yyyy format: 12/7/2026.

[System.Date("mm-dd-yy")]

Displays the date as 12-07-26.

[System.Date("mmmm d, yyyy")]

Displays the date as December 7, 2026.

[System.Date("mmm. d, yyyy")]

Displays the date as Dec. 7, 2026.

[System.Date("ddd., m/d/yyyy")]

Displays the date as Mon., 12/7/2026.

[System.Date("dddd, mmmm d, yyyy")]

Displays the date as Monday, December 7, 2026.

[$Day=System.Date("d");  
$Suf=System.NumberSuffix($Day);  
$MY=System.Date("mmmm, yyyy");  
System.Echo("the "&$Day&$Suf&" of "&$MY]

Displays the date in legal language format. For example, the 12th of July, 2024.

---

## Day of Week Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Day-of-Week.htm

This function displays the name of the day based on the value provided. Values 1–7 (where 1 is Sunday) are accepted.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.DayOfWeek()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DayOfWeek("Value")]

#### Value

Displays the name of the day based on the value provided.

[DayOfWeek("2")]

The word Monday displays.

### Script Examples

The following scripts show various ways the function can be used:

[System.DayofWeek("4")]

Displays Wednesday.

[System.DayofWeek("7")]

Displays Saturday.

---

## Day Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Day.htm

This function displays the numeric day from a specified date.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Day()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Day("Value")]

#### Value

Specify the date for which to return the numeric day.

[Day("1/25/2026")]

Displays the value 25.

### Script Examples

The following scripts show various ways the function can be used:

[System.Day("6/6/2026")]

Displays the value 6.

[System.Day(System.Date)]

Displays the numeric day of today's date.

---

## Days Vacant Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Days-Vacant.htm

This function displays the number of days the unit has been vacant as of a given date or for a given date range. Vacancy is calculated by move in and move out dates, as well as if unit statuses have been defined for the unit.

A unit status type is an exception to the standard status of Occupied or Vacant that is assigned to a unit for a specified date range. Definitions for unit status types include an underlying value of Yes or No for Show As Vacant that may be referenced for the days vacant calculation.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().DaysVacant()]  Displays the calculated total number of days the unit was vacant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DaysVacant("AsOfDate","VacancyStatus","FromDate")]

#### AsOfDate

Specify the date for which to retrieve the days vacant.

If no date is specified, today's date is used by default.

[DaysVacant("3/19/2026")]

Displays the calculated days vacant as of March 19, 2026.

#### VacancyStatus

Enter True or False to determine if an assigned unit status that does not have Show As Vacant checked is used in the calculation of days vacant.

If True, the system calculates the number of days the unit was vacant between the AsOfDate parameter and the tenant's last move out date or specified FromDate parameter. The number of days in that date range the unit was assigned a unit status without the Show As Vacant option are subtracted.

If False, Rent Manager calculates the number of days the unit was vacant between the AsOfDate and the tenant's last move out date or specified FromDate parameter.

[DaysVacant("","True")]

For a unit assigned a unit status type with Show As Vacant unchecked, this would subtract from the calculated days vacant the number of days the unit was assigned that status during this function's specified date range.

#### FromDate

Enter a date as the starting date for the days vacant calculation.

[DaysVacant("","","12/31/2026")]

Displays the calculated days vacant starting from December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().DaysVacant()]

Displays the number of days the unit of the first lease listed for the current tenant was vacant between today's date and the tenant's last move out date.

[Tenant().Lease().Unit().DaysVacant("12/31/2026")]

Displays the number of days the unit of the first lease listed for the current tenant was vacant between December 31, 2026 and the tenant's last move out date.

[Tenant().Lease().Unit().DaysVacant("","True")]

Displays the number of days the unit of the first lease listed for the current tenant was vacant between today's date and the tenant's last move out date. The displayed result includes the subtraction of the number of days the unit was assigned a unit status with a unit status type having Show As Vacant unchecked during that date range.

[Tenant().Lease().Unit().DaysVacant("12/31/2026","","1/1/2026")]

Displays the number of days the unit of the first lease listed for the current tenant was vacant between January 1, 2026 and December 31, 2026.

---

## Description Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Description.htm

This function displays the Description on the Description tile of the selected service issue. This describes the work that needs to be completed in order for this service issue to be considered resolved.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().Description]  Displays information found on the job's details page. |
| Pet | [Tenant().Pet().Description]  Displays information found in the Pets tile on the tenant's or prospect's details page. |
| Service Manager | [ServiceManager().Description()]  Displays information found on the Description tile of the issue. |
| Unit Type | [Unit().UnitType.Description]  Displays information found on the General tile of the unit's unit type. |
| Violation | [Violation().Description]  Displays information found on the Violation Details tile of the violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Description("ServiceIssueID")]

Warning

The ServiceIssueID parameter listed below applies only to the function when it is used with the ServiceManager class. If using this function with the other classes, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Description("53")]

Displays the information in the Description field in service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Job().Description]

Displays the Description the on the General tile of the job's details page.

[ServiceManager().Description("102")]

Displays the Description in service issue number 102.

[Tenant().ServiceManager(1).Description()]

Displays the Description in the second service issue associated with the tenant.

[Tenant().Pets().Description]

Displays the Description in the Pets tile on the tenant's details page.

[Violation().Description]

Displays the Description found on the Violation Details tile of the violation.

---

## Details Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Details.htm

This function returns selected information (such as credit score and credit bureau name) generated when a screening was performed on a tenant or prospect.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Screening | [Class().Contact().Screening.Details()]  Displays information from the Screening details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Details("Format")]

#### Format

List details of each screening using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the screening details including the agency, score, date, credit range, and credit factors, separated by tabs:

"\t$_Agency\t$_Score\t$_Date\t$_Min\t$_Max\t$_Factors\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Agency | Displays the name of the credit bureau reporting the score. |
| $_Date | Displays the date on which the screening requested the credit score. |
| $_Factor# | Displays the specified factor that adversely affected the credit score. Each agency can have 0–5 factors.  To display a specific factor, insert numbers 1 through 5 in place of # (e.g., $_Factor3). |
| $_Factors | Displays the list of factors with each factor separated by a semicolon. |
| $_Max | Displays the highest possible credit score in the range. |
| $_Min | Displays the lowest possible credit score in the range. |
| $_Name | Displays the name of the person being screened. |
| $_NumberedFactors | Displays a numbered list of factors that adversely affected the credit score. |
| $_Score | Displays the person's credit score. |

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().Contact().Screening.Details()]

Displays the Agency, Score, Date, Min, Max, and Factors for the primary contact on the prospect's account.

The output displays as shown below:

[Prospect().Contact(1).Screening.Details()]

Displays the screening information from the default format for the first additional contact on the prospect's account.

[Prospect(122).Contact().Screening.Details()]

Displays the screening information from the default format for the primary contact of the prospect with the system-generated account ID number 122.

[Prospect().Contact().Screening.Details(“$_Name\t$_Score\t$_Agency\t$_Date\n”)]

Displays the Name, Score, Agency, and Date for the primary contact on the prospect's account.

The output displays as shown below:

---

## Due Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Due-Date.htm

This function displays the Due Date of the selected service issue when used with the ServiceManager class. Alternatively, when used with the Stage class, it displays the date by which a violation stage must be resolved to prevent further escalation.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().DueDate()]  Displays information found in the selected service issue. |
| Stage | [Violation().Stage().DueDate]  Displays information found on the Stage Information tile of the violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[DueDate("ServiceIssueID")]

Warning

The ServiceIssueID parameter listed below applies only to the function when it is used with the ServiceManager class. If using this function with the Violation class, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[DueDate("23")]

Displays the Due Date of service issue number 23.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().DueDate()]

Displays the Due Date defined for the first service issue associated with the selected tenant.

[ServiceManager().DueDate("53")]

Displays the Due Date defined on service issue 53.

[Tenant().Violation().Stage().DueDate]

Displays the Due Date defined for the current violation stage of the tenant's most recent violation.

[Violation().Stage("0").DueDate]

Displays the Due Date defined for the first violation stage listed for the violation.

---

## Echo Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Echo.htm

Echo can be used to display the value stored in a variable. This can be valuable in troubleshooting the calculation of variable values at different points in an advanced script. For example, you may have a While loop that repeatedly redefines the value of a variable. Echo could be used to force the output of this redefined variable at different points in the script to ensure all calculations related to that variable are working properly.

In a multistatement script, Rent Manager displays the result only of the last statement as output. Script statements are separated by semicolons. For more information about multistatement scripts, refer to Scripting.

This function forces Rent Manager to immediately display the value identified in this function's parameter. Echo is mainly used to force the display of output within a multistatement script that would not otherwise print anything to the screen. This is typical with advanced scripts that use the If and While functions.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Echo()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Echo("Value")]

#### Value

This is the value to display. It can be static characters, the result of a script function, or a variable that stores a value.

[Echo("Rent past due.")]

Displays the phrase Rent past due.

### Script Examples

The following scripts show various ways the function can be used:

[System.Echo("SIGN YOUR NAME HERE")]

Displays the phrase SIGN YOUR NAME HERE.

[$i = 0 ; ""]  
[While($i<Tenant.ContactCount,  
 Echo(Contact($i).Email) ;   
 Echo(System.LineFeed) ;   
 $i=$i+1) ; ]

Displays the email address of every contact associated with the currently selected tenant and then follows that email address with a line break so that each email is printed on a separate line. Without the Echo functions in this While loop, Rent Manager would have determined the email address of each contact without actually displaying them to the screen.

[$var=System.If(Balance>0,"You have an outstanding balance.","You have no open charges.");""] [System.Echo($var)]

If the tenant has a balance due on their account, $var stores the value You have an outstanding balance. and the echo displays it.

If the tenant has no balance due on their account, $var stores the value You have no open charges. and the echo displays it.

---

## Encrypted Text User Defined Field Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Encrypted-Text-User-Defined-Field.htm

This function displays the information entered for the specified user defined field with a field type of Encrypted Text selected. Encrypted UDFs are used to store sensitive data that can be viewed only by users with the appropriate privileges.

To view the information generated by an encrypted user defined field, the user running the a letter containing encrypted text must have the applicable encrypted user defined field privileges.

For example, if a user wants to have the value of an encrypted tenant-level user defined field display in the letter, in the User Defined Fields privilege group, the Access Tenant encrypted UDFs privilege must be Enabled. Otherwise, the script returns a blank value.

However, if a user with the tenant-level encrypted user defined field privilege generates the letter, and a PDF copy of the letter is attached to the tenant's history/notes, anyone with the privileges to view tenant history/notes can view this information.

For more information, refer to User Defined Fields Privilege Group.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().UserDefinedField()]  Displays the information in the specified user defined field for the asset. |
| Contact | [Class().Contact().UserDefinedField()]  Displays the information in the specified user defined field for the contact. |
| Current User | [CurrentUser.UserDefinedField()]  Displays the information in the specified user defined field for the current user. |
| Home | [Class().Home().UserDefinedField()]  Displays the information in the specified user defined field for the home-type asset. |
| Job | [Job().UserDefinedField()]  Displays the information in the specified user defined field for the current job. |
| Lease | [Tenant().Lease().UserDefinedField()]  Displays the information in the specified user defined field for the tenant's lease. |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).UserDefinedField()]  Displays the information in the specified user defined field for the tenant's loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |
| Owner | [Owner().UserDefinedField()]  Displays the information in the specified user defined field for the owner. |
| Owner Prospect | [OwnerProspect().UserDefinedField()]  Displays the information in the specified user defined field for the owner prospect. |
| Primary Owner | [Property().PrimaryOwner.UserDefinedField()]  Displays the information in the specified user defined field for the property's primary owner. |
| Property | [Property().UserDefinedField()]  Displays the information in the specified user defined field for the property. |
| Prospect | [Prospect().UserDefinedField()]  Displays the information in the specified user defined field for the prospect. |
| Service Manager | [ServiceManager().UserDefinedField()]  Displays the information in the specified user defined field for the issue. |
| System | [System.UserDefinedField()]  Displays the information in the specified system-level user defined field. |
| Tenant | [Tenant().UserDefinedField()]  Displays the information in the specified user defined field for the tenant. |
| Unit | [Unit().UserDefinedField()]  Displays the information in the specified user defined field for the unit. |
| Vendor | [Vendor().UserDefinedField()]  Displays the information in the specified user defined field for the vendor. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UserDefinedField("Name")]

#### Name

Specify the name of the encrypted text–type UDF to display.

[UserDefinedField("Driver's License Number")]

Displays the information defined in the "Driver's License Number" UDF only if the user has the associated permissions.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().UserDefinedField("Car Model")]

Displays the information in the encrypted prospect-type UDF "Car Model" for the prospect only if the user has the associated permissions.

[Tenant().UserDefinedField("License Plate")]

Displays the information in the encrypted tenant-type UDF "License Plate" for the tenant only if the user has the associated permissions.

---

## Equal Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Equal.htm

This function compares the values of two text strings to determine whether or not they match. The function displays 1 if the values match and 0 if they do not. The case of alphabetic characters must be the same to return a match.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Equal()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Equal("Value1","Value2")]

#### Value1

This is the first string for the comparison.

[Equal("Margot Lawson","Margot Lawson")]

Displays the value 1, as both strings match exactly.

#### Value2

This is the second string for the comparison.

[Equal("Margot Lawson","Margaret Lawson")]

Displays the value 0, as the strings do not match exactly.

### Script Examples

The following scripts show various ways the function can be used:

[System.Equal("A","A")]

Displays the value 1.

[System.Equal("A","a")]

Displays the value 0 because one character is uppercase and the other is lowercase.

[System.Equal("a","z")]

Displays the value 0.

[System.Equal("3","3")]

Displays the value 1.

[System.Equal("1","3")]

Displays the value 0.

---

## Eviction Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Eviction-Count.htm

The EvictionCount function displays the total number of eviction processes associated with a tenant. Closed evictions that are reopened count as a single eviction process.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().EvictionCount()]  Displays the number of open and closed eviction processes associated with a tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Tenant().EvictionCount("Type")]

#### Type

Specify if you want to count eviction processes with an outcome Type of Evicted or Not Evicted. If no parameter is specified, all eviction processes are counted.

[Tenant().EvictionCount("Evicted")]

Displays the number of eviction processes that resulted in the tenant being evicted.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().EvictionCount()]

Displays the total number of eviction processes of all outcomes associated with a tenant.

[Tenant().EvictionCount("Not Evicted")]

Displays the total number of eviction processes that did not result in the tenant being evicted.

---

## Eviction List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Eviction-List.htm

The EvictionList function displays information about a tenant's eviction processes, including the process's start date, reason for eviction, close date, outcome, and whether or not the tenant was evicted. Closed evictions that are reopened count as a single eviction process.

The default output of the function displays below, and the Format parameter can be used to customize this output.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().EvictionList()]  Displays a tab-separated list of a tenant's eviction process(es) and associated information. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Tenant().EvictionList("Format")]

#### Format

List details of each tenant eviction process using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the process's start date, reason for eviction, close date, outcome, and eviction status variables separated by tabs:

"\t$_StartDate\t$_EvictionReason\t$_CloseDate\t$_Outcome\t$_Evicted"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_CloseDate | Displays the date that the tenant's eviction case was resolved in MM/DD/YYYY format. |
| $_Evicted | Displays the eviction result (Evicted or Not Evicted) determined by a tenant's eviction outcome in the Type field. For more information, refer to Eviction Outcomes (Page). |
| $_EvictionReason | Displays the reason that the tenant's eviction process began. |
| $_Outcome | Displays the landlord or court decision and resulting action against the tenant, based on the selected eviction outcome. |
| $_StartDate | Displays the date that the eviction process began for this tenant in MM/DD/YYYY format. |

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().EvictionList("\t$_CloseDate\t$_Outcome\t$_Evicted\n")]

Displays a new line customized list of the date the eviction case was resolved, the landlord or court decision, and the eviction status (separated by tabs) for all eviction processes associated with the tenant.

[Tenant().EvictionList("\t$_StartDate\t$_Outcome\t$_EvictionReason\n")]

Displays a new line with a customized list of the date that the eviction process began, the landlord or court decision, and the reason the eviction process began (separated by tabs) for all eviction processes associated with the tenant.

---

## Fill Budget Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Fill-Budget.htm

This function internally generates a collection of property-specific general ledger (GL) data related to the selected property's budget.

More Information

This function is used in conjunction with the BudgetValue function. The FillBudget function must be run first in your scripting to generate the collection of budgeted financial data as defined by your parameters (e.g., month and year start and end dates). Then the BudgetValue script is used to retrieve selected values from that data.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().FillBudget()]  Examines information found on the job's Budget tile. |
| Property | [Property().FillBudget()]  Examines information found on the property's budget information. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FillBudget("FromMonth","FromYear","ToMonth","ToYear","CollapseParents")]

#### FromMonth

Enter the numerical value (e.g., 1–12) for the beginning month for which the GL budget data is retrieved.

[FillBudget("1","2026","12","2026")]

Collects budgeted financial data from GL account transactions posted beginning in January of the specified year.

#### FromYear

Enter the two-digit or four-digit value for the beginning year for which the GL budget data is retrieved.

[FillBudget("1","2026","12","2026")]

Collects budgeted financial data from GL account transactions posted beginning in year 2026.

#### ToMonth

Enter the numerical value (e.g., 1–12) for the ending month for which the GL budget data is retrieved.

[FillBudget("1","2026","12","2026")]

Collects budgeted financial data from GL account transactions posted ending in December of the specified year.

#### ToYear

Enter the two-digit or four-digit value for the ending year for which the GL budget data is retrieved.

[FillBudget("1","2026","12","2026")]

Collects budgeted financial data from GL account transactions posted ending in year 2026.

#### CollapseParents

Specify if the parent GL accounts should be collapsed, which rolls the values of the subaccounts into the parent accounts and hides the subaccounts and their values. If no parameter is specified, the function defaults to False.

True rolls subaccount values into the parent account and hides the subaccounts. False does not roll the subaccount values into the parent account.

[FillBudget("1","2026","12","2026","True")]

This includes the subaccount values with the parent account and hides the subaccounts for budgeted data collected during the specified dates.

### Script Examples

The following scripts show various ways the function can be used. These examples do not generate output, but collect data for the BudgetValue function.

[Property().FillBudget("1","2026","6","2026","")]

Generates budgeted financial data from January of 2026 through June of 2026 for the selected property. GL subaccount values are not rolled up into parent accounts.

[Property().FillBudget("1","2026","6","2026","True")]

Generates budgeted financial data from January of 2026 through June of 2026 for the selected property. GL subaccount values are included with parent accounts.

---

## Fill Chart Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Fill-Chart.htm

This function internally generates a collection of unit-specific General Ledger (GL) data related to the selected property or unit.

More Information

This function is used in conjunction with the ChartValue function. This function must be run first in your scripting to generate the collection of financial data as defined by your parameters (e.g., date range and accounting basis), but does not display this data in the output. Then the ChartValue script is used to retrieve selected values from that data and determines what output to display.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().FillChart()]  Displays information from the Job General Ledger report. |
| Property | [Property().FillChart()]  Displays information from the General Ledger report for the property. |
| Unit | [Unit().FillChart()]  Displays information from the Unit General Ledger report for the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FillChart("FromDate", "ToDate", "Basis", "RollRE", "CollapseParents", "ExcludePeriodAdjustments")]

#### FromDate

Specify the beginning date in a range for which the GL data is retrieved. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preferences.

[FillChart("1/1/2026")]

Collects financial data from GL account transactions posted on or after January 1, 2026.

#### ToDate

Specify the ending date in a range for which the GL data is retrieved. If no date is specified, the function uses today's date.

[FillChart("","7/31/2026")]

Collects financial data from GL account transactions posted on or before July 31, 2026.

#### Basis

Specify which accounting basis to use to populate chart data. Basis options are Cash or Accrual. If no basis parameter is specified, the function defaults to Accrual.

[FillChart("","","Cash")]

Collects financial data from GL account transactions on a cash basis.

#### RollRE

Specify how the Roll ‘Net Income’ from prior fiscal years to ‘Retained Earnings’ on the balance sheet option in the General Ledger Settings section of system preferences is to be enforced. If no RollRE parameter is specified, the function defaults to the current setting in system preferences.

True enables the rollover regardless of the system preference setting and False disables the rollover regardless of the system preference setting.

[FillChart("","","","True")]

Enables the rollover of net income into retained earnings regardless of how the System Preference was set.

#### CollapseParents

Specify if the parent GL accounts should be collapsed, which rolls the values of the subaccounts into the parent accounts and hides the subaccounts and their values. If no parameter is specified, the function defaults to False.

True rolls subaccount values into the parent account and hides the subaccounts. False does not roll the subaccount values into the parent account.

[FillChart("","","","","True")]

This includes the subaccount values with the parent account and hides the subaccounts for General Ledger data collected.

#### ExcludePeriodAdjustments

Specify if the journal entries for which Period Adjustment has been checked is excluded from the financial data. If no parameter is specified, the function defaults to False.

True excludes from the financial data any journal entries for which Period Adjustment has been checked. False includes in the financial data any journal entries for which Period Adjustment has been checked.

[FillChart("","","","","","True")]

Excludes from the collected financial data any journal entries for which Period Adjustment has been checked.

### Script Examples

The following scripts show various ways the function can be used. These examples do not generate output, but collect data for the ChartValue function.

[Tenant().Lease().Unit().FillChart()]

Generates a collection of data with accrual transactions from the GL start date to the current date for the unit of the tenant's first-listed lease. GL subaccount values are not rolled up into parent accounts, and adjusted journal entries are included.

[Unit().FillChart("01/01/2026","12/31/2026","Cash")]

Generates a collection of data with cash basis transactions from January 1, 2026 through December 31, 2026 for the selected unit. GL subaccount values are not rolled up into parent accounts, and adjusted journal entries are included.

[Property().FillChart("01/01/2026","12/31/2026","Cash","","","True")]

Generates a collection of data with cash basis transactions from January 1, 2026 through December 31, 2026 for the selected property. GL subaccount values are not rolled up into parent accounts, and adjusted journal entries are excluded.

---

## Final Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Final-Date.htm

This function displays the final period adjustment date of a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

More Information

This function is used primarily for amortization-type CAM expense adjustments, which have multiple periods with ascending dates. For one time–type adjustments, this script functions the same as the AdjustmentDate function. For more information, refer to Adjustment Date Function (Script).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().FinalDate()]  Displays the final period date of the adjustment found on an amortized CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FinalDate("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine final period CAM adjustment dates. If no date is specified, the function defaults to the beginning of time.

[FinalDate("12/31/2026")]

Displays the last period date of an amortized expense adjustment, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine final period CAM adjustment dates. If no date is specified, the function defaults to the end of time.

[FinalDate("","12/31/2026")]

Displays the last period date of an amortization expense adjustment, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine final period CAM adjustment dates.

[FinalDate("","","5101")]

Displays the final period date of the amortization expense adjustment that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[FinalDate("","","","One-time")]

Displays the date of the one-time expense adjustment.

[FinalDate("","","","Amortization")]

Displays the final period date of the amortization expense adjustment.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[FinalDate("","","","","14")]

If it is a one-time adjustment, displays the date of expense adjustment number 14.

If it is an amortization adjustment, displays the final period date of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().FinalDate("01/01/2026", "12/31/2026", "", "Amortization")]

Displays the final period date of the amortization CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().FinalDate("06/30/2026")]

Displays the final period date of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).FinalDate()]

Displays the final period date of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).FinalDate("","","","Amortization")]

Displays the final period date of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().FinalDate("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the final period date of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).FinalDate("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the date of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## First Day of Month Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/First-Day-of-Month.htm

This function displays the first date in the month of the specified date. If no date parameter is specified, it returns the date of the first day in the current month.

This function can be utilized by the following classes:

| Class | Syntax |
| --- | --- |
| System | [System.FirstDayOfMonth()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FirstDayOfMonth("Date")]

#### Date

Specify the date to return the first date in that month.

[FirstDayOfMonth("9/18/2026")]

Displays the value 9/1/2026, as it is the first day in the month of the specified date.

### Script Examples

The following scripts show various ways the function can be used:

[System.FirstDayOfMonth()]

Displays the date of the first day of the current month and year.

[System.FirstDayOfMonth("2/10/2026")]

Displays the value 2/1/2026, as it is the first day in the month and year of the specified date.

[System.FirstDayOfMonth(Lease.MoveInDate)]

Displays the date of the first day in the month and year of the tenant's Move In date.

[System.FirstDayOfMonth(System.DateAdd("m",1))]

Displays the date as the first day of the month after the current month.

---

## First Day of Year Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/First-Day-of-Year.htm

This function displays the first date in the year of the specified date. If no date parameter is specified, it returns the date of the first day in the current year.

This function can be utilized by the following classes:

| Class | Syntax |
| --- | --- |
| System | [System.FirstDayOfYear()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FirstDayOfYear("Date")]

#### Date

Specify the date to return the first date in that year.

[FirstDayOfYear("9/18/2026")]

Displays the value 1/1/2026, as it is the first day in the year of the specified date.

### Script Examples

The following scripts show various ways the function can be used:

[System.FirstDayOfYear()]

Displays the first date of the current year.

[System.FirstDayOfYear("2/10/2026")]

Displays the value 1/1/2026, as it is the first day in the year of the specified date.

[System.FirstDayOfYear(Lease.MoveInDate)]

Displays the first date in the year of the tenant's Move In date.

---

## Format Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Format.htm

This function adjusts the formatting of a date, time, or numeric value and displays it in a way that better fits its content. You can make changes such as converting the day or month in a date to be spelled out rather than numerical or including symbols to represent a number as a currency or percent.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Format()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Format("Value","Format")]

#### Value

Enter the data that should be formatted by this function.
This can be a literal value, a script variable with a stored value, or another function.

[Format("Ohio",">")]

The value is Ohio, and the format > tells the output to display in all caps: OHIO.

#### Format

Enter one of these options to adjust the format of the parameter value accordingly:

| Parameter Value | Result |
| --- | --- |
| General Date | Display the date and time as defined by the system, which includes a numeric date and time stamp (e.g., 6/23/2026 12:00:00 AM). |
| Long Date | Display the date according to system's long format, which includes the full day of the week, full month, and numeric day and year (e.g., Wednesday, June 23, 2026). |
| Medium Date | Display the date according to system's medium format, which includes an abbreviated month and numeric day and year (e.g., 23-Jun-26). |
| Short Date | Display the date according to system's short format, which includes a numeric date (e.g., 6/23/2026). |
| Long Time | Display the time according to system's long format, which includes numeric hours, minutes, and seconds (e.g., 12:00:00 AM). |
| Medium Time | Display the time according to system's medium format, which includes numeric hours and minutes with leading zeros (e.g., 01:00 AM). |
| Short Time | Display the time according to system's short format, which includes numeric hours and minutes without leading zeros (e.g., 1:00 AM). |
| General Number | Display the number with no thousands separator (e.g., 2000.00). |
| Currency | Display the number with currency sign and thousands separator (comma) and two digits to the right of the decimal (e.g., $2000.00). |
| Fixed | Display the number with at least one digit to the left of the decimal and two to the right. This format has no comma separators, and it rounds decimals with more than two digits (e.g., 0.20). |
| Standard | Display the number with thousands separator (comma) and at least one digit to the left of the decimal and two to the right (e.g., 2,000.00). |
| Percent | Display the number multiplied by 100 with a % sign appended two digits to the right of the decimal (e.g., 20.00%). |
| > | Display the value in all caps (e.g., OHIO). |
| < | Display the value in all lowercase (e.g., ohio). |

Optionally, these parameter values can be combined or used with the following literal (static) characters:

- forward slash /
- hyphen –
- comma ,
- period .

| Parameter Value | Description |
| --- | --- |
| d | Day, numeric, no leading zero (e.g., 9) |
| dd | Day, numeric, with leading zero (e.g., 09) |
| ddd | Day of the week, three-character abbreviation (e.g., Wed) |
| dddd | Day of the week, full name (e.g., Wednesday) |
| m | Month, numeric, no leading zero (e.g., 3) |
| mm | Month, numeric, with leading zero (e.g., 03) |
| mmm | Month, three-character abbreviation (e.g., Feb) |
| mmmm | Month, full name (e.g., February) |
| yy | Year, two-digit number (e.g., 26) |
| yyyy | Year, four-digit number (e.g., 2026) |

[Format("Ohio","<")]

The value is Ohio, and the format < tells the output to display in lowercase: ohio.

### Script Examples

The following scripts show various ways the function can be used:

[System.Format("12/7/2026","General Date")]

Displays the specified date along with the current time stamp (which may r may not include seconds): 12/7/2026 12:00:00 AM.

[System.Format("12/7/2026","Long Date")]

Displays Monday, December 7, 2026.

[System.Format("12/7/2026","Short Date")]

Displays 12/7/2026.

[System.Format(Date,"Long Time")]

Displays the current time stamp (including seconds): 11:03:45 PM.

[System.Format("4500","Currency")]

Displays $4,500.00.

[System.Format(".45","Percent")]

Displays 45.00%.

---

## Full Name Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Full-Name.htm

This function displays the full name (First Name and Last Name or Company Name if Company is checked) of the selected tenant.

Related Preferences

If the Format Names by Last Name, First Name option in General Report Options (System Preferences) is checked, the full name displays as Last Name, First Name).

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().FullName()]  Displays information from the View Contacts page. |
| Contact by Type | [Class().ContactByType().FullName()]  Displays information from the View Contacts page for the specified contact type. |
| Screening | [Class().Contact().Screening.FullName]  Displays information from the View Contacts page of the screening's correlating contact. |
| Tenant | [Tenant().FullName]  Displays information from the tenant's View Contacts page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[FullName("IncludeMiddleName")]

Warning

The IncludeMiddleName parameter listed below only applies when this function is used with the Contact and ContactByType classes. If using this function with the Screening or Tenant classes, there are no available parameters.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().FullName]

Displays the first and last name of the selected tenant.

[Tenant().Contact().FullName("True")]

Displays the first, middle, and last name of the primary contact of the selected tenant.

[Tenant().ContactByType("Caretaker").FullName()]

Displays the first and last name of the first contact of the Caretaker type for the selected tenant.

---

## GL Account Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/GL-Account.htm

This function displays the general ledger (GL) account number and name of a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().GLAccount()]  Displays the GL account of the adjustment found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[GLAccount("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine the CAM adjustment GL account. If no date is specified, the function defaults to the beginning of time.

[GLAccount("12/31/2026")]

Displays the GL account of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine the CAM adjustment GL account. If no date is specified, the function defaults to the end of time.

[GLAccount("","12/31/2026")]

Displays the GL account of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the GL account for which to examine CAM adjustments.

[GLAccount("","","5101")]

Displays the GL account name and number of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[GLAccount("","","","One-time")]

Displays the GL account of the one-time expense adjustment with the earliest date.

[GLAccount("","","","Amortization")]

Displays the GL account of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[GLAccount("","","","","14")]

If it is a one-time adjustment, displays the GL account of expense adjustment number 14.

If it is an amortization adjustment, displays the GL account of the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().GLAccount("01/01/2026", "12/31/2026", "", "One-time")]

Displays the GL account of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().GLAccount("06/30/2026")]

Displays the GL account of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).GLAccount()]

Displays the GL account of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).GLAccount("","","","Amortization")]

Displays the GL account of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().GLAccount("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the GL account of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).GLAccount("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the GL account of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Has Pets Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Has-Pets.htm

This function displays whether the service issue associated with the selected property, tenant, prospect, or unit has the Pets option checked. The function displays True if the option is checked and False if it is not checked.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().HasPets()]  Displays information found in the Issue Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HasPets("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[HasPets("23")]

Displays True or False depending on whether the Pets option is checked on service issue number 23.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().HasPets()]

Displays True if the first service issue associated with the unit has the Pets option checked and False if the option is not checked.

[Tenant().ServiceManager().HasPets("103")]

Displays True if the Pets option is checked in service issue number 103 and False if the option is not checked.

---

## History Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/History-Count.htm

This function displays the number of history/note items for the specified account based on the parameters selected. For most entities (such as tenants, units, and so on), this information can be found by going to the entity's details page, then in the History/Notes tile header, click . The number of history/note items is located at the bottom of the History/Notes pop-up.

More Information

You can pre-filter history items to display for this function by inserting the Set History Filter Function (Script) before the HistoryCount function. This results in the parameters specified automatically applying to the function anywhere it is used after SetHistoryFilter.

Classes that utilize this function and the locations where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().HistoryCount()]  Displays the number of history/note items listed on the asset's History/Notes pop-up. |
| Eviction | [Tenant().Eviction().HistoryCount()]  On a tenant's Evictions tile, click to view the Eviction pop-up. This script displays the number of history/note items listed on the Eviction Notes tile. |
| Home | [Class().Home().HistoryCount()]  Displays the number of history/note items listed on the home-type asset's History/Notes pop-up. |
| Job | [Job().HistoryCount()]  Displays the number of history/note items listed on the job's History/Notes pop-up. |
| Owner | [Owner().HistoryCount()]  Displays the number of history/note items listed on the owner's History/Notes pop-up. |
| Owner Prospect | [OwnerProspect().HistoryCount()]  Displays the number of history/note items listed on the owner prospect's History/Notes pop-up. |
| Primary Owner | [Class().PrimaryOwner.HistoryCount()]  For the owner set as the property's primary owner, this script displays the number of history/note items listed on the owner's History/Notes pop-up. |
| Property | [Property().HistoryCount()]  Displays the number of history/note items listed on the property's History/Notes pop-up. |
| Service Manager | [ServiceManager().HistoryCount()]  Displays the number of history/note items listed on the History/Notes tile of the service issue. |
| Tenant | [Tenant().HistoryCount()]  Displays the number of history/note items listed on the tenant's History/Notes pop-up. |
| Unit | [Unit().HistoryCount()]  Displays the number of history/note items listed on the unit's History/Notes pop-up. |
| Vendor | [Vendor().HistoryCount()]  Displays the number of history/note items listed on the vendor's History/Notes pop-up. |
| Violation | [Violation().HistoryCount()]  Displays the number of history/note items listed on the History/Notes tile of the violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HistoryCount("Category", "Type", "FromDate", "ToDate", "Level", "ExcludedCategories", "ExcludedTypes")]

More Information

If using SetHistoryFilter prior to the HistoryCount function, each parameter specified in SetHistoryFilter is used by default. Any filters applied to the HistoryCount function are applied in addition to the parameters specified in SetHistoryFilter.

#### Category

Display the number of history items with this category assigned.

[HistoryCount("Complaints")]

Displays the number of history items with the category Complaints assigned.

#### Type

Displays the number of history items categorized with this type. If no Type parameter is defined, items of all types are returned.

The following values may be used in the Type parameter:

| History Type | Value |
| --- | --- |
| Appointments | [HistoryCount("","Appointment")]  Displays the number of history/note items with the type of Appointment.  Only appointments for the user generating the script are counted. |
| Call | [HistoryCount("","Call")]  Displays the number of history/note items with the type of Call. |
| Email - Note | [HistoryCount("","Email")]  Displays the number of history/note items with the type of Email - Note. |
| Note | [HistoryCount("","Note")]  Displays the number of history/note items with the type of Note. |
| OWA Files | [HistoryCount("","OWAFile")]  Displays the number of history/note items with the type of OWA File. |
| Phone Broadcast | [HistoryCount("","PhoneBroadcast")]  Displays the number of history/note items with the type of Phone Broadcast. |
| rmVoIP | [HistoryCount("","NDT")]  Displays the number of history/note items with the type of rmVoIP. |
| Email - Sent/Received | [HistoryCount("","SentEmail")]  Displays the number of history/note items with the type of Email - Sent/Received. |
| System | [HistoryCount("","System")]  Displays the number of history/note items with the type of System. |
| Task | [HistoryCount("","Task")]  Displays the number of history/note items with the type of Task. |
| Text Messages | [HistoryCount("","TextMessages")]  Displays the number of history/note items with the type of Text Messages. |
| Visit | [HistoryCount("","Visit")]  Displays the number of history/note items with the type of Visit. |
| Web Conversation | [HistoryCount("","CompletedWebConversations")]  Displays the number of history items with the type of Web Conversation. |

#### FromDate

Specify the date on or after which to examine history/note items. If no date is specified, the function uses the beginning of time.

[HistoryCount("","","5/4/2026")]

Displays the number of history items posted on or after May 4, 2026.

#### ToDate

Specify the date on or before which to examine history/note items. If no date is specified, the function uses the end of time.

[HistoryCount("","","","12/6/2026")]

Displays the number of history/note items posted on or before December 6, 2026.

#### Level

Warning

The Level parameter applies to the function only when it is used with the Tenant, Asset, Home, OwnerProspect, Prospect, ServiceManager, Unit, Job, or Violation classes. If using this function with the Owner, Vendor, or PrimaryOwner classes, there is no Level parameter.

Specify the entity type(s) of the history/note item to examine. Each level should be separated by a comma.

[HistoryCount("","","","","Tenant")]

Displays the tenant-level history/note note items associated with the current entity.

#### ExcludedCategories

Exclude the history items with this category assigned. Each excluded category should be separated with a comma.

[HistoryCount("","","","","Complaints,Legal")]

Displays a count of history/note items, excluding those with the categories of Complaints or Legal.

#### ExcludedTypes

Exclude the history items with this type assigned. Each excluded type should be separated with a comma.

[HistoryCount("","","","","","System,Email")]

Displays a count of history/note items, excluding those with the types of System or Email - Note.

### Script Examples

The following scripts show various ways the function can be used:

[Owner().HistoryCount()]

This displays the number of history/note items associated with the current owner.

[Tenant().HistoryCount("Complaints")]

This displays the number of history/note items with the category of Complaints for the current tenant.

[Violation().HistoryCount("","ViolationStages","01/01/2026")]

This displays the number of violation type history/note items from January 1, 2026 until the end of time for the current violation.

[Tenant().Eviction().HistoryCount("Notice","Call")]

Displays the number of history/note items with the category of Notice and the Call type for the tenant's current eviction.

---

## Home Image Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Home-Image.htm

The HomeImage function displays the specified image associated with the selected home-type asset based on the image type.

The classes that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Home | [Class().Home().HomeImage()]  Displays information from the home-type asset's Images tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HomeImage("ImageType","ImageIndex","Width","Height","IsInches")]

#### ImageType

Enter the name of the image type as it displays on the image header.

[HomeImage("Exterior")]

Displays the first image of the Exterior image type, based on the order established in the home-type asset's Images tile.

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[HomeImage("Exterior","1")]

Displays the second image of the Exterior image type, based on the order established in the home-type asset's Images tile.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[HomeImage("Master Bedroom","","100")]

Displays the first image of the Master Bedroom image type, based on the order established in the home-type asset's Images tile, scaled to 100 pixels wide and a proportional height.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[HomeImage("Master Bedroom","1","","50")]

Displays the second image of the Master Bedroom image type, based on the order established in the home-type asset's Images tile, scaled to 50 pixels high and a proportional width.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[HomeImage("Exterior","","3","","True")]

Displays the first image of the Exterior image type, based on the order established in the home-type asset's Images tile, scaled to three inches wide and a proportional height.

[HomeImage("Exterior","","","5","Y")]

Displays the first image of the Exterior image type, based on the order established in the home-type asset's Images tile, scaled to five inches high and a proportional width.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().HomeImage("Exterior")]

Displays the first image of the image type Exterior for the selected home-type asset, based on the order established in the home-type asset's Images tile.

[Tenant().Home().HomeImage("Living Room","1")]

Displays the second image of the image type Living Room for the selected home-type asset, based on the order established in the home-type asset's Images tile.

[Tenant().Home().HomeImage("Porch","","5","","Yes")]

Displays the first image of the image type Porch, based on the order established in the home-type asset's Images tile, scaled to five inches wide and a proportional height for the selected home-type asset.

---

## Homeowner Status Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Homeowner-Status-Count.htm

The HomeownerStatusCount function displays the total number of homeowner statuses that have been assigned to the home-type asset, as entered in the Homeowner Statuses pop-up.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Home | [Class().Home().HomeownerStatusCount()]  Displays the total number of homeowner statuses that were assigned to the home-type asset. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HomeownerStatusCount("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine the homeowner status count. If no date is specified, the function uses the beginning of time.

[HomeownerStatusCount("5/29/2026")]

Displays the number of homeowner statuses assigned to the home-type asset on or after May 29, 2026.

#### ToDate

Specify the date on or before which to examine the homeowner status count. If no date is specified, the function uses the end of time.

[HomeownerStatusCount("","11/21/2026")]

Displays the number of homeowner statuses assigned to the home-type asset on or before November 21, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().Home().HomeownerStatus("","5/29/2026")]

Displays the number of homeowner statuses assigned to the home-type asset on or before 5/29/2026. When running this function with the Prospect class, the script returns information only for prospect accounts that are moved in as tenants.

[Tenant().Home().HomeownerStatusCount("1/1/2026","12/31/2026")]

Displays the number of homeowner statuses assigned to the home-type asset for the 2026 calendar year.

[Tenant().Home().HomeownerStatusCount("",System.Date)]

Displays the number of homeowner statuses assigned to the home-type asset from the beginning of time until the current date.

---

## Homeowner Status List (Function)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Homeowner-Status-List.htm

The HomeownerStatusList function displays the history of homeowner statuses for a rentable home-type asset being leased by a tenant.

By default, the homeowner status name, start date, and end date are displayed separated by tabs on a separate line of information for each charge. Additional variables may be used in the Format parameter to customize how this information is displayed.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Home | [Class().Home().HomeownerStatusList()]  Displays a list of all homeowner statuses for the home-type asset. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HomeownerStatusList("FromDate","ToDate","Format")]

#### FromDate

Specify the date on or after which to examine the homeowner status history for a tenant's home-type asset. If no date is specified, the function uses the beginning of time.

[HomeownerStatusList("5/29/2026")]

Displays the homeowner status(es) assigned to the home-type asset from May 29, 2026 or after.

#### ToDate

Specify the date on or before which to examine the homeowner status history for a tenant's home-type asset. If no date is specified, the function uses the end of time.

[HomeownerStatusList("","9/6/2026")]

Displays the homeowner status(es) assigned to the home-type asset from September 6, 2026 or before.

#### Format

List details of each homeowner status history item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the homeowner status, start date, and end date variables, separated by tabs:

"\t$_Name\$_StartDate\t$_EndDate\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date on which this homeowner status was entered and first saved in Rent Manager. |
| $_CreateUser | Displays the user who entered and first saved this homeowner status in Rent Manager. |
| $_Duration | Displays the number of days since the asset was assigned this homeowner status, or the total number of total number of days a previous status was assigned. |
| $_EndDate | Displays the final date the homeowner status was assigned. |
| $_Name | Displays the name of the homeowner status. |
| $_StartDate | Displays the first date the homeowner status was assigned. |
| $_UpdateDate | Displays the date on which this homeowner status was last updated and saved in Rent Manager. |
| $_UpdateUser | Displays the user who last updated and saved this homeowner status in Rent Manager. |

HomeownerStatusList("","","\t$_Name\t$_Duration\t$_StartDate\t$_EndDate\t$_CreateUser\n")

Displays a new line with a customized list of the homeowner status name, number of days the status was or has been assigned, the date the status began, the date the status ended, and the user who added the status, separated by tabs for each status.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().Home().HomeownerStatusList("","5/29/2026")]

Displays the homeowner status(es) assigned to the home-type asset on or before 5/29/2026. When running this function with the Prospect class, the script returns information only for prospect accounts that are moved in as tenants.

[Tenant().Home().HomeownerStatusList("1/1/2026","12/31/2026")]

Displays the homeowner status(es) assigned to the home-type asset for the 2026 calendar year.

[Tenant().Home().HomeownerStatusList("",System.Date())]

Displays the homeowner status(es) assigned to the home-type asset from the beginning of time until the current date.

---

## Homeowner Status Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Homeowner-Status.htm

The HomeownerStatus function displays a home-type asset's homeowner status as of a specified date.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Home | [Class().Home().HomeownerStatus()]  Displays the current homeowner status of a home-type asset. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[HomeownerStatus("StageIndex","AsOfDate","Format")]

#### StageIndex

Specify the homeowner status to display. By default, the current status in the Homeowner Status field displays.

When specifying a StageIndex, Rent Manager examines homeowner statuses based on their system-generated create date. The statuses are indexed from oldest create date to newest.

[HomeownerStatus("1")]

Displays the homeowner status with the second-oldest create date associated with the home-type asset.

#### AsOfDate

Specify the date for which to retrieve the homeowner status. If no date is specified, today's date is used by default.

[HomeownerStatus("","12/31/2026")]

Displays the homeowner status as of December 31, 2026.

#### Format

List details of each homeowner status using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the homeowner status:

"\t$_Name"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date and time that the homeowner status was assigned. |
| $_CreateUser | Displays the username of the user who assigned the homeowner status. |
| $_Duration | Displays the number of days the asset spent in the homeowner status. |
| $_EndDate | Displays the End Date of the homeowner status. |
| $_Name | Displays the name of the homeowner status. |
| $_StartDate | Displays the Start Date of the homeowner status. |
| $_UpdateDate | Displays the date the homeowner status was last updated. |
| $_UpdateUser | Displays the username of the user who last updated the homeowner status. |

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().Home().HomeownerStatus("","5/29/2026")]

Displays the homeowner status of the asset as of 5/29/2026. When running this function with the Prospect class, the script returns information only for prospect accounts that are moved in as tenants.

[Tenant().Home().HomeownerStatus("0","","$_CreateDate")]

Displays the date on which the asset's first homeowner status was created in Rent Manager, as of the current date.

[Tenant().Home().HomeownerStatus("","","\t$_Name\t$_StartDate\n")]

Displays a line with the name of the current homeowner status and that status' Start Date, separated by a tab.

---

## If Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/If.htm

This function tests a condition parameter and then executes one of two specified statements. If the condition is true, the code defined for the TruePart parameter displays. Otherwise, the code defined for the FalsePart parameter displays. Various operators can be used in this function's parameters.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.If()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[If("Condition","TruePart","FalsePart")]

#### Condition

This is the condition to be evaluated by the If function.

If a script is used as the Condition parameter, the script output value determines whether the If function executes its TruePart or FalsePart parameter. Scripts that output a value of 0 or "false" execute the FalsePart parameter. Scripts that output any value greater than 0 or "true" execute the TruePart parameter.

[If(1>0,"Yes","No")]

Displays Yes because the condition is true; 1 is greater than 0.

[If(IndexOf("Commercial","e"), echo("True"), echo("False"))]

Displays True because the IndexOf function returns a value of 5, which is greater than 0.

[If(Lease.IsCurrent(), echo("True"), echo("False"))]

If a tenant's lease end date is after today's date, this script displays True because the IsCurrent function returns a value of "true."

#### TruePart

This text or function is executed only if the condition is evaluated as true.

[If(2>1,"Yes","No")]

Displays Yes because the condition is true; 2 is greater than 1.

#### FalsePart

This text or function is executed only if the condition is evaluated as false.

[If(1>2,"Yes","No")]

Displays No because the condition is false; 1 is not greater than 2.

#### Operators

Operators are symbols used in scripts to perform specific actions while determining what to display. Comparison operators are used in condition parameters, such as the parameters in If and While, to establish how Rent Manager evaluates the parameter values and if TruePart or FalsePart should be returned.

Comparison operators are listed below:

| Operator | Description |
| --- | --- |
| <  Less than | Determines if the first value is less than the second.  [System.If(1<2,"Yes","No")]  Displays Yes because one is less than two. |
| <=  Less than or equal | Determines if the first value is less than or equal to the second.  [System.If(2<=2,"Yes","No")]  Displays Yes because two is equal to two. |
| >  Greater than | Determines if the first value is greater than the second.  [System.If(1>2,"Yes","No")]  Displays No because one is not greater than two. |
| >=  Greater than or equal | Determines if the first value is greater than or equal to the second.  [System.If(2>=2,"Yes","No")]  Displays Yes because two is equal to two. |
| ==  Equal | Determines if the first value is equal to the second.  [System.If(1==0,"Yes","No")]  Displays No because one does not equal zero. |
| !=  Not equal | Determines if the first value is not equal to the second.  [System.If(1!=2,"Yes","No")]  Displays Yes because one does not equal two. |
| &&  And | Instructs Rent Manager to consider an additional comparison. All comparisons must be true to return the TruePart. Otherwise, the function returns the FalsePart.  [System.If(1<2 && 2<3,"Yes","No")]  Displays Yes because one is less than two and two is less than three. |
| ||  Or | Instructs Rent Manager to consider an alternate comparison. At least one comparison must be true to return the TruePart. Otherwise, the function returns the FalsePart.  [System.If(1<2 || 0>4,"Yes","No")]  Displays Yes because one is less than two despite zero not being greater than four. |
| ++  Increment | Adds one to the current value of a variable.  [$i=0 ; ""]  [System.If($i<3,echo($i++) ,"")]  Displays the number 1, which is one greater than the current variable value of zero.  More Information  If you are using the ++ operator to iteratively increment a variable in nested If and While functions, you must write the script as $i=$i++ to rewrite the variable ($i) with the incremented value. |
| --  Decrement | Subtracts one from the current value of a variable.  [$i=1 ; ""]  [System.If($i<3,echo($i--) ,"")]  Displays the number 0, which is one less than the current variable value of one.  More Information  If you are using the -- operator to iteratively decrement a variable in nested If and While functions, you must write the script as $i=$i-- to rewrite the variable ($i) with the decremented value. |

### Script Examples

The following scripts show various ways the function can be used:

[System.If(1<2,"True","False")]

Displays True.

[System.If(Balance>0,Balance,"No balance")]

Displays the outstanding balance if it is greater than zero.

Displays No balance for accounts without an outstanding balance.

[System.If(Balance>0,"Please pay immediately!","Thank you for your recent payment!")]

Displays Please pay immediately! for accounts with an outstanding balance.

Displays Thank you for your recent payment! for accounts without an outstanding balance.

[$RETURN = "";  
$DATE = Ask("What day do you want to check?");  
$LOW = Ask("What is the earliest date?");  
$HIGH = Ask("What is the latest date?");  
If(DateCompare($DATE, $LOW)>=0 && DateCompare($DATE,$HIGH)<=0, $RETURN = "True", $RETURN = "False");  
echo($RETURN)]

Returns true if a given date is between two other dates. You can use this as a filter in Report Writer.

---

## Image Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Image-Count.htm

This function displays the number of images for the entity, as shown on the Images tile.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().ImageCount()]  Displays information from the Images tile of the asset. |
| Financial Property | [Class().FinancialProperty.ImageCount()]  Displays information from the Images tile of the asset's financial property. |
| Home | [Class().Home().ImageCount()]  Displays information from the Images tile of the home-type asset. |
| Marketing | [Class().Marketing.ImageCount()]  Displays information from the Images tile of the property. |
| Property | [Property().ImageCount()]  Displays information from the Images tile of the property. |
| Unit | [Unit().ImageCount()]  Displays information from the Images tile of the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ImageCount("ImageType")]

#### ImageType

Enter the name of the image type as it appears on the image header in the Images tile.

[ImageCount("Interior")]

Displays the number of images with the Interior image type.

### Script Examples

The following scripts show various ways the function can be used:

[Property().ImageCount()]

Displays the number of images assigned to the first image type alphabetically on the property's Images tile.

[Unit().ImageCount("Floor Plan")]

Displays the number of images assigned to the Floor Plan image type on the unit's Images tile.

[Tenant().Home().ImageCount("Lot")]

Displays the number of images assigned to the Lot image type on the home-type asset's Images tile.

[Property().Marketing.ImageCount("Street View")]

Displays number of images assigned to the Street View image type on the property's Images tile, only if Street View is selected on the property Marketing Setup pop-up. Otherwise, it displays blank.

---

## Image URL Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Image-URL.htm

This function displays the web address of the selected image of the entity, as shown on the details page.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().ImageURL()]  Displays information from the details page of the asset. |
| Financial Property | [Class().FinancialProperty.ImageURL()]  Displays information from the details page of the asset's financial property. |
| Home | [Class().Home().ImageURL()]  Displays information from the details page of the home-type asset. |
| Marketing | [Class().Marketing.ImageURL()]  Displays information from the details page of the property or unit. |
| Property | [Property().ImageURL()]  Displays information from the details page of the property. |
| Unit | [Unit().ImageURL()]  Displays information from the details page of the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ImageURL("ImageType","ImageIndex")]

#### ImageType

Enter the name of the image type as it appears on the image header on the entity's details page.

[ImageURL("Street View")]

Displays the URL of the first image with the Street View image type.

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[ImageURL("Floor Plan","1")]

Displays the URL of the first additional image with the Floor Plan image type.

### Script Examples

The following scripts show various ways the function can be used:

[Property().ImageURL()]

Displays the URL to the first image file assigned to the first image type alphabetically on the property's details page.

[Unit().ImageURL("Floor Plan","1")]

Displays the URL of the first additional image of the Floor Plan image type on the unit's details page.

[Tenant().Home().ImageURL("Lot","2")]

Displays the URL of the second additional image of the Lot image type on the home-type asset's details page.

[Property().Marketing.ImageURL("Street View")]

Displays the URL of the first image file assigned to the Street View image type on the property's details page, only if Street View is selected on the property Marketing Setup pop-up. Otherwise, it displays blank.

---

## Image User Defined Field Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Image-User-Defined-Field.htm

This function displays the image stored in the specified user defined field (UDF) with a Field Type of Image for the selected entity, as shown on the UDFs tile.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().ImageUserDefinedField()]  Displays the image in the specified image UDF for the asset. |
| Contact | [Class().Contact().ImageUserDefinedField()]  Displays the image in the specified image UDF for the contact. |
| Current User | [CurrentUser.ImageUserDefinedField()]  Displays the image in the specified image UDF for the current user. |
| Eviction | [Eviction.ImageUserDefinedField()]  Displays the image in the specified UDF for the eviction. |
| Home | [Class().Home().ImageUserDefinedField()]  Displays the image in the specified image UDF for the home-type asset. |
| Job | [Job().ImageUserDefinedField()]  Displays the image in the specified image UDF for the current job. |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).ImageUserDefinedField()]  Displays the image in the specified image UDF for the tenant's loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |
| Owner | [Owner().ImageUserDefinedField()]  Displays the image in the specified image UDF for the owner. |
| Owner Prospect | [OwnerProspect().ImageUserDefinedField()]  Displays the image in the specified image UDF for the owner prospect. |
| Primary Owner | [Property().PrimaryOwner.ImageUserDefinedField()]  Displays the image in the specified image UDF for the property's primary owner. |
| Prospect | [Prospect.ImageUserDefinedField()]  Displays the image in the specified image UDF for the prospect. |
| Service Manager | [ServiceManager().ImageUserDefinedField()]  Displays the image in the specified image UDF for the issue. |
| System | [System.ImageUserDefinedField()]  Displays the image in the specified system-level image UDF. |
| Tenant | [Tenant().ImageUserDefinedField()]  Displays the image in the specified image UDF for the tenant. |
| Unit | [Unit().ImageUserDefinedField()]  Displays the image in the specified image UDF for the unit. |
| Vendor | [Vendor().ImageUserDefinedField()]  Displays the image in the specified image UDF for the vendor. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ImageUserDefinedField("Name")]

#### Name

Specify the name of the image UDF to display.

[ImageUserDefinedField("Pet Photo")]

Displays the image in the Pet Photo image UDF.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager.ImageUserDefinedField("Before Image")]

Displays the image in the issue-type image UDF Before Image for the associated issue.

[Tenant.Contact(1).ImageUserDefinedField("Pet")]

Displays the image in the contact-type image UDF Pet for the tenant's second contact.

[Vendor.ImageUserDefinedField("Vendor Logo")]

Displays the image in the vendor-type image UDF Vendor Logo for the vendor.

---

## Image Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Image.htm

This function embeds the specified image file using a file path or field in Rent Manager.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().Image(Contact.ImagePath)]  Displays information from the entity's View Contacts pop-up. |
| Financial Property | [Class().FinancialProperty.Image(Property.LogoPath)]  Displays information from the Property Logo tile of the financial property for the selected asset. |
| Pet | [Tenant().Pet().Image()]  Displays information from the Pets tile on the tenant's details page. |
| Property | [Property().Image(Property.LogoPath)]  Displays information from the property's Property Logo tile. |
| System | [System.Image()]  Displays information from the specified file path. |
| Violation | [Violation().Image()]  Displays information from the violation's Violation Image tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

Warning

The parameters listed below apply only when using this function with the specified classes. Using these parameters with other classes returns no data.

#### Parameters for Violation, Pet, and System Classes

[System.Image("Path","Width","Height","IsInches")]

Image("Width","Height","IsInches")

#### Path

Specify the file path where the image is located in your system. This parameter applies only when using this function with the System class.

[Image("\\tsclient\C\myImage.jpg")]

Displays the image named myImage.jpg located in this system path.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[Image("100")]

Displays the image of the specified entity scaled to 100 pixels wide and a proportional height.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[Image("","150")]

Displays the image of the specified entity scaled to 150 pixels high and a proportional width.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[Image("3","","True")]

Displays the image of the specified entity scaled to 3 inches wide and a proportional height.

[Image("","5","Yes")]

Displays the image of the specified entity scaled to 5 inches tall and a proportional width.

#### Parameters for the Contact Class

Image(Contact.ImagePath)

#### Contact.ImagePath

The Contact.ImagePath script entered as a parameter directs Rent Manager to the location of the image.

[Tenant().Contact().Image(Contact.ImagePath)]

Displays the image on the View Contacts pop-up of the specified tenant contact.

#### Parameters for the Property and Financial Property Classes

Image(Property.LogoPath)

#### Property.LogoPath

The Property.LogoPath script entered as a parameter directs Rent Manager to the location of the image.

[Property().Image(Property.LogoPath)]

Displays the image on the Property Logo tile of the selected property.

[Asset().FinancialProperty.Image(Property.LogoPath)]

Displays the image on the Property Logo tile of the specified asset's financial property.

### Script Examples

The following scripts show various ways the function can be used:

[System.Image("\\tsclient\C\myImage.jpg","500")]

Displays the image named myImage.jpg located in this system path, scaled to 500 pixels wide and a proportional height.

[Violation().Image("4","","True")]

Displays the image of the specified violation, scaled to 4 inches wide and a proportional height.

[Property().Image(Property.LogoPath)]

Displays the image on the Property Logo tile of the selected property, at its original size.

[Tenant().Contact().Image(Contact.ImagePath)]

Displays the image on the View Contacts pop-up of the specified tenant contact, at its original size.

---

## Images Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Images.htm

This function displays the selected image of the selected property or unit. Only images of the image types specified on the selected property or unit Marketing Setup pop-up are examined.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Marketing | [Class().Marketing.Images()]  Displays information found on the Images tile of the selected property or unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values as specified below.

[Images("ImageType","Imageindex","Width","Height","IsInches")]

#### ImageType

Enter the name of the image type as it displays on the image header.

[Images("Street View")]

Displays the first image of the Street View image type.

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[Images("Floor Plan","1")]

Displays the first additional image of the Floor Plan image type.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[Images("Floor Plan","","100")]

Displays the first image of the Floor Plan image type scaled to 100 pixels wide and a proportional height.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[Images("Floor Plan","1","","50")]

Displays the first additional image of the Floor Plan image type scaled to 50 pixels high and a proportional width.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[Images("Floor Plan","","3","","True")]

Displays the first image of the Floor Plan image type scaled to 3 inches wide and a proportional height.

[Images("Street View","","","5","Y")]

Displays the first image of the Street View image type scaled to 5 inches high and a proportional width.

### Script Examples

The following scripts show various ways the function can be used:

[Property().Marketing.Images("Exterior")]

Displays the first image of the image type Exterior for the selected property.

[Unit().Marketing.Images("Living Room","1")]

Displays the first additional image of the image type Living Room for the selected unit.

[Property().Marketing.Images("Fitness Center","2","3","5","True")]

Displays the third image of the image type Fitness Center scaled to 3 by 5 inches for the selected property.

---

## Index Of Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Index-Of.htm

This function finds the first occurrence of the Value2 parameter within the Value1 parameter and returns the index value of Value2's place in the string. If Value2 is not found, the function displays a value of 0. For example, the following script displays a value of 10. The first letter of Snider (Value2) is at the tenth position, which includes punctuation and spacing, in the string.

[System.IndexOf("Peabody, Snider, and Associates","Snider")]

Typically, this function is used as a parameter of the Left, Right, or Mid function because it allows you to find the correct place to separate text.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.IndexOf()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IndexOf("Value1","Value2")]

#### Value1

This is the first string for the comparison.

[IndexOf("wxyzx","x")]

This script locates x (Value2) within Value1 and displays 2, which is its position in the string.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

#### Value2

This is the second string for the comparison.

[IndexOf("wxyzx","w")]

This script locates w (Value2) within Value1 and displays 1, which is its position in the string.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

### Script Examples

The following scripts show various ways the function can be used:

[System.IndexOf("Peabody, Snider, and Associates","Snider")]

Displays a value of 10. The first letter of Snider (Value2) is at the tenth position, which includes punctuation and spacing, in the string.

[System.Left("1440 Toro Dr., Toro, NM 41234",System.IndexOf("1440 Toro Dr., Toro, NM 41234","."))]

Displays 1440 Toro Dr. IndexOf is used as the Length parameter of the Left function, and the period after Dr. is used to locate where to stop returning text.

[System.Left(Address.Street1(),IndexOf(Address.Street1()," "))]

Displays the house number of the current address, and follows that house number with a space. IndexOf is used as the Length parameter of the Left function, and the space is used to locate the place to stop returning values.

---

## Individual Hours Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Individual-Hours-Count.htm

This function displays the total number of entries made to record individual hours on a service issue.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().IndividualHoursCount()]  Displays hours information found on the Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IndividualHoursCount("ServiceIssueID", "CheckInFromDate", "CheckInToDate", "CheckOutFromDate", "CheckOutToDate", "UserNames")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[IndividualHoursCount("53")]

Displays the total number of entries made to record individual hours for service issue number 53.

#### CheckInFromDate

Display the number of entries with check-ins starting on or after the specified date. If no date is specified, Rent Manager examines entries from the beginning of time by default.

[IndividualHoursCount("53","11/18/2026")]

Displays the number entries with check-ins on or after November 18, 2026 for service issue number 53.

#### CheckInToDate

Display the number of entries with check-ins before or on the specified date. If no date is specified, Rent Manager examines entries to the end of time by default.

[IndividualHoursCount("53","","11/18/2026")]

Displays the number of entries with check-ins from the beginning of time to November 18, 2026 for service issue number 53.

#### CheckOutFromDate

Display the number of entries with a check-out on or before the specified date. If no date is specified, Rent Manager examines entries from the beginning of time by default.

[IndividualHoursCount("53","","","11/18/2026")]

Displays the number of entries with check-outs on or before November 18, 2026 for service issue number 53.

#### CheckOutToDate

Display the number of entries with check outs on or after the specified date. If no date is specified, Rent Manager examines entries to the end of time by default.

[IndividualHoursCount("53","","","","11/18/2026")]

Displays the number of entries with check-outs from November 18, 2026 to the end of time for service issue number 53.

#### UserNames

Display the number of check-ins from the specified username.

[IndividualHoursCount("53","","","","","SarahS")]

Displays the number of check-ins for the user SarahS for issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().IndividualHoursCount("53","","","","","SarahS")]

Displays the number of check-in entries for the user SarahS on service issue number 53.

[Tenant().ServiceManager().IndividualHours("","11/18/2026","11/19/2026")]

Displays the number of hours entries where the check-in to the issue occurred from November 18, 2026 through November 19, 2026 for the tenant's first listed service issue.

[ServiceManager().IndividualHours("","11/18/2026","","","11/18/2026")]

Displays the number of hours entries that have a check-in from the beginning of time to November 18, 2026 and a check-out date from November 18, 2026 to the end of time for the current service issue.

---

## Individual Hours Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Individual-Hours.htm

This function displays the user who performed the work, the date and time of the check in and check out, and the number of hours for a service tech hour entry on a service issue. The time a technician spends on a service issue can be recorded in rmAppSuite Pro or added manually in Rent Manager.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().IndividualHours()]  Displays information found on the issue's History/Notes tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IndividualHours("ServiceIssueID", "IndividualHourIndex", "CheckInFromDate", "CheckInToDate", "CheckOutFromDate", "CheckOutToDate", "UserNames", "Format")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[IndividualHours("53")]

Displays information from the oldest check-in on service issue number 53.

#### IndividualHourIndex

Display information from a specific check-in on the service issue. The oldest check-in has an index of 0, the second oldest has an index of 1, etc.

[IndividualHours("53","1")]

Displays the second-oldest check-in for service issue number 53.

#### CheckInFromDate

Display information from the hours entry with the earliest check-in starting on or after the specified date. If no date is specified, Rent Manager examines entries from the beginning of time by default.

[IndividualHours("53","","11/18/2026")]

Displays the first entry with a check-in on November 18, 2026 for service issue number 53.

#### CheckInToDate

Display information from the hours entry with the earliest check-in before or on the specified date. If no date is specified, Rent Manager examines entries to the end of time by default.

[IndividualHours("53","","","11/18/2026")]

Displays the first entry with a check-in before or on November 18, 2026 for service issue number 53.

#### CheckOutFromDate

Display information from the hours entry with the earliest check-out on or before the specified date. If no date is specified, Rent Manager examines entries from the beginning of time by default.

[IndividualHours("53","","","","11/18/2026")]

Displays information from the earliest entry with a check-out on or before November 18, 2026 for service issue number 53.

#### CheckOutToDate

Display information from the hours entry with the earliest check-out on or after the specified date. If no date is specified, Rent Manager examines entries to the end of time by default.

[IndividualHours("53","","","","","11/18/2026")]

Displays information from the earliest entry with a check-out on or after November 18, 2026 for service issue number 53.

#### UserNames

Display the oldest check-in from the specified username.

[IndividualHours("53","","","","","","SarahS")]

Displays the oldest check-in entry for the user SarahS for issue number 53.

#### Format

List details of each entry using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the user who checked into the issue, the date and time that user checked in, the date and time the user checked out, and the number of hours spent on the issue, separated by tabs:

"\n$_User\t$_CheckInTime\t$_CheckOutTime\t$_Hours"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_CheckInTime | Displays the date and time of the Check In. |
| $_CheckOutTime | Displays the date and time of the Check Out. |
| $_Comment | Displays text entered in the Note column of the entry. |
| $_Hours | Displays the number of hours spent on the issue between the check-in time and check-out time. |
| $_User | Displays the username of the Rent Manager user who checked into the issue. |

IndividualHours("","","","","","","","\t$_User\t$_Hours\n")

Displays a new line with a customized list of the User and Hours for each entry.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().IndividualHours("53","","","","","","SarahS")]

Displays the oldest check-in entry for the user SarahS on service issue number 53.

[ServiceManager().IndividualHours("","","11/18/2026","11/19/2026")]

Displays the oldest check-in entry that occurred from 11/18/2026 to 11/19/2026 for the selected service issue.

[ServiceManager().IndividualHours("","","11/18/2026","","","11/18/2026")]

Displays the oldest check-in entry that has a Check In date from the beginning of time to 11/18/2026 and a Check Out date from 11/18/2026 to the end of time for the selected service issue.

[ServiceManager().IndividualHours("53","","","","","","","\t$_User\t$_Hours")]

Displays the username and number of hours of the oldest check-in entry for issue number 53, with tabs separating the values.

---

## Interest Paid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Interest-Paid.htm

This function displays the interest paid for the selected tenant's owner-financed loan based on actual payments received. A parent class of Tenant must precede the Loan class to return results.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestPaid()]  Displays information found on the loan's details page.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[InterestPaid("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine interest paid. If no date is specified, the function uses the beginning of time.

[InterestPaid("5/10/2026")]

Displays the amount of interest paid on or after May 10, 2026.

#### ToDate

Specify the date on or before which to examine interest paid. If no date is specified, the function uses the end of time.

[InterestPaid("","7/15/2026")]

Displays the amount of interest paid on or before July 15, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().InterestPaid()]

Displays the interest paid as of today for the tenant's oldest loan.

[Tenant().Loan().InterestPaid("1/1/2026","12/31/2026")]

Displays the interest paid in the year 2026 for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).InterestPaid("","8/15/2026")]

Displays the interest paid on or before August 15, 2026 for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).InterestPaid("6/1/2026")]

Displays the interest paid on or after June 6, 2026 for the tenant's most recent loan.

---

## Interest Rate Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Interest-Rate.htm

This function displays the interest rate of the selected owner-financed loan of the selected tenant account.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestRate()]  Displays information found on the loan's details page.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[InterestRate("PaymentNumber")]

#### PaymentNumber

Specify the payment number for which to display the payment's interest rate. If no payment number is specified, it defaults to the first payment.

[InterestRate("5")]

Displays the interest rate for the loan's fifth payment.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan(Tenant.TenantLoanCount - 1).InterestRate()]

Displays the interest rate for the first payment of the tenant's most recent loan.

[Tenant().Loan().InterestRate("10")]

Displays the interest rate for the tenth payment of tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).InterestRate("4")]

Displays the interest rate for the fourth payment of the tenant's most recent loan.

---

## Internal Note Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Internal-Note.htm

This function displays the internal note on a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().InternalNote()]  Displays the internal note for the adjustment, found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[InternalNote("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment internal notes. If no date is specified, the function defaults to the beginning of time.

[InternalNote("12/31/2026")]

Displays the internal note of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment internal notes. If no date is specified, the function defaults to the end of time.

[InternalNote("","12/31/2026")]

Displays the internal note of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment internal notes.

[InternalNote("","","5101")]

Displays the internal note of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[InternalNote("","","","One-time")]

Displays the internal note of the one-time expense adjustment with the earliest date.

[InternalNote("","","","Amortization")]

Displays the internal note of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[InternalNote("","","","","14")]

If it is a one-time adjustment, displays the internal note of expense adjustment number 14.

If it is an amortization adjustment, displays the internal note of the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().InternalNote("01/01/2026", "12/31/2026", "", "One-time")]

Displays the internal note of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().InternalNote("06/30/2026")]

Displays the internal note of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment().InternalNote()]

Displays the internal note of the CAM expense adjustment with the earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).InternalNote()]

Displays the internal note of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).InternalNote("","","","Amortization")]

Displays the internal note of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().InternalNote("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the internal note of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).InternalNote("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the internal note of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Is Board Member Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Is-Board-Member.htm

This function displays whether or not a contact is an active board member by outputting 1 if it is true, and 0 if it is false. The result displays as true if the specified date falls on or between the contact's Term Start and Term End dates on an association-type property's Board Members pop-up.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().IsBoardMember()]  Displays a 1 for true or 0 for false, based on information on the Board Members tab on the association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IsBoardMember("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the contact's board member status. If no date is specified, today's date is used by default.

[IsBoardMember("3/14/2026")]

Displays 1 if the contact is an active board member as of March 14, 2026, and 0 if they are not.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().IsBoardMember()]

Displays 1 if the tenant's primary contact is an active board member as of today, and 0 if they are not.

[Tenant().Contact(1).IsBoardMember("6/1/2026")]

Displays 1 if the tenant's second contact is an active board member as of June 1, 2026, and 0 if they are not.

---

## Is Closed Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Is-Closed.htm

This function displays whether or not a service issue or violation is closed by outputting True if it is and False if it is not.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().IsClosed()]  Displays information found at the top of the service issue. |
| Violation | [Violation().IsClosed]  Displays information found in the Violation Details tile on the Violation details page of the violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IsClosed("ServiceIssueID")]

More Information

The ServiceIssueID parameter listed below applies to the function only when it is used with the Service Manager class. If using this function with the Violation class, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue #. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[IsClosed("53")]

Displays True if service issue number 53 has the Closed option checked and False if it has not.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().IsClosed("53")]

Displays True if service issue number 53 is closed and False if it is open.

[Tenant().Violation().IsClosed]

Displays True if the most recent violation for the current tenant is closed and False if it is open.

[Tenant().Violation(ViolationCount - 1).IsClosed]

Displays True if the oldest violation for the current tenant is closed and False if it is open.

---

## Is Read Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Is-Read.htm

This function displays whether the service issue of the selected property, tenant, prospect, or unit has been read. The function displays True if the issue has been read and False if it has not been read.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().IsRead()]  Issues that display in **bold** on the Issues page in have not yet been read. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IsRead("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[IsRead("53")]

Displays True if service issue number 53 has been read and False if it has not.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().IsRead()]

Displays True if the first service issue associated with the selected tenant has been read and False if it has not been read.

[ServiceManager().IsRead("112")]

Displays True if service issue 112 has been read and False if it has not been read.

---

## Issue History Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Issue-History.htm

This function displays entries in the Issue History tile of the selected service issue, which tracks service issues that are linked to the entities associated with this issue, based on the parameters specified.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().IssueHistory()]  Displays information from the Issue History tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[IssueHistory("ServiceIssueID","FromDate","ToDate","IsClosed","Format")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[IssueHistory("212")]

Displays information from associated service issues for service issue number 212.

#### FromDate

Specify the date on or after which to examine issue history. If no date is specified, the function uses the beginning of time.

[IssueHistory("","1/1/2026")]

Displays information from associated service issues opened on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine issue history. If no date is specified, the function uses the end of time.

[IssueHistory("","","6/1/2026")]

Displays information from associated service issues opened on or before June 1, 2026.

#### IsClosed

Specify True to examine only closed service issues. Specify False to examine only open service issues. Leave this parameter blank to examine both closed and open service issues.

[IssueHistory("","9/1/2026","","True")]

Displays information from closed associated service issues opened on or after September 1, 2026.

#### Format

List details of each issue history item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the date, issue number, and title, separated by tabs:

"\t$_CreateDate\t$_IssueID\t$_Title\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_AssignedClosedDate | Displays the date the issue was closed and saved in Rent Manager. |
| $_AssignedTo | Displays the user in the issues Assigned To User field. |
| $_Category | Displays the issue category in the Category field. |
| $_ClosedDate | Displays the date in the issue's Close Date field. |
| $_CreateDate | Displays the date in the issue's Open Date field. |
| $_Date | Displays the date the issue was opened and first saved in Rent Manager. |
| $_Description | Displays the text in the issue’s Description field. |
| $_DueDate | Displays the date in the issue's Due Date field. |
| $_Hours | Displays the total number of hours in the issue's Details tile. |
| $_IsClosed | Displays True if the issue is closed, and False if it is not. |
| $_IsRead | Displays True if the issue has been opened by the user, and False if it is not. |
| $_IssueID | Displays the system-generated number for the service issue. |
| $_Priority | Displays the issue priority level in the issue's Priority field. |
| $_Resolution | Displays the text in the issue's Resolution field. |
| $_Status | Displays the issue status in the issue's Status field. |
| $_Title | Displays the description text in the issue’s Title field. |
| $_UpdateDate | Displays the date the issue was last updated and saved in Rent Manager. |

IssueHistory("","","","","\t$_IssueID\t$_Category\t$_Status\t$_ClosedDate\n")

Displays a new line with a customized list of the issue number, the issue's assigned category, current status, and the date the issue was closed, separated by tabs for each issue history item.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().IssueHistory()]

Displays all issue history items for the tenant's oldest service issue.

[ServiceManager().IssueHistory("56","","","True")]

Displays all closed issue history items for issue number 56.

[Tenant().ServiceManager(1).IssueHistory("","1/1/2026","12/31/2026")]

Displays all issue history items that were opened in the year 2026 for the tenant's second oldest service issue.

[ServiceManager().IssueHistory("101", "", "", "False", "\n$_CreateDate\t$_IsClosed\t$_ClosedDate\t$_IssueID\t$_AssignedTo")]

Displays a new line with a customized list of the create date, whether or not the issue is closed, the closed date, issue number, and the user assigned to the issue for each open issue history item for issue number 101.

The output displays as shown below:

---

## Last Charge Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Charge-Date.htm

This function displays the date of the most recent charge posted for the selected tenant's owner-financed loan charges as of a specified date.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).LastChargeDate()]  Displays information found on the loan's details page.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastChargeDate("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the most recent charge posted for the tenant loan. If no date is specified, today's date is used by default.

[LastChargeDate("6/1/2026")]

Displays the loan's last charge date on or prior to June 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().LastChargeDate()]

Displays the last charge date for the tenant's oldest loan.

[Tenant().Loan().LastChargeDate("01/01/2026")]

Displays the last charge date as of January 1, 2026 for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).LastChargeDate()]

Displays the last charge date for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).LastChargeDate("01/01/2026")]

Displays the last charge date as of January 1, 2026 for the tenant's most recent loan.

---

## Last Day of Month Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Day-of-The-Month.htm

This function returns the last date in the month of the specified date. If no date parameter is specified, it returns the date of the last day in the current month.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LastDayOfMonth()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastDayOfMonth("Date")]

#### Date

Specify the date to return the last date in that month.

[LastDayOfMonth("3/19/2026")]

Displays the value 3/31/2026.

### Script Examples

The following scripts show various ways the function can be used:

[System.LastDayOfMonth()]

Displays the date of the last day of the current month and year.

[System.LastDayOfMonth("7/10/2026")]

Displays the value 7/31/2026, as it is the last day in the month and year of the specified date.

[System.LastDayOfMonth(Lease.MoveInDate)]

Displays the date of the last day in the month and year of the tenant's Move In date.

---

## Last Day of Year Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Day-of-The-Year.htm

This function returns the last date in the year of the specified date. If no date parameter is specified, it returns the date of the last day in the current year.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LastDayOfYear()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastDayOfYear("Date")]

#### Date

Specify the date to return the last date in that year.

[LastDateOfYear("5/27/2026")]

Displays the value 12/31/2026.

### Script Examples

The following scripts show various ways the function can be used:

[System.LastDayOfYear()]

Displays the date of the last day in the current year.

[System.LastDayOfYear("2/10/2026")]

Displays the value 12/31/2026, as it is the last day in the year of the specified date.

[System.LastDayOfYear(Lease.MoveInDate)]

Displays the date of the last day in the year of the current tenant's Move In date for the first lease listed.

---

## Last Hard Close Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Hard-Close-Date.htm

This function displays the accounting close date for the previous period.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().LastHardCloseDate()]  Displays information found on a property's details page at > Accounting Close. If Use System is selected on the pop-up, the information is found in system preferences. |

### Parameters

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

### Script Examples

The following scripts show various ways the function can be used:

[Property().LastHardCloseDate()]

Displays the accounting close date for the previous period for the selected property.

[Property().LastHardCloseDate("AP")]

Displays the accounting close date set for accounts payable transactions for the previous period for the selected property. The property must have Split Accounting Close for AR, AP, Journals/Adjustments selected.

---

## Last Hard Close Effective Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Hard-Close-Effective-Date.htm

This function displays the accounting close effective date for the previous period.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().LastHardCloseEffectiveDate()]  Displays information found on a property's details page at > Accounting Close. If Use System is selected on the pop-up, the information is found in system preferences. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastHardCloseEffectiveDate("Type")]

#### Type

For a property with the Split Accounting close for AR, AP, Journals/Adjustments option selected, this parameter allows you to select which accounting close date to display.

Available values for this parameter include:

| Value | Description |
| --- | --- |
| AP | [NextHardCloseEffectiveDate("AP")]  Displays the accounting close date set for your accounts payable ledger, including checks, bills, and credit card transactions. |
| AR | [NextHardCloseEffectiveDate("AR")]  Displays the accounting close date set for your accounts receivable ledger, including tenant charges and payments. |
| Journals | [NextHardCloseEffectiveDate("Journals")]  Displays the accounting close date set for journal entries. |

If the property has separately configured accounting close dates and no Type parameter value is defined, the latest of the three dates display.

[LastHardCloseEffectiveDate("AR")]

Displays the accounting effective close date for the previous period that is associated with accounts receivable transactions.

### Script Examples

The following scripts show various ways the function can be used:

[Property().LastHardCloseEffectiveDate()]

Displays the accounting effective close date for the previous period for the current property.

[Property().LastHardCloseEffectiveDate("AP")]

Displays the accounting effective close date set for accounts payable transactions for the previous period for the current property. The property must have Split Accounting Close for AR, AP, Journals/Adjustments selected.

---

## Last Move Out Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Last-Move-Out.htm

This function displays the last move-out date for the unit as entered in the Move Out Date column on the unit's Occupancy tile.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().LastMoveOut()]  Displays information found on the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LastMoveOut("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the last move out. If no date is specified, today's date is used by default.

[LastMoveOut("1/1/2026")]

Displays the last move-out date as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().LastMoveOut()]

Displays the last move-out date of the unit of the first lease listed for the selected tenant.

[Tenant().Lease(1).Unit().LastMoveOut()]

Displays the last move-out date of the unit of the first additional lease listed for the selected tenant.

[Unit().LastMoveOut("3/14/2026")]

Displays the last move-out date of the selected unit as of March 14, 2026.

---

## Late Fee Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Late-Fee-Amount.htm

This function displays the potential total of per-day late fees incurred by the tenant if they pay their rent on the parameter date. This function calculates only per-day late fees; it does not include fixed or percentage late fees.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().LateFeeAmount()]  Displays per-day late fee information found on the tenant's Add Payment pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LateFeeAmount("AsOfDate")]

#### AsOfDate

Specify the as of date to use when examining late fees. If no date is specified, the function uses the current date.

[LateFeeAmount("6/20/2026")]

Displays the total of the per-day late fees calculated as of the tenant paying their rent on June 20, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().LateFeeAmount()]

Displays the total of all per-day late fees calculated as of today for the current tenant.

[Tenant().LateFeeAmount("03/01/2026")]

Displays the total of all per-day late fees calculated as of March 1, 2026 for the current tenant, assuming they paid their accumulated charges on March 1, 2026.

---

## Left Trim Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Left-Trim.htm

This function displays a text string with the white space removed from the left side of the string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LeftTrim()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LeftTrim("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[LeftTrim(" Space before string")]

Displays the string without the leading white space: Space before string.

### Script Example

The following script shows one way the function can be used:

12345[System.LeftTrim(" 67890")]

Displays the completed string without the leading white space: 1234567890.

---

## Left Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Left.htm

This function displays a specified number of characters (including white spaces) from the left side of a string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Left()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Left("Value","Length")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[Left("Ohio Buckeyes","4")]

Displays all or part of the literal value Ohio Buckeyes based on the Length parameter.

#### Length

Enter the number of characters (including white spaces) to display from the Value parameter.

[Left("Ohio Buckeyes","4")]

Displays four characters from the left of the Value parameter. In this case, Ohio displays.

### Script Examples

The following scripts show various ways the function can be used:

[System.Left("12/24/2018 - Tenant meeting","10")]

Displays a value of 12/24/2018.

[System.Left(Address.PostalCode,"5")]

Displays the first five digits of the postal code of the selected tenant.

[System.Left(Address.Street1(),IndexOf(Address.Street1(), " "))]

Displays the house number of the current address and follows that house number with a space. Index Of is used as the Length parameter of the Left function, and the space is used to locate the place to stop returning values.

---

## Length Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Length.htm

This function displays the number of characters (including spaces) in a string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Length()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Length("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[Length("abcdefg")]

Displays 7, as that is how many characters are in this string.

### Script Examples

The following scripts show various ways the function can be used:

[System.Length("New Tenants:")]

Displays 12, as that is how many characters are in this string.

[System.Length(Pet.Name)]

Displays 5, given the selected pet is named Clove.

---

## Line Feed Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Line-Feed.htm

This function adds a line break to the output in certain scripts, such as the While function (also known as a While loop) when displaying a list of information. By default, the output of the While loop inserts each item of information as a string, which can be difficult to read. Using the Echo function, you can opt to insert a separation method between the output of information (such as a comma). Using the LineFeed function within the Echo function separates each item of information on a new line, presenting it as a clean list.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LineFeed] |

### Script Examples

The following scripts show various ways the function can be used:

[$i=0 ; ""]

[While($i<AmenitiesCount,

echo(amenity($i));

echo(linefeed);

$i=$i+1;

)]

This example displays the name of each amenity on the specified unit account. The script examines the number of amenities on the unit, and completes loops of the cycle until there are no more amenities associated with the unit. The inclusion of the function echo(linefeed) ensures each amenity displays on a new line.

Without the line for echo(linefeed), the output would display as follows:

PoolGym/Workout FacilityCable ReadyWIFILaundry FacilitySecurity SystemGated

By including the line for echo(linefeed), the output displays as follows:

Pool  
Gym/Workout Facility  
Cable Ready  
WIFI  
Laundry Facility  
Security System  
Gated

[$i=0;

while($i<contactcount,

if(Contact($i).ShowOnBill()==1,echo (Contact($i).GreetingName() & linefeed),””);

$i=$i+1)]

This example uses an If function to only conditionally show results for contact names marked as Show on Statement/Labels for the selected tenant(s). The While function loops in a cycle until reaching the total number of contacts on the account, then the script finishes. For each contact that applies to the If statement's criteria, Rent Manager outputs that contact's greeting name and starts a new line with linefeed.

The resulting output of this script displays as follows:

Charlie Apegian  
Alfred Pennywise

[$i = 0;

$output="";

While($i<Property.TenantCount(),

If(Tenant($i).Status() == "Current", $output = $output & Tenant($i).Contact.FullName() & linefeed, "");

$i=$i+1);

$output]

This example uses an If function to only conditionally show results for tenants with a status of Current associated with the selected property account. The While function loops in a cycle until reaching the total number of tenants on the account, then the script finishes. For each tenant that applies to the If statement's criteria, Rent Manager outputs that tenant's full name in Last Name, First Name format and starts a new line with linefeed.

The resulting output of this script displays as follows:

Clark, Marcia  
Gregory, Fred  
Lee, Meehee  
Villa, Laura  
Angelini, Mateo

---

## Links Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Links.htm

This function displays any tenant, prospect, unit, and/or property to which the selected Service Issue is linked. By default, each entity is displayed on a new line; however, you may specify a delimiter to separate each entity on the same line.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Links()]  Displays information found in the Links tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Links("ServiceIssueID","Level","Delimiter")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Links("127")]

Displays all entities linked to service issue number 127.

#### Level

Specify the level—or entity type—for the function to examine. Possible values include Tenant, Prospect, Unit, and Property.

[Links("127","Unit")]

Displays the unit, if any, linked to service issue number 127.

#### Delimiter

Separate multiple entities with a delimiter such as or, and, or &. If no delimiter is specified, Rent Manager displays each entity on a new line.

More Information

In order to define a delimiter, the first and second parameter positions must be defined. In this example, an empty set of quotation marks in the first and second positions tells Rent Manager to use the all entities.

[Links("",""," and ")]

Displays all entities with a spaced and between them.

More Information

It is recommended to include the spaces you wish to display between the delimiter and the entity name as Rent Manager defaults to no spaces between.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().Links()]

Displays any tenant, prospect, unit, and property that is linked to the first service issue associated with the selected tenant. By default, each entity displays on a new line.

[Property().ServiceManager().Links("207")]

Displays any tenant, prospect, unit, and property that is linked to service issue number 207. By default, each entity displays on a new line.

[Unit().ServiceManager().Links("43","Tenant")

Displays any tenant that is linked to service issue number 43.

[Prospect().ServiceManager().Links("","","—")]

Displays any tenant, prospect, unit, and property that is linked to the first service issue associated with the selected prospect. Entities are separated by — on a single line.

[Tenant().ServiceManager().Links("11","",System.Tab)]

Displays any tenant, prospect, unit, and property that is linked to service issue number 11. Entities are separated by a tab on a single line.

---

## List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/List.htm

This function displays a list of service issues linked to the selected property, tenant, prospect, or unit within a specified date range. This function creates a separate line for each issue and displays, by default, the Open Date, Issue ID, and Title separated by tabs. Additional variables are available to display in each line.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [Class().ServiceManager().List()]  Displays information found on the Issue details page or Issues list page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[List("FromDate","ToDate","IsClosed","Format")]

#### FromDate

Specify the date on or after which to examine service issues opened. If no date is specified, the function uses the beginning of time.

[List("1/1/2026")]

Displays service issues of the selected entity opened on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine service issues opened. If no date is specified, the function uses the end of time.

[List("","12/31/2026")]

Displays service issues of the selected entity from the beginning of time to December 31, 2026.

#### IsClosed

Specify True to examine only closed service issues. Specify False to examine only open service issues. Leave this parameter blank to examine both closed and open service issues.

[List("9/1/2026","","True")]

Displays service issues of the selected entity closed on or after September 1, 2026.

Format

List details of each issue using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the dates, ID numbers, and issue titles, separated by tabs:

"\t$_Date\t$_IssueID\t$_Title\n"

Variables

The following variables may be used in the Format parameter. Their values are pulled from the details page for service issues, or the Service Manager Issues page.

| Variable | Description |
| --- | --- |
| $_AssignedClosedDate | Displays the date currently in the Close Date field of the selected service issue. This can be the close date most recently entered by the user or the original close date (if the user has not changed the date). |
| $_AssignedTo | Displays the active Rent Manager user assigned to the service issue. |
| $_Category | Displays the Category created to help you sort and track service issues. |
| $_ClosedDate | Displays the date on which the Close Date box was initially checked on the selected service issue and the issue was saved. |
| $_CreateDate | Displays the date on which the selected service issue was created and first saved. |
| $_Date | Displays the Open Date of the service issue. |
| $_Description | Displays the text in the Description field on the Service Manager Issue details page. |
| $_DueDate | Displays the Due Date of the service issue. |
| $_Hours | Displays the number of Hours spent on the service issue. |
| $_IsClosed | Displays True if the issue is closed or False if the issue is still open. |
| $_IsRead | Displays True if the issue has been read or False if the issue has not been read. |
| $_IssueID | Displays the Issue ID of the service issue. |
| $_Priority | Displays Priority assigned to the service issue. |
| $_Resolution | Displays the text in the Resolution field on the Service Manager Issue details page. |
| $_Status | Displays the condition that describes the current progress of the service issue. |
| $_Title | Displays the brief summary in the Title field on the Service Manager Issue details page. |
| $_UpdateDate | Displays the date the selected service issue was most recently updated (saved). |

List("","","","\t$_Title\t$_Date\t$_Status\n")]

Displays a customized list of the issue title, date, and status of the service issues.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().List()]

Displays a list of the date, issue ID, and title of all open and closed service issues linked to the selected tenant.

[Unit().ServiceManager().List("01/01/2026","12/31/2026","True")]

Displays a list of the date, issue ID, and title of closed service issues that were opened on or after 1/1/2026 and closed on or before 12/31/2026 that are linked to the selected unit.

[Prospect().ServiceManager().List("", "", "True", "\t$_IssueID\t$_Date\t$_Status\t$_Category\n")]

Displays a customized list of the issue ID, date, status, and category of all closed service issues linked to the selected prospect.

The output displays as shown below:

---

## Location History Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Location-History-Count.htm

This function displays the number of locations to which the asset has been linked.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().LocationHistoryCount()]  Displays information from the Asset Location page. |
| Home | [Class().Home().LocationHistoryCount()]  Displays information from the Asset Location page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LocationHistoryCount("AssetID")]

#### AssetID

Specify the system-generated asset ID number you wish to examine. If no asset ID is specified, Rent Manager defaults to using the ID of the asset selected before running the script.

[LocationHistoryCount("710")]

Displays the number of location history items for the asset with ID number 710.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().LocationHistoryCount()]

Displays the number of locations to which the tenant's first-listed home-type asset has been linked.

[Asset().LocationHistoryCount("310")]

Displays the number of locations to which the asset with the system-generated ID number 310 has been linked.

---

## Location History Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Location-History.htm

This function displays the history of the selected asset's locations based on the parameters specified.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().LocationHistory()]  Displays information from the Asset Location tile for the asset. |
| Home | [Class().Home().LocationHistory()]  Displays information from the Home Location tile for the home-type asset. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LocationHistory("AssetID","LocationIndex","FromDate","ToDate","Format")]

#### AssetID

Specify the system-generated asset ID number you wish to examine. If no asset ID is specified, Rent Manager defaults to using the ID of the asset selected before running the script.

[LocationHistory("710")]

Displays location history items for the asset with ID number 710.

#### LocationIndex

Displays a specific line item in the location history. The first item in the location history has an index value of 0, the second item has an index value of 1, and so on.

[LocationHistory("","1")]

Displays the first additional location history line item for the selected asset.

#### FromDate

Specify the date on or after which to examine location history items. If no date is specified, the function uses the beginning of time.

[LocationHistory("","","5/4/2026")]

Displays the location history items for the asset from May 4, 2026 or after.

#### ToDate

Specify the date on or before which to examine location history items. If no date is specified, the function uses the end of time.

[LocationHistory("","","","12/6/2026")]

Displays the location history items for the asset from December 6, 2026 or before.

#### Format

List details of each location history item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the property, unit, from date, and to date variables, separated by tabs:

"\t$_EntityName\t$_UnitName\t$_FromDate\t$_ToDate\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date on which this location history item was entered and first saved in Rent Manager. |
| $_CreateUser | Displays the user who entered and first saved this location history item in Rent Manager. |
| $_EntityName | Displays the name of the Property for the location history item. |
| $_FromDate | Displays the From date for the location history item. |
| $_ToDate | Displays the To date for the location history item. |
| $_UnitName | Displays the name of the Unit for the location history item. |
| $_UpdateDate | Displays the date on which this location history item was last updated and saved in Rent Manager. |
| $_UpdateUser | Displays the user who last updated and saved this location history item in Rent Manager. |

LocationHistory("","","","","\t$_EntityName\t$_UpdateDate\t$_UpdateUser\n")

Displays a new line with a customized list of the property name, date on which the item was most recently updated, and the user who performed the last update, separated by tabs for each location history item.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().LocationHistory()]

Displays all location history items for the tenant's first listed home-type asset.

[Asset().LocationHistory("310")]

Displays all location history items for the asset with the system-generated ID number 310.

[Asset().LocationHistory("310","1")]

Displays the second location history item for the asset with the system-generated ID number 310.

[Tenant().Asset().LocationHistory("","","1/1/2026","12/31/2026")]

Displays location history items dated from January 1, 2026 through December 31, 2026 for the selected tenant's first listed asset.

[Asset().LocationHistory("","","","","\t$_UnitName\t$_CreateDate\t$_CreateUser\n")]

Displays a new line with a customized list of the unit name, create date, and create user for each location history item for the selected asset.

The output displays as shown below:

---

## Lost Reason Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Lost-Reason.htm

This function displays the reason the chosen prospect was lost, as selected on the prospect's Change Prospect Status pop-up.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.LostReason()]  Displays information found on the prospect's Lead Information tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LostReason("Format")]

#### Format

List details of each entry using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name and, if applicable, the description of the prospect lost reason, separated by tabs:

"$_Name\t$_Description"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date and time that the prospect's status was first assigned. |
| $_CreateUser | Displays the username of the Rent Manager user who first assigned the prospect's status. |
| $_Description | Displays text entered on the Change Prospect Status pop-up's Description field.  If no description was entered, this displays as blank. |
| $_Name | Displays the name of the lost reason (e.g. Price, Unit Unavailable, Eviction, Insufficient Income). |
| $_Status | Displays one of two system-generated outcomes (Lost or Lost-Rejected) of the prospect's account. |
| $_UpdateDate | Displays the date and time that the prospect's status was last updated. |
| $_UpdateUser | Displays the username of the Rent Manager user who last updated the prospect's status. |

LostReason("\t$_Name\t$_Description\t$_UpdateDate")

Displays the name of the lost reason, the text entered on the Change Prospect Status pop-up's Description field, and the date and time that the account status was last updated, separated by tabs for each prospect lost reason.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().LostReason()]

Displays the reason the selected prospect was lost, as selected on the Change Prospect Status pop-up's Reason field.

[Prospect().LostReason("\t$_Name\t$_Description\t$_CreateDate")]

Displays the name of the lost reason, the text entered on the Change Prospect Status pop-up's Description field, and the date and time that the account status was first assigned, separated by tabs for each prospect lost reason.

---

## Lower Case Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Lower-Case.htm

This function displays a text string in lowercase.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LowerCase()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[LowerCase("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[LowerCase("ToGgLe CaSe")]

Displays the text string in lowercase: toggle case.

### Script Examples

The following scripts show various ways the function can be used:

[System.LowerCase("National Holiday")]

Displays the text string in lowercase: national holiday.

[System.LowerCase(FullName)]

Displays zbornak, dorothy, given the selected tenant is named Dorothy Zbornak.

---
