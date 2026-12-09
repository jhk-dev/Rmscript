# Rent Manager Script Functions (A–C)

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Abs Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Abs.htm

This function returns the absolute value of the given number or the value returned by another script function. If an alphabetic text value is used, the function returns a value of zero.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Abs()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Abs("Value")]

#### Value

Specify the value for which to retrieve the absolute value. It can be a literal value contained within double quotes or the value returned by another script function (with no quotes).

[Abs("-523.76")]

Displays the value 523.76.

[Abs(Balance)]

Displays the absolute value of the account balance.

### Script Examples

The following scripts show various ways the function can be used:

[System.Abs("-450.25")]

Displays the value 450.25.

[System.Abs(Tenant.Balance)]

Displays the absolute value of the tenant's Balance, since the value entered is a script function.

[System.Abs("Eight")]

Displays the value 0, since the value entered is an alphabetic string.

---

## Additional Recurring Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Additional-Recurring.htm

The AdditionalRecurring function displays the total value for any additional recurring charges added to a prospect's active rent quote(s), with the ability to select which charge types are examined and if the amount displays as currency. This script evaluates recurring charges associated with any units and other rentable items (ORIs).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Rent Quotes | [Prospect.RentQuotes().AdditionalRecurring()]  Displays the amount of additional recurring charges associated with a prospect's rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.RentQuotes().AdditionalRecurring("ChargeType","Currency")]

#### ChargeType

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types are examined. Each charge type should be separated by a comma.

[AdditionalRecurring("RC,DP")]

Displays the total amount of all additional recurring charges with a charge type of RC and DP associated with a prospect's rent quote.

#### Currency

Determine if the amount that displays should show as a currency value.

[AdditionalRecurring("","Currency")]

Display the total amount of all additional recurring charges associated with a prospect's rent quote with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $1,700.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.RentQuotes.AdditionalRecurring("PET","Currency")]

Displays the total amount of all additional recurring charges with a charge type of PET associated with the first rent quote listed on the prospect's account and the amounts formatted as currency.

[Prospect.RentQuotes(1).OneTimeChargeAmount("","Currency")]

Displays the total amount of all additional recurring charges associated with the second rent quote listed on the prospect's account and the amounts formatted as currency.

---

## Adjustment Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Adjustment-Amount.htm

This function displays the total amount of a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentAmount()]  Displays the dollar amount of the adjustment found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AdjustmentAmount("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment amounts. If no date is specified, the function defaults to the beginning of time.

[AdjustmentAmount("12/31/2026")]

Displays the dollar amount of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment amounts. If no date is specified, the function defaults to the end of time.

[AdjustmentAmount("","12/31/2026")]

Displays the dollar amount of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment amounts.

[AdjustmentAmount("","","5101")]

Displays the dollar amount of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[AdjustmentAmount("","","","One-time")]

Displays the dollar amount of the one-time expense adjustment with the earliest date.

[AdjustmentAmount("","","","Amortization")]

Displays the dollar amount of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[AdjustmentAmount("","","","","14")]

If it is a one-time adjustment, displays the dollar amount of expense adjustment number 14.

If it is an amortization adjustment, displays the dollar amount of the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().AdjustmentAmount("01/01/2026", "12/31/2026", "", "One-time")]

Displays the dollar amount of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentAmount("06/30/2026")]

Displays the dollar amount of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).AdjustmentAmount()]

Displays the dollar amount of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).AdjustmentAmount("","","","Amortization")]

Displays the dollar amount of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentAmount("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the dollar amount of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).AdjustmentAmount("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the dollar amount of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Adjustment Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Adjustment-Date.htm

This function displays the date information for a common area maintenance (CAM) expense adjustment for a tenant's specified lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment Class (Script) | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentDate()]  Displays the date of the adjustment found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AdjustmentDate("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment amounts. If no date is specified, the function defaults to the beginning of time.

[AdjustmentDate("12/31/2026")]

Displays the date of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment amounts. If no date is specified, the function defaults to the end of time.

[AdjustmentDate("","12/31/2026")]

Displays the date of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment dates.

[AdjustmentDate("","","5101")]

Displays the date of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[AdjustmentDate("","","","One-time")]

Displays the date of the one-time expense adjustment with the earliest date.

[AdjustmentDate("","","","Amortization")]

Displays the date of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[AdjustmentDate("","","","","14")]

If it is a one-time adjustment, displays the date of expense adjustment number 14.

If it is an amortization adjustment, displays the date of the first period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().AdjustmentDate ("01/01/2026", "12/31/2026", "", "One-time")]

Displays the date of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentDate("06/30/2026")]

Displays the date of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).AdjustmentDate()]

Displays the date of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).AdjustmentDate("","","","Amortization")]

Displays the date of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentDate("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the date of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).AdjustmentDate("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the date of the third period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Adjustment List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Adjustment-List.htm

This function displays the list of a common area maintenance (CAM) expense adjustments (separated by commas) for a tenant's specified lease.

The output of the function displays the adjustment's Ref #, GL Account, Adj. Date, Adj. Amount, and Internal Note, separated by commas.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment Class (Script) | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentList()]  Displays a list of the adjustments found on the CAM Expense Adjustmentspage. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AdjustmentList("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine the CAM adjustments. If no date is specified, the function defaults to the beginning of time.

[AdjustmentList("12/31/2026")]

Displays the list of all expense adjustments dated on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine the CAM adjustments. If no date is specified, the function defaults to the end of time.

[AdjustmentList("","12/31/2026")]

Displays the list of all expense adjustments dated on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine the CAM adjustment list.

[AdjustmentList("","","5101")]

Displays the list of all expense adjustments that expense GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[AdjustmentList("","","","One-time")]

Displays the list of all one-time expense adjustments.

[AdjustmentList("","","","Amortization")]

Displays the list of all amortization expense adjustments.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[AdjustmentList("","","","","14")]

If it is a one-time adjustment, displays information only for expense adjustment number 14.

If it is an amortization adjustment, displays the list of all periods of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().AdjustmentList("01/01/2026", "12/31/2026", "", "One-time")]

Displays the list of one-time CAM expense adjustments dated in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentList("06/30/2026")]

Displays the list of CAM expense adjustments dated on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().AdjustmentList("","","","Amortization","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease and is an amortization-type expense, displays the list of all periods in the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

---

## Aggregate Budget Value Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Aggregate-Budget-Value.htm

This function displays property or job-level financial data related to the budget of the selected property or job for a specified field.

More Information

This function must be used in conjunction with the FillBudget Function. The FillBudget function must be run first in your scripting to generate the collection of budgeted financial data as defined by your parameters (e.g., month and year start and end dates). Then, the AggregateBudgetValue function is used to retrieve a selected value from that data.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job Class (Script) | [Job().AggregateBudgetValue()]  Displays information found on the Budget tile of the selected job. |
| Property | [Property().AggregateBudgetValue()]  Displays property-level financial data related to the budget of the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AggregateBudgetValue("FieldName")]

#### Fields

Fields are listed in the Insertable Fields list and automatically populate in the letter template along with the associated function. This function has the following available fields:

| Field Name | Description |
| --- | --- |
| Controllable NOI (Net Operating Income) | [AggregateBudgetValue("ControllableNetOperatingIncome")]  Displays the net operating income of controllable accounts, calculated as follows:  ControllableNetOperatingIncome = Income - CostOfGoodsSold + OtherIncomeExpense - Expense  More Information  Controllable accounts represent income and expenses that typically can be controlled, adjusted, or influenced. For example, landscaping costs can be controlled based on how often the property pays someone to mow the lawn, plant flowers, etc. Controllable accounts are determined by your company. |
| Cost Of Goods Sold | [AggregateBudgetValue("CostOfGoodsSold")]  Displays the sum of all cost of goods sold-type GL account balances. |
| Expense | [AggregateBudgetValue("Expense")]  Displays the sum of all expense-type GL account balances. |
| Gross Profit | [AggregateBudgetValue("GrossProfit")]  Displays the remaining income after paying for the goods you sold or produced, calculated as follows:  GrossProfit = Income - CostOfGoodsSold |
| Income | [AggregateBudgetValue("Income")]  Displays the sum of all income-type GL account balances. |
| Net Income | [AggregateBudgetValue("NetIncome")]  Displays the total income minus total expenses, calculated as follows:  NetIncome = Income + OtherIncomeExpense - Expense - CostOfGoodsSold + NetNonControllableIncome + NonOperatingIncome - NonOperatingExpense |
| Net Non Controllable Income | [AggregateBudgetValue("NetNonControllableIncome")]  Displays the net income of all non-controllable Income and non-controllable expense-type accounts, calculated as follows:  NetNonControllableIncome = NonControllableIncome - NonControllableExpense  More Information  Non-controllable accounts represent income and expenses that typically cannot be controlled or changed (e.g., the mortgage cannot be lowered by the property manager). Controllable accounts are determined by your company. |
| Net Operating Income | [AggregateBudgetValue("NetOperatingIncome")]  Displays income minus non-controllable expenses related to your normal business activities, calculated as follows:  NetOperatingIncome = Income - CostOfGoodsSold + OtherIncomeExpense - Expense + NonControllableIncome - NonControllableExpense  More Information  Operating accounts represent income and expenses related to typical activities of the business (e.g., rent income is common for properties). Operating accounts are determined by your company. |
| Non Controllable Expense | [AggregateBudgetValue("NonControllableExpense")]  Displays the sum of all non-controllable expense-type GL account balances. |
| Non Controllable Income | [AggregateBudgetValue("NonControllableIncome")]  Displays the sum of all non-controllable Income-type GL account balances. |
| Non Operating Expense | [AggregateBudgetValue("NonOperatingExpense")]  Displays the sum of all non-operating expense-type GL account balances not directly related to daily business (e.g., office supplies, coffee, maintenance on company vehicles). |
| Non Operating Income | [AggregateBudgetValue("NonOperatingIncome")]  Displays the sum of all non-operating income-type GL account balances not related to daily business (e.g., vending machines, laundry machines). |
| Other Expense | [AggregateBudgetValue("OtherExpense")]  Displays the sum of all other expense-type GL account balances. |
| Other Income | [AggregateBudgetValue("OtherIncome")]  Displays the sum of all other income-type GL account balances. |
| Other Income & Expense | [AggregateBudgetValue("OtherIncomeExpense")]  Displays the difference between other income-type GL accounts and other expense-type GL accounts, calculated as follows:  OtherIncomeExpense = OtherIncome - OtherExpense |

### Script Examples

The following scripts show various ways the function can be used. These examples assume FillBudget is run prior to these AggregateBudgetValue scripts to generate a collection of financial data.

[Property().AggregateBudgetValue("NetIncome")]

Displays the budgeted net income total for the property.

[Job().AggregateBudgetValue("Expense")]

Displays the budgeted sum of the balances of all expense-type GL accounts for the job.

---

## Aggregate Chart Value Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Aggregate-Chart-Value.htm

This function displays property- or unit-level financial data related to the selected property or unit based on the specified field.

More Information

This function must be used in conjunction with the FillChart Function. The FillChart function must be run first in your scripting to generate the collection of financial data as defined by your parameters (e.g., date range and accounting basis). Then, the AggregateChartValue function is used to retrieve a selected value from that data.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().AggregateChartValue()]  Displays information from the Job General Ledger report. |
| Asset | [Asset().AggregateChartValue()]  Displays information from the Unit General Ledger report for the asset. |
| Property | [Property().AggregateChartValue()]  Displays information from the General Ledger report for the property. |
| Unit | [Unit().AggregateChartValue()]  Displays information from the Unit General Ledger report for the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AggregateChartValue("FieldName")]

#### Fields

Fields are listed in the Insertable Fields list and automatically populate in the letter template along with the associated function. This function has the following available fields:

| Field Name | Description |
| --- | --- |
| Controllable NOI (Net Operating Income) | AggregateChartValue("ControllableNetOperatingIncome")]  Displays the net operating income of controllable accounts, calculated as follows:  ControllableNetOperatingIncome = Income - CostOfGoodsSold + OtherIncomeExpense - Expense  More Information  Controllable accounts represent income and expenses that typically can be controlled, adjusted, or influenced. For example, landscaping costs can be controlled based on how often the property pays someone to mow the lawn, plant flowers, etc. Controllable accounts are determined by your company. |
| Cost Of Goods Sold | [AggregateChartValue("CostOfGoodsSold")]  Displays the sum of all cost of goods sold-type GL account balances. |
| Expense | [AggregateChartValue("Expense")]  Displays the sum of all expense-type GL account balances. |
| Gross Profit | [AggregateChartValue("GrossProfit")]  Displays the remaining income after paying for the goods you sold or produced, calculated as follows:  GrossProfit = Income - CostOfGoodsSold |
| Income | [AggregateChartValue("Income")]  Displays the sum of all income-type GL account balances. |
| Net Income | [AggregateChartValue("NetIncome")]  Displays the total income minus total expenses, calculated as follows:  NetIncome = Income + OtherIncomeExpense - Expense - CostOfGoodsSold + NetNonControllableIncome + NonOperatingIncome - NonOperatingExpense |
| Net Non Controllable Income | [AggregateChartValue("NetNonControllableIncome")]  Displays the net income of all non-controllable Income and non-controllable expense-type accounts, calculated as follows:  NetNonControllableIncome = NonControllableIncome - NonControllableExpense  More Information  Non-controllable accounts represent income and expenses that typically cannot be controlled or changed (e.g., the mortgage cannot be lowered by the property manager). Controllable accounts are determined by your company. |
| Net Operating Income | [AggregateChartValue("NetOperatingIncome")]  Displays income minus non-controllable expenses related to your normal business activities, calculated as follows:  NetOperatingIncome = Income - CostOfGoodsSold + OtherIncomeExpense - Expense + NonControllableIncome - NonControllableExpense  More Information  Operating accounts represent income and expenses related to typical activities of the business (e.g., rent income is common for properties). Operating accounts are determined by your company. |
| Non Controllable Expense | [AggregateChartValue("NonControllableExpense")]  Displays the sum of all non-controllable expense-type GL account balances. |
| Non Controllable Income | [AggregateChartValue("NonControllableIncome")]  Displays the sum of all non-controllable Income-type GL account balances. |
| Non Operating Expense | [AggregateChartValue("NonOperatingExpense")]  Displays the sum of all non-operating expense-type GL account balances not directly related to daily business (e.g., office supplies, coffee, maintenance on company vehicles). |
| Non Operating Income | [AggregateChartValue("NonOperatingIncome")]  Displays the sum of all non-operating income-type GL account balances not related to daily business (e.g., vending machines, laundry machines). |
| Other Expense | [AggregateChartValue("OtherExpense")]  Displays the sum of all other expense-type GL account balances. |
| Other Income | [AggregateChartValue("OtherIncome")]  Displays the sum of all other income-type GL account balances. |
| Other Income & Expense | [AggregateChartValue("OtherIncomeExpense")]  Displays the difference between other income-type GL accounts and other expense-type GL accounts, calculated as follows:  OtherIncomeExpense = OtherIncome - OtherExpense |

