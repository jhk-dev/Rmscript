# Rent Manager Script Functions (S–Z)

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Sales Month Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Sales-Month.htm

This function displays the most recent month with retail sales immediately preceding the calculated date for the selected commercial lease of the selected tenant.

Related Preferences

To view sales information, the Track tenant retail sales option must be enabled in Commercial (System Preferences).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().SalesMonth()]  Displays information found when you click Sales on the lease's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SalesMonth("AsOfDate","Format","MonthsToOffset")]

#### AsOfDate

Specify the date for which to examine the amount of sales. Rent Manager begins looking at the month immediately preceding this date and continues searching backward until it finds a month with sales.

[SalesMonth("12/15/2026")]

Displays the month preceding December 15, 2026 for which sales were entered for the first commercial lease listed for the current tenant.

#### Format

Select the format of the sales month.

[SalesMonth("","M")]

Displays the sales month as November 01.

The parameter values below display as follows:

| Parameter Value | Description |
| --- | --- |
| M | The sales month displays as November 01. |
| MM | The sales month displays as the two digit numeric value of the month, such as 11. |
| MMM | The sales month displays as a three digit abbreviation of the month, such as Nov. |
| MMMM | The sales month displays as the full written name of the month, such as November. |
| D | The sales day displays as the full written date, such as Tuesday, November 01, 2026. |
| ddd | The sales day displays as a three letter weekday abbreviation, such as Thu. |
| dddd | The sales Day displays as the full name of the weekday, such as Thursday. |
| Y | The sales year displays as the month and year, such as November, 2026. |
| yy | The sales year displays as the two digit year, such as 26. |
| yyyy | The sales year displays as the four digit year, such as 2026. |

#### MonthsToOffset

Specify the number of months before or after the AsOfDate for which to examine the amount of sales. Offset values may be positive (e.g., 3) or negative (e.g., -3).

[SalesMonth("","-2")]

Displays the most recent month with retail sales as of two months prior to today for the first commercial lease listed for the current tenant.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().SalesMonth("11/12/2026")]

Displays the most recent month with retail sales preceding November 12, 2026 for the first commercial lease listed for the current tenant.

[Tenant().Lease().SalesMonth("","","-4")]

Displays the most recent month with retail sales preceding four months ago for the first commercial lease listed for the current tenant.

[Tenant().Lease().SalesMonth("11/15/2026","","-4")]

Displays the most recent month with retail sales preceding four months before November 15, 2026 for the first commercial lease listed for the current tenant.

---

## Sales Year Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Sales-Year.htm

This function displays the year with retail sales immediately preceding the calculated date for the selected commercial lease of the selected tenant.

Related Preferences

To view sales information, the Track tenant retail sales option must be enabled in Commercial (System Preferences).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().SalesYear()]  Displays information found when you click Sales on the lease's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SalesYear("AsOfDate","Format","MonthsToOffset")]

#### AsOfDate

Specify the date for which to retrieve the retail sales. If no date is specified, today's date is used by default.

[SalesYear("12/15/2026")]

Displays the year preceding December 15, 2026, that sales were entered for the first commercial lease listed for the current tenant.

#### Format

Select the format of the sales year.

SalesYear("","yy")

Displays the sales year as a two-digit year.

The parameter values below display as follows:

| Parameter Value | Description |
| --- | --- |
| M | The sales month displays as the full written name of the month, followed by the first day of the month, such as November 01. |
| MM | The sales month displays as the two digit numeric value of the month, such as 11. |
| MMM | The sales month displays as a three digit abbreviation of the month, such as Nov. |
| MMMM | The sales month displays as the full written name of the month, such as November. |
| D | The sales day displays as the full written date, including the first day of the month, such as Tuesday, November 01, 2026. |
| ddd | The sales day displays as a three letter weekday abbreviation, such as Thu. |
| dddd | The sales day displays as the full name of the weekday, such as Thursday. |
| Y | The sales year displays as the month and year, such as November, 2026. |
| yy | The sales year displays as the two digit year, such as 26. |
| yyyy | The sales year displays as the four digit year, such as 2026. |

#### MonthsToOffset

Specify the number of months before or after the AsOfDate for which to examine the amount of sales. Offset values may be positive (e.g., 3) or negative (e.g., -3).

[SalesYear("","-2")]

Displays the most recent year with retail sales as of two months prior to today for the first commercial lease listed for the current tenant.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease(1).SalesYear()]

Displays the year for the most recent month with retail sales for the first additional commercial lease listed for the selected tenant.

[Tenant().Lease().SalesYear("11/12/2026")]

Displays the year of the most recent month with retail sales preceding November 12, 2026 for the first commercial lease listed for the selected tenant.

[Tenant().Lease().SalesYear("","-4")]

Displays the year of the most recent month with retail sales preceding four months ago for the first commercial lease listed for the selected tenant.

[Tenant().Lease().SalesYear("11/15/2026","-4")]

Displays the year of the most recent month with retail sales preceding four months before November 15, 2026, for the first commercial lease listed for the selected tenant.

---

## Sales Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Sales.htm

This function displays the sales total entered for the tenant's selected commercial lease for the month immediately preceding the specified or calculated date. If no retail sales exist for that month, Rent Manager continues looking at prior month(s) until it finds a month with sales data. If none is found, it returns a blank for this script.

Related Preferences

To view sales information, the Track tenant retail sales option must be enabled in Commercial (System Preferences).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().Sales()]  Displays information found click Sales on the lease's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Sales("AsOfDate","MonthsToOffset")]

#### AsOfDate

Specify the date for which to examine the amount of sales. Rent Manager begins looking at the month immediately preceding this date and continues searching backward until it finds a month with sales.

[Sales("12/15/2026")]

Retrieves the sales amount for the month preceding December 15, 2026 for the first commercial lease listed for the current tenant.

#### MonthsToOffset

Specify the number of months before or after the AsOfDate for which to examine the amount of sales. Offset values may be positive (e.g., 3) or negative (e.g., -3).

[Sales("","-2")]

Retrieves the sales amount for the month that is two months prior to today for the first commercial lease listed for the current tenant.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease(1).Sales()]

Displays the sales total entered for the most recent month with sales data for the first additional commercial lease listed for the selected tenant.

[Tenant().Lease().Sales("11/12/2026")]

Displays the sales total entered for the most recent month with sales data preceding 11/12/2026 for the first commercial lease listed for the selected tenant.

[Tenant().Lease().Sales("","-4")]

Displays the sales total entered for the most recent month with sales data preceding four months ago for the first commercial lease listed for the selected tenant.

[Tenant().Lease().Sales("12/15/2026","-4")]

Displays the sales total entered for the most recent month with sales data preceding four months before 12/15/2026 for the first commercial lease listed for the selected tenant.

---

## Scheduled Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Scheduled-Date.htm

This function displays the date entered in the Scheduled field on the selected issue. For issues assigned to a time block on the Maintenance Schedule, the start and end times of the assigned time block display.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().ScheduledDate()]  Displays information found in the Scheduled Date field on the Issue details page. If the issue has a time block assigned through the Maintenance Schedule feature, this function displays the date and the start and end times of the time block. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ScheduledDate("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[ScheduledDate("53")]

Displays the Scheduled date linked to service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().ScheduledDate()]

Displays the Scheduled Date entered for the first issue associated with the selected tenant.

If the issue has a time block assigned on the Maintenance Schedule, this function displays the date and the start and end times of the time block listed as Preferred on the issue associated with the selected tenant.

[ServiceManager().ScheduledDate("23")]

Displays the Scheduled Date entered on issue number 23.

If the issue has a time block assigned on the Maintenance Schedule, this function displays the date and the start and end times of the time block listed as Preferred on issue number 23.

---

## Security Deposit Charged Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Security-Deposit-Charged.htm

This function displays the total amount of security deposit charges for the selected entity as of a specified date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page for the financial property of the asset. |
| Owner | [Owner().SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page for all the owner's properties. |
| Partner | [Owner().Partner().SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page for all the properties of the partner who shares ownership with the selected owner. |
| Primary Owner | [Class().PrimaryOwner.SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page for all the primary owner's properties. |
| Property | [Property().SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page of the specified property. |
| Unit | [Unit().SecurityDepositCharged()]  Displays information found on the tenant's View Transactions page of the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SecurityDepositCharged("AsOfDate")]

Warning

The AsOfDate parameter listed below only applies to the function when it is used with the Owner, Partner, PrimaryOwner, Property, and Unit classes. If using this function with the FinancialProperty class, there are no available parameters.

#### AsOfDate

Specify the date for which to retrieve the security deposit charges. If no date is specified, today's date is used by default.

[SecurityDepositCharged("3/14/2026")]

Displays the amount of the security deposit charges as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().FinancialProperty.SecurityDepositCharged()]

Displays the total amount of security deposits charged to all tenants at the asset's financial property as of today's date.

[Owner().Partner().SecurityDepositCharged()]

Displays the total amount of security deposits charged to all tenants across all the properties of the partner who shares ownership with the selected owner as of today's date.

[Property().PrimaryOwner.SecurityDepositCharged()]

Displays the total amount of security deposits charged to all tenants across all the primary owner's properties as of today's date.

[Tenant().Property().Owner().SecurityDepositCharged()]

Displays the total amount of security deposit charges for all properties belonging to the first owner of the default property listed for the current tenant as of today's date.

[Tenant().Lease(1).Unit().SecurityDepositCharged("1/1/2026")]

Displays the total amount of security deposit charges for the unit of the first additional lease listed for the current tenant as of January 1, 2026.

---

## Security Deposit Held Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Security-Deposit-Held.htm

This function displays the amount of the security deposits held by the management company for the selected entity as of a specified date and/or for a specified unit.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.SecurityDepositHeld()]  Displays security deposit information found on the details page for tenants associated with the asset's financial property. |
| Lease | [Tenant().Lease().SecurityDepositHeld()]  Displays security deposit information found on the details page for the tenant associated with the specified lease. |
| Owner | [Owner().SecurityDepositHeld()]  Displays security deposit information found on the details page for the tenants associated with the owner's properties. |
| Partner | [Owner().Partner().SecurityDepositHeld()]  Displays security deposit information found on the details page of the tenants associated with the properties belonging to the partner who shares ownership with the selected owner. |
| Primary Owner | [Class().PrimaryOwner.SecurityDepositHeld()]  Displays security deposit information found on the details page for the tenants associated with the primary owner's properties. |
| Property | [Property().SecurityDepositHeld()]  Displays security deposit information found on the details page for tenants associated with the specified property. |
| Tenant | [Tenant().SecurityDepositHeld()]  Displays security deposit information found on the details page for the specified tenant. |
| Unit | [Unit().SecurityDepositHeld()]  Displays security deposit information found on the details page for the tenant(s) leasing the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SecurityDepositHeld("AsOfDate","UnitID")]

Warning

The UnitID parameter listed below applies only to the function when it is used with the Tenant class.

#### AsOfDate

Specify the date for which to retrieve the security deposits held. If no date is specified, today's date is used by default.

[SecurityDepositHeld("3/14/2026")]

Displays the amount of the security deposits held as of March 14, 2026.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[SecurityDepositHeld("","157")]

Displays the amount of the security deposits held with the system-generated account ID number 157 as of today.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().FinancialProperty.SecurityDepositHeld()]

Displays the amount of the security deposits held for the current tenants at the asset's financial property as of today's date.

[Owner().Partner().SecurityDepositHeld()]

Displays the amount of security deposits held for the current tenants across all the properties of the first listed partner who shares ownership with the selected owner as of today's date.

[Property().PrimaryOwner.SecurityDepositHeld()]

Displays the amount of security deposits held for the current tenants across all the primary owner's properties as of today's date.

[Tenant().Property().Owner().SecurityDepositHeld()]

Displays the amount of security deposits held for all properties belonging to the first owner of the tenant's default property as of today's date.

[Tenant().Lease(1).Unit.SecurityDepositHeld()]

Displays the amount of the security deposits held by the management company for the unit of the tenant's first additional lease listed as of today's date.

[Tenant().Lease().Property().Owner(1).SecurityDepositHeld("6/15/2026")]

Displays the amount of security deposits held for all properties belonging to the first additional owner of the property of the tenant's first lease listed as of June 15, 2026.

[Tenant().SecurityDepositHeld("1/1/2026","123")]

Displays the amount of security deposits held for the current tenant as of January 1, 2026, for the unit with system-generated account ID number 123, if that unit is associated with one of the tenant's leases. Otherwise, it displays 0.

---

## Security Deposit Received Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Security-Deposit-Received.htm