### Script Examples

The following scripts show various ways the function can be used. These examples assume FillChart is run prior to these AggregateChartValue scripts to generate a collection of financial data.

[Property().AggregateChartValue("NetIncome")]

Displays the net income (total income minus total expenses) for the selected property.

[Unit().AggregateChartValue("Expense")]

Displays the sum of the balances of all expense-type GL accounts for the selected unit.

[Owner().Ownership().Property.AggregateChartValue("Income")]

Displays the sum of the balances of all income-type GL accounts for the property of the first ownership listed alphabetically for the selected owner account.

[Tenant().Lease().Unit.AggregateChartValue("GrossProfit")]

Displays the gross profit (income minus cost of goods sold) for the unit of the first lease listed for the selected tenant.

---

## Allowed to Enter Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Allowed-to-Enter.htm

This function displays whether the service issue of the selected property, tenant, prospect, or unit has the Allowed to Enter option checked. The function displays True if the option is checked and False if the option is not checked.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().AllowedToEnter()]  Displays information found in the Issue Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AllowedToEnter("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue #.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[AllowedToEnter("57")]

Displays True if the Allowed to Enter option is checked in service issue number 57 and False if the option is not checked.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().ServiceManager().AllowedToEnter()]

Displays True if the first service issue associated with the selected prospect has the Allowed to Enter option checked and False if it does not.

[ServiceManager().AllowedToEnter("112")]

Displays True if the Allowed to Enter option is checked in service issue number 112 and False if it is not.

---

## Amenity Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Amenity.htm

This function displays information about an amenity preferred by a tenant. Amenities are unit features or conveniences such as fireplaces, patios, pools, and so on.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect().Amenity()]  Displays information found on the prospect Preferences tile of a prospect whose Status has changed to Tenant. |
| Unit | [Unit().Amenity()]  Displays information about the amenities on the unit's Amenities tile, as listed from top to bottom. |
| Property | [Property().Amenity()]  Displays information found in the Property Amenities pop-up on the property's details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Amenity("Index","Field")]

#### Index

Select the sequential checked amenity to examine. The first amenity has an index value of 0, the second amenity has an index value of 1, and so on. If no parameter is specified, the index defaults to 0.

[Amenity("1")]

Displays the first additional checked amenity listed.

#### Field

Specify which of the amenity fields to examine:

| Field | Description |
| --- | --- |
| Comment | [Amenity("","Comment")]  Displays the information in the Comment field of the amenity. |
| Name | [Amenity("","Name")]  Displays the information in the Name field of the amenity. |
| Price | [Amenity("","Price")]  Displays the information in the Price field of the amenity.  More Information  Property-level amenities do not have a Price field. Adding the Price function does not return any results for property-level amenities. |

[Amenity("1","Comment")]

Displays the text from the Comment field of the first additional checked amenity.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().Amenity()]

Displays the name of the preferred amenity specified for the prospect who is now the selected tenant.

[Unit().Amenity()]

Displays the first checked amenity for the unit of the first-lease listed for the selected tenant.

[Unit().Amenity("2","Name")]

Displays the Name of the third checked amenity for the unit of the first-lease listed for the selected tenant.

[Unit().Amenity("","Price")]

Displays the price of the first checked amenity for the unit of the first lease listed for the selected tenant.

[Property().Amenity()]

Displays the name of the first checked amenity available at the property.

[Property().Amenity("1","Name")]

Displays the name of the first additional checked amenity for the property listed in the amenities field.

---

## Amount Charged Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Amount-Charged.htm

This function displays the total amount charged to all the tenants of the property.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.AmountCharged()]  Displays information found in the View Transactions pop-up of the tenants for the asset's financial property. |
| Property | [Property().AmountCharged()]  Displays information found in the View Transactions pop-up for the tenants of the specified property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AmountCharged("FromDate","ToDate","ChargeTypes")]

More Information

Entering parameters for the AmountCharged function determines how the script examines the data in the following ways:

- If you enter a ToDate, it examines charges on or before that date.
- If you enter a FromDate, it examines charges on or after that date.
- If you enter both a ToDate and FromDate, it examines all charges in the date range.
- If you don't enter ToDate and FromDate parameters, the function only examines charges from today.

#### FromDate

Specify the date on or after which to examine charges posted. If no date is specified, the function uses today's date.

[AmountCharged("1/1/2026")]

Displays the total amount of charges posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine charges posted. If no date is specified, the function uses today's date.

[AmountCharged("","6/1/2026")]

Displays the total amount of charges posted on or before June 1, 2026.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[AmountCharged("1/12026","","RC,LC")]

Examines the posted charge amounts for Rent Charge (RC) and Late Charge (LC) charge types since January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().AmountCharged()]

Displays the total amount charged today for all tenants of the property.

[Tenant().Property.AmountCharged("3/1/2026")]

Displays the total amount charged since 3/1/2026 for all tenants of the selected tenant's default property.

[Asset().FinancialProperty.AmountCharged("2/1/2026","3/31/2026")]

Displays the total amount charged from 2/1/2026 to 3/31/2026 for all tenants of the asset's financial property.

[Property().AmountCharged("1/1/2026","2/28/2026","RC")]

Displays the total Rent Charge (RC) amount charged from 1/1/2026 to 2/28/2026 for all tenants of the property.

[Tenant().Lease().Property.AmountCharged("4/1/2026")]

Displays the total amount charged since 4/1/2026 for all tenants of the property of the tenant's first listed lease.

[Tenant().Lease(1).Property.AmountCharged("","","RC")]

Displays the total Rent Charge (RC) amount charged today for all tenants of the property of the tenant's first additional lease.

---

## Amount Paid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Amount-Paid.htm

This function displays the total amount paid by all tenants of a property.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.AmountPaid()]  Displays information found View Transactions page for the tenants of the financial property of the asset. |
| Property | [Property().AmountPaid()]  Displays information found View Transactions page for the tenants of the specified property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AmountPaid("FromDate","ToDate","ChargeTypes")]

More Information

Entering parameters for the AmountPaid function determines how the script will examine the data in the following ways:

- If you enter a ToDate, it examines payments on or before that date.
- If you enter a FromDate, it examines payments on or after that date.
- If you enter both, it examines all payments in the date range.
- If you don't enter ToDate and FromDate parameters, the function examines payments from today only.

#### FromDate

Specify the date on or after which to examine payments made. If no date is specified, the function uses today's date.

[AmountPaid("1/1/2026")]

Displays the total amount of payments made on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine payments made. If no date is specified, the function uses today's date.

[AmountPaid("","6/1/2026")]

Displays the total amount of payments made on or before June 1, 2026.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[AmountPaid("1/12026","","RC,LC")]

Examines the amounts of payments made for Rent Charge (RC) and Late Charge (LC) charge types since January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().AmountPaid()]

Displays the total amount paid today by all tenants of the property:

[Tenant().Property.AmountPaid("3/1/2026")]

Displays the total amount paid since March 1, 2026 by all tenants of the selected tenant's default property.

[Asset().FinancialProperty.AmountPaid("2/1/2026","3/31/2026")]

Displays the total amount paid between February 1, 2026 and March 31, 2026 by all tenants of the asset's financial property.

[Property().AmountPaid("1/1/2026","2/28/2026","RC")]

Displays the total Rent Charge (RC) amount paid between January 1, 2026 and February 28, 2026 by all tenants of the property.

[Tenant().Lease().Property.AmountPaid("4/1/2026")]

Displays the total amount paid since April 1, 2026 by all tenants of the property of the tenant's first listed lease.

[Tenant().Lease(1).Property.AmountPaid("","","RC")]

Displays the total Rent Charge (RC) amount paid today by all tenants of the property of the tenant's first additional lease.

---

## Ask Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Ask.htm

This function asks the Rent Manager user a question and records the response. In most cases, the user response is either displayed or stored in a variable that can be used later in another scripting function.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Ask()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Ask("Question","Reference")]

More Information

If two or more Ask functions are used with the same Question and have either no Reference parameter or identical Reference parameters, only the first Ask prompt displays. The system uses the answer to this question for all subsequent Ask functions with the same Question and, if applicable, Reference parameter.

To prompt the user to respond to each Ask function with an identical Question value, include a unique Reference parameter value for each.

#### Question

Specify the question that displays to the user who is running the script.

[Ask("Date of Birth")]

Prompts the user to enter a response to the question in the quotation marks (in this example, their date of birth).

#### Reference

Enter a unique numeric value to allow multiple prompts in cases of identical questions.

[Ask("Date of Birth",1);Ask("Date of Birth",2)]

Prompts the user to enter a response to the question two times.

### Script Examples

The following scripts show various ways the function can be used:

[System.Ask("In what city were you born?")

Prompts the user to enter the city where they were born. The result displays.

[$mysalary = System.Ask("Annual Salary")]

Prompts the user to enter their salary. The result displays and is also stored in a variable called $mysalary. This variable can then be used in another scripting function.

For example, the following script displays the salary amount stored in the variable in currency-format (with dollar sign, thousands separator, and two decimal places): [System.Format($mysalary,"Currency")]

[$mysalary = System.Ask("Annual Salary");""]

Prompts the user to enter a yearly salary. The results do not display because ;"" was added and the answer is stored in the $mysalary variable.

[$a1 = System.Ask("Number of Pets?"); $a2 = System.Ask("Number of Pets?"); $a1 + $a2]

Prompts the user once to enter their number of pets. The same answer displays twice, both answers are added together, and that total is displayed.

[$a1 = System.Ask("Number of Pets?",3); $a2 = System.Ask("Number of Pets?",4); $a1 + $a2]

Prompts the user twice to enter their number of pets. The two answers both display, are added together, and that total displays.

---

## Asset Image Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Asset-Image.htm

The AssetImage function displays the specified image associated with the selected asset based on the image type.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Class().Asset().AssetImage()]  Displays information from the asset's Images tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AssetImage("ImageType","ImageIndex","Width","Height","IsInches")]

#### ImageType

Enter the name of the image type as it displays on the image header.

[AssetImage("Exterior")]

Displays the first image of the Exterior image type, based on the order established in the asset's Images tile.

#### ImageIndex

Enter the index value of the image type to display. The first image of a particular image type has an index value of 0, the second has an index value of 1, and so on.

[AssetImage("Exterior","1")]

Displays the second image of the Exterior image type, based on the order established in the asset's Images tile.

#### Width

Specify the width of the image. If a height parameter value is not specified after the width, the image is scaled proportionately.

[AssetImage("Furnace","","100")]

Displays the first image of the Furnace image type, based on the order established in the asset's Images tile, scaled to 100 pixels wide and a proportional height.

#### Height

Specify the height of the image. If a width parameter value is not specified before the height, the image is scaled proportionally.

[AssetImage("Furnace","1","","50")]

Displays the second image of the Furnace image type, based on the order established in the asset's Images tile, scaled to 50 pixels high and a proportional width.

#### IsInches

Enter the value False if the width and height are in pixels and True if they are in inches. If no parameter value is specified, the function defaults to False.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[AssetImage("Furnace","","3","","True")]

Displays the first image of the Furnace image type, based on the order established in the asset's Images tile, scaled to three inches wide and a proportional height.

[AssetImage("Furnace","","","5","Y")]

Displays the first image of the Furnace image type, based on the order established in the asset's Images tile, scaled to five inches high and a proportional width.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Asset().AssetImage("Exterior")]

Displays the first image of the image type Exterior for the selected asset, based on the order established in the asset's Images tile.

[Tenant().Asset().AssetImage("Furnace","1")]

Displays the second image of the image type Furnace for the selected asset, based on the order established in the asset's Images tile.

[Tenant().Asset().AssetImage("Shed","","5","","Yes")]

Displays the first image of the image type Shed, based on the order established in the asset's Images tile, scaled to five inches wide and a proportional height for the selected asset.

---

## Assigned Closed Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Assigned-Closed-Date.htm

This function displays either the Closed date of the service issue that was most recently entered by a user or the original Closed date (if the user has not changed it).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().AssignedClosedDate()]  Displays information found on the Issue details page or the Issues page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AssignedClosedDate("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[AssignedClosedDate("23")]

Displays the Closed date of service issue number 23.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().AssignedClosedDate()]

Displays the date and time currently in the Closed field of the first service issue associated with the selected unit.

[ServiceManager().AssignedClosedDate("53")]

Displays the date and time currently in the Closed field on service issue number 53.

---

## Assigned Open Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Assigned-Open-Date.htm

This function displays either the Opened date of the service issue that was most recently entered by the user or the original Opened date (if the user has not changed it).

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().AssignedOpenDate()]  Displays information found on the Issue details page or the Issues page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AssignedOpenDate("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[AssignedOpenDate("23")]

Displays the Opened date of service issue number 23.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().AssignedOpenDate()]

Displays the date and time currently in the Opened field of the first service issue associated with the selected unit.

[ServiceManager().AssignedOpenDate("53")]

Displays the date and time currently in the Opened field on service issue number 53.

---

## Assignee Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Assignee.htm

This function displays the Rent Manager user selected in the Assigned To User field of the specified service issue.

The class that utilizes this function and the location from where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Assignee()]  Displays information found on the Details tile of the issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Assignee("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Assignee("53")]

Displays the user assigned to service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().Assignee()]

Displays the user assigned to the oldest service issue for the selected tenant, as shown in the tenant's History/Notes tile.

[ServiceManager().Assignee("102")]

Displays the user assigned to service issue number 102.

[Unit().ServiceManager().Assignee("75")]

Displays the user assigned to service issue number 75.

[Property().ServiceManager().Assignee("214")]

Displays the user assigned to service issue number 214.

---

## Availability Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Availability.htm

This function displays the specified information about the selected unit as shown on the unit's Occupancy tile, including the next occupant's name, account number, move-in date, and move-out date.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().Availability()]  Displays information from the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Availability("FieldName")]

#### Fields

The following fields are available to use as a parameter:

| Field Name | Description |
| --- | --- |
| Next Move In Date | [Availability("NextMoveInDate")]  Displays the move-in date for the next occupant of the unit. |
| Next Move Out Date | [Availability("NextMoveOutDate")]  Displays the move-out date for the next occupant of the unit. |
| Next Occupant | [Availability("NextOccupant")]  Displays the first and last name of the next occupant of the unit. |
| Next Occupant Account Number | [Availability("NextOccupantAccountNumber")]  Displays the system-generated account number of the next occupant of the unit. |

### Script Examples

The following scripts show various ways the function can be used:

[Unit().Availability("NextMoveInDate")]

Displays the Move In date for the next tenant scheduled to occupy the selected unit.

[Tenant().Unit().Availability("NextMoveOutDate")]

Displays the Move Out date for the next tenant scheduled to occupy the unit of the selected tenant's first-listed lease.

[Unit().Availability("NextOccupant")]

Displays the name of the next tenant scheduled to occupy the selected unit.

[Property().Unit(20B).Availability("NextOccupantAccountNumber")]

Displays the system-generated account ID of the next tenant scheduled to occupy unit 20B at the selected property.

---

## Available Unit Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Available-Unit-Count.htm

This function displays the number of units available at the selected property on the specified date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.AvailableUnitCount()]  Displays information found on the details page of the asset's financial property. |
| Property | [Property().AvailableUnitCount()]  Displays information found on the details page of the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AvailableUnitCount("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the number of available units. If no date is specified, today's date is used by default.

[AvailableUnitCount("1/1/2026")]

Displays the number of available units as of January 1, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[AvailableUnitCount("","Studio")]

Displays the number of units with a unit type of Studio that are available today.

### Script Examples

[Property().AvailableUnitCount()]

Displays the number of units available today at the selected property.

[Property().AvailableUnitCount("","2Bed")]

Displays the number of units with the type of 2Bed available today at the selected property.

[Tenant().Property.AvailableUnitCount("3/1/2026")]

Displays the number of units available on March 1, 2026 at the default property listed for the selected tenant.

[Tenant().Lease().Property.AvailableUnitCount("4/1/2026")]

Displays the number of units available on April 1, 2026 at the property of the first lease listed for the selected tenant.

[Tenant().Lease().Property.AvailableUnitCount("4/1/2026","Studio")]

Displays the number of units available on April 1, 2026 that are also of the Studio type at the property of the first lease listed for the selected tenant.

---

## Available Unit List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Available-Unit-List.htm

This function displays a list of unit names (separated by commas) of available units at the selected property on the specified date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.AvailableUnitList()]  Displays information found on the Occupancy tile of each unit at the financial property. |
| Property | [Property().AvailableUnitList()]  Displays information found on the Occupancy tile of each unit at the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[AvailableUnitList("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the list of unit IDs. If no date is specified, today's date is used by default.

[AvailableUnitList("1/1/2026")]

Displays a list of unit names, separated by commas, of units that are available as of January 1, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[AvailableUnitList("","Studio")]

Displays a list of unit names, separated by commas, of units of the Studio type that are available today.

### Script Examples

The following scripts show various ways the function can be used:

[Property().AvailableUnitList()]

Displays a list of unit names for units available today at the selected property.

[Property().AvailableUnitList("","Retail")]

Displays a list of unit names for units with the type of Retail available today at the selected property.

[Tenant().Property.AvailableUnitList("3/1/2026")]

Displays a list of unit names for units available on 3/1/2026 at the default property listed for the selected tenant.

[Tenant().Lease().Property.AvailableUnitList("4/1/2026")]

Displays a list of unit names for units available on 4/1/2026 at the property of the first lease listed for the selected tenant.

[Tenant().Lease().Property.AvailableUnitList("4/1/2026","1Bed")]

Displays a list of unit names for units available on 4/1/2026 that are also of the type of 1Bed at the property of the first lease listed for the selected tenant.

[Asset().FinancialProperty.AvailableUnitList()]

Displays a list of unit names for units available today at the financial property of the selected asset.

---

## Available Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Available.htm

This function displays whether the selected unit is available to be occupied on the specified date. The function outputs True if the unit is available and False if it is not available.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().Available()]  Displays information from the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Available("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the unit availability. If no date is specified, today's date is used by default.

[Available("1/1/2026")]

Displays whether the unit is available as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().Available()]

Displays True if the selected unit is available as of today. Otherwise, it displays False.

[Unit().Available("3/1/2026")]

Displays True if the selected unit is available on March 1, 2026. Otherwise, it displays False.

[Unit(132).Available("3/1/2026")]

Displays True if the unit with the system-generated account ID number 132 is available on March 1, 2026. Otherwise, it displays False.

---

## Balance Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Balance.htm

This function displays an account's balance as of a specified date.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Lease().Balance()]  Displays information from the selected lease as found on the tenant's Transactions tile. |
| Owner | [Owner().Balance()]  Displays information found on the owner's Mgmt Company pop-up. |
| PrimaryOwner | [Class().PrimaryOwner.Balance()]  Displays information found on the primary owner's Mgmt Company pop-up. |
| Reservation | [Class().Reservation().Balance()]  Displays information on the reservation's details page on the Transactions tab. |
| Tenant | [Tenant().Balance()]  Displays information found on the tenant's Transactions pop-up. |
| Vendor | [Vendor().Balance()]  Displays information found on the vendor's Transactions pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Balance("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the balance.

If you do not enter a date, Rent Manager examines transactions from the beginning of time until the end of time.

If you enter today's date, any transactions from the beginning of time up to and including that date are calculated as part of the balance. Future transactions entered on the account are not included.

If you enter a future date, any transactions from the beginning of time up to and including that date are calculated as part of the balance.

[Balance("1/1/2026")]

Displays the account balance as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Vendor().Balance()]

Displays the balance of the vendor.

[Tenant().Balance("12/7/2026")]

Displays the balance of the tenant as of 12/7/2026.

[Tenant().Lease().Balance()]

Displays the balance of the tenant's first lease.

[Owner().Balance("12/7/2026")]

Displays the balance of the owner as of 12/7/2026.

---

## Bank Balance Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Bank-Balance.htm

This function displays the total bank balance of all active ownerships of the selected owner and property as of a specified date. Active ownerships are determined by the Contract Start and Contract End dates on the owner's Ownership pop-up. Optionally, a parameter allows the balances of inactive ownerships to be included.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Owner | [Owner().BankBalance()]  Displays information found on the owner's Checks page. |
| Primary Owner | [Class().PrimaryOwner.BankBalance()]  Displays information found on the owner's Checks page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BankBalance("FromDate","IsIncludeInactiveContracts")]

#### FromDate

Specify the date on or after which to examine bank balances. If no date is specified, the function uses today's date.

[BankBalance("1/1/2026")]

Displays the total bank balance of the owner's ownerships active as of January 1, 2026.

#### IsIncludeInactiveContracts

Specify whether to include the bank balances of inactive ownerships. By default, True is used, meaning both active and inactive bank balances are calculated. False means only active ownerships are calculated.

[BankBalance("","False")]

Displays the total bank balance of only active ownerships as of today.

### Script Examples

The following scripts show various ways the function can be used:

[Owner().BankBalance()]

Displays the total bank balance of active ownerships of the current owner as of today.

[Property().PrimaryOwner.BankBalance()]

Displays the total bank balance of active ownerships of the primary owner on the current property's Owners tile as of today.

[Owner().BankBalance("1/1/2026","true")]

Displays the total bank balance of active and inactive ownerships of the current owner as of January 1, 2026.

[Property().Owner(1).BankBalance()]

Displays the total bank balance of active ownerships of the first additional owner alphabetically for the current property as of today.

[Property(102).Owner().BankBalance()]

Displays the total bank balance of active ownerships of the first owner alphabetically of the property with the system generated account ID number 102 as of today.

---

## Board Member List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Board-Member-List.htm

This function displays the list of members on the association board of a property with the Property Type of Association selected on the property's General tile.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().BoardMemberList()]  Displays information on the association-type property's Board Members pop-up. |
| FinancialProperty | [Class().FinancialProperty.BoardMemberList()]  Displays information on the home or asset's association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BoardMemberList("AsOfDate","Role","Format")]

#### AsOfDate

Specify the date for which to retrieve the list of board members.

If no date is specified, today's date is used by default.

[BoardMemberList("3/14/2026")]

Displays the list of board members as of March 14, 2026.

#### Role

Specify the role of these board members you wish to examine. If no role is specified, all roles display.

[BoardMemberList("","Secretary")]

Displays the list of board members with the role of "Secretary" as of today.

#### Format

List details of each member on the Board Members tab using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the members' first and last names:

"\t$_FirstName\t$_LastName\n"

Variables

The following variables may be used in the Format parameter. These return data from the association-type property's Board Members pop-up.

| Variable | Description |
| --- | --- |
| $_Comments | Displays the Comments entered for the board member. |
| $_Email | Displays the Email address entered for the board member. |
| $_FirstName | Displays the first name of the board member. |
| $_LastName | Displays the last name of the board member. |
| $_Role | Displays the Role of the board member. |
| $_TermEnd | Displays the end date of the board member's term. |
| $_TermStart | Displays the start date of the board member's term. |

[BoardMemberList("","","\t$_LastName\t$_Role\t$_Comments\n")]

Displays a new line with a customized list of the last name, role, and comments for all board members as of today.

### Script Examples

The following scripts show various ways the function can be used:

[Property().BoardMemberList()]

Displays a new line with the default formatted text string for each member on the association-type property's Board Members pop-up.

[Property().BoardMemberList("06/01/2026")]

Displays a new line with the default formatted text string for each member on the Board Members tab on the association-type property's Board Members pop-up as of June 1, 2026.

[Property().BoardMemberList("01/01/2026","Treasurer")]

Displays a new line with the default formatted text string for each member on the association-type property's Board Members pop-up with a role of Treasurer as of January 1, 2026.

[Property().BoardMemberList("","","\t$_LastName\t$_Role\t$_TermStart\t$_TermEnd\n")]

Displays a new line with a customized list of last name, role, term start date, and term end date for each member on the association-type property's Board Members pop-up as of today.

The output displays as shown below:

---

## Board Member Status Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Board-Member-Status.htm

This function displays the status of the contact on the board of a property with the Property Type of Association selected on the property's Board Members pop-up. A status of Past, Current, or Future displays based on the board member's Term Start and Term End dates on the association-type property's Board Members pop-up.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().BoardMemberStatus()]  Displays a status based on information on the association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BoardMemberStatus("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the board member's status.

If no date is specified, today's date is used by default.

[BoardMemberStatus("3/14/2026")]

Displays the status of the board member as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().BoardMemberStatus()]

Displays the status of the primary contact of a tenant as a board member as of today.

[Tenant().Contact(1).BoardMemberStatus("6/1/2026")]

Displays the status of the first additional contact of a tenant as a board member as of June 1, 2026.

---

## Board Role Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Board-Role.htm

This function displays the contact's role on the board of a property with the Property Type of Association selected on the property's details page.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().BoardRole()]  Displays information on the association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BoardRole("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the contact's board role. If no date is specified, today's date is used by default.

[BoardRole("3/14/2026")]

Displays the role of the board member as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().BoardRole()]

Displays the board role of the tenant's primary contact as of today.

[Tenant().Contact(1).BoardRole("6/1/2026")]

Displays the board role of the tenant's first additional contact as of June 1, 2026.

---

## Board Term End Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Board-Term-End.htm

This function displays the end date of the contact's term on the board of a property with the Property Type of Association selected on the property's details page.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().BoardTermEnd()]  Displays information on the association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BoardTermEnd("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the contact's board term end date.

If no date is specified, today's date is used by default.

[BoardTermEnd("3/14/2026")]

Displays the Term End date of the board member as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().BoardTermEnd()]

Displays the term end date of the tenant's primary contact on the board as of today.

[Tenant().Contact(1).BoardTermEnd("6/1/2026")]

Displays the term end date of the tenant's first additional contact as of June 1, 2026.

---

## Board Term Start Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Board-Term-Start.htm

This function displays the start date of the contact's term on the board of a property with the Property Type of Association selected on the property's details page.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().BoardTermStart()]  Displays information on the association-type property's Board Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BoardTermStart("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the contact's board term start date. If no date is specified, today's date is used by default.

[BoardTermStart("3/14/2026")]

Displays the Term Start date of the board member as of March 14, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().BoardTermStart()]

Displays the term start date of the tenant's primary contact on the board as of today.

[Tenant().Contact(1).BoardTermStart("6/1/2026")]

Displays the term start date of the tenant's first additional contact as of June 1, 2026.

---