This function displays the total amount of security deposits received for the selected entity as of a specified date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenants at the asset's financial property. |
| Owner | [Owner().SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenants at all the owner's properties. |
| Partner | [Owner().Partner().SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenants at all the properties of the partner who shares ownership with the selected owner. |
| Primary Owner | [Class().PrimaryOwner.SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenants at all the primary owner's properties. |
| Property | [Property().SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenants at the specified property. |
| Unit | [Unit().SecurityDepositReceived()]  Displays security deposit information found on the View Transactions page of the tenant(s) in the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SecurityDepositReceived("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the security deposits received. If no date is specified, today's date is used by default.

[SecurityDepositReceived("1/1/2026")]

Displays the total amount of security deposits received as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().FinancialProperty.SecurityDepositReceived()]

Displays the total amount of security deposits received from current tenants at the asset's financial property.

[Owner().SecurityDepositReceived()]

Displays the total amount of security deposits received by all tenants across all of the owner's properties.

[Tenant().Property().Owner().SecurityDepositReceived()]

Displays the total amount of security deposits received for all properties belonging to the first owner of the default property listed for the current tenant as of today.

[Tenant().Lease().Property().Owner().SecurityDepositReceived()]

Displays the total amount of security deposits received for all properties belonging to the first owner of the property of the tenant's first lease listed as of today.

[Tenant().Lease(1).Property().Owner().SecurityDepositReceived("3/14/2026")]

Displays the total amount of security deposits received for all properties belonging to the first owner of the selected property of the tenant's first additional lease as of March 14, 2026.

[Tenant().Lease().Unit().SecurityDepositReceived("1/1/2026")]

Displays the total amount of security deposits received for the unit of the tenant's first lease listed as of January 1, 2026.

---

## Security Deposit Refunded Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Security-Deposit-Refunded.htm

This function displays the total amount of the security deposits refunded for the selected entity as of a specified date.

More Information

This value may not be equal to the value of all security deposits refunded to past tenants because it includes deposit funds that were allocated to outstanding tenant charges before a refund was completed.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenants at the financial property of the asset. |
| Owner | [Owner().SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenants at all the owner's properties. |
| Partner | [Owner().Partner().SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenants at all the properties of the partner who shares ownership with the selected owner. |
| Primary Owner | [Class().PrimaryOwner.SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenants at all the primary owner's properties. |
| Property | [Property().SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenants at the specified property. |
| Unit | [Unit().SecurityDepositRefunded()]  Displays security deposit information found on the Transactions tile of the tenant(s) in the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SecurityDepositRefunded("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the refunded security deposits. If no date is specified, today's date is used by default.

[SecurityDepositRefunded("3/14/2026")]

Displays the total amount of security deposits refunded as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().FinancialProperty.SecurityDepositRefunded()]

Displays the total amount of security deposits refunded to all tenants at the asset's financial property as of today's date.

[Owner().SecurityDepositRefunded()]

Displays the total amount of security deposits refunded to all tenants across all the owner's properties as of today's date.

[Owner().Partner().SecurityDepositRefunded()]

Displays the total amount of security deposits refunded to all tenants across all the properties of the partner who shares ownership with the selected owner as of today's date.

[Property().PrimaryOwner.SecurityDepositRefunded()]

Displays the total amount of security deposits refunded to all tenants across all the primary owner's properties as of today's date.

[Tenant().Property().Owner().SecurityDepositRefunded()]

Displays the total amount of security deposits refunded for all properties belonging to the first owner of the default property listed for the current tenant as of today's date.

[Tenant().Lease().Property().Owner().SecurityDepositRefunded()]

Displays the total amount of security deposits refunded for all properties belonging to the first owner of the property of the tenant's first lease listed as of today's date.

[Tenant().Lease(1).Property().Owner().SecurityDepositRefunded("6/15/2026")]

Displays the total amount of security deposits refunded for all properties belonging to the first owner of the selected property of the tenant's first additional lease as of June 15, 2026.

[Tenant().Lease().Unit().SecurityDepositRefunded("1/1/2026")]

Displays the total amount of security deposits refunded for the unit of the tenant's first lease listed as of January 1, 2026.

---

## Set Adjustment Filter Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Set-Adjustment-Filter.htm

This function filters CAM expense adjustment items associated with the selected entity based on the assigned parameter values. The CAMExpenseAdjustment functions that are used after this script retrieve values based on the parameter filters set in the SetAdjustmentFilter function and determine what output to display based on that information.

If this function is run again with different parameters, any following CAMExpenseAdjustment functions are run again based on the new parameter filters. If this function is run again with no parameters, all filters are removed for examining any adjustment item scripts that follow.

This function is useful for establishing filter parameters in one location that are then applied to multiple CAMExpenseAdjustment scripts that follow so that you don't have to establish the same parameters for every single CAMExpenseAdjustment function.

More Information

This function is used in conjunction with any functions that follow the CAMExpenseAdjustment class. This function must be run first in your scripting to compile the data set as defined by your parameters, but does not directly display any output. For a list of all CAMExpenseAdjustment functions, refer to CAM Expense Adjustment Class (Script).

Any Lease class or CAMExpenseAdjustment class indexes must be established on the functions that follow, as the SetAdjustmentFilter class filters only by the function's parameters.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter()]  Examines information found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SetAdjustmentFilter("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustments. If no date is specified, the function defaults to the beginning of time.

[SetAdjustmentFilter("12/31/2026")]

All following CAMExpenseAdjustment function scripts display information from the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustments. If no date is specified, the function defaults to the end of time.

[SetAdjustmentFilter("","12/31/2026")]

All following CAMExpenseAdjustment function scripts display information from the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustments.

[SetAdjustmentFilter("","","5101")]

All following CAMExpenseAdjustment function scripts display information from the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-Time CAM expense adjustments.

[SetAdjustmentFilter("","","","One-Time")]

All following CAMExpenseAdjustment function scripts display information from the one-time expense adjustment with the earliest date.

[SetAdjustmentFilter("","","","Amortization")]

All following CAMExpenseAdjustment function scripts display information from the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[SetAdjustmentFilter("","","","","14")]

If it is a one-time adjustment, all following CAMExpenseAdjustment function scripts display information from expense adjustment number 14.

If it is an amortization adjustment, all following CAMExpenseAdjustment function scripts display information from the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used. These examples do not generate output, but collect data for the CAMExpenseAdjustment functions that follow them.

[Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter()]

Removes any filters to the adjustment function scripts that follow.

[Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter("01/01/2026", "12/31/2026", "", "One-Time")]

Filters following adjustment scripts to display information from the one-time CAM expense adjustment with the earliest date in the year 2026.

[Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter("","","","Amortization")]

Filters following adjustment scripts to display information from the amortization-type CAM expense adjustment with the earliest date.

[Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter("","","","","20")]

Filters following adjustment scripts to display information from CAM expense adjustment number 20.

---

## Set History Filter Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Set-History-Filter.htm

This function filters history items associated with the selected entity based on the assigned parameter values. This result is reused until the function is run again with different parameters. If the function is run again with no parameters, all filters are removed for examining history items.

For most entities (such as tenants, units, and so on), this information can be found by going to the entity's details page, then in the History/Notes tile header, click .

More Information

This function is used in conjunction with the Note Function (Script) and History Count Function (Script) functions. This function must be run first in your scripting to compile the data set as defined by your parameters, but does not display this data in output. Then, the Note and HistoryCount scripts are used to retrieve selected values from that data and determines what output to display.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().SetHistoryFilter()]  Examines information found on the asset's History/Notes page. |
| Eviction | [Tenant().Eviction().SetHistoryFilter()]  On a tenant's Evictions tile, click to view the Eviction pop-up. This script examines information found on the Eviction Notes tile. |
| Home | [Class().Home().SetHistoryFilter()]  Examines information found on the home-type asset's History/Notes page. |
| Job | [Job().SetHistoryFilter()]  Examines information found on the job's History/Notes page. |
| Owner | [Owner().SetHistoryFilter()]  Examines information found on the owner's History/Notes page. |
| Owner Prospect | [OwnerProspect().SetHistoryFilter()]  Examines information found on the owner prospect's History/Notes page. |
| Primary Owner | [Class().PrimaryOwner.SetHistoryFilter()]  For the owner set as the property's primary owner, this script examines information found on the owner's History/Notes pop-up. |
| Property | [Property().SetHistoryFilter()]  Examines information found on the property's History/Notes page. |
| Service Manager | [ServiceManager().SetHistoryFilter()]  Examines information found on the issue's History/Notes page. |
| Tenant | [Tenant().SetHistoryFilter()]  Examines information found on the tenant's History/Notes page. |
| Unit | [Unit().SetHistoryFilter()]  Examines information found on the unit's History/Notes page. |
| Vendor | [Class().Vendor().SetHistoryFilter()]  Examines information found on the vendor's History/Notes page. |
| Violation | [Violation().SetHistoryFilter()]  Examines information found on the violation's History/Notes page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SetHistoryFilter("Category", "Type", "FromDate", "ToDate", "Level", "ExcludedCategories", "ExcludedTypes")]

Warning

The Level parameter listed below applies to the function only when it is used with the Tenant, Asset, Home, Owner Prospect, Service Manager, Unit, Job, or Violation classes. If using this function with the Owner, Primary Owner, or Vendor classes, there is no Level parameter.

#### Category

Display the number of history items with this category assigned.

[SetHistoryFilter("Complaints")]

Selects the history items with the category Complaints assigned.

#### Type

Select the history items with this type.

The following values may be used in the Type parameter:

| History Type | Value |
| --- | --- |
| Appointments | [SetHistoryFilter("","Appointment")]  Selects the history items with the type Appointment.  Only appointments for the user generating the script are counted. |
| Call | [SetHistoryFilter("","Call")]  Selects the history items with the type Call. |
| Email - Note | [SetHistoryFilter("","Email")]  Selects the history items with the type Email - Note. |
| Email - Sent/Received | [SetHistoryFilter("","SentEmail")]  Selects the history items with the type Email - Sent/Received. |
| Eviction Stage | [SetHistoryFilter("","EvictionStage")]  Selects the history items with the type Eviction Stage. |
| Note | [SetHistoryFilter("","Note")]  Selects the history items with the type Note. |
| OWA Files | [SetHistoryFilter("","OWAFile")]  Selects the history items with the type OWA File. |
| Phone Broadcast | [SetHistoryFilter("","PhoneBroadcast")]  Selects the history items with the type Phone Broadcast. |
| rmVoIP | [SetHistoryFilter("","NDT")]  Selects the history items with the type rmVoIP. |
| System | [SetHistoryFilter("","System")]  Selects the history items with the type System. |
| Task | [SetHistoryFilter("","Task")]  Selects the history items with the type Task. |
| Text Messages | [SetHistoryFilter("","TextMessages")]  Selects the history items with the type Text Messages. |
| Visit | [SetHistoryFilter("","Visit")]  Selects the history items with the type Visit. |
| Web Conversation | [SetHistoryFilter("","CompletedWebConversations")]  Selects the history items with the type Web Conversation. |

#### FromDate

Select only history items dated on or after this date. If no date is specified, the function uses the beginning of time.

[SetHistoryFilter("","","5/4/2026")]

Select the history items posted on or after May 4, 2026.

#### ToDate

Select only history items dated on or before this date. If no date is specified, the function uses the end of time.

[SetHistoryFilter("","","","12/6/2026")]

Select the history items posted on or before December 6, 2026.

#### Level

Specify the entity type(s) of the history item to examine. Each level should be separated by a comma.

[SetHistoryFilter("","","","","Unit,Prop")]

Selects only the unit and property history items.

#### ExcludedCategories

Exclude the history items with this category assigned. Each excluded category should be separated with a comma.

[SetHistoryFilter("","","","","","Complaints,Legal")]

Selects history items excluding those with the categories of Complaints or Legal.

#### ExcludedTypes

Exclude the history items with this type assigned. Each excluded type should be separated with a comma.

[SetHistoryFilter("","","","","","","System,Email")]

Selects history items excluding those with the types of System or Email - Note.

More Information

The history/note types that you can enter for exclusion are the same as the types listed in the table for the Type parameter above.

### Script Examples

The following scripts show various ways the function can be used. These examples do not generate output, but collect data for the Note and HistoryCount functions.

[Violation().SetHistoryFilter()]

Removes any filters to the history items associated with the selected violation.

[Tenant().Lease().Unit().SetHistoryFilter("Complaints")]

Filters history items associated with the unit of the tenant's first listed lease to include only items with the category Complaints.

[Tenant().SetHistoryFilter("","Call","01/01/2026","12/31/2026")]

Filters history items associated with the selected tenant to include only items of the Call type created during the year 2026.

[Property().SetHistoryFilter("","","01/01/2026","12/31/2026,"","Social")]

Filters history items associated with the selected property for the year 2026, excluding the category Social.

[Owner().SetHistoryFilter("","","1/1/2026","","Social")]

Filters history items associated with the selected owner posted on or after January 1, 2026, excluding the category Social.

[Tenant().Eviction().SetHistoryFilter()]

Removes any filters to the history/note items associated with the selected eviction.

---

## Set Script Invalid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Set-Script-Invalid.htm

This function controls the output of the letter template in which it appears. If the Value parameter is set to True, the letter does not generate. This applies when the letter is an individual document or as part of a document packet or letter batch.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.SetScriptInvalid()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SetScriptInvalid("Value")]

#### Value

Set to True to prevent a letter from generating or False to generate a letter.

[SetScriptInvaild("True")]

This prevents the letter from generating.

### Script Examples

The following scripts show various ways the function can be used:

[System.SetScriptInvalid("True")]

If this function is included in a letter template, the True value prevents that letter from being generated.

[System.If(Property.Name()=="Buckeye Hall",System.SetScriptInvalid("True"),"")]

If this script is included in a tenant letter template, it prevents the letter from being generated to any tenant that is associated with the property named Buckeye Hall.

---

## Signature On File Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Signature-on-File.htm

This function displays whether the service issue has the Signature on File option checked. The function displays True if the option is checked and False if it is not checked.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().SignatureOnFile()]  Displays information found in the Issue Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SignatureOnFile("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[SignatureOnFile("31")]

Displays True or False depending on whether the Signature on File option is checked on service issue number 31.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().SignatureOnFile()]

Displays True if the first service issue associated with the unit has the Signature on File option checked and False if the option is not checked.

[Tenant().ServiceManager().SignatureOnFile("103")]

Displays True if the Signature on File option is checked in service issue number 103 and False if the option is not checked.

---

## Site Classification Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Site-Classification-Count.htm

The SiteClassificationCount function displays the total number of Rent Manager-generated site classifications that have been assigned to a unit.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Class().Unit().SiteClassificationCount()]  Displays the number of site classifications associated with the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SiteClassificationCount("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine the unit's site classification count. If no date is specified, the function uses the beginning of time.

[SiteClassificationCount("5/29/2026")]

Displays the number of site classifications assigned to the unit on or after May 29, 2026.

#### ToDate

Specify the date on or before which to examine the unit's site classification count. If no date is specified, the function uses the end of time.

[SiteClassificationCount("","11/21/2026")]

Displays the number of site classifications assigned to the unit on or before November 21, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().SiteClassificationCount("1/1/2026","12/31/2026")]

Displays the number of site classifications assigned to the unit for the 2026 calendar year.

[Unit().SiteClassificationCount("",System.Date)]

Displays the number of site classifications assigned to the unit from the beginning of time until the current date.

---

## Site Classification List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Site-Classification-List.htm

This function can be used with the Unit class to display a list of site classifications for a unit, or a list of site classifications in a date range. Site classifications are determined by the site's legal owner, whether the site can be rented, the occupancy status, and the type of asset(s) and/or resident-owned RV present at that site.

This script returns data only from units associated with properties that have a Property Type of Manufactured Housing. The unit's site classification can be found on the unit's details page on the scoreboard.

| Class | Syntax |
| --- | --- |
| Unit | [Class().Unit().SiteClassificationList()]  Displays the list of site classifications assigned to the unit, as shown on the unit's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SiteClassificationList("FromDate","ToDate","Format")

#### FromDate

Specify the start date to use when examining site classifications. If no date is specified, the function uses the beginning of time.

[SiteClassificationList("1/5/2026")]

Displays the list of site classifications that applied to the unit from January 5, 2026 and on.

#### ToDate

Specify the ending date to use when examining site classifications. If no date is specified, the function uses the end of time.

[SiteClassificationList("","1/5/2026")]

Displays the list of site classifications that applied to the unit since the beginning of time until January 5, 2026.

#### Format

List details of the site classification using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

#### Default Format

If no custom format is specified, Rent Manager's default formatting displays the site classification name, the date the classification first applied, and the date on which the classification ended.

"$_Name\t$_FromDate\t$_ToDate"

#### Variables

The following variables can be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Duration | Displays the number of days the unit has spent in this site classification. |
| $_FromDate | Displays the date this unit was first associated with this site classification. |
| $_Name | Displays the name of the site classification, as shown on the unit's details page.  If there is no homeowner status assigned to the unit to determine a site classification, <Unassigned Homeowner Status> displays. |
| $_ToDate | Displays the last date this unit was still associated with the site classification before it changed. If there are no future classifications, this output displays blank. |

[SiteClassificationList("","","$_Name\t$_Duration")]

Displays a list with a customized output that shows the current site classification's name and how long it's been assigned to that classification.

### Script Examples

The following scripts show various ways the function can be used:

[Unit.SiteClassificationList("5/10/2026")]

Displays a list of the unit's assigned site classifications since May 10, 2026.

[Unit.SiteClassificationList("2/12/2026","10/20/2026")]

Displays a list of the unit's assigned site classifications from January 12, 2026 through October 20, 2026.

[Tenant().Lease(1).Unit.SiteClassificationList()]

Displays a list of the site classifications for the unit associated with the tenant's first additional lease.

[Unit.SiteClassificationList("","","$_Name\t$_FromDate\t$_Duration")]

Displays a customized output that shows a list of the unit's site classifications, including the classification name, the day the current classification first applied, and how long the unit has been assigned to that classification.

Community Owned - Occupied 7/11/2026 112  
Community Owned - Vacant 10/31/2026 20  
Abandoned - Community Owned - 11/20/2026 55

---

## Site Classification Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Site-Classification.htm

This function can be used with the Unit class to display a unit's current site classification, or the site classification as of a certain date. Site classifications are determined by the site's legal owner, whether the site can be rented, the occupancy status, and the type of asset(s) and/or resident-owned RV present at that site.

This script returns data only from units associated with properties that have a Property Type of Manufactured Housing. The unit's site classification can be found on the unit's details page on the scoreboard.

| Class | Syntax |
| --- | --- |
| Unit | [Class().Unit().SiteClassification()]  Displays the site classification assigned to the unit, as shown on the unit's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[SiteClassification("AsOfDate","Format","Index")]

#### AsOfDate

Specify the as of date to use when examining site classifications. If no date is specified, the function uses the current date.

[SiteClassification("1/5/2026")]

Displays the site classification that applied to the unit on January 5, 2026.

#### Format

List details of the site classification using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays only the site classification name.

"$_Name"

Variables

The following variables can be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Duration | Displays the number of days the unit has spent in this site classification. |
| $_FromDate | Displays the date this unit was first associated with this site classification. |
| $_Name | Displays the name of the site classification, as shown on the unit's details page. |
| $_ToDate | Displays the last date this unit was still associated with the site classification before it changed. If there are no future classifications, this output displays blank. |

[SiteClassification("","$_Name\t$_Duration")]

Displays a new line with a customized output that shows the current site classification's name and how long it's been assigned to that classification.

#### Index

Select the site classification to examine. The classification the unit was most recently assigned to has an index value of 0, the second most recent classification has an index value of 1, and so on. If no Index parameter is specified, the index defaults to 0.

Warning

A custom format must be specified in the Format parameter for indexed site classification information to display. Additionally, if a value is entered for the AsOfDate parameter, the Index parameter is not examined.

[SiteClassification("","$_Name\t$_ToDate",1)]

Displays the second most recent site classification that applied to the unit and the date that the classification changed.

### Script Examples

The following scripts show various ways the function can be used:

[Unit.SiteClassification("5/10/2026")]

Displays the unit's assigned site classification as of May 10, 2026.

[Tenant().Lease(1).Unit.SiteClassification()]

Displays the current site classification for the unit associated with the tenant's first additional lease.

[Unit.SiteClassification("","$_Name\t$_ToDate",2)]

Displays the third most recent site classification that applied to the unit, the date the classification first applied, and the date that the classification changed.

Vacant Lot 1/31/2026

[Unit.SiteClassification("","$_Name\t$_FromDate\t$_Duration")]

Displays a customized output that shows the site classification's name, the day the current classification first applied, and how long the unit has been assigned to that classification.

Community Owned - Occupied 7/11/2026 112

---

## Stage Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Stage-Count.htm

This function is used in two different ways depending on which class precedes it.

- If used with the Violation class, the function displays the number of stages defined for the selected violation.
- If used with the Prospect class, this function displays the stage number of the selected prospect as they progress through the leasing process.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.StageCount()]  Displays how many times the Prospect Stage has progressed on the prospect's details page. |
| Violation | [Violation().StageCount]  Displays the number of stages on the View Stages page for the selected violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[StageCount("FromDate","ToDate")]

Warning

The FromDate and ToDate parameters listed below only apply to the function when it is used with the Prospect class. If using this function with the Violation class, there are no available parameters.

#### FromDate

Specify the date on or after which to examine the stage count. If no date is specified, the function uses today's date.

[StageCount("1/1/2026")]

Displays the stage number of the selected prospect on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine the stage count. If no date is specified, the function uses today's date.

[StageCount("","6/1/2026")]

Displays the stage number of the selected prospect on or before June 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Violation().StageCount]

Displays the number of stages defined for the selected violation.

[Tenant().Violation(1).StageCount]

Displays the number of stages defined for the selected tenant's second most recent violation.

[Unit().Violation(ViolationCount-1).StageCount]

Displays the number of stages defined for the oldest violation of the selected unit.

[Prospect.StageCount("3/14/2026")]

Displays the stage number of the selected prospect on or after March 14, 2026.

---

## Stage List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Stage-List.htm

This function displays a list of stages defined for the selected prospect. Prospect stages allow you to track the progression of a prospect through the leasing process and filter and report on prospects assigned to those stages.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.StageList()]  Displays the history of the prospect's Prospect Stage that has been on the prospect's Lead Information tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[StageList("StageIndex","FromDate","ToDate","Format")]

#### StageIndex

Specify the prospect stage to display. By default, the description, date, and time for all stages that have been entered on the selected prospect's account display.

[StageList("1")]

Displays the description, date, and time of the second most recent stage in the leasing process of the selected prospect.

#### FromDate

Specify the date on or after which to examine the prospect's stage(s). If no date is specified, the function uses the beginning of time.

[StageList("","3/19/2026")]

Displays the description, date, and time of the stage(s) defined for the selected prospect on or after March 19, 2026.

#### ToDate

Specify the date on or before which to examine the prospect's stage(s). If no date is specified, the function uses the end of time.

[StageList("","","4/21/2026")]

Displays the description, date, and time of the stage(s) defined for the selected prospect on or before April 21, 2026.

#### Format

List details of each stage using a special format sequence.

- Use \t to insert a tab.
- Use \n to insert a new line.

Default Format

If no fields are specified, Rent Manager's default formatting displays the stage Name, Description, FromDate, and ToDate separated by tabs:

"$_Name\t$_Description\t$_FromDate\t$_ToDate\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_Name | Displays the name of the stage. |
| $_Description | Displays the description of the stage. |
| $_FromDate | Displays the date and time on which the stage was defined for the prospect. |
| $_ToDate | Displays the date and time the stage was changed for the prospect. |
| $_CreateUser | Displays the Rent Manager username of the person who added the stage. |
| $_CreateDate | Displays the date and time the stage was created. |
| $_UpdateUser | Displays the Rent Manager username of the person who edited the stage. |
| $_UpdateDate | Displays the date and time the stage was edited. |

StageList("","","","$_Name\t$_UpdateUser\t$_UpdateDate\n")

Displays a new line with a customized list of the stage name, update username, and update date and time, separated by a tab for each stage.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.StageList()]

Displays the description, date, and time for the stage(s) defined for the selected prospect.

[Prospect.StageList("2")]

Displays the description, date, and time of the third most recent stage in the leasing process for the selected prospect.

[Prospect.StageList("","1/1/2026","12/31/2026")]

Displays the description, date, and time for the stage(s) defined for the selected prospect from January 1, 2026 through December 31, 2026.

[Prospect.StageList("1", "", "", "$_Name\t$_Description\t$_UpdateUser\t$_UpdateDate\n")]

Displays the name, description, user who updated the stage, and the date and time of the update (separated by tabs) for the second most recent stage in the leasing process for the selected prospect.

---

## Start Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Start-Date.htm

This function displays the first period adjustment date of a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

More Information

This function is used primarily for amortization-type CAM expense adjustments, which have multiple periods with ascending dates. For one time–type adjustments, this script functions the same as the AdjustmentDate function. For more information, refer to Adjustment Date Function (Script).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().StartDate()]  Displays the first period date of the adjustment found on an amortized CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[StartDate("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine first period CAM adjustment dates. If no date is specified, the function defaults to the beginning of time.

[StartDate("12/31/2026")]

Displays the first period adjustment date of an amortized expense adjustment, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine first period CAM adjustment dates. If no date is specified, the function defaults to the end of time.

[StartDate("","12/31/2026")]

Displays the first period adjustment date of an amortization expense adjustment, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine first period CAM adjustment dates.

[StartDate("","","5101")]

Displays the first period adjustment date of the amortization expense adjustment that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[StartDate("","","","One-time")]

Displays the adjustment date of the one-time expense adjustment.

[StartDate("","","","Amortization")]

Displays the first period adjustment date of the amortization expense adjustment.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[StartDate("","","","","14")]

If it is a one-time adjustment, displays the date of expense adjustment number 14.

If it is an amortization adjustment, displays the first period adjustment date of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().StartDate("01/01/2026", "12/31/2026", "", "Amortization")]

Displays the first period adjustment date of the amortization CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().StartDate("06/30/2026")]

Displays the first period adjustment date of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).StartDate()]