## Budget Comment Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Budget-Comment.htm

This function displays the comment entered on the Budget grid of the selected property based on the specified general ledger (GL) account number, year, and month of the budget.

More Information

This function must be used in conjunction with the Fill Budget function. The FillBudget function must be run first in your script to generate the collection of budgeted financial data as defined by your parameters (e.g., month and year start and end dates). Then, the BudgetComment function is used to retrieve comments from that data.

To display comments for multiple Chart Accounts, you need to run the FillBudget function only once to generate data. You can then run the BudgetComment function multiple times with different chart account numbers.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().BudgetComment]  Displays information found on the job's Budget tile. |
| Property | [Property().BudgetComment()]  Displays information found on the Budget Item Details pop-up found on the Budget page for the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BudgetComment("AccountNumber","Year","Month")]

Warning

The parameters listed below apply only to the function when it is used with the Property class. If using this function with the Job class, there are no available parameters.

#### AccountNumber

Examine the chart account with this general ledger (GL) account number.

[BudgetComment("1001","2026")]

Displays the budget comment entered for the chart account with GL account number 1001 for the budget year specified in the second parameter.

#### Year

Enter the two-digit or four-digit value for the budget year you wish to examine.

[BudgetComment("1001","2026")]

Displays the budget comment entered for the chart account with GL account number 1001 in the budget year 2026.

#### Month

Enter the numerical value (e.g., 1–12) for the month whose budget comment displays.

If no Month parameter is specified, this function displays the comment entered for the GL account Total (for P&L budgets) or Final (for Balance Sheet budgets) columns.

[BudgetComment("1001","2026","7")]

Displays the budget comment entered for the chart account with GL account number 1001 for July, 2026.

### Script Examples

[Property().BudgetComment("4101","2026","6")]

From the data generated by the FillBudget function, this displays the budget comment entered for the chart account with GL account number 4101 for June, 2026.

[Property().BudgetComment("4101","2026")]

From the data generated by the FillBudget function and with no Month parameter specified, this displays the budget comment entered for the 4101 GL account Total (for P&L budgets) or Final (for Balance Sheet budgets) columns in a 2026 budget.

---

## Budget Value Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Budget-Value.htm

This function displays property-level general ledger (GL) account data related to the budget of the selected property or the property of an ownership of the selected owner based on the specified GL account number and field.

More Information

This function must be used in conjunction with the Fill Budget Function. The FillBudget function must be run first in your scripting to generate the collection of budgeted financial data as defined by your parameters (e.g., month and year start and end dates). Then, the BudgetValue function is used to retrieve a selected value from that data.

To display values for multiple Chart Accounts from the same date range, you need to run the FillBudget function only once to generate data. You can then run the BudgetValue function multiple times with different chart account numbers.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().BudgetValue()]  Displays information found on the job's Budget tile. |
| Property | [Property().BudgetValue()]  Displays information found on the Budget pop-up for the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[BudgetValue("AccountNumber","FieldName")]

#### AccountNumber

Examine the chart account with this general ledger (GL) account number.

[BudgetValue("1001","Description")]

Selects the chart account with the GL account number 1001 and displays budget data from the field specified in the second parameter.

#### FieldName

Fields are listed in the Insertable Fields list and automatically populate in the letter template along with the associated function. This function has the following available fields:

"AccountNumber", represents the GL account number that must be specified before a field.

| Field | Description |
| --- | --- |
| Account Number Name | Returns the GL Account No followed by the Name as displayed in the chart of accounts. |
| Amount | [BudgetValue("AccountNumber","Amount")]  Returns the balance of the account at the end of the date range selected in the FillBudget function. |
| Amount In | Returns the total credits or total debits that move into the account for the given date range based on the GL account type.  Total credits are returned for the following GL account types: Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income.  Total debits are returned for the following GL account types: Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Expense, Other Expense, Non Operating Expense, Non Controllable Expense, Cost Of Goods Sold. |
| Amount Out | Returns the total credits or total debits that move out of the account for the given date range based on the GL account type.  Total credits are returned for the following GL account types: Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Expense, Other Expense, Non Operating Expense, Non Controllable Expense, Cost Of Goods Sold.  Total debits are returned for the following GL account types: Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income. |
| Credit Amount | Returns a number for CreditAmount if there are more credits than debits in that account for the given date range. Otherwise, this returns a blank.  CreditAmount = Total Credits - Total Debits |
| Debit Amount | Returns a number for DebitAmount if there are more debits than credits in that account for the given date range. Otherwise, this returns a blank.  DebitAmount = Total Debits - Total Credits |
| Description | Returns a description of the GL account as shown in the Description field in the chart of accounts. |
| Invoice Multiplier | This is an invoice multiplier used in a calculation to achieve the desired positive or negative result for the selected account. The strategy for using this option is similar to that of Multiplier.  This multiplies by 1 or -1 based on the following account types:  Account types of Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income are multiplied by 1.  Account types of Cost Of Goods Sold, Expense, Other Expense, Non Operating Expense, Non Controllable Expense are multiplied by -1. |
| Multiplier | This is a multiplier used in a calculation to achieve the desired positive or negative result for the selected account.  This multiplies by a 1 or -1 based on the following account types:  Account types of Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset are multiplied by 1.  Account types of Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income, Cost Of Goods Sold, Expense, Other Expense, Non Operating Expense, Non Controllable Expense are multiplied by -1.  More Information  As an example, suppose your company rents a space for $750. To record this, you increase the company's asset (Cash) with a $750 debit to the Cash account, which, because it is an asset type account, typically has a debit (positive) balance.  To balance your entry, a $750 credit is recorded to the Rental Income account, which, because it is an income type account, typically has a credit (negative) balance.  Your entries can be used to display as:    For reporting purposes, you would not want to see Rental Income earned as a credit (negative) balance.  In this case, if you select Multiplier for the Value field, the multiplier can be applied to allow Rental Income to show with a positive balance (a negative entry multiplied by -1 results in a positive). |
| Name | Returns the name of the GL account as shown in the Name field in the chart of accounts. |

### Script Examples

The following scripts show various ways the function can be used. These examples assume FillBudget is run prior to these BudgetValue scripts to generate a collection of financial data.

[Property().BudgetValue("1001","Name")]

Displays the name of the general ledger (GL) account with the account number 1001 for the current property.

[Job().BudgetValue("6401","AccountNumberName")]

Displays the general ledger (GL) account number and name of account number 6401 for the selected job.

[Owner().Ownership().Property().BudgetValue("1001","AmountIn")]

Displays the total credits or total debits (based on GL account type) that moved into the GL account with the account number 1001 for the property of the first ownership listed alphabetically for the current owner account. Since GL accounts numbered in the low 1000s are typically banks, the AmountIn here would represent the total debits, as defined in the table of descriptions above.

---

## Calc 1099 Checks Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Calc-1099-Checks.htm

This function displays the total amount of a vendor's checks with expense items marked as 1099 within a specified date range.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Vendor | [Vendor().Calc1099Checks()]  Displays information found on the Vendor Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Calc1099Checks("FromDate","ToDate","PropertyShortName")]

#### FromDate

Specify the date on or after which to examine vendor 1099 checks. If no date is specified, the function uses the beginning of the current year.

[Calc1099Checks("7/15/2026")]

Displays the total amount of the vendor's 1099 checks from July 15, 2026 to December 1 of the current year.

#### ToDate

Specify the date on or before which to examine 1099 vendor checks. If no date is specified, the function uses December 1 of the current year.

[Calc1099Checks("","11/30/2026")]

Displays the total amount of the vendor's 1099 checks from January 1 of the current year to November 30, 2026.

#### PropertyShortName

Enter the short name of the property for which to examine vendor 1099 checks.

More Information

If this parameter is specified, the FromDate parameter defaults to the beginning of time and the ToDate parameter defaults to the end of time if left unspecified.

[Calc1099Checks("","","RIVER")]

Displays information from the vendor's 1099 checks linked to the property with the property short name RIVER.

### Script Examples

The following scripts show various ways the function can be used:

[Vendor().Calc1099Checks()]

Displays the total amount of the vendor's 1099 checks from January 1 of the current year to December 1 of the current year.

[Vendor().Calc1099Checks("4/1/2026")]

Displays the total amount of the vendor's 1099 checks from April 1, 2026 to December 1 of the current year.

[Vendor().Calc1099Checks("6/1/2026","6/30/2026")]

Displays the total amount of the vendor's 1099 checks from June 1, 2026 to June 30, 2026.

[Vendor().Calc1099Checks("","3/15/2026","FHMP")]

Displays the total amount of all the vendor's 1099 checks for the property with the short name FHMP from January 1 of the current year through March 15, 2026.

---

## Calculated Square Footage Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Calculated-Square-Footage.htm

This function displays the total of all active units' square footage at the selected property as of a specified date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.CalculatedSquareFootage()]  Displays the sum of all Square Footage values specified on the unit's details page for every unit that does not have an inactive status at the property assigned to track financial and reporting activity for an asset. |
| Property | [Property().CalculatedSquareFootage()]  Displays the sum of all Square Footage values specified on the unit's details page for each unit at the property that does not have an inactive status. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CalculatedSquareFootage("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the total calculated square footage. If no date is specified, today's date is used by default.

[CalculatedSquareFootage("11/22/2026")]

Displays the total calculated square footage as of November 22, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().CalculatedSquareFootage()]

Displays the total calculated square footage of the property.

[Tenant().Property.CalculatedSquareFootage()]

Displays the total calculated square footage of the tenant's default property.

[Tenant().Lease(1).Property.CalculatedSquareFootage()]

Displays the total calculated square footage of the first property associated with the tenant's second lease.

[Tenant().Home().FinancialProperty.CalculatedSquareFootage("03/17/2026")]

Displays the total calculated square footage at the property to which the tenant's home-type asset is currently linked on the details page as of March 17, 2026.

---

## Category Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Category.htm

This function displays the Category (e.g., Maintenance) assigned to the service issue. Issue categories describe the classifications you create to help you sort and track types of service issues.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Category()]  Displays information found on the Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Category("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Category("846")]

Displays the Category of service issue number 846.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().Category()]

Displays the value of the Category field of the first service issue associated with the selected unit.

[Prospect().ServiceManager().Category("53")]

Displays the value of the Category field on service issue number 53.

---

## Charge List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Charge-List.htm

This function displays each charge linked to the most recent reservation on the selected account within a specified date range. Each charge can be displayed on a separate line and shown as a string of one or more specified charge data fields.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Reservation | [Class().Reservation(ReservationCount - 1).ChargeList()]  Displays a list of charges found on the most recent reservation's Transaction tab. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ChargeList("FromDate","ToDate","Format")]

#### FromDate

Specify the date on or after which to examine charges posted. If no date is specified, the function uses the beginning of time.

[ChargeList("1/1/2026")]

Displays the charges posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine charges posted. If no date is specified, the function uses the end of time.

[ChargeList("","6/1/2026")]

Displays the charges posted on or before June 1, 2026.

#### Format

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

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Reservation(ReservationCount - 2).ChargeList()]

Displays a list of charges found on the second most recent reservation's Transaction tab.

[Tenant().Reservation(ReservationCount - 1).ChargeList("","","\t$_Date\t$_Amount\t$_ChargeType\t$_Comment\n")]

Displays a new line with a customized list of the Date, Amount, Charge Type, and Comment for each charge on the most recent reservation's Transaction tab.

The output displays as shown below:

---

## Charges List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Charges-List.htm

This function displays each charge linked to the selected account within a specified date range. Each charge can be displayed on a separate line and shown as a string of one or more specified charge data fields.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().ChargesList()]  Displays information from the tenant's View Transactions pop-up for the specified lease. |
| Owner | [Owner().ChargesList()]  Displays information from the owner's Management Company pop-up. |
| PrimaryOwner | [Class().PrimaryOwner.ChargesList()]  Displays information from the primary owner's Management Company pop-up. |
| Tenant | [Tenant().ChargesList()]  Displays information from the tenant's View Transactions pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager will use default values.

[ChargesList("FromDate","ToDate","Format")]

#### FromDate

Specify the date on or after which to examine charges posted. If no date is specified, the function uses the beginning of time.

[ChargesList("1/1/2026")]

Displays the charges posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine charges posted. If no date is specified, the function uses the end of time.

[ChargesList("","6/1/2026")]

Displays the charges posted on or before June 1, 2026.

#### Format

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

ChargesList("","","\t$_Amount\t$_ChargeType\n")

Displays a new line with a customized list of the Amount and Charge Type for each charge.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ChargesList()]

Displays a new line with the default formatted text string for each charge linked to the current tenant.

[Owner().ChargesList("01/01/2026")]

Displays a new line with the default formatted text string for each charge that was charged on or after January 1, 2026 to the current owner.

[Tenant().Lease().ChargesList("01/01/2026",”01/31/2026”)]

Displays a new line with the default formatted text string for each charge that was posted from January 1, 2026 to January 31, 2026 to the current tenant's first-listed lease.

[Tenant().ChargesList("","","\t$_Date\t$_Amount\t$_ChargeType\t$_Comment\n")]

Displays a new line with a customized list of the Date, Amount, Charge Type, and Comment for each charge that was charged to the current tenant.

The output displays as shown below:

---

## Chart Value Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Chart-Value.htm

This function displays property- or unit-level general ledger (GL) account data related to the selected property or unit based on the specified GL account number and its field.

More Information

This function must be used in conjunction with the FillChart Function. The FillChart function must be run first in your scripting to generate the collection of financial data as defined by your parameters (e.g., date range and accounting basis). Then, the ChartValue function is used to retrieve a selected value from that data.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Job | [Job().ChartValue()]  Displays information from the Job General Ledger report. |
| Asset | [Asset().ChartValue()]  Displays information from the Unit General Ledger report for the asset. |
| Property | [Property().ChartValue()]  Displays information from the General Ledger report for the property. |
| Unit | [Unit().ChartValue()]  Displays information from the Unit General Ledger report for the unit. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ChartValue("AccountNumber","FieldName")]

#### AccountNumber

Examine the chart account with this general ledger (GL) account number.

[ChartValue("1001","Description")]

Selects the chart account with GL account number 1001 and displays data from the field specified in the second parameter.

#### Fields

Fields are listed in the Insertable Fields list and automatically populate in the letter template along with the associated function. This function has the following available fields:

"AccountNumber", represents the GL account number that must be specified before a field.

| Field | Description |
| --- | --- |
| Account Number Name | [ChartValue("AccountNumber","AccountNumberName")]  Returns the GL Account No followed by the Name as displayed in the chart of accounts. |
| Amount | [ChartValue("AccountNumber","Amount")]  Returns the balance of the account at the end of the date range selected in the FillChart function. |
| Amount In | [ChartValue("AccountNumber","AmountIn")]  Returns the total credits or total debits that move into the account for the given date range based on the GL account type.  Total credits are returned for the following GL account types: Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income.  Total debits are returned for the following GL account types: Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Expense, Other Expense, Non Operating Expense, Non Controllable Expense, Cost Of Goods Sold. |
| Amount Out | [ChartValue("AccountNumber","AmountOut")]  Returns the total credits or total debits that move out of the account for the given date range based on the GL account type.  Total credits are returned for the following GL account types: Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Expense, Other Expense, Non Operating Expense, Non Controllable Expense, Cost Of Goods Sold.  Total debits are returned for the following GL account types: Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income. |
| Credit Amount | [ChartValue("AccountNumber","CreditAmount")]  Returns a number for CreditAmount if there are more credits than debits in that account for the given date range. Otherwise, this returns a blank.  CreditAmount = Total Credits - Total Debits |
| Debit Amount | [ChartValue("AccountNumber","DebitAmount")]  Returns a number for DebitAmount if there are more debits than credits in that account for the given date range. Otherwise, this returns a blank.  DebitAmount = Total Debits - Total Credits |
| Description | [ChartValue("AccountNumber","Description")]  Returns a description of the GL account as shown in the Description field in the chart of accounts. |
| Invoice Multiplier | [ChartValue("AccountNumber","InvoiceMultiplier")]  This is an invoice multiplier used in a calculation to achieve the desired positive or negative result for the selected account. The strategy for using this option is similar to that of Multiplier.  This multiplies by 1 or -1 based on the following account types:  Account types of Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset, Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income are multiplied by 1.  Account types of Cost Of Goods Sold, Expense, Other Expense, Non Operating Expense, Non Controllable Expense are multiplied by -1. |
| Multiplier | [ChartValue("AccountNumber","Multiplier")]  This is a multiplier used in a calculation to achieve the desired positive or negative result for the selected account.  This multiplies by a 1 or -1 based on the following account types:  Account types of Bank, Accounts Receivable, Other Current Asset, Fixed Asset, Other Asset are multiplied by 1.  Account types of Accounts Payable, Credit Card, Other Current Liability, Long Term Liability, Equity, Income, Other Income, Non Operating Income, Non Controllable Income, Cost Of Goods Sold, Expense, Other Expense, Non Operating Expense, Non Controllable Expense are multiplied by -1.  More Information  As an example, suppose your company rents a space for $750. To record this, you increase the company's asset (Cash) with a $750 debit to the Cash account, which, because it is an asset type account, typically has a debit (positive) balance.  To balance your entry, a $750 credit is recorded to the Rental Income account, which, because it is an income type account, typically has a credit (negative) balance.  Your entries can be used to display as:    For reporting purposes, you would not want to see Rental Income earned as a credit (negative) balance.  In this case, if you select Multiplier for the Value field, the multiplier can be applied to allow Rental Income to show with a positive balance (a negative entry multiplied by -1 results in a positive). |
| Name | [ChartValue("AccountNumber","Name")]  Returns the name of the GL account as shown in the Name field in the chart of accounts. |

### Script Examples

The following scripts show various ways the function can be used. These examples assume FillChart is run prior to these ChartValue scripts to generate a collection of financial data.

[Property().ChartValue("1001","Name")]

Displays the name of the GL account with account number 1001 for the selected property.

[Unit().ChartValue("1001","AmountIn")]

Displays the total credits or total debits (based on GL account type) that moved into the GL account with account number 1001 for the selected unit. Since GL accounts numbered in the low 1000s are typically banks, the AmountIn here would represent the total debits, as defined in the table of descriptions above.

[Owner().Ownership().Property().ChartValue("1001","Description")]

Displays the description of the GL account with account number 1001 for the property of the first ownership alphabetically of the selected owner account.

---

## Checklist Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Checklist-Count.htm

This function displays the number of items on the checklist of the selected service issue. This value may be filtered for items assigned to a selected Rent Manager user, or it may be used to show how many items on a checklist are either open or closed.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().ChecklistCount()]  Displays information found on the issue's Check List Items page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ChecklistCount("ServiceIssueID","UsernameResponsible","IsClosed")]

#### ServiceIssueID

Select the service issue with this Issue ID.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[ChecklistCount("45")]

Displays the number of checklist items in service issue number 45.

#### UsernameResponsible

Displays the number of checklist item(s) assigned to a Rent Manager user. Both outstanding items and items marked as Completed display.

[ChecklistCount("45","ChrisS")]

Displays the number of checklist items in service issue number 45 assigned to the user ChrisS.

#### IsClosed

Specify True to display the number of items in the checklist marked as Completed. Specify False to display the number of items in the checklist that are open. If no value is specified, the function defaults to True and displays all completed checklist items.

[ChecklistCount("45","","True")]

Displays the number of checklist items in service issue number 45 that have been completed.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().ChecklistCount()]

Displays the total number of checklist items on the selected service issue.

[ServiceManager().ChecklistCount("45")]

Displays the total number of checklist items on issue number 45.

[ServiceManager().ChecklistCount("45","ChrisS")]

Displays the number of all checklist items assigned to the user ChrisS on issue number 45.

[ServiceManager().ChecklistCount("45","ChrisS","True")]

Displays the number of completed checklist items assigned to the user ChrisS on issue number 45.

[ServiceManager().ChecklistCount("45","ChrisS","False")]

Displays the number of open checklist items assigned to the user ChrisS on issue number 45.

[ServiceManager().ChecklistCount("45","","True")]

Displays the total number of completed checklist items on issue number 45.

[ServiceManager().ChecklistCount("45","","False")]

Displays the total number of open checklist items on issue number 45.

---

## Checklist Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Checklist.htm

This function displays the checklist of the selected service issue.

If no custom format is specified, Rent Manager's default formatting displays all items in the checklist, their status, the description of the item, and the user to whom the item is assigned. If the item is complete, the user who marked it complete and the time and date when it was completed display.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Checklist()]  Displays information found on the Check List Items tile for the issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Checklist("ServiceIssueID","ChecklistIndex","UsernameResponsible","IsClosed","Format")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Checklist("53")]

Displays the checklist in service issue number 53.

#### ChecklistIndex

Displays a specific line item in the checklist. The first item in the checklist has an index value of 0, the second item has an index value of 1, and so on.

[Checklist("53","1")]

Displays the first additional checklist line item in service issue number 53.

#### UsernameResponsible

Displays the checklist item(s) assigned to a Rent Manager user. Both outstanding items and items marked as Completed display.

More Information

A user who only marks an issue as Completed is not counted as the responsible user. This parameter displays the user listed in the User Responsible column in the Checklist section of the selected issue.

[Checklist("53","","ChrisS")]

Displays the checklist items in service issue number 53 that are assigned to the user ChrisS.

#### IsClosed

Specify True to display the number of items in the checklist marked as Completed. Specify False to display the number of items in the checklist that are open. If no value is specified, the function defaults to True and displays all completed checklist items.

[Checklist("53","","","True")]

Displays the checklist items in service issue number 53 that have been completed.

#### Format

List details of each checklist using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the completion status, user who completed the item, the date and time of completion, the item's description, and the user assigned to the item variables separated by tabs:

"\t$_IsCompleted \t$_CompletedByUser \t$_CompletedDate \t$_Description \t$_AssignedToUser \n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_AssignedToUser | Displays the active Rent Manager user assigned to the checklist item. |
| $_CompletedByUser | Displays the active Rent Manager user who completed the checklist item. |
| $_CompletedDate | Displays the date and time when the checklist item was marked as Completed and the issue was saved. |
| $_Description | Displays the text entered in the Description of the checklist item. |
| $_IsCompleted | Displays Complete or Open, depending on whether or not the checklist item is marked as Completed. |

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().Checklist()]

Displays the checklist on the first service issue of the selected entity.

[ServiceManager().Checklist("53","0")]

Displays the first checklist item on issue number 53.

[ServiceManager().Checklist("53","1")]

Displays the first additional checklist item on issue number 53.

[ServiceManager().Checklist("53","1","ChrisS")]

Displays the first additional checklist item on issue 53 assigned to the user ChrisS.

[ServiceManager().Checklist("53","","","True")]

Displays all checklist items marked as Completed on issue number 53.

[ServiceManager().Checklist("53","","ChrisS","True")]

Displays all checklist items assigned to the user ChrisS that are marked as Completed on issue number 53.

[ServiceManager().Checklist("53","","ChrisS","False")]

Displays all checklist items assigned to the user ChrisS that are open on issue number 53.

[ServiceManager().Checklist("53","","","","\t$_CompletedDate\t$_Description\n")]

Displays the completion date (if any) and description of each checklist item on issue number 53, with tabs separating the values and a new line for each checklist item.

The output displays as shown below:

---

## Close Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Close-Date.htm

This function displays the date on which the selected violation was closed as entered in the Closed field on the Violation Details tile. Additionally, when utilized with the Eviction class, the function displays the date that an eviction case associated with a tenant was resolved, as selected on the Eviction tile.

In addition, when utilized with the ServiceManager class, the function displays the date on which the Closed box was initially checked on the selected service issue and the issue was saved. This date is saved in Rent Manager and cannot be overwritten.

More Information

Note that another scripting function, Assigned Closed Date, displays the date currently displayed in the Closed field on the Service Manager Issues page of the selected service issue. This date can be changed by the user.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Eviction | [Tenant().Eviction().CloseDate]  Displays the date that the tenant's eviction case was resolved. |
| Service Manager | [ServiceManager().CloseDate()]  Displays information found on the Issue details page. |
| Violation | [Violation().CloseDate]  Displays information found on the Violation details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CloseDate("ServiceIssueID")]

Warning

The parameter listed below applies to this function only when used with the ServiceManager class. If using this function with the Violation class, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

[CloseDate("53")]

Displays the date that Closed was checked on service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Eviction().CloseDate]

Displays the date on which the most recent eviction process was resolved for the selected tenant.

[Tenant().Eviction(1).CloseDate]

Displays the date on which the second-most recent eviction process was resolved for the selected tenant.

[ServiceManager().CloseDate()]

Displays the date on which the Closed field was initially checked on the first service issue associated with the selected property, tenant, prospect, or unit.

[ServiceManager().CloseDate("34")]

Displays the date on which the Closed field was initially checked on service issue number 34.

[Tenant().Violation().CloseDate]

Displays the date on which the most recent violation was closed for the selected tenant.

[Tenant().Violation(1).CloseDate]

Displays the date on which the second most recent violation was closed for the selected tenant.

---

## Closed By Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Closed-By.htm

This function displays the First Name and Last Name of the user who closed a service issue. If the issue is not closed, no value is returned. If the issue was closed, reopened, and closed again, the name of the last user to close the issue displays.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().ClosedBy()]  Displays information found in the specified service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ClosedBy("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[ClosedBy("53")]

Displays the first and last name of the user who checked Closed on service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().ClosedBy()]

Displays the first and last name of the user who marked the current service issue as Closed.

[Tenant().ServiceManager().ClosedBy()]

Displays the first and last name of the user who marked the first service issue associated with the tenant as Closed.

[ServiceManager().ClosedBy("53")]

Displays the first and last name of the user who marked service issue number 53 as Closed.

---

## Column Value Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Column-Value.htm

This System class function allows columns in Report Writer to reference the results of another previously calculated column in the same report, allowing you to compare the columns against each other.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.ColumnValue()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

More Information

It is required that you specify either the ColumnName parameter or the ColumnIndex parameter for the ColumnValue function. The following examples show the options you have when specifying parameters for this function:

[ColumnValue("ColumnName","ColumnIndex")]

[ColumnValue("ColumnName","ColumnIndex")]

#### ColumnName

Specify the name of the column for which to display previously calculated values.

[ColumnValue("AccountBalance")]

This populates the column with the values of the Account Balance column.

#### ColumnIndex

Specify the number of the column (with the first column having an index of 1, reading from top to bottom on the Report Writer window) for which to display previously calculated values.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[ColumnValue("","1")]

This populates the column with the values of the first column.

### Script Examples

The following scripts show various ways the function can be used:

[System.ColumnValue("TotalPayments")]

Displays the values of the column named Total Payments in the specified column.

[System.ColumnValue("","2")]

Displays the values of the second column in the specified column.

[System.ColumnValue("ColumnA") / ColumnValue("ColumnB") * 100]

Divides the total of Column A by the total of Column B, and multiplies the result by 100.

---

## Commercial User-Defined Field Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Commercial-User-Defined-Field.htm

This function displays the information defined for the Commercial Lease user-defined field (UDF) of the selected entity, as shown on the lease details pop-up's User Defined Fields tile.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant.Lease.CommercialUserDefinedField()]  Displays the information in the specified UDF for the tenant's commercial lease. |
| Renewal | [Tenant.Lease.Renewal(Tenant.Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField()]  Displays the information in the specified UDF found on the tenant's most recent commercial lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CommercialUserDefinedField("Name")]

#### Name

Specify the name of the commercial lease UDF to display.

CommercialUserDefinedField("Commercial Lease Comments")]