Displays the first period adjustment date of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).StartDate("","","","Amortization")]

Displays the first period adjustment date of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().StartDate("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the first period adjustment date of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).StartDate("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the date of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Status History Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Status-History-Count.htm

This function displays the number of current and past statuses for the specified entity based on the parameters selected.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().StatusHistoryCount()]  Displays information found on the Asset Status History tile. |
| Home | [Class().Home().StatusHistoryCount()]  Displays information found on the Asset Status History tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[StatusHistoryCount("AssetID")]

#### AssetID

Specify the system-generated asset ID number you wish to examine. If no asset ID is specified, Rent Manager defaults to using the ID of the asset selected before running the script.

[StatusHistoryCount("710")]

Displays the number of statuses for the asset with ID number 710.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().StatusHistoryCount()]

Displays the number of current and past statuses for the tenant's first home-type asset.

[Asset().StatusHistoryCount("310")]

Displays the number of current and past statuses for the asset with the system-generated ID number 310.

---

## Status History Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Status-History.htm

This function displays the history of the selected asset's statuses based on the parameters specified.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().StatusHistory()]  Displays information found on the View Asset Status page. |
| Home | [Class().Home().StatusHistory()]  Displays information found on the View Asset Status page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[StatusHistory("AssetID","StatusIndex","FromDate","ToDate","Format")]

#### AssetID

Specify the system-generated asset ID number you wish to examine. If no asset ID is specified, Rent Manager defaults to using the ID of the asset selected before running the script.

[StatusHistory("710")]

Displays status history for the asset with ID number 710.

#### StatusIndex

Displays a specific line item in the status history. The oldest item in the status history has an index value of 0, the second item has an index value of 1, and so on.

[StatusHistory("","1")]

Displays the first additional status history line item for the selected asset.

#### FromDate

Specify the date on or after which to examine status history. If no date is specified, the function uses the beginning of time.

[StatusHistory("","","5/4/2026")]

Displays the status history for the asset from May 4, 2026 or after.

#### ToDate

Specify the date on or before which to examine status history. If no date is specified, the function uses the end of time.

[StatusHistory("","","","12/6/2026")]

Displays the status history for the asset from December 6, 2026 or before.

#### Format

List details of each status history item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the status, from date, and to date variables, separated by tabs:

"\t$_Status\t$_Description\t$_FromDate\t$_ToDate\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_Comment | Displays the Comment on the asset status on the Asset Status History tile. |
| $_CreateDate | Displays the date and time that the status was assigned. |
| $_CreateUser | Displays the username of the Rent Manager user who assigned the specified status. |
| $_Description | Displays the Description of the status. |
| $_Duration | Displays the amount of time the asset spent in the current status. If the status is currently active, this output is blank. |
| $_FromDate | Displays the date and time the selected status began, as shown in the Date field on the Asset Status History tile. |
| $_Status | Displays the name of the selected status. |
| $_ToDate | Displays the date and time the selected status ended. If the status is currently active, this output is blank. |
| $_UpdateDate | Displays the date on which this status for the asset was last updated. |
| $_UpdateUser | Displays the username of the Rent Manager user who last updated the status. |

StatusHistory("","","","","\t$_Status\t$_Description\t$_Duration\n")

Displays a new line with a customized list of the asset status, its description, and the length of time the status was selected for the asset, separated by tabs for each status history item.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().StatusHistory()]

Displays all status history items for the tenant's first listed home-type asset.

[Asset().StatusHistory("310")]

Displays all status history items for the asset with the system-generated ID number 310.

[Asset().StatusHistory("310","1")]

Displays the second oldest status history item for the asset with the system-generated ID number 310.

[Tenant().Asset().StatusHistory("","","1/1/2026","12/31/2026")]

Displays status history items dated from January 1, 2026 through December 31, 2026 for the selected tenant's first listed asset.

[Asset().StatusHistory("","","","","\$_FromDate\t$_ToDate\t$_Duration\n")]

Displays a new line with a customized list of the date the asset status began, date the asset status was ended, and the amount of time spent in that asset status for each status history item for the selected asset.

The output displays as shown below:

---

## Status Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Status.htm

This function displays the status for the specified entity based on the parameters selected.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Owner Prospect | [OwnerProspect().Status]  Displays information found on the owner prospect's details page. |
| Prospect | [Prospect.Status]  Displays information found on the prospect's details page. |
| Renewal Offer | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Status]  Displays information found on the tenant's details page for the selected renewal offer.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant. |
| Service Manager | [ServiceManager().Status()]  Displays information found on the service issue's details page. |
| Tenant | [Tenant().Status]  Displays information found on the selected tenant's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Status("ServiceIssueID")]

Warning

The ServiceIssueID parameter listed below only applies to the function when it is used with the ServiceManager class. If using this function with any other class, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue #. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[ServiceManager().Status("53")]

Displays the Status of service issue # 53.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Status]

Displays whether the selected tenant is a Past tenant, Current tenant, or Future tenant.

[Tenant().ServiceManager().Status()]

Displays the Status of the first service issue associated with the selected tenant.

[Property().Asset(1).Status]

Displays the current Status of the second asset listed alphabetically for the current property.

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Status]

Displays the Status of the tenant's most recent renewal offer.

---

## Tenant Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Tenant-Count.htm

This function displays the total number of current, past, and future tenants associated with the selected property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.TenantCount()]  Displays information found on the Occupancy tile of each unit at the financial property of a selected asset. |
| Property | [Property().TenantCount()]  Displays information found on the Occupancy tile of each unit at the property. |
| Tenant | [Tenant().Unit().TenantCount()]  Displays information found on the Occupancy tile of the unit associated with the selected tenant. |
| Unit | [Unit().TenantCount()]  Displays information found on the Occupancy tile of the selected unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TenantCount("FromDate","TenantType")]

#### FromDate

Specify the date on or after which to examine the tenant count. If no date is specified, the function uses the beginning of time.

[TenantCount("1/1/2026")]

Displays the total number of current, past, and future tenants on or after January 1, 2026.

#### TenantType

Specify the type of tenant (Current, Past, or Future) to examine. If no parameter is specified, the function examines all tenant types.

[TenantCount("","Current")]

Displays the total number of tenants with the tenant type Current at the selected property.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().FinancialProperty.TenantCount()]

Displays the total number of current, past, and future tenants at the asset's financial property.

[Property().TenantCount("5/1/2026")]

Displays the total number of current, past, and future tenants on or after May 1, 2026 at the selected property.

[Property().TenantCount("1/1/2026","Past")]

Displays the total number of tenants with the tenant type Past on or after January 1, 2026 at the selected property.

---

## Tenant Note Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Tenant-Note.htm

This function displays the tenant note on a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().TenantNote()]  Displays the tenant note for the adjustment, found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TenantNote("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment tenant notes. If no date is specified, the function defaults to the beginning of time.

[TenantNote("12/31/2026")]

Displays the tenant note of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment tenant notes. If no date is specified, the function defaults to the end of time.

[TenantNote("","12/31/2026")]

Displays the tenant note of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment tenant notes.

[TenantNote("","","5101")]

Displays the tenant note of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[TenantNote("","","","One-time")]

Displays the tenant note of the one-time expense adjustment with the earliest date.

[TenantNote("","","","Amortization")]

Displays the tenant note of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[TenantNote("","","","","14")]

If it is a one-time adjustment, displays the tenant note of expense adjustment number 14.

If it is an amortization adjustment, displays the tenant note of the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().TenantNote("01/01/2026", "12/31/2026", "", "One-time")]

Displays the tenant note of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().TenantNote("06/30/2026")]

Displays the tenant note of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment().TenantNote()]

Displays the tenant note of the CAM expense adjustment with the earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).TenantNote()]

Displays the tenant note of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).TenantNote("","","","Amortization")]

Displays the tenant note of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().TenantNote("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the tenant note of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).TenantNote("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the tenant note of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Time Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Time.htm

This function displays the current system time in the specified format.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Time()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Time("Format")]

#### Format

Enter combinations of these options to specify how the time is formatted. You may also include a colon as a literal (static) character.

By default, the system time formats as Hh:Nn am/pm.

| Parameter Value | Description |
| --- | --- |
| H | Hour, twelve-hour format, no leading zero |
| Hh | Hour, twelve-hour format, with leading zero |
| h | Hour, twenty-four-hour format, no leading zero |
| hh | Hour, twenty-four-hour format, with leading zero |
| N | Minute, no leading zero |
| Nn | Minute, with leading zero |
| s | Seconds, no leading zero |
| ss | Seconds, with leading zero |
| AM/PM | AM/PM in upper case |
| am/pm | am/pm in lower case |
| a.m./p.m. | a.m./p.m. in lower case |
| A/P | A/P in upper case |
| a/p | a/p in lower case |
| AMPM | Use system to determine am/pm |

### Script Examples

The following scripts show various ways the function can be used:

[System.Time()]

Displays the current time in the system default format of Hh:Nn am/pm: 04:05pm.

[System.Time("H:Nn am/pm")]

Displays 4:05 pm.

[System.Time("hh:Nn")]

Displays 16:05.

---

## Title Status History Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Title-Status-History.htm

This function displays the history of the selected asset's title status(es) based on the parameters specified. The history is based on the time and date on which the asset's title status was changed and then saved.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().TitleStatusHistory()]  Displays information found on the asset's details page. |
| Home | [Class().Home().TitleStatusHistory()]  Displays information found on the home-type asset's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TitleStatusHistory("AssetID","TitleStatusIndex","FromDate","ToDate","Format")]

#### AssetID

Specify the system-generated asset ID number you wish to examine. If no asset ID is specified, Rent Manager defaults to using the ID of the asset selected before running the script.

[TitleStatusHistory("710")]

Displays title status history for the asset with ID number 710.

#### TitleStatusIndex

Displays a specific line item in the title status history. The second oldest item in the title status history has an index value of 0, the second item has an index value of 1, and so on.

[TitleStatusHistory("","1")]

Displays the second oldest title status assigned to the selected asset.

#### FromDate

Specify the date on or after which to examine title status history. If no date is specified, the function uses the beginning of time.

[TitleStatusHistory("","","5/4/2026")]

Displays the history of title statuses for the asset from May 4, 2026 or after.

#### ToDate

Specify the date on or before which to examine title status history. If no date is specified, the function uses the end of time.

[TitleStatusHistory("","","","12/6/2026")]

Displays the history of title statuses for the asset on December 6, 2026 or before.

#### Format

List details of each title status history item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the title status, from date, and to date variables separated by tabs:

"\t$_Status\t$_FromDate\t$_ToDate\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date on which this title status was created and saved on the Asset Title Statuses page. |
| $_CreateUser | Displays the user who first created and saved this title status in the Asset Title Statuses page. |
| $_Description | Displays the Description of the title status. |
| $_Duration | Displays the number of days, hours, and minutes the title status has been selected on the asset's details page.  If the stage is currently active, this displays as blank. |
| $_FromDate | Displays the date the title status was selected and saved on the asset's details page. |
| $_Status | Displays the name of the selected Title Status for the title status history item. |
| $_ToDate | Displays the date the title status was removed or changed and saved on the asset's details page. |
| $_UpdateDate | Displays the date on which this title status was last updated and saved in the Asset Title Statuses page. |
| $_UpdateUser | Displays the user who last updated and saved this title status in the Asset Title Statuses page. |

TitleStatusHistory("","","","","\t$_Status\t$_Description\t$_Duration\n")

Displays a new line with a customized list of the title status, its description, and the length of time the status was selected for the asset, separated by tabs for each title status history item.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Home().TitleStatusHistory()]

Displays the history of title statuses that have been assigned to the tenant's first-listed home-type asset.

[Asset().TitleStatusHistory("310")]

Displays the history of title statuses that have been assigned to the asset with the system-generated ID number 310.

[Asset().TitleStatusHistory("310","1")]

Displays the second oldest title status assigned to the asset with the system-generated ID number 310.

[Tenant().Asset().TitleStatusHistory("","","1/1/2026","12/31/2026")]

Displays the history of title statuses dated from January 1, 2026 through December 31, 2026 for the selected tenant's first-listed asset.

[Asset().TitleStatusHistory("","","","","$_CreateDate\t$_CreateUser\t$_Status\n")]

Displays a new line with a customized list of the date the title status was created, the user who created the title status, and the name of each title status history item for the selected asset.

The output displays as shown below:

---

## Title Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Title.htm

This function displays the text entered in the Title field on the Service Manager Issues details page. This is a brief, one-line summary to act as the title of the service issue.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Title()]  Displays information found on the Service Manager Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Title("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Title("53")]

Displays the text in the Title field of service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().Title()]

Displays the text entered in the Title field of the first service issue associated with the selected tenant.

[ServiceManager().Title("53")]

Displays the text entered in the Title field on service issue number 53.

---

## Total Accounts Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Accounts.htm

This function displays the number of tenant accounts associated with the selected unit as of a specified date.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().TotalAccounts()]  Displays information found on the Occupancy tile on the Unit details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalAccounts("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the number of accounts.

If no date is specified, today's date is used by default.

[TotalAccounts("12/15/2026")]

Displays the total number of tenant accounts associated with the unit as of December 15, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().TotalAccounts()]

Displays the number of accounts for the unit of the first lease listed for the current tenant as of today.

[Tenant().Lease(1).Unit().TotalAccounts()]

Displays the number of accounts for the unit of the first additional lease listed for the current tenant as of today.

[Tenant().Lease().Unit().TotalAccounts("1/1/2026")]

Displays the number of accounts for the unit of the first lease listed for the current tenant as of 1/1/2026.

---

## Total Allocations Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Allocations.htm

This function displays the total value of applied allocations for the specified class. The parameters in this function can examine only the current state of the allocation and not if it was previously allocated.

More Information

The function TotalPrepayAllocations can be used to evaluate credits and payments that have not yet been applied to a charge. No prepayments or unallocated credits are returned by this script.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.TotalAllocations()]  Displays information from the tenant's View Transactions pop-up for all tenants at the financial property listed for the selected Asset. |
| Lease | [Tenant().Lease().TotalAllocations()]  Displays information from the tenant's View Transactions pop-up for the specified lease. |
| Property | [Property().TotalAllocations()]  Displays information from the tenant's View Transactions pop-up for all tenants at the specified property. |
| Tenant | [Tenant().TotalAllocations()]  Displays information from the tenant's View Transactions pop-up. |
| Unit | [Unit().TotalAllocations()]  Displays information from the tenant's View Transactions pop-up for all tenants at the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalAllocations("ChargeTypes", "CreditTypes", "ChargeFromDate", "ChargeToDate", "CreditFromDate", "CreditToDate", "ExcludeCreditTypes", "AllocationFromDate", "AllocationToDate")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalAllocations("RC")]

Displays the value of payment received credit type allocations applied to the rent charge (RC) charge type.

#### CreditTypes

Specify the credit type(s) you wish to examine. If no credit types are specified, PR—or Payment Received—transactions are examined. Each credit type should be separated by a comma.

[TotalAllocations("RC","PR")]

Displays the value of payment received (PR) credit type allocations applied to the rent charge (RC) charge type.

#### ChargeFromDate

Specify charges posted on or after this date. This examines the date the charge was posted, not the date a payment was allocated to a charge. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preferences.

[TotalAllocations("RC","PR","1/1/2026")]

Displays the value of payment received (PR) credit type allocations that have been applied to the rent charge (RC) charge type starting on January 1, 2026.

#### ChargeToDate

Specify charges posted on or before this date. This examines the date the charge was posted, not the date a payment was allocated to a charge. If no date is specified, the function defaults to the end of time.

[TotalAllocations("RC,LC","PR","1/1/2026","2/1/2026")]

Displays the value of payment received (PR) credit type allocations applied to the rent charge (RC) and late charge (LC) charge types starting on January 1, 2026 through February 1, 2026.

#### CreditFromDate

Specify payments and credits applied on or after this date. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preferences.

[TotalAllocations("RC,LC","PR","1/1/2026","2/1/2026","1/1/2026")]

Displays the total value of all credits applied to the rent charge (RC) and late charge (LC) charge types from January 1, 2026 to February 1, 2026 and the value of payment received (PR) credit type allocations applied from January 1, 2026 to the current date.

#### CreditToDate

Specify payments and credits posted on or after this date. If no date is specified, the function defaults to the end of time.

[TotalAllocations("RC,LC","PR","1/1/2026","2/1/2026","1/1/2026","2/1/2026")]

Displays the total value of all credits applied to the rent charge (RC) and late charge (LC) charge types from January 1, 2026 to February 1, 2026 and the value of payment received (PR) credit type allocations applied from January 1, 2026 to February 1, 2026.

#### ExcludeCreditTypes

Specify whether to ignore certain credit types. If no parameter is specified, the function defaults to False.

True means to return all credit types except the type defined in the Credit Types parameter. False means examine only the credit type specified in the Credit Types parameter.

[TotalAllocations("RC,LC","PR","1/1/2026","2/1/2026","1/1/2026","2/1/2026","True")]

Displays the total value of all credits applied to the rent charge (RC) and late charge (LC) charge types from January 1, 2026 to February 1, 2026 and the value of all credit type allocations, except for the payment received (PR) type, applied from January 1, 2026 to February 1, 2026.

#### AllocationFromDate

Specify the start date for displaying allocated credit amounts. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preference.

More Information

This parameter is helpful when troubleshooting and looking for payments and credits issued during the CreditTo and CreditFrom dates that were posted during a closed accounting period and the user chose to date the allocation of that transaction in an open period. This is considered the allocation date of that transaction.

Unless you are specifically looking for credits and payments made outside the hard close period, the AllocationFrom and AllocationTo dates should be left blank. Generally, the transactions are allocated on the same date that they are made.

[TotalAllocations("", "PR", "1/1/2026", "1/31/2026", "1/1/2026", "1/1/2026", "1/31/2026", "", "2/1/2026")]

Displays the total value of all payments received in January that were allocated to any charge posted in January but that were actually allocated on February 1 or later.

#### AllocationToDate

Specify the end date for displaying allocated credit amounts. If no date is specified, the function defaults to the end of time.

More Information

This parameter is helpful when troubleshooting and looking for payments and credits issued during the CreditTo and CreditFrom dates that were posted during a closed accounting period and the user chose to date the allocation of that transaction in an open period. This is considered the allocation date of that transaction.

Unless you are specifically looking for credits or payments made outside the hard close period, the AllocationFrom and AllocationTo dates should be left blank. Generally, the transactions are allocated on the same date that they are made.

[TotalAllocations("", "PR", "1/1/2026", "1/31/2026", "1/1/2026", "1/31/2026", "", "2/1/2026", "2/28/2026")]

Displays the total value of all payments received in January that were allocated to any charge posted in January but that were actually allocated in February.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().TotalAllocations()]

Displays the value of all paid allocations for the current tenant.

[Property().TotalAllocations()]

Displays the value of all paid allocations for all tenants at the current property.

[Tenant().Lease().Unit().TotalAllocations()]

Displays the value of all allocations for the unit of the first lease listed for the current tenant.

[Tenant().TotalAllocations("RC", "WCRD", "1/1/2026", "1/31/2026", "1/1/2026", "1/31/2026")]

Displays the value of credits and payments allocated to the rent charge (RC) charge type that were dated from January 1, 2026, through January 31, 2026, and the allocated (applied) credits for the work credit (WCRD) credit type that were dated from January 1, 2026, through January 31, 2026, for the current tenant.

[Tenant().TotalAllocations("RC", "PR", "1/1/2026", "1/31/2026", "1/1/2026", "1/31/2026", "True")]

Displays the value of credits allocated to the rent charge (RC) charge type from January 1, 2026, through January 31, 2026, and all allocated (applied) credit types except payment received (PR) from January 1, 2026, through January 31, 2026, for the current tenant.

[Tenant().TotalAllocations("", "", "10/1/2026", "10/31/2026", "", "", "", "11/1/2026", "11/30/2026")]

Displays the value of credits allocated to all charge types where charges were posted from October 1, 2026, through October 31, 2026, and all allocated (applied) credits for all credit types where an allocation was made from November 1, 2026, through November 30, 2026, for the current tenant.

---

## Total Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Amount.htm

This function displays the Total Amount of an amortization-type common area maintenance (CAM) expense adjustment for a tenant's specified lease.

More Information

This function is used primarily for amortization-type CAM expense adjustments, which have multiple periods with varying adjustment amounts that make up the total amount of the adjustment. For one time-type adjustments, this script functions the same as the AdjustmentAmount function. For more information, refer to Adjustment Amount Function (Script).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().TotalAmount()]  Displays the Total Amount of the adjustment found on the amortization-type CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalAmount("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment amounts. If no date is specified, the function defaults to the beginning of time.

[TotalAmount("12/31/2026")]

Displays the total dollar amount of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment amounts. If no date is specified, the function defaults to the end of time.

[TotalAmount("","12/31/2026")]

Displays the total dollar amount of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment amounts.

[TotalAmount("","","5101")]

Displays the total dollar amount of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[TotalAmount("","","","One-time")]

Displays the dollar amount of the one-time expense adjustment with the earliest date.

[TotalAmount("","","","Amortization")]

Displays the total dollar amount of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[TotalAmount("","","","","14")]

If it is a one-time adjustment, displays the dollar amount of expense adjustment number 14.

If it is an amortization adjustment, displays the total dollar amount of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().TotalAmount("01/01/2026", "12/31/2026", "", "Amortization")]

Displays the total dollar amount of the amortization CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().TotalAmount("06/30/2026")]

Displays the total dollar amount of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).TotalAmount()]

Displays the total dollar amount of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).TotalAmount("","","","Amortization")]

Displays the total dollar amount of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().TotalAmount("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the total dollar amount of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

---

## Total Bills Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Bills.htm

This function displays the total amount of the Bills transaction type on the selected vendor's Vendor Transactions page during the selection time.

The class that utilizes this function, and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Vendor | [Vendor().TotalBills()]  Displays information found on the vendor's Vendor Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalBills("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine vendor bills. If no date is specified, the function uses the beginning of time.

[TotalBills("01/01/2026")]

Displays the total amount of vendor bills dated on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine vendor bills. If no date is specified, the function uses the end of time.

[TotalBills("","12/31/2026")]

Displays the total amount of vendor bills dated on or before December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Vendor().TotalBills()]

Displays the total amount of all bills from the selected vendor.

[Vendor().TotalBills("01/01/2026")]

Displays the total amount of all bills dated on or after January 1, 2026 from the selected vendor.

[Vendor().TotalBills("01/01/2026","12/31/2026")]

Displays the total amount of all bills from the selected vendor from January 1, 2026 to December 31, 2026.

---

## Total Charged Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Charged.htm

This function displays the total amount of charges posted over a specified date range.

More Information

NSFADJ (non-sufficient funds adjustment) charges are included in the TotalCharged function. However, NSF payments are not included in the TotalPayments function.

This would result in Total Charged – Total Payments ≠ 0.

To remove the NSFADJ charges from the equation, use the following script:

[Format((TotalCharged-TotalCharged("NSFADJ")),"currency")]

Payments that are voided can be removed in the same way. Replace "NSFADJ" in the above example with "VOIDAJ".

CashPay adjustments use "CASHAJ".

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Lease().TotalCharged()]  Displays the total charges as shown on the lease holder's Transactions page. |
| Owner | [Owner().TotalCharged()]  Displays the total charges as shown in the owner's Mgmt Company page. |
| PrimaryOwner | [Class().PrimaryOwner.TotalCharged()]  Displays the total charges as shown in the primaryowner's Mgmt Company page. |
| Tenant | [Tenant().TotalCharged()]  Displays the total charges as shown on the tenant's Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalCharged("ChargeTypes","FromDate","ToDate","UnitID")]

Warning

The UnitID parameter listed below only applies to the function when it is used with the Tenant class. If using this function with the Lease class or the Owner class, this parameter is not available.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalCharged("RC,LC")]

Displays the charges for Rent Charge plus Late Charge charge types.

#### FromDate

Specify the date on or after which to examine charges.

[TotalCharged("","1/1/2026")]

Displays charges for all charge types posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine charges.

[TotalCharged("","1/1/2026","6/30/2026")]

Displays charges for all charge types posted from January 1, 2026, to June 30, 2026.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[TotalCharged("","","","585")]

Displays the unit with the ID number 585 if that unit is associated with one of the tenant's leases.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().TotalCharged()]

Displays the total of all charges ever posted to the current tenant.

[Owner().TotalCharged()]

Displays the total of all charges ever posted to the current owner.

[Tenant().Lease(1).TotalCharged("RC")]

Displays the total of all Rent Charges ever posted to the first additional lease for the current tenant.

[Tenant().TotalCharged("","1/1/2026","12/31/2026")]

Displays the total of all charges posted to the current tenant for the year 2026.

[Tenant().TotalCharged("","","","112")]

Displays the total of all charges ever posted to the current tenant for the unit with the unit ID number 112, if that unit is associated with one of the tenant's leases. Otherwise, it displays 0.

---

## Total Credits Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Credits.htm

This function displays the total amount of credits posted to the selected tenant, prospect, or vendor over a specified date range.

More Information

Rent Manager treats all negative charges as credits.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.TotalCredits()]  Displays information from the tenant's View Transactions page for the financial property of a selected asset. |
| Lease | [Tenant().Lease().TotalCredits()]  Displays information from the tenant's View Transactions page for the specified lease. |
| Owner | [Owner().TotalCredits()]  Displays information from the owner's Management Company page. |
| PrimaryOwner | [Class().PrimaryOwner.TotalCredits()]  Displays information from the owner's Management Company page. |
| Property | [Property().TotalCredits()]  Displays information from the tenant's View Transactions page for the specified property. |
| Tenant | [Tenant().TotalCredits()]  Displays information from the tenant's View Transactions page. |
| Vendor | [Vendor().TotalCredits()]  Displays information found on the Vendor Credits page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalCredits("ChargeTypes","FromDate","ToDate")]

Warning

The following exceptions apply to the TotalCredits function:

- The ChargeTypes parameter listed below applies only to the function when it is used with the FinancialProperty, Lease, Property, and Tenant classes.
- The UnitID parameter listed below applies only to the function when it is used with the Lease and Tenant classes.
- If using this function with the Vendor class, only the FromDate and ToDate parameters are available.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalCredits("RC,DP")]

Displays the credits for Rent Charge (RC) and Security Deposit (DP) charge types.

#### FromDate

Specify the date on or after which to examine credits. If no date is specified, the function uses the beginning of time.

[TotalCredits("","1/1/2026")]

Displays credits for all charge types posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine credits. If no date is specified, the function uses the end of time.

[TotalCredits("","1/1/2026","6/30/2026")]

Displays credits for all charge types posted from January 1, 2026 to June 30, 2026.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[TotalCredits("","1/1/2026","6/30/2026","107")]

Displays credits for all charge types posted from January 1, 2026 to June 30, 2026 on the unit with unit ID number 107.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().TotalCredits()]

Displays the total of all credits ever posted to the current tenant.

[Tenant().Lease().TotalCredits()]

Displays the total of all credits ever posted to the current tenant associated with the first lease listed.

[Tenant().Lease(1).TotalCredits()]

Displays the total of all credits ever posted to the current tenant associated with the first additional lease listed.

[Vendor().TotalCredits("1/1/2026","12/31/2026")]