Displays the information defined in the Commercial Lease Comments commercial lease UDF.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant.Lease.Renewal(Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField("Attached Documents")]

Displays the information in the commercial lease-type UDF Attached Documents on the User Defined Fields tile of the current tenant's most recent commercial lease.

[Tenant.Lease.CommercialUserDefinedField("Link to Advertised Unit")]

Displays the information in the commercial lease-type UDF Link to Advertised Unit on the User Defined Fields tile of the current tenant's most recent commercial lease.

---

## Committee Member List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Committee-Member-List.htm

This function displays the list of members on a committee at a property with the Property Type of Association selected on the property's details page.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().CommitteeMemberList()]  Displays information on the association-type property's Committee Members pop-up |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CommitteeMemberList("CommitteeName","Format")]

#### CommitteeName

Specify the association committee you wish to examine. If no committee is specified, all members of all committees display.

[CommitteeMemberList("Architectural Requests")]

Displays the list of committee members on the Architectural Requests committee.

#### Format

List details of each committee member using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the members' first and last names:

"\t$_FirstName\t$_LastName\n"

Variables

The following variables may be used in the Format parameter. These return data from the Committee Members tab of the selected association-type property's Committee Members pop-up.

| Variable | Description |
| --- | --- |
| $_Comments | Displays the Comments entered for the committee member. |
| $_Committee | Displays the name of the Committee. |
| $_Email | Displays the Email address entered for the committee member. |
| $_FirstName | Displays the first name of the committee member. |
| $_LastName | Displays the last name of the committee member. |

[CommitteeMemberList("","","\t$_LastName\t$_Committee\t$_Comments\n")]

Displays a new line with a customized list of the last name, committee name, and comments for all committee members.

### Script Examples

The following scripts show various ways the function can be used:

[Property().CommitteeMemberList()]

Displays a new line with the default formatted text string for each member on the Committee Members tab on the association-type property's Committee Members pop-up.

[Property().CommitteeMemberList("Events and Planning")]

Displays a new line with the default formatted text string for each member of the Events and Planning committee.

[Property().CommitteeMemberList("","","\t$_LastName\t$_Committee\t$_Email\n")]

Displays a new line with a customized list of last name, committee, and email address for each member on the Committee Members tab on the association-type property's Committee Members pop-up

The output displays as shown below:

---

## Committee Name Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Committee-Name.htm

This function displays the name of the committee to which the contact has been added on a property with the Property Type of Association selected on the property's Committee Members pop-up.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Contact | [Class().Contact().CommitteeName()]  Displays information on the association-type property's Committee Members pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CommitteeName("Index")]

#### Index

Select the committee to examine. The committee the tenant contact was most recently added to has an index value of 0, the second most recent committee has an index value of 1, and so on. If no Index parameter is specified, the index defaults to 0.

[CommitteeName("1")]

Displays the name of the second most recent committee the tenant contact was added to on the association-type property's Committee Members pop-up.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Contact().CommitteeName()]

Displays the name of the most recent committee to which the tenant's primary contact was added.

[Tenant().Contact(1).CommitteeName("2")]

Displays the name of the third most recent committee to which the tenant's first additional contact was added.

---

## Compare Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Compare.htm

This function compares the values of two text strings. The function returns 0 if the strings are equal, -1 if String1 is less than String2 alphabetically, and 1 if String1 is greater than String2 alphabetically, where uppercase letters and letters at the end of the alphabet are considered greater.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Compare()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Compare("String1","String2")]

#### String1

This is the first string in the comparison.

[Compare("Roy Jones","Roy Jones")]

Displays the value 0.

#### String2

This is the second string in the comparison.

[Compare("Bob Smith","Bob Smythe")]

Displays the value -1.

### Script Examples

The following scripts show various ways the function can be used:

[System.Compare("A","A")]

Displays a value of 0.

[System.Compare("A","a")]

Displays a value of 1.

[System.Compare("a","Z")]

Displays a value of -1.

[System.Compare("z","a")]

Displays a value of 1.

[System.Compare("a","z")]

Displays a value of -1.

---

## Contact Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Contact-Count.htm

This function displays a count of contacts associated with the selected tenant or vendor account.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().ContactCount()]  Displays information found on the tenant's View Contacts pop-up. |
| Vendor | [Vendor().ContactCount()]  Displays information found on the vendor's View Contacts pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ContactCount("IncludeInactive")]

#### IncludeInactive

Warning

The IncludeInactive parameter applies to the function only when it is used with the Tenant class. If using this function with the Vendor class, there is no IncludeInactive parameter.

Specify whether to include inactive contacts. By default, False is used. To include the tenant's inactive contacts, enter True.

[ContactCount("True")]

Displays a count of all the tenant's active and inactive contacts.

### Script Examples

The following scripts show various ways the function can be used:

[Vendor().ContactCount()]

Displays a count of contacts associate with the vendor account.

[Tenant().ContactCount(True)]

Displays a count of all contacts, including ones marked inactive, that are associated with the tenant account.

---

## Contact List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Contact-List.htm

This function displays a list of contact names associated with the selected tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().ContactList()]  Displays information found on the tenant's View Contacts pop-up. |
| Vendor | [Vendor().ContactList()]  Displays information found on the vendor's View Contacts pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ContactList("ContactType","Delimiter","IncludeInactive")]

#### ContactType

Specify the contact type you want Rent Manager to list. If no contact type is specified, the function defaults to displaying the names of all contacts.

[ContactList(“Roommate”)]

Displays all contact names identified as roommates.

#### Delimiter

Separate multiple entities with a delimiter such as or, and, or &. If no delimiter is specified, Rent Manager displays each entity separated by commas.

More Information

In order to define a delimiter, the first parameter position must be defined. In this example, an empty set of quotation marks in the first position tells Rent Manager to use the default value of all contact types.

[ContactList(""," and ")]

Displays all contact names with a spaced and between them.

More Information

It is recommended to include the spaces you wish to display between the delimiter and the entity name as Rent Manager defaults to no spaces between.

#### IncludeInactive

Warning

The IncludeInactive parameter applies to the function only when it is used with the Tenant class. If using this function with the Vendor class, there is no IncludeInactive parameter.

Specify whether to include inactive contacts. By default, False is used. To include the tenant's inactive contacts, enter True.

[ContactList("","","True")]

Displays the names of all the tenant's active and inactive contacts separated by commas.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ContactList("Roommate"," or ")]

Displays the full name of every "Roommate" contact of the tenant, separated by or.

The output is formatted as displayed below:

Jonathan Samuels or Marcus West

[Tenant().ContactList("Co-signer")]

Displays the full name of every "Co-signer" contact of the tenant separated with commas by default.

The output is formatted as displayed below:

Mary Adams, Christine Crosby

[Tenant().ContactList("Tenant,Occupant"," and ")]

Displays the full name of every "Tenant" and "Occupant" contact of the tenant, separated by and.

The output is formatted as displayed below:

Abigail Brewis and Shaun Ahgren and Charlie Gooden

[Tenant().ContactList(""," & ")]

Displays the full name of every contact of the tenant, separated by &.

The output is formatted as displayed below:

Diana Stone & Carmen Stone & Jordan Jensen

[Tenant().ContactList(""," or ","True")]

Displays the full name of every active and inactive contact of the tenant, separated by or.

The output is formatted as displayed below:

Mark Stevens or Gary Huber or Mary Wagner

[Vendor().ContactList()]

Displays the full name of every contact of the vendor, separated with commas by default.

Ralph Koenig, Sierra Culbertson

---

## Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Count.htm

This function can be used with the CAMExpenseAdjustment and ServiceManager classes. When used with the ServiceManager class, this function displays the number of service issues (both open and closed, by default) linked to the property, tenant, prospect, or unit within a specified date range. A parent class of Tenant, Prospect, Unit, or Property must precede the Service Manager class for this function to return results.

When used with the CAMExpenseAdjustment class, this function displays the total number of CAM expense adjustments processed for the specified lease within the specified date range (or for all time, by default).

This function can be utilized by the following classes:

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().Count()]  Displays information found on the CAM Expense Adjustments page. |
| Service Manager | [Class().ServiceManager().Count()]  Displays information found on the Service Manager Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

The parameters available for this function vary depending on which class the function is used with. The parameters available for each class are as follows:

| Class | Parameters |
| --- | --- |
| ServiceManager | [Count("FromDate", "ToDate", "IsClosed")] |
| CAMExpenseAdjustment | [Count("FromDate", "ToDate", "GLAccount", "AdjustmentType", "Reference")] |

#### FromDate

Specify the date on or after which to examine the count. If no date is specified, the function uses the beginning of time.

[Count("1/1/2026")]

Displays the number of issues or CAM expense adjustments dated on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine the count. If no date is specified, the function uses the end of time.

[Count("","6/1/2026")]

Displays the number of issues or CAM expense adjustments dated on or before June 1, 2026.

#### IsClosed

Specify True to count only closed issues. Specify False to count only open issues. If no parameter is specified, all issues in the date range—both open and closed—are counted.

More Information

In addition to True and False, this parameter also accepts the following alternate input options: T and  F, Yes and No, and Y and N. The options T, Yes, and Y all behave the same as True, while F, No, and N all behave the same as False.

[Count("9/1/2026","","True")]

Displays the number of issues closed on or after September 1, 2026.

[Count("7/1/2026","10/31/2026","N")]

Displays the number of open issues dated from July 1, 2026 to October 31, 2026.

#### GLAccount

Specify the number of the GL account (e.g., 5501) to display the count for only the CAM expense adjustments linked to the account.

[Count("","","5501")]

Displays the total number of CAM expense adjustments linked to the GL account number 5501 (e.g., 5101 - CAM Repairs & Maintenance) for the specified tenant lease.

#### AdjustmentType

Specify One-time to examine only one-time CAM expense adjustments. Specify Amortization to examine only amortization CAM expense adjustments. If no parameter is specified, the function displays the total count of all expense adjustments for the specified tenant lease. When using this parameter, each period of an Amortization type expense adjustment is included individually in the count. For instance, if the tenant has two amortized adjustments with three periods each, the count function returns 6.

[Count("","","","One-time")]

Displays the total number of One-time type CAM expense adjustments for the specified tenant lease.

[Count("","","5501","Amortization")]

Displays the total number of Amortization type CAM expense adjustments linked to the GL account 5501 for the specified tenant lease.

#### Reference

Specify the system-generated reference number of the CAM expense adjustments to count. Reference numbers can be found in the Ref# column on the CAM Expense Adjustments page. Because Amortization type expense adjustments have multiple periods, specifying the reference number of the adjustment displays the total number of periods. All One-time type adjustments display 1 in output.

[Count("","","","","5")]

Displays the total number of periods in an adjustment with the system-generated reference number of 5 for the specified tenant lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().Count("","8/15/2026")]

Displays the number of issues opened for the tenant on or before August 15, 2026.

[Unit().ServiceManager().Count("6/1/2026","6/30/2026")]

Displays the number of issues opened for the unit in the month of June in year 2026.

[Tenant().Lease().CAMExpenseAdjustment().Count("1/1/2026", "12/31/2026", "5501", "Amortization")]

Displays the total number of periods in all amortization CAM expense adjustments linked to the GL account 5501 for the specified tenant in the year 2026.

[Tenant().Lease().CAMExpenseAdjustment().Count("1/1/2026","12/31/2026","","","15")]

Displays the total number of expense adjustments with the Ref# 15 in the year 2026. For example, Amortization type expense adjustments have multiple periods, so if adjustment 15 is amortized, this script displays the total number of periods that are posted for the year 2026.

[Tenant().Lease().CAMExpenseAdjustment().Count("1/1/2026","12/31/2026")]

Displays the sum total of all one-time expense adjustments and amortization periods for the first-listed lease in the year 2026.

---

## Country Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Country.htm

We're excited about this new update, and documentation is on the way! Check back soon for help with this release.

---

## CRE Account Administrative Fee Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Account-Administrative-Fee.htm

This function displays commercial recoverable expense (CRE) account administrative fee percentages assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee()]  Displays information found on the CRE Setup tab in of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREAccountAdministrativeFee("Index","CREAccount")]

#### Index

Enter the index value of the CRE account to display. The first account has an index value of 0, the second account has an index value of 1, and so on.

More Information

If no Index parameter is specified, the Index defaults to 0 and examines the first CRE account's administrative fee percentage unless the CREAccount parameter is specified, in which case the function examines that account's administrative fee percentage.

[CREAccountAdministrativeFee("1")]

Displays the Administrative Fee % of the first additional CRE account on the CRE Setup tab of the current tenant's most recent commercial lease.

#### CREAccount

Enter the name of the CRE account to examine as it displays on the CRE Account column on the CRE Setup tab of the tenant's commercial lease.

More Information

The CRE Account parameter should be used with no Index parameter specified. If an Index parameter is also specified, the function displays an error.

[CREAccountAdministrativeFee("","5503 CAM - Insurance")]

Displays the Administrative Fee % specified for the 5503 CAM - Insurance CRE account.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee()]

Displays the Administrative Fee % of the first CRE account on the CRE Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREAccountAdministrativeFee()]

Displays the Administrative Fee % of the first CRE account on the CRE Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee("1")]

Displays the Administrative Fee % of the first additional CRE account on the CRE Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee("","5501 CAM - Repairs & Maintenance")]

Displays the Administrative Fee % specified for the 5501 CAM - Repairs & Maintenance CRE account on the CRE Setup tab of the current tenant's most recent commercial lease.

---

## CRE Account Pro Rata Share Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Account-Pro-Rata-Share.htm

This function displays the Pro Rata Share % of the commercial recoverable expense (CRE) account assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare()]  Displays information found on the CRE Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREAccountProRataShare("Index","CREAccount")]

#### Index

Enter the index value of the CRE account to display. The first account has an index value of 0, the second account has an index value of 1, and so on.

More Information