Displays the total of all credits posted to the current vendor for the year 2026.

[Owner().TotalCredits("LC")]

Displays the total of all Late Charge (LC) credits ever posted to the current owner.

[Tenant().TotalCredits("","","","112")]

Displays the total of all credits ever posted to the current tenant associated with the first lease listed on the unit with the system-generated account ID number 112.

---

## Total Hours Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Hours.htm

This function displays the total number of hours spent on a service issue. Hours are either manually entered, or are calculated based on the amount of time a user has been checked in on an issue. The hours can be updated via both Rent Manager and rmAppSuite Pro.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().TotalHours()]  Displays information found on the Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalHours("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[TotalHours("53")]

Displays the total hours of service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().TotalHours()]

Displays the total number of hours on the first service issue associated with the selected property, tenant, prospect, or unit.

[ServiceManager().TotalHours("12")]

Displays the total number of hours on service issue number 12.

---

## Total Occupants Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Occupants.htm

This function displays the total number of contacts for all tenants occupying the unit of the selected lease as of a specified date. The results of this function can be narrowed to display only the occupancy count of a specific leased unit by using the Lease index parameter.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().TotalOccupants()]  Displays information found on the tenant's Contacts tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalOccupants("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the number of contacts. If no date is specified, today's date is used by default.

[TotalOccupants("12/10/2026")]

Displays the total tenant occupants of the unit as of December 10, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit.TotalOccupants()]

Displays the total number of contacts for all tenants occupying the unit of the first lease listed for the current tenant.

[Tenant().Lease(1).Unit.TotalOccupants()]

Displays the total number of contacts for all tenants occupying the unit of the first additional lease listed for the current tenant.

[Unit.TotalOccupants("3/19/2026")]

Displays the total number of contacts for all tenants occupying the unit of the first lease listed for the current tenant as of March 19, 2026.

---

## Total Other Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Other-Charges.htm

This function displays the total amount of all charges that are associated with an owner-financed loan and posted when the loan is posted.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).TotalOtherCharges()]  Displays information found in the Other Charges section on the loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalOtherCharges("ChargeType")]

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma.

[TotalOtherCharges("ESC,PMI")]

Displays the charges for the Escrow (ESC) and Private Mortgage Insurance (PMI) charge types listed in Other Charges.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().TotalOtherCharges()]

Displays the total dollar value of all charges of the tenant's oldest loan.

[Tenant().Loan().TotalOtherCharges("PMI")]

Displays the total dollar value of all charges with the Private Mortgage Insurance (PMI) charge type for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount()-1).TotalOtherCharges()]

Displays the total dollar value of all charges of the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount()-1).TotalOtherCharges("ESC")]

Displays the total dollar value of all charges with the Escrow (ESC) charge type for the tenant's most recent loan.

---

## Total Paid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Paid.htm

This function displays the total payment amount of the Checks payment type to the selected vendor during the selected date range.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Vendor | [Vendor().TotalPaid()]  Displays information found on the vendor's Vendor Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalPaid("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine check payments to vendors. If no date is specified, the function uses the beginning of time.

[TotalPaid("01/01/2026")]

Displays the total amount of payments made on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine check payments to vendors. If no date is specified, the function uses the end of time.

[TotalPaid("","12/31/2026")]

Displays the total amount of payments made on or before December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Vendor().TotalPaid()]

Displays the total amount of all check payments to vendors.

[Vendor().TotalPaid("01/01/2026","12/31/2026")]

Displays the total amount of check payments to vendors made from January 1, 2026, to December 31, 2026.

[Vendor(23).TotalPaid("04/01/2026")]

Displays the total amount of check payments to the vendor with the ID number 23 since April 1, 2026.

---

## Total Payments Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Payments.htm

This function displays the total amount of payments received on selected charge types within a specified date range.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().TotalPayments()]  Displays information found on the lease holder's View Transactions page. |
| Owner | [Owner().TotalPayments()]  Displays information found on the owner's Management Company page. |
| PrimaryOwner | [Class().PrimaryOwner.TotalPayments()]  Displays information found on the primary owner's Management Company page. |
| Tenant | [Tenant().TotalPayments()]  Displays information found on the tenant's View Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalPayments("FromDate","ToDate","ChargeTypes","UnitID")]

Warning

The UnitID parameter listed below applies only to the function when it is used with the Lease and Tenant classes.

#### FromDate

Specify the date on or after which to examine loan payments. If no date is specified, the function uses the beginning of time.

[TotalPayments("1/1/2026")]

Displays the payment amount for all payments received on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine loan payments. If no date is specified, the function uses the end of time.

[TotalPayments("","6/30/2026")]

Displays the payment amount for all payments received on or before June 30, 2026.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalPayments("","","RC,LC")]

Displays the payment amounts for Rent Charge (RC) plus Late Charge (LC) charge types.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[TotalPayments("","","","710")]

Displays payment amounts for the unit with ID number 710 if that unit is associated with one of the tenant's leases.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().TotalPayments()]

Displays the total of all payments received for all charge types for the current tenant.

[Tenant().Lease(1).TotalPayments()]

Displays the total of all payments received for all charge types associated with the first additional lease listed for the current tenant.

[Owner().TotalPayments("01/01/2026","12/31/2026")]

Displays the total of all payments received between January 1, 2026, and December 21, 2026, for all charge types for the current owner.

[Tenant().Lease().TotalPayments("","","RC")]

Displays the total of all payments received for the Rent Charge (RC) charge type associated with the first lease listed for the current tenant.

[Tenant().TotalPayments("01/01/2026","12/31/2026","RC","710")]

Displays the total of all Rent Charge payments received in 2026 from the current tenant for the unit with the unit ID of 710, if that unit is associated with one of the tenant's leases. Otherwise, it displays 0.

---

## Total Prepay Allocations Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Prepay-Allocations.htm

This function displays the total value of prepayments and/or credits that are unapplied to charge(s) as of a specified date.

You can examine credits and prepayments toward specific charge types, limit the types of credits (including prepayments) that are examined; specify the date that examines whether the credit or prepayment is still unapplied to a charge; the date range of the prepayments and/or credits to examine; which types of credits, if any, should be excluded; and whether or not unallocated prepays and credits should be included in the total.

More Information

The Total Allocations Function can be used to evaluate credits and payments that have been applied to a charge. Only prepayments are evaluated in this script.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.TotalPrepayAllocations()]  Displays information from the tenant's Transactions page for the financial property listed for the selected asset. |
| Lease | [Tenant().Lease().TotalPrepayAllocations()]  Displays information from the tenant's Transactions page for the specified lease. |
| Property | [Property().TotalPrepayAllocations()]  Displays information from the tenant's Transactions page for the specified property. |
| Tenant | [Tenant().TotalPrepayAllocations()]  Displays information from the tenant's Transactions page. |
| Unit | [Unit().TotalPrepayAllocations()]  Displays information from the tenant's Transactions tile for the specified unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalPrepayAllocations("ChargeTypes", "CreditTypes", "AsOfDate", "CreditFromDate", "CreditToDate", "ExcludeCreditTypes", "ExcludeUnallocatedPrepays")]

More Information

By default, unallocated prepayments and credits of the types specified by the CreditTypes parameter are added to your results.

If you do not want unallocated prepayments and credits returned, set the ExcludeUnallocatedPrepays parameter to True.

#### ChargeTypes

Specify the preallocations to these charge type(s) you wish to examine. If no charge types are specified, all charge types display. Each charge type should be separated by a comma.

[TotalPrepayAllocations("RC")]

Displays the total value of all prepayments that have been allocated to the rent charge (RC) charge type as of today's date.

#### CreditTypes

Specify the preallocations to these credit type(s) you wish to examine. If no credit types are specified, all credit types display. Each credit type should be separated by a comma.

[TotalPrepayAllocations("RC","PR")]

Displays the total value of all prepayments that have been preallocated to the rent charge (RC) charge type as of today's date and unallocated prepayments of the payment received (PR) credit type.

#### AsOfDate

Specify the date for which to determine if the credit or payment is considered unapplied. If no date is specified, today's date is used by default.

[TotalPrepayAllocations("","MCRD","1/1/2026")]

Displays the value of move in special credits (MCRD) preallocated to any charge type as well as unallocated MCRD credits as of January 1, 2026.

#### CreditFromDate

Specify the start date for returning preallocated credit amounts. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preferences.

[TotalPrepayAllocations("RC","PR","10/31/2026","10/1/2026")]

Displays the value of prepayments made on or after October 1 that are unapplied as of October 31 and are preallocated to the rent charge (RC) charge type.

#### CreditToDate

Specify the end date for returning preallocated credit amounts. If no date is specified, the function defaults to the end of time.

[TotalPrepayAllocations("RC","PR","10/31/2026","10/1/2026","10/31/2026")]

Displays the value of preallocated payments of the payment received (PR) charge type made between October 1 and October 31 that are unapplied as of October 31 and are preallocated to the rent charge (RC) charge type.

#### ExcludeCreditTypes

Specify whether to ignore certain credit types. If no parameter is specified, the function defaults to False.

True means to return all credit types except the type defined in the Credit Types parameter. False means examine only the credit type specified in the Credit Types parameter.

[TotalPrepayAllocations("RC","PR","10/31/2026","10/1/2026","10/31/2026","True")]

Displays the value of all preallocated credits, except for the payment received (PR) charge type, that were made between October 1 and October 31, that are unapplied as of October 31, and that are preallocated to the rent charge (RC) charge type.

#### ExcludeUnallocatedPrepays

Specify whether to exclude prepayments or credits that are not allocated to any charge. By default, payments or charges that are not allocated to anything are included in the results.

[TotalPrepayAllocations("","PR","10/31/2026","10/1/2026","10/31/2026","","True")]

Displays the value of all prepayments made between October 1 and October 31 that are unapplied as of October 31.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().TotalPrepayAllocations()]

Displays the value of all unapplied prepayments (of the payment-received type) for the current tenant, plus unallocated prepayments of all credit types.

[Property().TotalPrepayAllocations()]

Displays the value of all unapplied prepayments (of the payment-received type) for all tenants at the current property, plus unallocated prepayments of all credit types.

[Tenant().Lease().TotalPrepayAllocations()]

Displays the value of all unapplied prepayments (of the payment-received type) for the first lease listed for the current tenant, plus unallocated prepayments of all credit types.

[Tenant().Lease().TotalPrepayAllocations("RC", "PR", "1/31/2026", "1/1/2026", "1/31/2026")]

Displays the value of preallocated payments (of the payment-received type) that were received beginning January 1, 2026 through January 31, 2026 that are preallocated to the rent charge (RC) charge type, as well as unallocated prepayments of the payment received type, but that have not been allocated as of January 31, 2026.

[Tenant().Lease().TotalPrepayAllocations("", "PR", "", "1/1/2026", "1/31/2026", "", "True")]

Displays the value of all preallocated payments (of the payment-received type) that were received beginning January 1, 2026 through January 31, 2026 that are preallocated to any charge and unapplied as of today's date for the first lease listed for the current tenant. No unallocated prepayments are included.

---

## Total Reserve Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Reserve.htm

This function displays the total amount of the Reserve of all active ownerships of the selected owner. Active ownerships are determined by the Contract Start and Contract End dates.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Owner | [Owner().TotalReserve()]  Displays information found on the owner's Ownership page. |
| Primary Owner | [Class().PrimaryOwner.TotalReserve()]  Displays information found on the Ownership page of the property's primary owner. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalReserve("ContractFromDate","ContractToDate")]

#### ContractFromDate

Examines only active ownerships whose contracts begin on or after this date. This corresponds to the ownership's Contract Start date.

More Information

If you specify this optional parameter, you must also specify the ContractToDate parameter (or use its default of today's date) to establish a date range.

[TotalReserve("1/1/2026","")]

Displays the sum of reserves for ownerships with contract active anytime between 1/1/2026 and today.

#### ContractToDate

Examines only active ownerships whose contracts end on or before this date. This corresponds to the ownership's Contract End date.

More Information

If you specify this optional parameter, you must also specify the ContractFromDate parameter (or use its default of today's date) to establish a date range.

[TotalReserve("1/1/2026","12/31/2026")]

Displays the sum of reserves for ownerships with contracts active anytime between 1/1/2026 and 12/31/2026.

### Script Examples

The following scripts show various ways the function can be used:

[Owner().TotalReserve()]

Displays the total amount of the reserves of all ownerships active as of today for the selected owner.

[Property().PrimaryOwner.TotalReserve()]

Displays the total amount of the reserves of active ownerships of the selected property's primary owner as of today.

[Owner().TotalReserve("1/1/2026","")]

Displays the total amount of the reserves of the ownerships active anytime between 1/1/2026 and today for the selected owner.

[Owner().TotalReserve("1/1/2026","7/1/2026")]

Displays the total amount of the reserves of the ownerships active anytime between 1/1/2026 and 7/1/2026 for the current owner.

---

## Total Unit Allocations Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Unit-Allocations.htm

This function displays the total value of all payment and prepay allocations for a specified period and/or specified charge or credit types for the unit of the tenant's selected lease.

More Information

This script has been replaced with a newer version. If you have used this script in letters or reports, it will continue to function.

For more information refer to Total Allocations Function (Script) or Total Prepay Allocations Function (Script).

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Tenant().Lease().Unit.TotalUnitAllocations()]  Displays information from the tenant's View Transactions pop-up for the specified lease. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalUnitAllocations("ChargeTypes", "CreditTypes", "ChargeFromDate", "ChargeToDate", "CreditFromDate", "CreditToDate", "ExcludeCreditTypes", "AllocationFromDate", "AllocationToDate")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalUnitAllocations("RC")]

Displays the value of payment received credit type allocations applied to the rent charge (RC) charge type.

#### CreditTypes

Specify the credit type(s) you wish to examine. If no credit types are specified, PR—or Payment Received—transactions are examined. Each credit type should be separated by a comma.

[TotalUnitAllocations("RC","PR")]

Displays the value of payment received (PR) credit type allocations applied to the rent charge (RC) charge type.

#### ChargeFromDate

Specify the start date for displaying allocated charge amounts. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preferences.

[TotalUnitAllocations(“RC,LC”,””,”1/1/2026”)]

Examines the value of paid allocations for Rent Charge (RC) and Late Charge (LC) charge types and allocated (applied) credits for the Payment Received (PR) credit type beginning January 1, 2026.

#### ChargeToDate

Specify the end date for displaying allocated charge amounts. If no date is specified, the function defaults to the end of time.

[TotalUnitAllocations(“”,””,”1/1/2026”,”2/1/2026”)]

Examines the value of paid allocations for all applied charge types and allocated (applied) credits for the Payment Received (PR) credit type from January 1, 2026 to February 1, 2026.

#### AllocationFromDate

Specify the start date for displaying allocated credit amounts. If no date is specified, the function uses the G/L Start Date as entered in the General Ledger Settings section of system preference.

[TotalUnitAllocations(“”,””,”1/1/2026”,”2/1/2026”,”1/1/2026”)]

Examines the value of paid allocations for all applied charge types from January 1, 2026 to February 1, 2026 and allocated (applied) credits for the Payment Received credit type from January 1, 2026 to the end of time.

#### AllocationToDate

Specify the end date for displaying allocated credit amounts. If no date is specified, the function defaults to the end of time.

[TotalUnitAllocations(“”,””,”1/1/2026”,”2/1/2026”,”1/1/2026”,”2/1/2026”)]

Examines the value of paid allocations for all applied charge types from January 1, 2026 to February 1, 2026 and allocated (applied) credits for the Payment Received credit type from January 1, 2026 to February 1, 2026.

#### ExcludeCreditTypes

Specify whether to ignore certain credit types. If no parameter is specified, the function defaults to False.

True means to return all credit types except the type defined in the Credit Types parameter. False means examine only the credit type specified in the Credit Types parameter.

[TotalUnitAllocations(“RC,LC”,”PR”,””,””,””,””,"True")]

Examines the value of paid allocations for Rent Charge (RC) and Late Charge (LC) charge types for all credit types except the Payments Received credit type.

#### IgnorePreallocations

Specify whether to ignore preallocations. If no parameter is specified, the function defaults to False.

True means to ignore preallocations. False means to include preallocations.

More Information

Preallocations display only if they have been applied to a charge.

[TotalUnitAllocations(“RC,LC”,”PR”,””,””,””,””,"True","False")]

Examines the value of paid allocations for Rent Charge (RC) and Late Charge (LC) charge types for all credit types except the Payments Received credit type and including preallocations.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit.TotalUnitAllocations()]

Displays the value of all allocations for the unit of the tenant's first listed lease.

[Tenant().Lease(1).Unit.TotalUnitAllocations()]

Displays the value of all allocations for the unit of the tenant's first additional lease.

[Tenant().Lease().Unit.TotalUnitAllocations(“RC”,”WCRD”,”1/1/2026”,”1/31/2026”,”1/1/2026”,”1/31/2026”,”False”)]

Displays the value of the paid allocations for the Rent Charge (RC) charge type from 1/1/2026–1/31/2026 and the allocated (applied) credits for the Work Credit (WCRD) credit type from 1/1/2026–1/31/2026 for the unit of the tenant's first listed lease.

[Tenant().Lease().Unit.TotalUnitAllocations(“RC”,”PR”,”1/1/2026”,”1/31/2026”,”1/1/2026”,”1/31/2026”,”True”,”True”)]

Displays the value of paid allocations for the Rent Charge (RC) charge type from 1/1/2026–1/31/2026 and all allocated (applied) credit types except Payment Received (PR) from 1/1/2026–1/31/2026 plus preallocations for the unit of the tenant's first listed lease.

[Tenant().Lease().Unit.TotalUnitAllocations(“RC,LC”,””,””,””,””,””,””,”True”)]

Displays the value of all paid allocations for the Rent Charge (RC) and Late Charge (LC) charge types and all allocated (applied) credits for the Payment Received(PR) credit type, ignoring preallocations, for the unit of the tenant's first listed lease.

---

## Total Unit Default Security Deposit Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Total-Unit-Default-Security-Deposit.htm

This function displays the total value of all unit-level security deposits, optionally for specified charge types, listed in the Default Security Deposits tile of the selected unit. Charge types that are designated as security deposit charges are specified in Security Deposit Options (System Preferences).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().TotalUnitDefaultSecurityDeposit()]  Displays information found on the unit's Default Security Deposits tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[TotalUnitDefaultSecurityDeposit("ChargeTypes")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[TotalUnitDefaultSecurityDeposit("DP,PETDEP")]

Displays the charges for Security Deposit (DP) plus Pet Deposit (PETDEP) charge types for the selected unit.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().TotalUnitDefaultSecurityDeposit()]

Displays the total combined value of all unit default security deposits for the current unit.

[Unit().TotalUnitDefaultSecurityDeposit("DP")]

Displays the value of the unit default security deposit for the Security Deposit (DP) charge type listed for the current unit.

---

## Transactions Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Transactions.htm

This function displays each linked transaction within a specified date range.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().Transactions()]  Displays information found on the lease holder's Transactions page. |
| Owner | [Owner().Transactions()]  Displays information found on the owner's Management Company page. |
| PrimaryOwner | [Class().PrimaryOwner.Transactions()]  Displays information found on the primary owner's Management Company page. |
| Tenant | [Tenant().Transactions()]  Displays information found on the tenant's Transactions page. |
| Reservation | [Class().Reservation(ReservationCount - 1).Transactions]  Displays a list of charges, payments, and transactions, found on the most recent reservation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Transactions("FromDate","ToDate","Format")]

#### FromDate

Specify the date on or after which to examine transactions. If no date is specified, the function uses the beginning of time.

[Transactions("7/15/2026")]

Displays a list of all transaction data from July 15, 2026 to the end of time.

#### ToDate

Specify the date on or before which to examine transactions. If no date is specified, the function uses the end of time.

[Transactions("","11/30/2026")]

Displays a list of all transaction data from the beginning of time to November 30, 2026.

#### Format

List details of each transaction using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the dates, descriptions, and amounts of the transactions, separated by tabs:

"$_Date\t$_Description\t$_Amount\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the transaction. |
| $_ChargeType | Displays the shortened charge type name. |
| $_ChargeTypeDescription | Displays the charge type description. |
| $_Comment | Displays the Comment entered on the transaction. |
| $_Comment25 | Displays only the first twenty-five characters of the Comment entered on the transaction. |
| $_Date | Displays the date the transaction was posted. |
| $_Description | Displays the text in the transaction’s Description field. |
| $_Reference | Displays the Reference entered on the transaction. |

Transactions("01/01/2026","","$_Description\t$_Amount\n")

Displays a new line with a customized list of the description and amount, separated by a tab, for each transaction from January 1, 2026, to the end of time.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Transactions()]

Displays a new line with Date, Description, and Amount separated by tabs for each transaction linked to the current tenant.

[Tenant().Lease().Transactions()]

Displays a new line with Date, Description, and Amount separated by tabs for each transaction linked to the first lease listed for the current tenant.

[Owner().Transactions("1/1/2026",”1/31/2026”)]

Displays a new line with Date, Description, and Amount separated by tabs for each transaction that was posted to the current owner from January 1, 2026, to January 31, 2026.

[Tenant().Lease().Transactions("","","$_Date\t$_Amount\t$_Description\n")]

Displays a new line with a customized list of the date, amount, and description for each transaction that was posted to the first lease listed for the current tenant.

The output displays as shown below:

[Tenant().Reservation(ReservationCount - 1).Transactions]

Displays a list of charges, credits, and payments linked to the guest for the most recent reservation.

Displays a new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the most recent reservation for the guest.

---

## Trim Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Trim.htm

This function displays a text string with the white space removed from both the left and right sides of the string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Trim()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Trim("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[System.Trim(" Spaces before and after string ")]

Displays the string without the leading and trailing white space: Spaces before and after string.

### Script Examples

The following scripts show various ways the function can be used:

12345[System.Trim(" 67890 ")]

Displays the completed string without the leading and trailing white space: 1234567890.

[System.Trim(Tenant.Address.FullAddress)]

Displays the tenant's address with all leading and trailing spaces removed.

---

## Type Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Type.htm

This function displays the type (One-time or Amortization) of a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().Type()]  Displays the type of the adjustment found on the CAM Expense Adjustments page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Type("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment types. If no date is specified, the function defaults to the beginning of time.

[Type("12/31/2026")]

Displays the type of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment types. If no date is specified, the function defaults to the end of time.

[Type("","12/31/2026")]

Displays the type of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment types.

[Type("","","5101")]

Displays the type of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[Type("","","","One-time")]

Displays One-time for the one-time expense adjustment with the earliest date.

[Type("","","","Amortization")]

Displays Amortization for the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[Type("","","","","14")]

If it is a one-time adjustment, displays One-time for expense adjustment number 14.

If it is an amortization adjustment, displays Amortization for the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease(1).CAMExpenseAdjustment().Type("06/30/2026")]

Displays the type of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).Type()]

Displays the type of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().Type("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the type of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).Type("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the type of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Unit Availability Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Availability.htm

This function displays if the selected unit is occupied or vacant as of the specified date. If the unit is vacant with a current unit status, the name of that status displays.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitAvailability()]  Displays information found on the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitAvailability("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the unit availability. If no date is specified, today's date is used by default.

[UnitAvailability("1/1/2026")]

Displays the unit availability as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitAvailability()]

Displays the unit availability status as of today for the selected unit.

[Unit().UnitAvailability("3/12/2026")]

Displays the unit availability status on March 12, 2026 for the selected unit.

[Unit("132").UnitAvailability("3/1/2026")]

Displays the unit availability status on March 1, 2026 of the unit with the system-generated account ID number 132.

---

## Unit Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Count.htm

This function displays the number of units associated with the selected tenant, property, or owner prospect.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.UnitCount()]  Displays information found on the scoreboard of the selected asset's financial property. |
| Owner Prospect | [OwnerProspect().UnitCount()]  Displays information found on the owner prospect's Properties pop-up. |
| Property | [Property().UnitCount()]  Displays information found on the scoreboard of the selected property. |
| Tenant | [Tenant().UnitCount]  Displays information found on the tenant's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitCount("UnitTypes")

Warning

The UnitTypes parameter listed below applies only to this function when used with the FinancialProperty, OwnerProspect, or Property classes. If using this function with the Tenant class, there are no available parameters.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[UnitCount("1B1B")]

Displays the unit count of unit type 1B1B at the selected property.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().UnitCount]

Displays the number of units that the current tenant is actively leasing or has leased in the past.

[Asset().FinancialProperty.UnitCount()]

Displays the total number of active and inactive units for the asset's financial property.

[Property().UnitCount("1B1B,2B2B")]

Displays the total number of unit types 1B1B and 2B2B at the selected property.

---

## Unit Image Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Image.htm

This function displays the specified image of the selected unit based on the image type.

The classes that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitImage()]  Displays information on the unit's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitImage("ImageType","ImageIndex","Width","Height","IsInches")]

#### ImageType

Enter the name of the image type as it displays on the image header.

[UnitImage("Floor Plan")]

Displays the first unit image of the Floor Plan image type.

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[UnitImage("Floor Plan","1")]

Displays the first additional unit image of the Floor Plan image type.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[UnitImage("Floor Plan","","100")]

Displays the first unit image of the Floor Plan image type scaled to 100 pixels wide and a proportional height.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[UnitImage("Floor Plan","","","50")]

Displays the first unit image of the Floor Plan image type scaled to 50 pixels high and a proportional width.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[UnitImage("Floor Plan","","3","","True")]

Displays the first unit image of the Floor Plan image type scaled to 3 inches wide and a proportional height.

[UnitImage("Street View","1","","5","Y")]

Displays the first additional unit image of the Street View image type scaled to 5 inches high and a proportional width.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitImage("Exterior")]

Displays the first image of the image type Exterior for the selected unit.

[Unit().UnitImage("Living Room","1")]

Displays the first additional image of the image type Living Room for the selected unit.

[Unit().UnitImage("Porch","","5","","Yes")

Displays the first image of the image type Porch, scaled to 5 inches wide and a proportional height for the selected unit.

---

## Unit List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-List.htm

This function displays a list of unit names, separated by commas, for every unit where the tenant is either currently leasing or has leased in the past when used with the Tenant class. The results are listed in chronological order based on the Original Date for each lease.

In addition, this function can be utilized with the Property class to display unit names, separated by commas, for every unit at the selected property as of the selected date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.UnitList()]  Displays information found on the details page of each unit at the asset's financial property. |
| Property | [Property().UnitList()]  Displays information found on the details page of each unit at the property. |
| Tenant | [Tenant().UnitList]  Displays information found on the tenant's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitList("UnitTypes")]

Warning

The UnitTypes parameter applies only to the function when it is used with the FinancialProperty or Property class. If using this function with the Tenant class, there are no available parameters.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[UnitList("1B1B")]

Displays units of unit type 1B1B for the selected property or tenant.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().UnitList()]

Displays a list of unit names for every unit where the current tenant is either actively leasing or has leased in the past.

[Property().UnitList("1B1B,2B2B")]

Displays a list of units of the unit types 1B1B and 2B2B at the selected property.

[Asset().FinancialProperty.UnitList()]

Displays a list of unit names for every unit at the financial property of the current asset.

---

## Unit Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Recurring-Charges.htm

This function displays the total value of recurring charges in effect for the unit on the specified date.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitRecurringCharges()]  Displays information found on the unit's Recurring Charges tile for the selected unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitRecurringCharges("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the total value of recurring charges.

If no date is specified, today's date is used by default.

[UnitRecurringCharges("10/31/2026")]

Displays the total value of recurring charges as of October 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitRecurringCharges()]

Displays the total value of recurring charges for the unit.

[Tenant().Lease(1).Unit().UnitRecurringCharges()]

Displays the total value of recurring charges for the unit associated with the tenant's second lease.

[Tenant().Unit().UnitRecurringCharges("04/23/2026")]

Displays the total value of recurring charges as of April 23, 2026 for the unit to which the tenant is currently linked on the tenant's Recurring Charges tile.

---

## Unit Rent Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Rent-Recurring-Charges.htm

This function displays the total value of rent recurring charges in effect on the specified date for the selected unit. Charge types that are designated as rent type charges are specified on each property's Other Information tile in the Rent Charge Type field.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitRentRecurringCharges()]  Displays information found on the unit's Recurring Charges tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitRentRecurringCharges("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the recurring charges. If no date is specified, today's date is used by default.

[UnitRentRecurringCharges("1/1/2026")]

Displays recurring charges as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitRentRecurringCharges()]

Displays the total value of rent recurring charges in effect today for the selected unit.

[Unit().UnitRentRecurringCharges("3/14/2026")]

Displays the total value of rent recurring charges in effect on March 14, 2026 for the selected unit.

---

## Unit Status Information Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Status-Information.htm

This function displays information on the selected unit's Unit Status tile. The function's internal variables must be used to display results.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitStatusInformation()]  Displays information found on the unit's Unit Status tile and the Unit Status Types page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

UnitStatusInformation("AsOfDate")

#### AsOfDate

Specify the date for which to retrieve the status information. If no date is specified, today's date is used by default.

[UnitStatusInformation("02/01/2026")]

Instructs the function's internal variables to display the selected unit's status information as of February 1, 2026.

### Variables

Some function parameters store information in system variables. These variables allow Rent Manager to display information that would typically be pulled through the use of more complex scripts. You can easily recognize system variables because they always have an underscore following a dollar sign "$_ " preceding the variable name.

The following variables are available for the AsOfDate parameter:

| Variable | Description |
| --- | --- |
| [$_statuscomment] | Displays the Comment of the status from the unit's General tile as of the given date. If no comment is specified, no value is returned. |
| [$_statusdescription] | Displays the Description of the status from the Unit Status Types page as of the given date. If no status is specified, no value is returned. |
| [$_statusenddate] | Displays the End Date of the status from the unit's General tile as of the given date. If no status is specified, this pulls the start date of the next active unit status and returns one day prior. If there is neither a future unit status nor a current unit status as of the given date, no value is returned. |
| [$_statusname] | Displays the Name of the status from the Unit Status Types page as of the given date. If no status is specified, <No Status> is returned. |
| [$_statusshowasavailable] | Displays True or False corresponding with the Show As Available checkbox on the Unit Status Types page as of the given date. If no status is specified, no value is returned. |
| [$_statusshowasva | Displays True or False corresponding with the Show As Vacant checkbox on the Unit Status Types page as of the given date. If no status is specified, no value is returned. |
| [$_statusstartdate] | Displays the Start Date of the status from the Unit Status tile of the unit's details page as of the given date. If there is not a status for the given AsOfDate, this variable examines the status active prior to the given date and returns one day after its End Date. If there was no status prior to or during the AsOfDate, no value is returned. |

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitStatusInformation()]  

[$_statusname]  
[$_statusstartdate]

Displays the status Name and status Start Date for the selected unit as of today's date in the following format:

[Unit().UnitStatusInformation("01/08/2026")]  

[$_statusname]  
[$_statusstartdate]–[$_statusenddate]

Displays the status Name, status Start Date, and status End Date for the selected unit as of January 8, 2026, in the following format:

[Unit().UnitStatusInformation("12/01/2026")]  

[$_statusname]  
[$_statuscomment]  
Completed: [$_statusenddate]  
Unit Available: [$_statusshowasavailable]

Displays the status Name, status Comment, status End Date, and the status's Show As Available data as of December 1, 2026, in the following format:

---

## Unit Status Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Status.htm

This function displays the unit status for the specified unit as of a specified date.

Possible returns of this script are the same as the Unit Availability Listing report and are as follows:

| Result | Description |
| --- | --- |
| Occupied No Pre-Lease | Occupied units with no Move Out date entered on the selected lease. |
| Occupied Pre-Lease | Occupied units that have both a current tenant with a Move Out date entered on Leases and a new tenant with a future Move In date. |
| Occupied With Notice | Occupied units that either have a current tenant with a future Notice date or a future Move Out date. |
| Available | Units that are vacant, not leased with a future date, and either do not have a unit status or have a unit status with Show As Available checked. |
| Will Be Available | Vacant units with a unit status that has Show as Available unchecked and a future unit status End Date entered on View Unit Status. |
| Pre-Lease Vacant | Currently vacant units with a tenant that has a future Move In date. |
| Pre-Lease Not Ready | Vacant units with a unit status that has Show As Vacant checked and that have a tenant with a future Move In date. |

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().UnitStatus()]  Displays information found on the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitStatus("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the unit status.

If no date is specified, today's date is used by default.

[UnitStatus("12/31/2026")]

Displays the unit status as of December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().UnitStatus()]

Displays the status of the unit of the first lease listed for the current tenant.

[Tenant().Lease(1).Unit().UnitStatus()]

Displays the status of the unit of the first additional lease listed for the current tenant.

[Unit().UnitStatus("1/1/2026")]

Displays the status of the unit as of January 1, 2026.

---

## Unit Type Image Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-Type-Image.htm