If no Index parameter is specified, the Index defaults to 0 and examines the first CRE account's pro rata share percentage unless the CREAccount parameter is specified, in which case the function examines that account's pro rata share percentage.

[CREAccountProRataShare("1")]

Displays the Pro Rata Share % of the second CRE account on the CRE Setup tab of the tenant's most recent commercial lease.

#### CREAccount

Enter the name of the CRE account to examine as it displays in the CRE Account column on the CRE Setup tab of the tenant's commercial lease.

More Information

The CREAccount parameter should be used with no Index parameter specified. If an Index parameter is specified, the script returns an error.

[CREAccountProRataShare("","5503 CAM - Insurance")]

Displays the Pro Rata Share % specified for the 5503 CAM - Insurance CRE account.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare()]

Displays the Pro Rata Share % of the first CRE account on the CRE Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREAccountProRataShare()]

Displays the Pro Rata Share % of the first CRE account on the CRE Setup tab of the tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare("2")]

Displays the Pro Rata Share % of the third CRE account on the CRE Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare("","5501 CAM - Repairs & Maintenance")]

Displays the Pro Rata Share % specified for the 5501 CAM - Repairs & Maintenance CRE account on the CRE Setup tab of the tenant's most recent commercial lease.

---

## CRE Account Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Account.htm

This function displays commercial recoverable expense (CRE) accounts assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccount()]  Displays information found on the CRE Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREAccount("Index")]

#### Index

Enter the index value of the CRE account to display. The first account has an index value of 0, the second account has an index value of 1, and so on.

[CREAccount("1")]

Displays the first additional account on the CRE Setup tab of the current tenant's most recent lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccount()]

Displays the first account on the CRE Setup tab of the current tenant's most recent lease.

[Tenant().Lease().Renewal().CREAccount()]

Displays the first account on the CRE Setup tab of the current tenant's oldest lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccount("1")]

Displays the first additional account on the CRE Setup tab of the current tenant's most recent lease.

---

## CRE Charge Type Base Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Base-Amount.htm

This function displays the Base Amount of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeBaseAmount("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeBaseAmount("1")]

Displays the Base Amount of the second charge type with values entered on the renewed commercial lease's Charge Type Setup tab.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeBaseAmount("","CAM")]

Displays the Base Amount of the Common Area Maintenance (CAM) charge type on the renewed commercial lease's Charge Type Setup tab.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount()]

Displays the Base Amount of the first charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeBaseAmount()]

Displays the Base Amount of the first charge type with values entered on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount("1")]

Displays the Base Amount of the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount("","CAM")]

Displays the Base Amount of the CAM charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Charge Type Base Term Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Base-Term.htm

This function displays the Base Term of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeBaseTerm("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeBaseTerm("1")]

Displays the Base Term of the second charge with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeBaseTerm("","CAM")]

Displays the Base Term of the Common Area Maintenance (CAM) charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm()]

Displays the Base Term of the first charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeBaseTerm()]

Displays the Base Term of the first charge type with values entered on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm("1")]

Displays the Base Term of the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm("","CAM")]

Displays the Base Term of the CAM charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Charge Type Base Year Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Base-Year.htm

This function displays the Base Year of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeBaseYear("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeBaseYear("1")]

Displays the Base Year of the second charge with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeBaseYear("","CAM")]

Displays the Base Year of the Common Area Maintenance (CAM) charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear()]

Displays the Base Year of the first charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeBaseYear()]

Displays the Base Year of the first charge type with values entered on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear("1")]

Displays the Base Year of the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear("","CAM")]

Displays the Base Year of the CAM charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Charge Type Cap Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Cap-Amount.htm

This function displays the Cap Amount of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeCapAmount("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeCapAmount("1")]

Displays the Cap Amount of the second charge with values entered on the renewed commercial lease's Charge Type Setup tab.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeCapAmount("","CAM")]

Displays the Cap Amount of the Common Area Maintenance (CAM) charge type on the renewed commercial lease's Charge Type Setuptab.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount()]

Displays the Cap Amount of the first charge type with values entered on the Charge Type Setup tab of the selected tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeCapAmount()]

Displays the Cap Amount of the first charge type with values entered on the Charge Type Setup tab of the selected tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount("1")]

Displays the Cap Amount of the second charge type with values entered on the Charge Type Setup tab of the selected tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount("","CAM")]

Displays the Cap Amount of the CAM charge type on the Charge Type Setup tab of the selected tenant's most recent commercial lease.

---

## CRE Charge Type Cap Increase Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Cap-Increase.htm

This function displays the % Cap Increase of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeCapIncrease("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeCapIncrease("1")]

Displays the % Cap Increase of the second charge with values entered on the Charge Type Setup tab.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeCapIncrease("","CAM")]

Displays the % Cap Increase of the Common Area Maintenance (CAM) charge type on the Charge Type Setup of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease()]

Displays the % Cap Increase of the first charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeCapIncrease()]

Displays the % Cap Increase of the first charge type with values entered on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease("1")]

Displays the % Cap Increase of the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease("","CAM")]

Displays the % Cap Increase of the CAM charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Charge Type Cap Term Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-Cap-Term.htm

This function displays the Cap Term of the commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeCapTerm("Index","ChargeType")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

More Information

If no Index parameter is specified, the Index defaults to 0 unless a ChargeType parameter is specified, in which case the function examines that charge type.

[CREChargeTypeCapTerm("1")]

Displays the Cap Term of the second charge with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the charge type defined by the Index parameter.

More Information

The ChargeType parameter should be used with no Index parameter specified. If both an Index and ChargeType parameter are specified, the function displays information only if the ChargeType parameter matches the charge type of the specified index.

[CREChargeTypeCapTerm("","CAM")]

Displays the Cap Term of the Common Area Maintenance (CAM) charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm()]

Displays the Cap Term of the first charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeCapTerm()]

Displays the Cap Term of the first charge type with values entered on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm("1")]

Displays the Cap Term of the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm("","CAM")]

Displays the Cap Term of the CAM charge type on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Charge Type List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type-List.htm

This function displays CRE charge type(s) with values entered on the Charge Type Setup tab of a tenant's commercial lease.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeTypeList("ChargeType","Format")]

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines all charge types.

[CREChargeTypeList("CAM")]

Displays the information for charge type Common Area Maintenance (CAM) on the Charge Type Setup tab of the current tenant's most recent commercial lease.

#### Format

List details of each charge type using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the list of CRE charge types as well as their start year, terms, amounts, and increase amount, separated by tabs:

"$_ChargeType \t$_BaseYearStart \t$_BaseTerm \t$_BaseAmount \t$_CapTerm \t$_CapAmount \t$_CapIncrease \n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_BaseAmount | Displays the Base Amount entered on the commercial lease's Charge Type Setup tab. |
| $_BaseTerm | Displays the Base Term entered on the commercial lease's Charge Type Setup tab. |
| $_BaseYearStart | Displays the Base Year Start entered on the commercial lease's Charge Type Setup tab. |
| $_CapAmount | Displays the Cap Amount entered on the commercial lease's Charge Type Setup tab. |
| $_CapIncrease | Displays the % Cap Increase entered on the commercial lease's Charge Type Setup tab. |
| $_CapTerm | Displays the Cap Term entered on the commercial lease's Charge Type Setup tab. |
| $_ChargeType | Displays the shortened charge type name. |

CREChargeTypeList("","\t$_CapAmount\t$_CapIncrease\n")

Displays a new line with a customized list of the Cap Amount and % Cap Increase for the charge type with values entered on the commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList()]

Displays all charge types with values entered on the Charge Type Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeTypeList()]

Displays all charge types with values entered on the Charge Type Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList("CAM")]

Displays the information for the CAM charge type with values entered on the Charge Type Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList("","\n$_ChargeType\t$_BaseTerm\t$_BaseAmount")]

Displays a new line with a customized list of the Charge Type, Base Term, and Base Amount for each charge type with values entered on the Charge Type Setup tab for the tenant's most recent commercial lease.

The output displays as shown below:

---

## CRE Charge Type Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Charge-Type.htm

This function displays the name of commercial recoverable expense (CRE) charge types assigned to the selected lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeType()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREChargeType("Index")]

#### Index

Enter the index value of the CRE charge type to display. The first charge type has an index value of 0, the second charge type has an index value of 1, and so on. Charge types must have values entered to be examined.

[CREChargeType("1")]

Displays the second charge type with values entered on the Charge Type Setup tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeType()]

Displays the first charge type with values on the Charge Type Setup tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREChargeType()]

Displays the first charge type with values on the Charge Type Setup tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeType("1")]

Displays the second charge type with values on the Charge Type Setup tab of the current tenant's most recent commercial lease.

---

## CRE Escalation Amount PSF Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Escalation-Amount-PSF.htm

This function displays the amount per square foot of a single commercial recoverable expense (CRE) escalation assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager will use default values.

[CREEscalationAmountPSF("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first escalation has an index value of 0, the second escalation has an index value of 1, and so on.

[CREEscalationAmountPSF("1")]

Displays the Amount / Sq. Foot of the second escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREEscalationAmountPSF("","CAM")]

Displays the Amount / Sq. Foot of the first common area maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF()]

Displays the Amount / Sq. Foot of the first escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREEscalationAmountPSF()]

Displays the Amount / Sq. Foot of the first escalation on the Charge Escalations tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF("2")]

Displays the Amount / Sq. Foot of the third escalation listed on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF("1","CAM")]

Displays the Amount / Sq. Foot of the second escalation of the common area maintenance (CAM) charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Escalation Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Escalation-Amount.htm

This function displays the Amount of a single commercial recoverable expense (CRE) escalation assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREEscalationAmount("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first escalation has an index value of 0, the second escalation has an index value of 1, and so on.

[CREEscalationAmount("1")]

Displays the Amount of the second escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREEscalationAmount("","CAM")]

Displays the Amount of the first Common Area Maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount()]

Displays the Amount of the first escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREEscalationAmount()]

Displays the Amount of the first escalation on the Charge Escalations tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount("2")]

Displays the Amount of the third escalation listed on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount("1","CAM")]

Displays the Amount of the second escalation for the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Escalation Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Escalation-Date.htm

This function displays the Escalation Date of a single commercial recoverable expense (CRE) escalation assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREEscalationDate("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first escalation has an index value of 0, the second escalation has an index value of 1, and so on.

[CREEscalationDate("1")]

Displays the Escalation Date of the second escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short-name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREEscalationDate("","CAM")]

Displays the Escalation Date of the first Common Area Maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate()]

Displays the Escalation Date of the first escalation on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal().CREEscalationDate()]

Displays the Escalation Date of the first escalation on the Charge Escalations tab of the current tenant's oldest commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate("2")]

Displays the Escalation Date of the third escalation listed on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate("1","CAM")]

Displays the Escalation Date of the second escalation for the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Escalation List Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Escalation-List-Count.htm

This function displays the total number of escalations on the Charge Escalations tab of a tenant's commercial lease.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationListCount()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREEscalationListCount("ChargeTypes","AsOfDate")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[CREEscalationListCount("CAM,CAMTAX")]

Displays the CRE escalations for Common Area Maintenance (CAM) and CAM - Tax (CAMTAX) charge types.

#### AsOfDate

Specify the date for which to retrieve the number of CRE escalations. If no date is specified, the parameter defaults to the end of time.

[CREEscalationListCount("","12/31/2026")]

Displays the number of CRE escalations as of December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationListCount()]

Displays the number of escalations on the Charge Escalations tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREEscalationListCount("","1/1/2026")]

Displays the number of escalations on the Charge Escalations tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationListCount("CAM")]

Displays the number of escalations for the Common Area Maintenance (CAM) charge type on the Charge Escalations tab of the tenant's most recent commercial lease.

---

## CRE Escalation List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Escalation-List.htm

This function displays the list of commercial recoverable expense (CRE) escalations on the Charge Escalations tab on a tenant's commercial lease.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREEscalationList("ChargeTypes","AsOfDate","Format")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all allocated charge types display. Each charge type should be separated by a comma.

[CREEscalationList("CAM,CAMTAX")]

Displays the CRE escalations for Common Area Maintenance (CAM) and CAM - Tax (CAMTAX) charge types.

#### AsOfDate

Specify the date for which to retrieve the list of CRE escalations. If no date is specified, the parameter defaults to the end of time.

[CREEscalationList("","12/31/2026")]

Displays a list of the CRE escalations as of December 31, 2026.

#### Format

List details of each escalation using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

#### Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the charge types, overall amount and amount per square foot, and date of the CRE escalations, separated by tabs:

"$_ChargeType\t$_PSFAmount\t$_Amount\t$_Date\n"

#### Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Amount | Displays the Amount entered on the commercial lease's Charge Escalations tab. |
| $_ChargeType | Displays the charge type on the commercial lease's Charge Escalations tab. |
| $_Date | Displays the Escalation Date entered on the commercial lease's Charge Escalations tab. |
| $_PSFAmount | Displays the Amount / Sq. Foot entered on the commercial lease's Charge Escalations tab. |

CREEscalationList("","","\t$_ChargeType\t$_Amount\n")

Displays a new line with a customized list of the charge type and amount for the escalations on the commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList()]

Displays all escalations on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CREEscalationList("","1/1/2026")]

Displays all escalations on the Charge Escalations tab of the current tenant's most recent commercial lease as of January 1, 2026.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList("CAM")]

Displays the information for the Common Area Maintenance (CAM) charge type on the Charge Escalations tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList("","","\n$_ChargeType\t$_Amount\t$_PSFAmount")]

Displays a new line with a customized list of the Charge Type, Amount, and Amount / Sq. Foot for each escalation on the Charge Escalations tab for the tenant's most recent commercial lease.

The output displays as shown below:

---

## CRE Next Escalation Amount PSF Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Next-Escalation-Amount-PSF.htm