This function displays the images for the unit type of the selected unit.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit Type | [Unit().UnitType.UnitTypeImage()]  Displays information found on the unit type's images section carousel. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitTypeImage("ImageIndex","Width","Height","IsInches")]

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[UnitTypeImage("1")]

Displays the first additional image on the unit type.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[UnitTypeImage("0","100")]

Displays the graphic scaled to 100 pixels wide with height proportional.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[UnitTypeImage("0","","50")]

Displays the graphic scaled to 50 pixels high with width proportional.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[UnitTypeImage("0","3","","True")]

Displays the graphic scaled to 3 inches wide and proportional height.

[UnitTypeImage("0","","5","Y")]

Displays the graphic scaled to 5 inches high and proportional width.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().UnitType.UnitTypeImage()]

Displays the image for the unit type of the selected unit at its existing size.

[Unit().UnitType.UnitTypeImage("1","5","","True")]

Displays the first additional image for the unit type of the selected unit scaled to 5 inches wide and proportional height.

[Tenant().Lease().Unit().UnitType.UnitTypeImage()]

Displays the image for the unit type of the first unit of the first least of the selected tenant at its existing size.

---

## Unit User Defined Field Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Unit-User-Defined-Field.htm

This function displays the value of a unit user defined field specified on the prospect Details page of a selected prospect whose Status has changed to Tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Tenant().Prospect().UnitUserDefinedField()]  Displays information found on the prospect's Unit User Defined Information tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UnitUserDefinedField("Index","ShowName")]

#### Index

Select the unit user defined field to examine.

[UnitUserDefinedField("1")]

Displays the value of the first additional unit user defined field specified on the prospect's Unit User Defined Field Information tile.

#### ShowName

Enter True to display the name of the unit user defined field or False to display the value of the unit user defined field.

[UnitUserDefinedField("","True")]

Displays the name of the first unit user defined field.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Prospect().UnitUserDefinedField("1")]

Displays the value of the first additional unit user defined field specified for the prospect who is now the current tenant.

[Tenant().Prospect().UnitUserDefinedField("2","True")]

Displays the name of the second additional unit user defined field specified for the prospect who is now the current tenant.

[Tenant().Prospect().UnitUserDefinedField("","True")]

Displays the name of the first unit user defined field specified for the prospect who is now the current tenant.

---

## Update Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Update-Date.htm

This function displays the date and time that the selected service issue was most recently updated (saved).

More Information

Adding, editing, or deleting history/note items does not change the update date. Only actions that require the corresponding service issue, violation, or account to be updated and saved impact this function.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().UpdateDate()]  Displays the date and time that the service issue was most recently updated and saved. |
| Tenant | [Tenant().UpdateDate]  Displays the date and time the tenant's account was last updated. |
| Vendor | [Vendor().UpdateDate]  Displays the date and time the vendor's account was last updated. |
| Violation | [Violation().UpdateDate]  Displays the date and time the violation was most recently updated and saved. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UpdateDate("ServiceIssueID")]

Warning

The ServiceIssue ID parameter listed below only applies to the function when it is used with the ServiceManager class. If using this function with the Tenant, Vendor, or Violation classes, there is no ServiceIssueID parameter.

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[UpdateDate("53")]

Displays the date and time that service issue number 53 was most recently updated.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().UpdateDate("53")]

Displays the date and time that service issue number 53 was most recently saved.

[Tenant().UpdateDate]

Displays the date and time the current tenant account was most recently updated and saved.

[Vendor(15).UpdateDate]

Displays the date and time the vendor with the system-generated account ID was most recently updated and saved.

[Violation().UpdateDate]

Displays the date and time the current violation was most recently updated and saved.

---

## Upper Case Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Upper-Case.htm

This function returns a text string converted to upper case text.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.UpperCase()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UpperCase("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[UpperCase("Total Due")]

Displays the value TOTAL DUE.

### Script Examples

The following scripts show various ways the function can be used:

[System.UpperCase("Bubbles and Barks")]

Displays the text string in uppercase: BUBBLES AND BARKS.

[System.UpperCase(FullName)]

Displays ZBORNAK, DOROTHY, given the selected tenant is named Dorothy Zbornak.

---

## User Defined Field Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/User-Defined-Field.htm

This function displays the information defined for the specified user defined field of the selected entity, as shown on the UDFs tile.

More Information

Some UDF Field Type options work differently in scripting. Depending on the type of UDF selected from the User Defined Fields section of the Insertable Fields list, some UDFs may display differently.

For example, UDFs with a Field Type of Image use the ImageUserDefinedField function to display picture in the script's output.

[ServiceManager(92).ImageUserDefinedField("Bathroom Photo","","2",True)]

Displays the image for the issue-type image UDF "Bathroom Photo" of service issue 92, scaled to 2 inches high and proportional width.

Alternatively, you can use the UserDefinedField function for UDFs with a Field Type of Encrypted Text, but the script's output displays the sensitive information only if the user has the appropriate permissions.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().UserDefinedField()]  Displays the information in the specified user defined field for the asset. |
| Contact | [Class().Contact().UserDefinedField()]  Displays the information in the specified user defined field for the contact. |
| Current User | [CurrentUser.UserDefinedField()]  Displays the information in the specified user defined field for the current user. |
| Eviction | [Eviction.UserDefinedField()]  Dispalys the information in the specified user defined field for the eviction |
| Home | [Class().Home().UserDefinedField()]  Displays the information in the specified user defined field for the home-type asset. |
| Job | [Job().UserDefinedField()]  Displays the information in the specified user defined field for the current job. |
| Lease | [Tenant().Lease().UserDefinedField()]  Displays the information in the specified user defined field for the tenant's lease. |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).UserDefinedField()]  Displays the information in the specified user defined field for the tenant's loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |
| Owner | [Owner().UserDefinedField()]  Displays the information in the specified user defined field for the owner. |
| Owner Prospect | [OwnerProspect().UserDefinedField()]  Displays the information in the specified user defined field for the owner prospect. |
| Primary Owner | [Class().PrimaryOwner.UserDefinedField()]  Displays the information in the specified user defined field for the property's primary owner. |
| Property | [Property().UserDefinedField()]  Displays the information in the specified user defined field for the property. |
| Prospect | [Prospect.UserDefinedField()]  Displays the information in the specified user defined field for the prospect. |
| Service Manager | [ServiceManager().UserDefinedField()]  Displays the information in the specified user defined field for the issue. |
| System | [System.UserDefinedField()]  Displays the information in the specified system-level user defined field. |
| Tenant | [Tenant().UserDefinedField()]  Displays the information in the specified user defined field for the tenant. |
| Unit | [Unit().UserDefinedField()]  Displays the information in the specified user defined field for the unit. |
| Vendor | [Vendor().UserDefinedField()]  Displays the information in the specified user defined field for the vendor. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UserDefinedField("Name")]

#### Name

Specify the name of the UDF to display.

[UserDefinedField("Driver's License Number")]

Displays the information defined in the "Driver's License Number" UDF.

More Information

For UDFs with a Field Type of Image, you should instead use the ImageUserDefinedField function.

This function uses different parameters than the UserDefinedField function, as described below.

| Parameter | Description |
| --- | --- |
| Width | Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately. |
| Height | Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionately. |
| IsInches | Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.  In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False. |

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().UserDefinedField("Car Model")]

Displays the information in the prospect-type UDF "Car Model" for the prospect.

[Tenant().Loan(Tenant.TenantLoanCount()-1).UserDefinedField("Door Number")]

Displays the information in the loan-type UDF "Door Number" for the tenant's most recent loan.

[Unit(122).UserDefinedField("Nearest Cross Street")]

Displays the information in the unit-type UDF "Nearest Cross Street" for the unit with the system-generated account ID 122.

[Eviction.UserDefinedField("Priority")]

Displays the information in the in the eviction-type UDF "Priority" for the tenant's most recent eviction.

---

## Utility Readings History Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Utility-Readings-History.htm

This function retrieves metered utilities information for the tenant based on the utility charge type and date.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().UtilityReadingsHistory()]  Displays information found on the Tenant Consumption History window. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[UtilityReadingsHistory("ChargeType","AsOfDate")]

#### ChargeType

Specify the short name of the metered utility charge type whose information to retrieve.

[UtilityReadingsHistory("Sewer","")]

This retrieves the values of the Sewer charge type.

#### AsOfDate

Retrieve metered utility values posted on or before this date. By default, today's date is used.

[UtilityReadingsHistory("Sewer","1/20/2026")]

This retrieves the value of the Sewer charge type as of January 20, 2026.

### Variables

Some function parameters store information in system variables. These variables allow Rent Manager to display information that would typically be pulled through the use of more complex scripts. You can easily recognize system variables because they always have an underscore following a dollar sign "$_ " preceding the variable name.

The following variables are available for the AsOfDate parameter:

| Variable | Description |
| --- | --- |
| [$_chargeamt] | Displays the Amount that was charged, based on the reading. |
| [$_consumption] | Displays the calculated value of usage during the period between $_prevdate and $_currdate. |
| [$_currdate] | Displays the Current Reading Date of the most recent reading. |
| [$_currread] | Displays the value of the Current Reading. |
| [$_custaccno] | Displays the account number associated with a meter. |
| [$_metername] | Displays the name of the meter type associated with the reading. |
| [$_prevdate] | Displays the Previous Reading Date. |
| [$_prevread] | Displays the value of the Previous Reading. |

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().UtilityReadingsHistory("ELECT","01/01/2026");$_currread]

This retrieves and stores the electrical charge type variable values as of January 1, 2026 for the selected tenant. It then displays the value of the current electrical reading.

[Tenant().UtilityReadingsHistory("ELECT","01/01/2026")]

[$_consumption]

This retrieves and stores the electrical charge type variable values as of January 1, 2026 for the selected tenant. It then displays the electrical usage value for the period between the most recent reading and the previous reading.

---

## Vacant Unit Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Vacant-Unit-Count.htm