This function displays the amount per square foot of the next upcoming escalation (based on the date) on commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CRENextEscalationAmountPSF("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first upcoming escalation has an index value of 0, the second upcoming escalation has an index value of 1, and so on.

[CRENextEscalationAmountPSF("1")]

Displays the Amount / Sq. Foot of the escalation following the next escalation on the renewed commercial lease's Charge Escalations tab.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CRENextEscalationAmountPSF("","CAM")]

Displays the Amount / Sq. Foot of the upcoming Common Area Maintenance (CAM) escalation on the renewed commercial lease's Charge Escalations tab.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF()]

Displays the Amount / Sq. Foot value of the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CRENextEscalationAmountPSF()]

Displays the z value of the second escalation of the first charge type on the Charge Escalations tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF("1")]

Displays the Amount / Sq. Foot value of the escalation after the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF("","CAM")]

Displays the Amount / Sq. Foot value of the next escalation of the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Next Escalation Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Next-Escalation-Amount.htm

This function displays the Amount of the next upcoming escalation (based on the date) on commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CRENextEscalationAmount("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first upcoming escalation has an index value of 0, the second upcoming escalation has an index value of 1, and so on.

[CRENextEscalationAmount("1")]

Displays the Amount of the escalation following the next escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CRENextEscalationAmount("","CAM")]

Displays the Amount of the upcoming Common Area Maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount()]

Displays the Amount value of the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CRENextEscalationAmount()]

Displays the Amount value of the second escalation of the first charge type on the Charge Escalations tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount("1")]

Displays the Amount value of the escalation after the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount("","CAM")]

Displays the Amount value of the next escalation of the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Next Escalation Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Next-Escalation-Date.htm

This function displays the Escalation Date of the next upcoming escalation (based on the date) of commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CRENextEscalationDate("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The first upcoming escalation has an index value of 0, the second upcoming escalation has an index value of 1, and so on.

[CRENextEscalationDate("1")]

Displays the Escalation Date of the escalation following the next escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CRENextEscalationDate("","CAM")]

Displays the Escalation Date of the upcoming Common Area Maintenance (CAM) escalation on the Charge Escalations tab in of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate()]

Displays the Escalation Date of the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CRENextEscalationDate()]

Displays the Escalation Date of the second escalation of the first charge type on the Charge Escalations tab of the current tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate("1")]

Displays the Escalation Date of the escalation after the next escalation of the first charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate("","CAM")]

Displays the Escalation Date of the next escalation of the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Previous Escalation Amount PSF Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Previous-Escalation-Amount-PSF.htm

This function displays the amount per square foot of the prior escalation (based on the date) on commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREPreviousEscalationAmountPSF("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The most recent escalation has an index value of 1, the second most recent escalation has an index value of 2, and so on.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[CREPreviousEscalationAmountPSF("1")]

Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREPreviousEscalationAmountPSF("","CAM")]

Displays the Amount / Sq. Foot of the most recent Common Area Maintenance (CAM) escalation on the renewed lease's Charge Escalations tab.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF("1")]

Displays the Amount / Sq. Foot of the escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF("2")]

Displays the Amount / Sq. Foot of the second escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF("1","CAM")]

Displays the Amount / Sq. Foot of the first escalation before the most recent one for the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Previous Escalation Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Previous-Escalation-Amount.htm

This function displays the Amount of the prior escalation (based on the date) on commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREPreviousEscalationAmount("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The most recent escalation has an index value of 1, the second most recent escalation has an index value of 2, and so on.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[CREPreviousEscalationAmount("1")]

Displays the Amount of the escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREPreviousEscalationAmount("","CAM")]

Displays the Amount of the most recent Common Area Maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount("1")]

Displays the Amount of the escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount("2")]

Displays the Amount of the second escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount("1","CAM")]

Displays the Amount of the first escalation before the most recent one for the CAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Previous Escalation Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Previous-Escalation-Date.htm

This function displays the Escalation Date of the prior escalation (based on the date) on commercial recoverable expense (CRE) charge types assigned to the lease of the commercial tenant.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent renewed lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CREPreviousEscalationDate("Index","ChargeType")]

#### Index

Enter the index value of the CRE escalation to display. The most recent escalation has an index value of 1, the second most recent escalation has an index value of 2, and so on.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[CREPreviousEscalationDate("1")]

Displays the Escalation Date of the escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease.

#### ChargeType

Specify the short name code of the escalation to examine. If no parameter is specified, the function examines the escalation defined by the Index parameter.

[CREPreviousEscalationDate("","CAM")]

Displays the Escalation Date of the most recent Common Area Maintenance (CAM) escalation on the Charge Escalations tab of the current tenant's most recent commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate("1")]

Displays the Escalation Date of the escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate("2")]

Displays the Escalation Date of the second escalation before the most recent one on the Charge Escalations tab of the current tenant's most recent commercial lease, regardless of charge type.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate("1","CAM")]

Displays the Escalation Date of the first escalation before the most recent one for theCAM charge type on the Charge Escalations tab of the current tenant's most recent commercial lease.

---

## CRE Setup List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/CRE-Setup-List.htm

This function displays information found on the Charge Type Setup tab of a tenant's commercial lease as a list.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList()]  Displays information found on the Charge Type Setup tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CRESetupList("CREAccount","Format")]

#### CREAccount

Enter the name of the CRE account to examine as it displays in the CRE Account column on the CRE Setup tab of the current tenant's most recent commercial lease.

[CRESetupList("5503")]

Displays the CRE setup information for the 5503 CAM - Insurance CRE account.

#### Format

List details of the CRE setup using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

#### Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the CRE accounts, pro rata shares, and administrative fees, separated by tabs:

"$_CREAccount\t$_ProRataShare\t$_AdministrativeFee\n"

#### Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_AdministrativeFee | Displays the Administrative Fee % entered on the commercial lease's Charge Type Setup tab. |
| $_CREAccount | Displays the CRE Account on the commercial lease's Charge Type Setup tab. |
| $_ProRataShare | Displays the Pro Rata Share % entered on the commercial lease's Charge Type Setup tab. |

CRESetupList("","\t$_AdministrativeFee\t$_ProRataShare\n")

Displays a new line with a customized list of the Administrative Fee % and Pro Rata Share % for the CRE setup on the commercial lease.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList()]

Displays the information on the Charge Type Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal().CRESetupList()]

Displays the information on the Charge Type Setup tab of the tenant's oldest commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList("5502")]

Displays the information for the 5502 Cam - Property Tax CRE account on the Charge Type Setup tab of the tenant's most recent commercial lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList("","\n$_ProRataShare\t$_CREAccount")]

Displays a new line with a customized list of the Pro Rata Share % and CRE Account on the Charge Type Setup tab of the tenant's most recent commercial lease.

The output displays as shown below:

---

## Create Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Create-Date.htm

This function displays the date and time on which the selected item or entity was created and first saved. This date and time is saved in the system and cannot be overwritten.

More Information

If you are looking for a script to pull the date and time from the Opened field on the service issue, use the AssignedOpenDate function. The opened date can be changed by a user and is separate from the date the service issue was first saved in Rent Manager.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().CreateDate()]  Displays information found on Issues page. You may need to use the option to add the Create Date column to the page. |
| Tenant | [Tenant().CreateDate]  Displays information found on a tenant's account creation history/note item details by clicking at the bottom. |
| Vendor | [Vendor().CreateDate]  Displays information found on a vendor's account creation history/note item details by clicking at the bottom. |
| Violation | [Violation().CreateDate]  Displays information found on the Violations page. You may need to use the option to add the Create Date column to the page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CreateDate("ServiceIssueID")]

Warning

The ServiceIssueID parameter listed below only applies to the function when it is used with the ServiceManager class. If using this function with other classes, there are no available parameters.

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[CreateDate("23")]

Displays the date and time service issue number 23 was first saved in Rent Manager.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().CreateDate()]

Displays the date and time on which the first service issue associated with the selected tenant was first saved.

[ServiceManager().CreateDate("53")]

Displays the date and time on which service issue number 53 was first saved.

[Violation().CreateDate]

Displays the date and time on which the selected violation was first saved.

[Vendor().CreateDate]

Displays the date and time on which the selected vendor was first saved.

---

## Current Balance Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Balance.htm

This function displays the principal balance of a tenant's owner-financed loan.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).CurrentBalance()]  Displays loan information on a tenant's View Recurring Charges pop-up.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentBalance("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the principal balance.

If no date is specified, today's date is used by default.

[CurrentBalance("1/1/2026")]

Displays the principal balance as of January 1, 2026.

### Script Examples

The following are examples of this function in scripts:

[Tenant().Loan().CurrentBalance()]

Displays the loan balance as of today for the oldest loan of the current tenant.

[Tenant().Loan(Tenant.TenantLoanCount - 1).CurrentBalance()]

Displays the loan balance as of today for the most recent loan of the current tenant.

[Tenant().Loan(Tenant.TenantLoanCount - 1).CurrentBalance("1/1/2026")]

Displays the loan balance as of January 1, 2026, for the most recent loan of the current tenant.

[System.If(LoanCount>0,Tenant.Loan(Tenant.TenantLoanCount - 1).CurrentBalance, "Tenant has had no loans.")]

Checks to see if the current tenant has had at least one loan. If they have, it displays the loan balance of the most recent loan. If they have not, it displays Tenant has had no loans.

---

## Current Location Property Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Location-Property.htm

This function displays the property at which the asset is located.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().CurrentLocationProperty()]  Displays the property to which the asset is linked. |
| Home | [Class().Home().CurrentLocationProperty()]  Displays the property to which the home-type asset is linked. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentLocationProperty("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the property information. If no date is specified, today's date is used by default.

[CurrentLocationProperty("12/7/2026")]

Displays the associated property as of 12/7/2026.

### Script Examples

The following are examples of this function in scripts:

[Asset().CurrentLocationProperty()]

Displays the property to which the asset is linked as of today's date.

[Asset().CurrentLocationProperty("10/30/2026")]

Displays the property to which the asset is linked as of October 30, 2026.

[Tenant().Asset(1).CurrentLocationProperty()]

Displays the property associated with the first additional asset associated with the tenant as of today's date.

[Tenant("101").Home().CurrentLocationProperty("11/6/2026")]

Displays the property associated with the home of the tenant with account number 101 as of November 6, 2026.

---

## Current Location Unit Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Location-Unit.htm

This function displays the unit to which the entity is currently linked.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().CurrentLocationUnit()]  Displays the unit to which the asset is currently linked. |
| Home | [Class().Home().CurrentLocationUnit()]  Displays the unit to which the home-type asset is currently linked. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentLocationUnit("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the unit information. If no date is specified, today's date is used by default.

CurrentLocationUnit("12/7/2026")

Displays the associated unit as of 12/7/2026.

### Script Examples

The following are examples of this function in scripts:

[Asset().CurrentLocationUnit()]

Displays the unit to which the asset is linked as of today's date.

[Asset().CurrentLocationUnit("10/12/2026")]

Displays the unit to which the asset was linked as of October 12, 2026.

[Tenant().Lease(1).Asset().CurrentLocationUnit()]

Displays the unit associated with the asset at the tenant's first additional lease as of today's date.

[Tenant("101").Home().CurrentLocationUnit("11/16/2026)]

Displays the unit associated with the home of the tenant with account number 101 as of November 16, 2026.

---

## Current Occupancy Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Occupancy-Count.htm

This function displays the total number of active contacts for the selected tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().CurrentOccupancyCount()]  Displays information shown on the tenant's View Contacts page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentOccupancyCount("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the total number of active contacts. If no date is specified, today's date is used by default.

A date during the tenant's occupancy period must be entered in this parameter to return results. If the provided date or default current date is outside the tenant's occupancy period, this parameter returns 0.

[CurrentOccupancyCount("1/1/2026")]

Displays the total number of active contacts as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().CurrentOccupancyCount()]

This displays the number of active contacts associated with the current tenant on today's date.

[Tenant(13).CurrentOccupancyCount("01/01/2026")]

This displays the number of active contacts associated with the tenant with the system-generated account ID number 13 on January 1, 2026.

---

## Current Occupancy List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Occupancy-List.htm

This function displays a complete list of active contacts, which are separated by commas, for the selected tenant.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().CurrentOccupancyList()]  Displays information shown on the tenant's Contacts tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentOccupancyList("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the complete list of active contacts, separated by commas.

If no date is specified, today's date is used by default.

A date during the tenant's occupancy period must be entered in this parameter to return results. If the provided date or default current date is outside the tenant's occupancy period, this parameter returns nothing.

[CurrentOccupancyList("1/1/2026")]

Displays the complete list of active contacts as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().CurrentOccupancyList()]

Displays the list of active contacts associated with the current tenant on today's date.

[Tenant(13).CurrentOccupancyList("01/01/2026")]

Displays the list of active contacts associated with the tenant with the system-generated account ID number 13 on January 1, 2026.

---

## Current Status Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Current-Status.htm

This function displays the asset status assigned to the entity. Asset statuses are displayed on the asset's details page.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().CurrentStatus()]  Displays the status assigned to the asset. |
| Home | [Class().Home().CurrentStatus()]  Displays the status assigned to the home. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CurrentStatus("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the status information.

If no date is specified, today's date is used by default.

[CurrentStatus("12/7/2026")]

Displays the associated status as of 12/7/2026.

### Script Examples

The following scripts show various ways the function can be used:

[Asset().CurrentStatus()]

Displays the status of the asset as of today's date.

[Asset().CurrentStatus("11/22/2026")]

Displays the status of the asset as of November 22, 2026.

[Tenant().Lease(1).Asset().CurrentStatus()]

Displays the status of the asset at the tenant's first additional lease as of today's date.

[Tenant("101").Home().CurrentStatus("10/20/2026)]

Displays the status of the home of the tenant with account number 101 as of October 20, 2026.

---