This function displays the number of vacant units for the selected property.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.VacantUnitCount()]  Displays information found on the Occupancy tile of each unit at the financial property of a selected asset. |
| Property | [Property().VacantUnitCount()]  Displays information found on the Occupancy tile of each unit at the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[VacantUnitCount("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the number of vacant units. If no date is specified, today's date is used by default.

[VacantUnitCount("1/1/2026")]

Displays the number of vacant units as of January 1, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[VacantUnitCount("","1B1B")]

Displays the number of vacant units of unit type 1B1B at the selected property.

### Script Examples

The following scripts show various ways the function can be used:

[Property().VacantUnitCount()]

Displays the number of vacant units as of today at the selected property.

[Tenant().Property().VacantUnitCount("3/1/2026")]

Displays the number of vacant units as of March 1, 2026, at the default property listed for the selected tenant.

[Asset().FinancialProperty.VacantUnitCount()]

Displays the number of vacant units for the financial property of the selected asset as of today's date.

[Property().VacantUnitCount("1/1/2026","2B1B,3B2B")]

Displays the number of vacant units of the unit types 2B1B and 3B2B at the selected property as of January 1, 2026.

---

## Vacant Unit List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Vacant-Unit-List.htm

This function displays unit names, separated by commas, of vacant units of the selected unit type(s) at the selected property as of the selected date. Units are considered vacant if there is no occupant with the Status of Current Occupant listed on the unit's View Unit Occupancy page.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.VacantUnitList()]  Displays information regarding the units at the selected asset's financial property. |
| Property | [Property().VacantUnitList()]  Displays information regarding the units at the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[VacantUnitList("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the vacant unit list. If no date is specified, today's date is used by default.

[VacantUnitList("12/31/2026")]

Displays the names of vacant units, separated by commas, of the current property as of December 31, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[VacantUnitList("","1B1B")]

Displays the vacant units of unit type 1B1B at the selected property.

### Script Examples

The following scripts show various ways the function can be used:

[Property().VacantUnitList()]

Displays the names of vacant units, separated by commas, at the selected property as of today's date.

[Asset().FinancialProperty.VacantUnitList()]

Displays the names of vacant units, separated by commas, at the selected asset's financial property as of today's date.

[Property().VacantUnitList("1/1/2026")]

Displays the names of vacant units, separated by commas, at the selected property as of January 1, 2026.

[Property().VacantUnitList("1/1/2026","2B1B,3B2B")]

Displays the names of vacant units, separated by commas, of the unit types 2B1B and 3B2B at the selected property as of January 1, 2026.

---

## Vendor Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Vendor.htm

This function displays the Vendor selected in the Details tile on the Service Manager Issue details page.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Vendor()]  Displays information found on the Service Manager Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Vendor("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Vendor("53")]

Displays the Vendor of service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().Vendor()]

Displays the vendor name for the selected service issue.

[Tenant().ServiceManager().Vendor()]

Displays the vendor name for the selected service issue associated with the current tenant.

[ServiceManager().Vendor("23")]

Displays the vendor name assigned to service issue number 23.

---

## Violation List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Violation-List.htm

This function displays information about each violation associated with the selected tenant or unit within a specified date range. The function displays a separate line of information from each violation listed for the tenant or unit on the violations page. By default, the violation's code name, violation date, and stage name are displayed separated by tabs. Additional variables may be used in the format parameter to customize how this information displays.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Violation | [Class().Violation().ViolationList()]  Displays information found on the Violations page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Violation().ViolationList("FromDate","ToDate","IsClosed","Format")]

#### FromDate

Specify the Violation Date on or after which to examine violations. If no date is specified, the function uses the beginning of time.

[Violation().ViolationList("1/1/2026")]

Displays violations with a Violation Date on or after January 1, 2026.

#### ToDate

Specify the Violation Date on or before which to examine violations. If no date is specified, the function uses the end of time.

[Violation().ViolationList("","1/31/2026")]

Displays violations with a Violation Date on or before January 31, 2026.

#### IsClosed

Display violations based on if the Closed field is checked and has a date on the Violation Details tile.

Specify True to examine only closed violations. Specify False to examine only open violations. Leave this parameter blank to examine both closed and open violations.

[Violation().ViolationList("1/1/2026","12/31/2026","True")]

Displays violations within the specified date range that are closed.

[Violation().ViolationList("1/1/2026","12/31/2026","False")]

Displays violations within the specified date range that are open.

#### Format

List details of each violation using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the code name, violation date, and stage name variables, separated by tabs:

"\t$_Code\t$_ViolationDate\t$_StageName\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_CCRReference | Displays the letter or number that precedes the text of the CC&R code, as entered in the CC&R Reference field on the Violation Details tile. |
| $_CloseDate | Displays the date on which the violation was closed, as entered in the Closed field on the Violation Details tile. |
| $_Code | Displays the name of the individual code or rule within the violation code group on the Violation Details scoreboard. |
| $_Description | Displays the text of the violation, as entered in the Description field on the Violation Details tile. |
| $_ResolveAction | Displays the text that specifies what the tenant must do to remedy the violation, as entered in the Action To Resolve field on the Violation Details tile. |
| $_StageDate | Displays the date on which a violation stage was escalated, as entered in the Escalation Date field on the Escalate Violation page. |
| $_StageDueDate | Displays the date by which a violation stage must be resolved to prevent further escalation, as entered in the Due Date field on the Escalate Violation page. |
| $_StageName | Displays the name of the violation stage, as shown in the Current Stage field on the Stage Information tile. |
| $_StageNumber | Displays the stage number of the violation stage, as shown in the # column on the View Stages page. |
| $_ViolationDate | Displays the date of the infraction, as entered in Violation Date on the Violation Details tile. |

[Violation().ViolationList("", "", "", "\"t$_Code\t$_ViolationDate\t$_StageNumber\t$_StageName\t$_StageDueDate\n")]

Displays a new line with a customized list of the code, violation date, stage number, stage name, and stage due date for each open and closed violation for the specified entity.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Violation().ViolationList()]

Displays a new line with the default formatted text string for each violation listed for the selected tenant.

[Unit().Violation().ViolationList("1/1/2026","1/31/2026")]

Displays a new line with the default formatted text string for each open and closed violation with a violation date from January 1, 2026 through January 31, 2026 listed for the selected unit.

[Tenant().Violation().ViolationList("1/1/2026","1/31/2026","True")]

Displays a new line with the default formatted text string for each open violation with a violation date from January 1, 2026 through January 31, 2026 listed for the selected tenant.

[Unit().Violation().ViolationList("", "", "", "\t$_Code\t$_ViolationDate\t$_StageNumber\t$_StageName\t$_StageDueDate\n")]

Displays a new line with a customized list of the code, violation date, stage number, stage name, and stage due date for each open and closed violation listed for the selected unit.

---

## While Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/While.htm

This function (sometimes referred to as a While loop) repeatedly executes specific actions or returns results. The While loop examines a Condition parameter, and if that condition is true, the actions specified in the Statement parameters are executed. Then the condition is examined again, and if it remains true, the statements are executed again. This cycle continues until the condition becomes false, at which point the While loop ends.

This function can be utilized by the following classes:

| Class | Syntax |
| --- | --- |
| System | [System.While()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[While("Condition","Statement")]

#### Condition

This is the expression to be tested before each loop of the Statements parameter. Two values are compared, and the expression is either true or false.

If this expression is true, Rent Manager executes the Statements parameter. When the expression is false, the while function ends. Conditions evaluate two values using various operators, such as <, >, ==, and !=.

Warning

If the Condition does not reach a point where it becomes false, this becomes an infinite loop and crashes Rent Manager, requiring you to log out and back in. It is imperative to include an item that eventually causes the expression to register as false. This is almost always done with a variable and an incremental counter.

[$i=0 ; ""]

[While($i<ContactCount,

echo(contact($i).email) ;

echo(linefeed) ;

$i=$i+1;

)]

This While function example displays the email address of each contact on the specified tenant account. The $i stands for an "iterating variable" and serves as a counter for the loop. The variable is set to 0 ($i=0) at the beginning of the loop.

After the variable is set to 0, the condition is examined. The condition states that while the iterating variable is less than the ContactCount on the tenant account, the statements are true and will be executed.

The script examines the number of contacts on the tenant account, and if there are three contacts on that account, it completes three loops of the cycle (loop 0, loop 1, and loop 2) before becoming false and stopping.

#### Statement

These values, scripts, or variables are executed when the condition parameter is evaluated to be true.

[$i=0 ; ""]

[While($i<ContactCount,

echo(contact($i).email) ;

echo(linefeed) ;

$i=$i+1;

)]

Displays the email address of each contact on the specified tenant account. When the condition of While($i<ContactCount is returned as true, the three statements of the while loop are output.

The first statement is echo(contact($i).email). Echo instructs Rent Manager to display text in the letter or report. This statement displays the email address of the indexed contact that is currently being examined (as designated by $i). The second statement, echo(linefeed) ;, displays a new line. Semicolons (;) are used to separate statements.

The third statement is $i=$i+1. After echoing the current contact's email address, this statement adds 1 to the iterating variable. In the top line of the script, the iterating variable is set to 0. After displaying the first contact's email, the script adds 1 to 0, resulting in a new $i value of 1. The script then reruns, and since $i is still less than ContactCount, it displays the email of the second contact. Again, the script adds 1, bringing the iterating variable to 2. If the tenant account has three contacts, the last loop will be when the iterating variable is 3, and the loop stops after displaying the third email.

#### Operators

Operators are symbols used in scripts to perform specific actions while determining what to display. In While functions, operators are used alongside variables to determine whether or not the Condition parameter is true. For example, if the operator < (Less Than) is used with the variable $i in the Condition statement, the While loop continues to execute the Statement parameter until the value of $i surpasses the value the operator compares it to.

Comparison operators are listed below:

| Operator | Description |
| --- | --- |
| <  Less than | Determines if the first value is less than the second.  [$i=0 ; ""]  [System.While($i<3,echo($i) ;  echo(linefeed) ;  $i=$i+1;)]  Displays a running count of the $i variable starting at the initial value of $i (i.e., 0) as long as $i is less than 3. This script writes the numbers 0, 1, and 2, but not 3. Three is not less than three, so the loop ends because the condition is no longer true. |
| <=  Less than or equal | Determines if the first value is less than or equal to the second.  [$i=0 ; ""]  [System.While($i<=3,echo($i) ;  echo(linefeed) ;  $i=$i+1;)]  Displays a running count of the $i variable starting at the initial value of $i (i.e., 0)as long as $i is less than or equal to 3. This script writes the numbers 0, 1, 2, and 3. After the count passes three, the loop ends because the condition is no longer true. |
| >  Greater than | Determines if the first value is greater than the second.  [$i=3 ; ""]  [System.While($i>0,echo($i) ;  echo(linefeed) ;  $i=$i-1;)]  Displays a backwards running count of the $i variable starting at the initial value of $i (i.e., 3) and counting down as long as $i is greater than 3. This script writes the numbers 3, 2, and 1, but not 0. Zero is not greater than zero, so the loop ends because the condition is no longer true. |
| >=  Greater than or equal | Determines if the first value is greater than or equal to the second.  [$i=3 ; ""]  [System.While($i>=0,echo($i) ;  echo(linefeed) ;  $i=$i-1;)]  Displays a backwards running count of the $i variable starting at the initial value of $i (i.e., 3) and counting down as long as $i is greater than or equal to 3. This script writes the numbers 3, 2, 1, and 0. After the countdown passes zero, the loop ends because the condition is no longer true. |
| ==  Equal | Determines if the first value is equal to the second.  [$i=1 ; ""]  [$x=9 ; ""]  [System.While($i != $x,  System.If($x==7,echo("Three"),echo($i)) ;  echo(linefeed) ;  $i=$i+1;  $x=$x-1)]  Displays a running count of the $i variable starting at the initial value of $i (i.e., 1) and counting as long as $i and $x are not equal. When the value of $x is equal to (==) 7, the script returns the word Three instead of the numeral. Otherwise, this script writes the numbers 1, 2, and 4. After the values of $i and $x are equal, the loop ends because the condition is no longer true. |
| !=  Not equal | Determines if the first value is not equal to the second.  [$i=1 ; ""]  [$x=9 ; ""]  [System.While($i != $x,echo($i) ;  echo(linefeed) ;  $i=$i+1;  $x=$x-1)]  Displays a running count of the $i variable starting at the initial value of $i (i.e., 1) and counting down as long as $i and $x are not equal. This script writes the numbers 1, 2, 3, and 4. When both $i and $x equal five, the loop ends because the condition is no longer true. |
| &&  And | Instructs Rent Manager to consider an additional comparison. All comparisons must be true for the function to iterate.  [$i=10 ; ""]  [$x=0 ; ""]  [System.While($i>=0 && $x<=5,echo($i) ;  echo(linefeed) ;  $i=$i-1;  $x=$x+1)]  Displays a backwards running count of the $i variable starting at the initial value of $i (i.e., 10) and counting down as long as $i is greater than or equal to 0 and $x is less than or equal to 5. This script writes the numbers 10 through 5. After the value of $x passes five, the loop ends because both parts of the condition are no longer true at the same time. |
| ||  Or | Instructs Rent Manager to consider an alternate comparison. As long as at least one of the two compared values is true, the function continues to iterate.  [$i=10 ; ""]  [$x=0; ""]  [System.While($i>=0 || $x<=5,echo($i) ;  echo(linefeed) ;  $i=$i-1;  $x=$x+1)]  Displays a backwards running count of the $i variable starting at the initial value of $i (i.e., 10) and counting down as long as $i is greater than or equal to 0 or $x is less than or equal to 5. This script writes the numbers 10 through 0 since one or both of the conditions remains true until $i is less than zero. |
| ++ Increment | Adds one to the current value of a variable.  [$i=0 ; ""]  [System.While($i<3,echo($i) ;  echo(linefeed) ;  $i=$i++;)]  Displays a running count of the $i variable starting at the initial value of $i (i.e., 0) as long as $i is less than 3. This script writes the numbers 0, 1, and 2, but not 3. Three is not less than three, so the loop ends because the condition is no longer true.  More Information  The ++ operator adds one to the current value of the variable but does not save the incremented value to the variable for reuse. To permanently change the variable using the ++ operator, you must write the script as $i=$i++, where $i is the variable. |
| --  Decrement | Subtracts one from the current value of a variable.  [$i=3 ; ""]  [System.While($i>0,echo($i) ;  echo(linefeed) ;  $i=$i--;)]  Displays a backwards running count of the $i variable starting at the initial value of $i (i.e., 3) and counting down as long as $i is greater than 0. This script writes the numbers 3, 2, and 1, but not 0. Zero is not greater than zero, so the loop ends because the condition is no longer true.  More Information  The -- operator subtracts one from the current value of the variable but does not save the decremented value to the variable for reuse. To permanently change the variable using the -- operator, you must write the script as $i=$i--, where $i is the variable. |

### Script Examples

The following scripts show various ways the function can be used:

[$i=0;

while($i<contactcount,

if(Contact($i).ShowOnBill()==1,echo (Contact($i).GreetingName() & linefeed),””);

$i=$i+1)]

Displays the contact names marked as Show on Statement/Labels for the selected tenant(s) on separate lines.

The variable $i sets the beginning value of the index to 0. The while function examines the number of contacts counted by comparing the index ($i) to the results of the ContactCount function.

While that index is below the total number of contacts, the contact is examined with the function ShowOnBill()==1, and ==1 specifies that this function should return as True to be included. Rent Manager goes to the contact that matches the number in the iterating variable, checks to see if that contact has Show on Statement/Labels enabled, and, if so, outputs that contact's greeting name and starts a new line with linefeed.

After that contact is evaluated, the while function adds a 1 to the index to indicate another contact has been examined. The While function loops again until reaching the total number of contacts on the account. At that time, the script finishes.

[$index=0;$totalsalary=0;””]

[system.while($index<ContactCount,

$totalsalary=$totalsalary+tenant.contact($index).userdefinedfield("Salary");

$index=$index+1;)]

[echo($totalsalary)]

Displays the total salary of all contacts of the current tenant account.

[$index=0;$totalsalary=0] sets the beginning value of the $index and $totalsalary variables at 0 but does not print, because ;”” was used. The $index variable is used to count each contact associated with the tenant.

The condition parameter examines the value of $index in relation to the ContactCount function. While $index is less than the ContactCount, the statement parameter adds the value from the user defined field of Salary and then adds 1 to the value of $index. Then the condition parameter is tested again.

The value of $totalsalary accumulates with each contact's salary until the value of $index is no longer less than ContactCount.

[echo($totalsalary)] then prints the final value of $totalsalary.

[$i=0;$SEP = ", ";  
While($i<ContactCount(),  
if($i<>0, echo($SEP), "");  
echo(Contact($i).GreetingName());  
$i=$i+1)]

Displays the greeting name for each contact, separated by a comma.

---

## Work Order Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Work-Order-Count.htm

This function displays the number of line items on the work orders that have inventory items specified for the selected issue.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().WorkOrderCount()]  Displays information found on the Work Orders Table tile on the issue's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[WorkOrderCount("ServiceIssueID", "PropertyShortNames", "UnitNames", "ItemNames", "VendorNames")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[WorkOrderCount("23")]

Displays the number of line items in the work order for service issue number 23.

#### PropertyShortNames

Enter the short name of the property specified on the work order. Multiple property names may be separated by commas.

[WorkOrderCount("","RIVER")]

Displays the number of line items in the work order that specify RIVER in the Property column.

#### UnitNames

Enter the name of the unit specified on the work order. Multiple unit names may be separated by commas.

[WorkOrderCount("","","17")]

Displays the number of line items in the work order that specify 17 in the Unit column.

#### ItemNames

Enter the inventory item specified on the work order. Multiple items may be separated by commas.

[WorkOrderCount("","","","Labor")]

Displays the number of line items in the work order that specify the inventory item Labor in the Item column.

#### VendorNames

Enter the name of the vendor specified on the work order. Multiple vendor names may be separated by commas.

[WorkOrderCount("","","","","Home Depot,Lowe's")]

Displays the number of line items in the work order that specify Home Depot and Lowe's in the Vendor column.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().WorkOrderCount()]

Displays the number of line items with inventory items in the work order for the selected service issue.

[ServiceManager(57).WorkOrderCount()]

Displays the number of line items with inventory items in the work order for service issue number 57.

[Unit().ServiceManager(1).WorkOrderCount()]

Displays the number of line items with inventory items in the work order for the second oldest service issue, as sorted by opened date, at the selected unit.

[Tenant().ServiceManager().WorkOrderCount("","","","","Home Depot")]

Displays the number of line items with Home Depot as the vendor in the oldest service issue for the selected tenant.

[$i = 0; while($i<WorkOrderCount("223"), echo(WorkOrder("223",$i) & linefeed); $i=$i+1]

Displays all line items with inventory items in the work order for service issue number 223 in their default format.

---

## Work Order Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Work-Order.htm

This function displays information from the line items that have an inventory item on the work order specified for the selected issue.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().WorkOrder()]  Displays information found on the Work Orders Table tile of the issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[WorkOrder("ServiceIssueID", "WorkOrderIndex", "PropertyShortNames", "UnitNames", "ItemNames", "VendorNames", "Format")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[WorkOrder("223")]

Displays information from the line items in the work order for service issue number 223.

#### WorkOrderIndex

Enter the index value of the work order line item you want to display. The first line item in the work order has an index value of 0, the second line item has an index value of 1, and so on.

[WorkOrder("223","1")]

Displays information from the first additional line item on the work order for service issue number 223.

#### PropertyShortNames

Enter the short name of the property specified on the work order. Multiple property names may be separated by commas.

[WorkOrderCount("","RIVER")]

Displays the number of line items in the work order that specify RIVER in the Property column.

#### UnitNames

Enter the name of the unit specified on the work order line item.

[WorkOrder("223","","","12A")]

Displays information from the first work order line item to specify the unit number 12A in the Unit column for service issue number 223.

#### ItemNames

Enter the inventory item specified on the work order line item.

[WorkOrder("223","","","","Parts")]

Displays information from the first work order line item to specify the inventory item Parts in the Item column for service issue number 223.

#### VendorNames

Enter the name of the vendor specified on the work order line item.

[WorkOrder("223","","","","","Home Depot")]

Displays information from the first work order line item to specify Home Depot in the Vendor column for service issue number 223.

#### Format

List details of each work order using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the Property, Unit, Item, Description, and Quantity variables separated by tabs:

"\t$_Property\t$_Unit\t$_Item\t$_Description\t$_Qty\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_Property | Displays the short name of the Property assigned to the work order line item. |
| $_Unit | Displays the name of the Unit assigned to the work order line item. |
| $_Item | Displays the inventory Item assigned to the work order line item. |
| $_Description | Displays the Description assigned to the work order line item. |
| $_Vendor | Displays the name of the Vendor assigned to the work order line item. |
| $_Qty | Displays the quantity assigned to the work order line item. |
| $_CostPrice | Displays the Cost assigned to the work order line item. |
| $_TotalCostPrice | Displays the total cost amount of all inventory items associated with the work order line item.  Total Cost Price = Cost x Quantity |
| $_SalePrice | Displays the Sale Price per inventory item on the work order line item. |
| $_TotalSalePrice | Displays the Total sale amount of all inventory items associated with the work order line item.  Total Sale Price = Sales Price x Quantity |
| $_HasInvoiceLink | Displays True if the Invoice Tenant option is checked on the work order line item. Displays False if it is not checked. |
| $_HasVendorBill | Displays True if the Vendor Bill option is checked on the work order line item. Displays False if it is not checked. |
| $_HasOwnerBill | Displays True if the Owner Bill option is checked on the work order line item. Displays False if it is not checked. |
| $_HasPOLink | Displays True if the PO option is checked on the work order line item. Displays False if it is not checked. |

WorkOrder("","","","","","","$_Property\t$_Unit\t$_Vendor\t$_TotalCostPrice\n")

Displays a new line with a customized list of the property, unit, vendor, and total cost, separated by tabs, for the selected work order line item.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().WorkOrder()]

Displays information from the first line item in the work order for the selected service issue.

[ServiceManager(57).WorkOrder()]

Displays information from the first line item in the work order for service issue number 57.

[Unit().ServiceManager(1).WorkOrder()]

Displays information from the first line item in the work order for the selected unit's second-oldest service issue.

[ServiceManager().WorkOrder("223","1","","","","","$_Vendor\n")]

Displays the name of the vendor on the first additional work order line item on service issue number 223.

[$i = 0; while($i<WorkOrderCount("223"), echo(WorkOrder("223",$i) & linefeed); $i=$i+1]

Displays all line items with inventory items in the work order for service issue number 223 in their default format.

---

## Year Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Year.htm

This function returns the year component of a date value. A non-date value returns a value of 1.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Year()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Year("Value")]

#### Value

Enter a date to return the year component value.

[Year("3/18/2016")]

Displays the value 2016.

### Script Examples

The following scripts show various ways the function can be used:

[System.Year("4/21/2014")]

Displays the value 2014.

[System.Year(System.Date)]

Displays the year component of the current date.

[System.Year(InsuranceExpirationDate)]

Displays the year the vendor's insurance expires as entered on the vendor's details page in the Miscellaneous tile.

---
