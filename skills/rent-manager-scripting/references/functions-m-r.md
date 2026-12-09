# Rent Manager Script Functions (M–R)

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Market Rent Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Market-Rent.htm

This function displays the market rent as of a specified date for the selected unit. The market rent may be defined for each unit on the Current Market Rent tile. It is the estimated value of the unit in relation to similar rental units in that area.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().MarketRent]  Displays the Market Rent of the rentable asset as entered on the asset's General tile. |
| Financial Property | [Class().FinancialProperty.MarketRent()]  Displays information found on the unit's Current Market Rent tile for the asset's listed financial property. |
| Home | [Class().Home().MarketRent]  Displays the Market Rent of the rentable home as entered on the home's General tile. |
| Property | [Property().MarketRent()]  Displays property information found on the unit's Current Market Rent tile. |
| Unit | [Unit().MarketRent()]  Displays information found on the unit's Current Market Rent tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[MarketRent("FromDate","ToDate","AsOfDate")]

Warning

The FromDate and ToDate parameters listed below apply only to the function when it is used with the FinancialProperty and Property classes.

The AsOfDate parameter listed below applies only to the function when it is used with the Unit class.

#### FromDate

Specify the date on or after which to examine market rent. If no date is specified, the function uses today's date.

[MarketRent("1/1/2026")]

Displays the market rent on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine market rent. If no date is specified, the function uses today's date.

[MarketRent("","1/1/2026")]

Displays the market rent on or before January 1, 2026.

#### AsOfDate

Specify the date for which to retrieve the market rent.

If no date is specified, today's date is used by default.

[MarketRent("12/31/2026")]

Displays the market rent amount as of December 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().MarketRent()]

Displays the market rent as of today for the unit.

[Unit().MarketRent("3/1/2026")]

Displays the market rent as of March 1, 2026 for the unit.

[Tenant().Lease().Unit().MarketRent()]

Displays the market rent for the unit of the first lease listed for the current tenant as of today.

[Tenant().Property().MarketRent()]

Displays the market rent for the default property listed for the current tenant as of today.

[Tenant().Lease().Property().MarketRent("6/1/2026")]

Displays the market rent for the property of the first lease listed for the current tenant on or after June 1, 2026.

[Asset().FinancialProperty.MarketRent("","3/1/2026")]

Displays the market rent on or before March 1, 2026 at the financial property of the asset.

[Tenant().Home().MarketRent("","5/29/2026")]

Displays the market rent on or before May 29, 2026 for the rentable home-type asset.

[Tenant().Lease().Property().MarketRent("5/1/2026","6/1/2026")]

Displays the market rent for the property of the first lease listed for the tenant between May 1, 2026 and June 1, 2026.

---

## Maximum Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Maximum.htm

This function compares two numeric values and displays the larger value. If neither of the values are numeric, it displays 0.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Maximum()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Maximum("Value1","Value2")]

#### Value1

This is the first string for the comparison.

[Maximum("0.45","0.25")]

Displays Value1 (0.45), as it is larger than Value2.

#### Value2

This is the second string for the comparison.

[Maximum("4","23")]

Displays Value2 (23), as it is larger than Value1.

### Script Examples

The following scripts show various ways the function can be used:

[System.Maximum("100",Balance)]

Displays the larger value after comparing the value 100 and the current Balance.

[System.Maximum(LastPaymentAmount,SecurityDepositHeld)]

Displays the larger value after comparing the Last Payment Amount and the Security Deposit Held.

[System.Maximum("Janus","Mars")]

Displays 0 because the values are not numeric.

---

## Mid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Mid.htm

This function displays a portion of a given value starting at a specified character and running for a specified number of characters.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Mid()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Mid("Value","Start","Length")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[Mid("Ohio Buckeyes")]

Displays the value Ohio Buckeyes.

#### Start

Enter the index number of the first character to begin the display.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[Mid("Ohio Buckeyes","6")]

Displays the value Buckeyes because B is the sixth character (including white space) from the left.

#### Start

Enter the index number of the first character to begin the display.

More Information

This parameter starts with an index of 1, which differs from most Rent Manager parameters that use an index of 0.

[Mid("Ohio Buckeyes","6")]

Displays the value Buckeyes because B is the sixth character (including white space) from the left.

#### Length

Enter the total number of characters to display.

[Mid("Ohio Buckeyes","6","4")]

Displays the value Buck because B is the sixth character (including white space) from the left, and the total number of characters to display is four.

### Script Examples

The following scripts show various ways the function can be used:

[System.Mid(System.Date,1,4)]

Displays 1/31, given that today's date (the system date) is January 31, 2026, and four characters should be returned.

[System.Mid(System.Format(System.Date,"Medium Date"),4,3)]

Displays Jan, given the selected date is formatted as 31-Jan-26.

---

## Minimum Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Minimum.htm

This function compares two numeric values and displays the smaller value. If neither of the values are numeric, it displays 0.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Minimum()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Minimum("Value1","Value2")]

#### Value1

This is the first string for the comparison.

[Minimum("0.15","0.35")]

Displays Value1 (0.15), as it is smaller than Value2.

#### Value2

This is the second string for the comparison.

[Minimum("23","4")]

Displays Value2 (4), as it is smaller than Value1.

### Script Examples

The following scripts show various ways the function can be used:

[System.Minimum(LastPaymentAmount,SecurityDepositHeld)]

Displays the smaller value after comparing the Last Payment Amount and the Security Deposit Held.

[System.Minimum("100",Balance)]

Displays the smaller value after comparing the value 100 and the current Balance.

[System.Minimum("Janus","Mars")]

Displays 0 because the values are not numeric.

---

## Month Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Month.htm

This function displays the month component of a date value. A non-date returns a value of 1.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Month()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Month("Value")]

#### Value

Enter a date to display the month component value.

[Month("12/12/2026")]

This displays the value 12.

### Script Examples

The following scripts show various ways the function can be used:

[System.Month("3/19/2026")]

Displays the value 3.

[System.Month(System.Date)]

Displays the month component of the current date.

---

## Move In Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Move-In-Count.htm

This function displays the number of move ins for the unit as entered in the Move In Date column on the unit Occupancy tile.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().MoveInCount()]  Displays information found on the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[MoveInCount("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine move ins. If no date is specified, the function uses the beginning of time.

[MoveInCount("1/1/2026")]

Displays the move ins on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine move ins. If no date is specified, the function uses the end of time.

[MoveInCount("","1/31/2026")]

Displays the move ins on or before January 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().MoveInCount()]

Displays the move in count of the unit of the first lease listed for the selected tenant.

[Unit().MoveInCount("1/1/2018","1/1/2026")]

Displays the move in count of the unit with move in dates between January 1, 2018, and January 1, 2026.

[Tenant().Lease().Unit().MoveInCount("","12/1/2026")]

Displays the move in count of the unit of the first lease listed for the selected tenant with move in dates up to and including December 1, 2026.

---

## Move Out Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Move-Out-Count.htm

This function displays the number of move outs for the unit as entered in the Move Out Date column on the unit Occupancy tile.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Unit | [Unit().MoveOutCount()]  Displays information found on the unit's Occupancy tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[MoveOutCount("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine move outs. If no date is specified, the function uses the beginning of time.

[MoveOutCount("1/1/2026")]

Displays the move outs on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine move outs. If no date is specified, the function uses the end of time.

[MoveOutCount("","1/31/2026")]

Displays the move outs on or before January 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Unit().MoveOutCount()]

Displays the move out count of the unit of the first lease listed for the selected tenant.

[Tenant().Lease().Unit().MoveOutCount("1/1/2018","1/1/2026")]

Displays the move out count of the unit of the first lease listed for the selected tenant with move-out dates between January 1, 2018 and January 1, 2026.

[Tenant().Lease().Unit().MoveOutCount("","1/1/2026")]

Displays the move out count of the unit of the first lease listed for the selected tenant with move-out dates up to and including January 1, 2026.

---

## Next Hard Close Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Next-Hard-Close-Date.htm

This function displays the accounting close date for the current period.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().NextHardCloseDate()]  Displays information found on a property's details page at > Accounting Close. If Use System is selected on the pop-up, the information is found in system preferences. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[NextHardCloseDate("Type")]

#### Type

For a property with the Split Accounting close for AR, AP, Journals option selected in system preferences, this parameter allows you to select which accounting close date to display.

Available values for this parameter include:

| Value | Description |
| --- | --- |
| AP | [NextHardCloseEffectiveDate("AP")]  Display the accounting close date set for your accounts payable ledger, including checks, bills, and credit card transactions. |
| AR | [NextHardCloseEffectiveDate("AR")]  Display the accounting close date set for your accounts receivable ledger, including tenant charges and payments. |
| Journals | [NextHardCloseEffectiveDate("Journals")]  Display the accounting close date set for journal entries. |

If the property has separately configured accounting close dates and no Type parameter value is defined, the latest of the three dates display.

[NextHardCloseDate("AR")]

Displays the accounting close date associated with accounts receivable transactions.

### Script Examples

The following scripts show various ways the function can be used:

[Property().NextHardCloseDate()]

Displays the accounting close date for the current period for the selected property.

[Property().NextHardCloseDate("AP")]

Displays the accounting close date set for accounts payable transactions for the current period for the selected property. The property must have Split Accounting Close for AR, AP, Journals/Adjustments selected in system preferences.

---

## Next Hard Close Effective Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Next-Hard-Close-Effective-Date.htm

This function displays the accounting close effective date for the current period.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Property | [Property().NextHardCloseEffectiveDate()]  Displays information found on a property's details page at > Accounting Close. If Use System is selected on the pop-up, the information is found in system preferences. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[NextHardCloseEffectiveDate("Type")]

#### Type

For a property with the Split Accounting close for AR, AP, Journals option selected in system preferences, this parameter allows you to select which accounting close date to display.

Available values for this parameter include:

| Value | Description |
| --- | --- |
| AP | [NextHardCloseEffectiveDate("AP")]  Display the accounting close date set for your accounts payable ledger, including checks, bills, and credit card transactions. |
| AR | [NextHardCloseEffectiveDate("AR")]  Display the accounting close date set for your accounts receivable ledger, including tenant charges and payments. |
| Journals | [NextHardCloseEffectiveDate("Journals")]  Display the accounting close date set for journal entries. |

If the property has separately configured accounting close dates and no Type parameter value is defined, the latest of the three dates display.

[NextHardCloseEffectiveDate("AR")]

Displays the accounting effective close date associated with accounts receivable transactions.

### Script Examples

The following scripts show various ways the function can be used:

[Property().NextHardCloseEffectiveDate()]

This displays the accounting effective close date for the current period for the selected property.

[Property().NextHardCloseEffectiveDate("AP")]

This displays the accounting effective close date set for accounts payable transactions for the current period for the selected property. The property must have Split Accounting Close for AR, AP, Journals/Adjustments selected in system preferences.

---

## Next Recurring Charge Change Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Next-Recurring-Charge-Change-Date.htm

This function displays the date of the next scheduled change to the recurring charge on the View Recurring Charges page of the selected tenant as of the specified date.

Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The next recurring charge change date is one day after that recurring charge's To Date column. For example, if a tenant had the following charges and today was 12/5/2021, Tenant.NextRecurringChargeChangeDate with default parameters would examine the Rent Charge (RC) charge types in effect 01/01/2021 through 12/31/2021 and return 01/01/2022 (one day after the To Date) as the next change date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().NextRecurringChargeChangeDate()]  Displays information found on the tenant's View Recurring Charges page for the specified lease. |
| Tenant | [Tenant().NextRecurringChargeChangeDate()]  Displays information found on the tenant's View Recurring Charges page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

Warning

The UnitID parameter listed below applies to the function only when it is used with the Tenant class. If using this function with the Lease class, this parameter is not available.

[NextRecurringChargeChangeDate("ChargeType","AsOfDate","Level","UnitID")]

#### ChargeType

Specify the short name code of the charge type to examine. If no parameter is specified, the function examines the Rent Charge (RC) charge type.

[NextRecurringChargeChangeDate("PETFEE")]

Displays the next change date for the Pet Fee (PETFEE) charge type.

#### AsOfDate

Specify the date for which to retrieve the recurring charge. If no date is specified, today's date is used by default.

[NextRecurringChargeChangeDate("","12/31/2026")]

Displays the next change date that occurs after December 31, 2026.

#### Level

Examine only the recurring charges of the specified level (Cust for tenant-level, Unit for unit-level, Type for unit type–level, Prop for property-level, or Util for utility-level) associated with the selected tenant. If no parameter is specified, the function examines all levels.

[NextRecurringChargeChangeDate("","","Type")]

Displays the next change date for unit type-level recurring charges only.

More Information

Only one level may be specified if you are not using the default of all levels.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[NextRecurringChargeChangeDate("","","","535")]

Displays next change date for the unit with the system-generated account ID number 535.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().NextRecurringChargeChangeDate()]

Displays the date of the next change after today for the Rent Charge (RC) charge type of the current tenant.

[Tenant().Lease(1).NextRecurringChargeChangeDate()]

Displays the date of the next change after today for the RC charge type of the tenant's first additional lease.

[Tenant().NextRecurringChargeChangeDate("PETFEE")]

Displays the date of the next change after today for the Pet Fee (PETFEE) charge type of the current tenant.

[Tenant().Lease().NextRecurringChargeChangeDate("","7/1/2026")]

Displays the date of the next change after July 1, 2026, for the Rent Charge (RC) charge type of the tenant's first lease listed.

[Tenant().NextRecurringChargeChangeDate("","7/1/2026","prop")]

Displays the date of the next change after July 1, 2026, for the property-level Rent Charge (RC) charge type of the current tenant.

[Tenant().NextRecurringChargeChangeDate("","7/1/2026","","479")]

Displays the date of the next change after July 1, 2026, for the Rent Charge (RC) charge type of the unit with system-generated account ID number 479, if the unit is associated with the current tenant.

---

## Note Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Note.htm

The Note function displays information about a single history/note item on the selected entity. By default, this includes the date and time the history/note item was created, the category, type, description, and the username of the person who created the item.

This function can be preceded by the History class to further specify, using an index, which history/note item information displays. If you do not specify an index for the History class, the function pulls information about the most recent history/note item posted to the account. Optionally, use the available parameters to specify which parts of the history/note item display.

More Information

You can pre-filter history/note items to display for this function by inserting the SetHistoryFilter function before the Note function. This results in the parameters specified automatically apply to the Note function anywhere it is used after SetHistoryFilter. For more information, refer to Set History Filter Function (Script).

Classes that utilize this function and the locations from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Asset | [Asset().History().Note()]  Displays information found on the asset's History/Notes pop-up. |
| Eviction | [Eviction().History().Note()]  Displays information found on the Eviction Notes tile of the eviction. |
| Home | [Class().Home().History().Note()]  Displays information found on the home-type asset's History/Notes pop-up. |
| Job | [Job().History().Note()]  Displays information found on the job's History/Notes pop-up. |
| Owner | [Owner().History().Note()]  Displays information found on the owner's History/Notes pop-up. |
| Owner Prospect | [OwnerProspect().History().Note()]  Displays information found on the owner prospect's History/Notes pop-up. |
| Primary Owner | [Property().PrimaryOwner().History().Note()]  Displays information found on the primary owner's History/Notes pop-up. |
| Property | [Property().History().Note()]  Displays information found on the property's History/Notes pop-up. |
| Service Manager | [ServiceManager().History().Note()]  Displays information found on the History/Notes pop-up of the service issue. |
| Tenant | [Tenant().History().Note()]  Displays information found on the tenant's History/Notes pop-up. |
| Unit | [Unit().History().Note()]  Displays information found on the unit's History/Notes pop-up. |
| Vendor | [Vendor().History().Note()]  Displays information found on the vendor's History/Notes pop-up. |
| Violation | [Violation().History().Note()]  Displays information found on the History/Notes pop-up of the violation. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Note("Category", "Type", "FromDate", "ToDate", "Level", "ExcludedCategories", "ExcludedTypes", "Format")]

More Information

If using SetHistoryFilter prior to the Note function, each parameter specified in SetHistoryFilter is used by default. Any filters applied to the Note function are applied in addition to the parameters specified in SetHistoryFilter.

#### Category

Display the most recent history items with this category assigned.

[Note("Complaints")]

Displays information about the most recent history item with the category Complaints assigned.

#### Type

Displays the most recent history/note items categorized with this type. If no Type parameter is defined, the most recent history/note item is returned.

The following values may be used in the Type parameter:

| History Type | Value |
| --- | --- |
| Amenity Reservation Request | [Note("","AmenityReservationRequest")]  Displays information about the most recent history/note item assigned the Amenity Reservation Request type. |
| Appointment | [Note("","Appointment")]  Displays information about the most recent history/note item assigned the Appointment type. Only appointments for the user generating the script are counted. |
| Architectural Request | [Note("","ArchitecturalRequest")]  Displays information about the most recent history/note item assigned the Architectural Request type. |
| Call | [Note("","Call")]  Displays information about the most recent history/note item assigned the Call type. |
| Email | [Note("","SentEmail")]  Displays information about the most recent history/note item assigned the Email type. |
| Email Note | [Note("","Email")]  Displays information about the most recent history/note item assigned the Email Note type. |
| Eviction | [Note("","Eviction")]  Displays information about the most recent history/note item assigned the Eviction type. |
| Eviction Notes | [Note("","EvictionNotes")]  Displays information about the most recent history/note item assigned the Eviction Notes type. |
| Inspections | [Note("","Inspections")]  Displays information about the most recent history/note item assigned the Inspections type. |
| Lease Renewal Offer | [Note("","LeaseRenewalOffers")]  Displays information about the most recent history/note item assigned the Lease Renewal Offer type. |
| Note | [Note("","Note")]  Displays information about the most recent history/note item assigned the Note type. |
| OWA File | [Note("","OWAFile")]  Displays information about the most recent history/note item assigned the OWA File type. |
| Phone Broadcast | [Note("","PhoneBroadcast")]  Displays information about the most recent history/note item assigned the Phone Broadcast type. |
| Prospect Applications | [Note("","ProspectApplications")]  Displays information about the most recent history/note item assigned the Prospect Applications type. |
| rmVoIP | [Note("","rmVoIP")]  Displays information about the most recent history/note item assigned the rmVoIP type. |
| Screening | [Note("","Screening")]  Displays information about the most recent history/note item assigned the Screening type. |
| Service Issue | [Note("","Service Issues")]  Displays information about the most recent history/note item assigned the Service Issue type. |
| Signable Document | [Note("","SignableDocument")]  Displays information about the most recent history/note item assigned the Signable Document type. |
| Survey | [Note("","Survey")]  Displays information about the most recent history/note item assigned the Survey type. |
| System | [Note("","System")]  Displays information about the most recent history/note item assigned the System type. |
| Task | [Note("","Task")]  Displays information about the most recent history/note item assigned the Task type. Only tasks for the user generating the script are counted. |
| Text Messages | [Note("","TextMessages")]  Displays information about the most recent history/note item assigned the Text Messages type. |
| Violation Notes | [Note("","ViolationNotes")]  Displays information about the most recent history/note item assigned the Violation Notes type. |
| Violation Stages | [Note("","ViolationStages")]  Displays information about the most recent history/note item assigned the Violation Stages type. |
| Violations | [Note("","Violations")]  Displays information about the most recent history/note item assigned the Violations type. |
| Visit | [Note("","Visit")]  Displays information about the most recent history/note item assigned the Visit type. |
| Web Account Updates | [Note("","WebAccountUpdate")]  Displays information about the most recent history/note item assigned the Web Account Updates type. |
| Web Conversation | [Note("","CompletedWebConversations")]  Displays information about the most recent history/note item assigned the Web Conversation type. |

#### FromDate

Select only history/note items dated on or after this date. If no date is specified, the function uses the beginning of time.

[Note("","",1/1/2026")]

Displays information about the last history/note item posted on or after January 1, 2026.

#### ToDate

Select only history/note items dated on or before this date. If no date is specified, the function uses the end of time.

[Note("","","","12/1/2026")]

Displays information last history/note item posted on or before December 31, 2026.

#### Level

Warning

The Level parameter applies only to the function when it is used with the Tenant, Asset, Home, OwnerProspect, Prospect, ServiceManager, Unit, Job, or Violation classes. If using this function with the Owner, Vendor, or PrimaryOwner classes, there is no Level parameter.

Specify the entity type(s) of the history/note item to examine. Each level should be separated by a comma.

[Note("","","","","Tenant")]

Displays information about the most recent tenant-level history/note item associate with the current entity.

#### ExcludedCategories

Exclude the history items with this category assigned. Each excluded category should be separated with a comma.

[Note("","","","","Complaints,Legal")]

Displays information about the last history item posted excluding those assigned the categories of Complaints and Legal.

#### ExcludedTypes

Exclude the history items with this type assigned. Each excluded type should be separated with a comma.

[Note("","","","","","System,Email")]

Displays information about the last history item posted excluding those with the type of System and Email - Note.

#### Format

List details of each history/note item using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the date and time the item was created, the history category, the item type, the text entered in the Note field, and the user that created the item variables, separated by tabs:

"\t$_Date\t$_Time\t$_Category\t$_Type\t$_Regarding\t$_CreatedBy\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Category | Displays the Category assigned to the history/note item. |
| $_CreatedBy | Displays the Rent Manager user who created the history/note item. |
| $_Date | Displays the date on which the history/note item was created. |
| $_Regarding | Displays the text entered in the Note field of the history/note item. |
| $_Time | Displays the time the history/note item was created. |
| $_Type | Displays the Type of the history/note item. |

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Note]

Displays information about the most recent history/note item posted to the selected tenant's account.

[Vendor().History(1).Note]

Displays information about the second-most recent history/note item posted to the selected vendor's account.

[Owner().Note("Legal")]

Displays information about the most recent history/note item with the category of Legal posted to the selected owner's account.

[Tenant().Note("","","","","","","","$_Regarding")]

Displays only the description of the history/note item last posted to the selected tenant's account.

[Violation().Note("","Email","1/1/2026")]

Displays information about the most recent Email - Note type history/note item posted on or after January 1, 2026 for the selected violation.

[Tenant().Eviction().Note("","Notice","Call")]

Displays information about the most recent history/note item with the category of Notice and the Call type on the tenant's eviction.

---

## Number as Text Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Number-as-Text.htm

This function converts the specified numeric value into written text including decimals represented as xx/100. Non-numeric values return a value of ZERO AND 00/100.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.NumberAsText()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[NumberAsText("Value")]

#### Value

Specify the numeric value that should be written as text.

[NumberAsText("67.23")]

This returns the value SIXTY SEVEN AND 23/100.

### Script Examples

The following scripts show various ways the function can be used:

[System.NumberAsText("101")]

Displays ONE HUNDRED ONE AND 00/100.

[System.NumberAsText("345.67")]

Displays THREE HUNDRED FORTY FIVE AND 67/100.

[System.NumberAsText(Tenant.Balance)]

Displays the tenant’s ending balance as a written value.

---

## Number Suffix Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Number-Suffix.htm

This function returns the text suffix for a numeric value. Note that the numeric value itself is not returned, and a literal number or an appropriate function to return a number should precede this function.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.NumberSuffix()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[NumberSuffix("Value")]

#### Value

Enter the numeric value to be evaluated.

[NumberSuffix("5")]

Returns the value ”th”.

### Script Examples

The following scripts show various ways the function can be used:

[System.NumberSuffix("3")]

This returns the value rd.

[System.NumberSuffix(RentDueDay)]

Given a Rent Due Day of the first of each month, this returns 1st.

---

## Number Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Number.htm

This function displays the specified phone number (excluding extension) for the contact of the selected tenant account when used with the PhoneNumber class. When used with the ServiceManager class, it displays the Issue ID of the specified service issue.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Phone Number | [Class().PhoneNumber().Number]  Displays information found in the Contacts tile of the entity or contact. |
| Service Manager | [ServiceManager().Number()]  Displays information found on the Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Number("ServiceIssueID")]

#### ServiceIssueID

Warning

The ServiceIssueID parameter listed below applies only to the function when it is used with the ServiceManager class. If using this function with the PhoneNumber class, there are no available parameters.

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Number("23")]

Displays the Issue ID of service issue number 23.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().Number()]

Displays the Issue ID of the first service issue associated with the selected tenant.

[ServiceManager().Number("53")]

Displays the Issue ID of service issue 53.

[Property().PhoneNumber().Number]

Displays the phone number (excluding extension) checked as Default for the selected property.

[Property().PhoneNumber("Office").Number]

Displays the phone number (excluding extension) of the "Office" phone number for the selected property.

[Prospect().Contact().PhoneNumber().Number]

Displays the phone number (excluding extension) checked as Default for the primary contact of the selected prospect.

[Tenant().Contact(1).PhoneNumber("Work").Number]

Displays the phone number (excluding extension) of the "Work" phone number for the first additional contact of the selected tenant.

---

## Occupancy Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Occupancy-Count.htm

This function displays the total number of contacts as of a specified date for the selected property as shown on the View Contacts page of each tenant at the property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.OccupancyCount()]  Displays information found on the View Contacts page of each tenant at the asset's financial property. |
| Property | [Property().OccupancyCount()]  Displays information found on the View Contacts page of each tenant at the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OccupancyCount("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the occupancy count. If no date is specified, today's date is used by default.

[OccupancyCount("12/01/2026")]

Displays the occupancy count as of December 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().OccupancyCount()]

Displays the number of contacts as of today at the selected property.

[Tenant().Lease(1).Property().OccupancyCount("04/01/2026")]

Displays the number of contacts at the first property associated with the tenant's second lease as of April 1, 2026.

[Tenant().Home().FinancialProperty.OccupancyCount("03/17/2026")]

Displays the number of contacts at the financial property of the selected tenant's home-type asset, as of March 17, 2026.

---

## Occupied Unit Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Occupied-Unit-Count.htm

This function displays the number of units occupied as of a specified date for the selected property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.OccupiedUnitCount()]  Displays information found on the Occupancy tile of each unit at the financial property of a selected asset. |
| Property | [Property().OccupiedUnitCount()]  Displays information found on the Occupancy tile of each unit at the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OccupiedUnitCount("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the total number of occupied units. If no date is specified, today's date is used by default.

A date during the tenant's occupancy period must be entered in this parameter to return results. If the provided date or default current date is outside the tenant's occupancy period, this parameter returns 0.

[OccupiedUnitCount("1/1/2026")]

Displays the total number of occupied units as of January 1, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[OccupiedUnitCount("","1B1B")]

Displays the occupied unit count of unit type 1B1B at the selected property.

### Script Examples

The following scripts show various ways the function can be used:

[Property().OccupiedUnitCount()]

Displays the number of units occupied as of today for the selected property.

[Tenant().Home().FinancialProperty.OccupiedUnitCount("03/17/2026")]

Displays the number of units at the financial property to which the tenant's home-type asset is currently linked as of March 17, 2026.

[Property(113).OccupiedUnitCount("","2B1B")]

Displays the number of occupied units of unit type 2B1B for the property with the system-generated account ID number 113.

[Property().OccupiedUnitCount("01/01/2026","1B1B")]

Displays the number of occupied units of unit type 1B1B as of January 1, 2026 for the selected property.

---

## Occupied Unit List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Occupied-Unit-List.htm

This function displays a list of the unit names (separated by commas) of units occupied as of a specified date for the selected property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.OccupiedUnitList()]  Displays a list of the occupied unit names at the selected asset's financial property. |
| Property | [Property().OccupiedUnitList()]  Displays a list of the occupied unit names at the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OccupiedUnitList("AsOfDate","UnitTypes")]

#### AsOfDate

Specify the date for which to retrieve the list of occupied units. If no date is specified, today's date is used by default.

[OccupiedUnitList("10/31/2026")]

Displays a list of the unit names (separated by commas) of units occupied as of October 31, 2026.

#### UnitTypes

Examine units only of the selected unit type(s). Multiple unit types are separated by commas.

[OccupiedUnitList("1B1B")]

Displays the unit names (separated by commas) for occupied units of unit type 1B1B for the current property.

### Script Examples

The following scripts show various ways the function can be used:

[Property().OccupiedUnitList()]

Displays a list of the unit names (separated by commas) occupied as of today for the selected property.

[Prospect().Property().OccupiedUnitList("","2B2B")]

Displays a list of the occupied unit names (separated by commas) of the unit type 2B2B at the selected prospect's current property.

[Property(113).OccupiedUnitList("01/01/2026")]

Displays a list of the unit names (separated by commas) of units occupied as of January 1, 2026 for the property with the system-generated account ID number 113.

[Tenant().Home().FinancialProperty.OccupiedUnitList("03/17/2026")]

Displays a list of the unit names (separated by commas) occupied at the financial property of the selected tenant's home-type asset as of March 17, 2026.

---

## One-Time Charge Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/One-Time-Charge-Amount.htm

The OneTimeChargeAmount function displays the total amount of all one-time charges associated with a prospect's rent quote, with the ability to select which charge types are examined and if the amount displays as currency.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Rent Quotes | [Prospect.RentQuotes().OneTimeChargeAmount()]  Displays the total amount of all one-time charges associated with a prospect's rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.RentQuotes.OneTimeChargeAmount("ChargeType","Currency")]

#### ChargeType

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types are examined. Each charge type should be separated by a comma.

[OneTimeChargeAmount("RC,DP")]

Displays the total amount of all one-time charges with a charge type of RC and DP associated with a prospect's rent quote.

#### Currency

Determine if the amount that displays should show as a currency value.

[OneTimeChargeAmount("","Currency")]

Display the total amount of all one-time charges associated with a prospect's rent quote with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $1,650.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.RentQuotes.OneTimeChargeAmount("DP","Currency")]

Displays the total amount of all one-time charges with a charge type of DP associated with the first rent quote listed on the prospect's account and the amounts formatted as currency.

[Prospect.RentQuotes(1).OneTimeChargeAmount("","Currency")]

Displays the total amount of all one-time charges associated with the second rent quote listed on the prospect's account and the amounts formatted as currency.

---

## One Time Charges List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/One-Time-Charges-List.htm

The OneTimeChargesList function displays a list of one time charges associated with a rent quote, including the charge type and amount.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Rent Quotes | [Prospect.RentQuotes().OneTimeChargesList()]  Displays a list of one-time charges associated with a prospect's rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.RentQuotes.OneTimeChargesList("Currency")]

#### Currency

Determine if the amount that displays should show as a currency value.

[OneTimeChargesList("Currency")]

Display the one-time charge amounts with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $2,000.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.RentQuotes.OneTimeChargesList("Currency")]

Displays a new line for each one-time charge associated with the first rent quote listed on the prospect's account and the amounts formatted as currency.

[Prospect.RentQuotes(1).OneTimeChargesList()]

Displays a new line for each one-time charge associated with the second rent quote listed on the prospect's account.

---

## Open Charges Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Open-Charges-Amount.htm

This function displays the total amount of open (unpaid) charges of selected charge types within a specified date range.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().OpenChargesAmount()]  Displays information found on the tenant's View Transactions page for the specified lease. |
| Owner | [Owner().OpenChargesAmount()]  Displays information found on the owner's Management Company page. |
| PrimaryOwner | [Class().PrimaryOwner.OpenChargesAmount()]  Displays information found on the owner's Management Company page. |
| Tenant | [Tenant().OpenChargesAmount()]  Displays information found on the tenant's View Transactions page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager will use default values.

[OpenChargesAmount("ChargeTypes","FromDate","ToDate","AsOfDate")]

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[OpenChargesAmount("RC,LC")]

Displays the total charge amounts for unpaid Rent Charge (RC) plus Late Charge (LC) charge types.

#### FromDate

Specify the date on or after which to examine charges. If no date is specified, the function uses the beginning of time.

[OpenChargesAmount("","1/1/2026")]

Displays the total charge amount for all unpaid charge types posted on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine charges. If no date is specified, the function uses the end of time.

[OpenChargesAmount("","1/1/2026","6/30/2026")]

Displays the total charge amount for all unpaid charge types posted from January 1, 2026, to June 30, 2026.

#### AsOfDate

Specify the date for which to retrieve the unpaid amount of the open charges. If a charge has been paid, even in the future, only the remaining balance displays as open. If no date is specified, the function uses the current date.

[OpenChargesAmount("","1/1/2026","6/30/2026","3/31/2026")]

Examines the charge amount for all charge types posted from January 1, 2026, to June 30, 2026, and displays only the amount that was unpaid as of March 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().OpenChargesAmount()]

Displays the total of all open charges on the current tenant's account.

[Tenant().Lease(1).OpenChargesAmount()]

Displays the total of all open charges associated with the first additional lease listed for the current tenant.

[Owner().OpenChargesAmount("MGTFEE")]

Displays the total of all unpaid Management Fee (MGTFEE) charges associated with the current owner.

[Tenant().OpenChargesAmount("","1/1/2026","12/31/2026")]

Displays the total of all open charges that were posted in 2026 for the current tenant.

[Tenant().Lease().OpenChargesAmount("RC","1/1/2026","12/31/2026","6/30/2026")]

Examines the unpaid balance of all Rent Charge charges posted in the year 2026 but displays only the amount that was unpaid as of June 30, 2026.

[$X=Left(OldestActiveChargeAge(), Length(OldestActiveChargeAge())-5);  
$Y=DateAdd("d", -1*$X, Date);  
$OLDEST=$Y;  
$COUNT=System.DateDifference("m", System.FirstDayOfMonth($OLDEST), System.FirstDayOfMonth(Date))+1;  
$i=0;  
While($i<=$COUNT,  
$MONTH=DateAdd("m", $i, $OLDEST);  
$FMONTH=Format(DateAdd("m", $i, $OLDEST), "mmmm");  
$VALUE=OpenChargesAmount("",System.FirstDayOfMonth($MONTH),System.LastDayOfMonth($MONTH));  
echo($FMONTH & Tab & $VALUE & Linefeed);  
$i=$i+1)]

Displays open charges by month. For more information on While loops, refer to While Function (Script).

---

## Open Charges List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Open-Charges-List.htm

This function displays open (unpaid) charges of selected charge type(s) as of a specified date for the selected class.

Each charge can be displayed on a separate line and shown as a string of one or more specified charge data fields. If no fields are specified in the Format parameter, the results display by default the charge date, description, and amount separated by spaces. Additional variables are available to display on each line.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().OpenChargesList()]  Displays information found on the tenant's View Transactions pop-up associated with a specific lease. |
| Owner | [Owner().OpenChargesList()]  Displays information found on the owner's Management Company pop-up. |
| PrimaryOwner | [Class().PrimaryOwner.OpenChargesList()]  Displays information found on the primary owner's Management Company pop-up. |
| Prospect | [Prospect().OpenChargesList()]  Displays information found on the prospect's View Transactions pop-up. |
| Tenant | [Tenant().OpenChargesList()]  Displays information found on the tenant's View Transactions pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OpenChargesList("ChargesAsOfDate", "ChargeType", "Format", "DaysToCheckPrior", "AsOfDate")]

#### ChargesAsOfDate

Specify the date on or before which to examine posted open charges. If no date is specified, today's date is used by default.

[OpenChargesList("5/31/2026")]

Retrieves the list of open charges as of May 31, 2026.

More Information

A date must be specified for this parameter in order for the DaysToCheckPrior parameter value to be applied.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines all charge types.

[OpenChargesList("","LC,APP")]

Displays the open charges for the Late Charge (LC) and Application FEE (APP) charge types.

#### Format

List details of each open charge using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the date, description, and amount variables separated by tabs:

"\t$_Date\t$_Description\t$_Amount\n"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the open charge. |
| $_AmountLeft | Displays the amount of the open charge left after payment allocation. |
| $_AmountPaid | Displays the amount of the open charge that has been paid/allocated. |
| $_ChargeType | Displays the shortened charge type name. |
| $_ChargeTypeDescription | Displays the charge type Description. |
| $_Comment | Displays the Comment entered on the open charge. |
| $_Comment25 | Displays the first 25 characters of the Comment entered on the open charge. |
| $_Date | Displays the date the open charge was posted. |
| $_Description | Displays the text in the open charge’s Description field. |
| $_Reference | Displays the Reference entered on the open charge. |
| $_ShortDate | Displays the open charge date in a shortened format (mm/dd/yy). |

#### DaysToCheckPrior

Specify the number of days before ChargesAsOfDate to begin looking for open charges. This is used to calculate the equivalent of a ChargesFrom date. If no parameter is specified, the function defaults to 0.

[OpenChargesList("2/6/2026","","","5")]

Retrieves the list of open charges that were posted from February 1, 2026 (which is 2/6/2026 – 5 days), to February 6, 2026.

More Information

This parameter is applied only if a date value is provided for the ChargesAsOfDate parameter.

If no value is specified for this parameter, the function returns open charges that were created on or before the ChargesAsOfDate.

If a number greater than zero is specified, this function returns open charges that were created between the ChargesAsOfDate and the date resulting from ChargesAsOfDate – DaysToCheckPrior.

#### AsOfDate

Specify the date for which to retrieve the unpaid amount remaining on the charges posted on or before the specified date. If no date is specified, the current date is used. When the default is used, if a charge has been paid (even in the future), only the remaining balance displays as open.

More Information

For example, if you create a charge on 1/1/2026 and pay it off on 1/31/2026, this charge shows as open if the AsOfDate is less than 1/31/2026.

If no AsOfDate is specified, the system considers there to be no evaluation date, meaning that payments with a date in the future are still considered.

[OpenChargesList("","","","0","2/12/2026")]

Evaluates the unpaid amount remaining on all charge types as of February 12, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().OpenChargesList()]

Displays a list in default format for each open charge created as of today linked to the tenant.

The output displays as shown below:

[Tenant().Lease(1).OpenChargesList("","RC,LC")]

Displays a list in default format for each open Rent Charge (RC) and Late Charge (LC) as of today linked to the tenant's first additional lease.

[Owner().OpenChargesList("2/1/2026","","","31")]

Displays a list in default format for each open charge created from January 1, 2026, (which is 2/1/2026 − 31 days) to February 1, 2026, linked to the owner's account.

[Tenant().OpenChargesList("", "", "\t$_Date\t$_ChargeType\t$_Amount\t$_AmountPaid\t$_AmountLeft\t$_Comment\n")]

Displays a new line with a customized list of the date, charge type, amount, amount paid, amount left, and comment for each open charge as of today linked to the tenant.

The output displays as shown below:

[Prospect.OpenChargesList("1/1/2026","RC")]

Displays a list in default format for each open charge created on or before January 1, 2026 with the charge type RC for the associated prospect account.

---

## Open Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Open-Charges.htm

This function displays the total amount of all open (unpaid) charges at the selected property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.OpenCharges()]  Displays information found on the scoreboard of the details page for the tenants at the selected asset's financial property. |
| Property | [Property().OpenCharges()]  Displays information found on the scoreboard of the details page for the tenants at the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OpenCharges("AsOfDate","FromDate","ToDate","ChargeTypes")]

#### AsOfDate

Specify the date for which to retrieve the unpaid amount of the open charges. If no date is specified, today's date is used by default.

[OpenCharges("12/31/2026")]

Displays the total value of all open charges as of December 31, 2026.

#### FromDate

Specify the date on or after which to examine charges. If no date is specified, the function uses the beginning of time.

#### ToDate

Specify the date on or before which to examine charges. If no date is specified, the function uses the end of time.

[OpenCharges("","1/1/2026","6/30/2026")]

Displays the value of all open charges posted from January 1, 2026 through June 30, 2026.

#### ChargeTypes

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types that have been allocated display. Each charge type should be separated by a comma.

[OpenCharges("","","","RC,LC")]

Displays the charge amount for Rent Charge (RC) plus Late Charge (LC) charge types.

[OpenCharges("","1/1/2026")]

Displays the value of all open charges posted on or after January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().OpenCharges()]

Displays the total value of all open charges for all tenants at the selected property as of today's date.

[Tenant().Home().FinancialProperty.OpenCharges()]

Displays the total value of all open charges for all tenants at the financial property of the selected home-type asset.

[Property().OpenCharges("3/31/2026","1/1/2026","6/30/2026","")]

Examines the total value of all open charges of all charge types for all tenants at the selected property posted from January 1, 2026 to June 30, 2026 and displays only the amount that was unpaid as of March 31, 2026.

---

## Open Credits Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Open-Credits.htm

This function displays the total amount of open (unapplied) credits at the selected property.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.OpenCredits()]  Displays information found on the tenant's View Transactions page for the financial property of the Asset. |
| Property | [Property().OpenCredits()]  Displays information found on the tenant's View Transactions page of the specified property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OpenCredits("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the open credits.

If no date is specified, today's date is used by default.

[OpenCredits("1/31/2026")]

Displays the open credits amount as of January 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().OpenCredits()]

Displays the total amount of open credits for all tenants of the property as of today's date.

[Asset().FinancialProperty.OpenCredits("5/1/2026")]

Displays the total amount of open credits as of May 1, 2026 for all tenants of the asset's financial property.

---

## ORI Property Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/ORI-Property.htm

The ORIProperty function displays the name of the property where the rent quote's other rentable item (ORI) unit is located. This is the name of the ORI unit's property itself, not the name of the rent quote's associated property.

| Class | Syntax |
| --- | --- |
| Rent Quotes | [Prospect.RentQuotes().ORIProperty()]  Displays the name of the property associated with the ORI unit on the rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.RentQuotes().ORIProperty("Index")]

#### Index

Select the ORI on the rent quote to examine. The first-listed ORI item on the rent quote has a value of 0, the second-listed ORI item has an index value of 1, and so on. If no Index parameter is specified, the index defaults to 0.

[ORIProperty(1)]

Displays the property name associated with the second-listed ORI item on the rent quote, as shown on the prospect's Rent Quotes tile.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().RentQuotes().ORIProperty(2)]

Displays the property name associated with the third-listed ORI item on the rent quote.

[Prospect().RentQuotes(1).ORIProperty()]

Displays the property name associated with the first-listed ORI item on the prospect's second-listed rent quote.

---

## ORI Unit Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/ORI-Unit.htm

The ORIUnit function displays the name of the other rentable item (ORI) unit included in the prospect's rent quote. This is the name of the ORI unit itself, not the name of the rent quote's associated unit.

| Class | Syntax |
| --- | --- |
| Rent Quotes | [Prospect.RentQuotes().ORIUnit()]  Displays the unit name of the ORI associated with the rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.RentQuotes().ORIUnit("Index")]

#### Index

Select the ORI on the rent quote to examine. The first-listed ORI item on the rent quote has a value of 0, the second-listed ORI item has an index value of 1, and so on. If no Index parameter is specified, the index defaults to 0.

[ORIUnit(1)]

Displays the unit name of the second-listed ORI item on the rent quote, as shown on the prospect's Rent Quotes tile.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect().RentQuotes().ORIUnit(2)]

Displays the unit name of the third-listed ORI item on the rent quote.

[Prospect().RentQuotes(1).ORIUnit()]

Displays the unit name of the first-listed ORI item on the prospect's second-listed rent quote.

---

## Other Charges List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Other-Charges-List.htm

This function displays a list of information related to other charges that can be associated with a loan and posted when the loan is posted, such as Escrow and PMI. A parent class of Tenant must precede the Loan class to return results.

By default, the charge's description and amount are displayed separated by tabs on a separate line of information for each charge. Additional variables may be used in the Format parameter to customize how this information is displayed.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesList()]  Displays charges shown in the Other Charges section on the General tab in Rent Manager 12 of the selected owner-financed loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OtherChargesList("ChargeType","Format")]

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma.

[OtherChargesList("RC,LC")]

Displays the charges for the Rent Charge (RC) and Late Charge (LC) charge types.

#### Format

List details of each charge in Other Charges using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the descriptions and amounts of the charges, separated by tabs:

"\t$_Description\t$_Amount\n"

Variables

The following variables may be used in the Format parameter. These return data from the Other Charges section in Rent Manager 12 of the selected loan.

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the charge. |
| $_ChargeType | Displays the shortened name of the charge type. |
| $_ChargeTypeDescription | Displays the charge type Description. |
| $_Comment | Displays the optional comment entered for the charge type. |

OtherChargesList("","\t$_ChargeType\t$_Amount\n")

Displays a new line with a customized list of the charge type and amount for each charge.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().OtherChargesList()]

Displays a new line with the default formatted text string for each charge in the Other Charges section in Rent Manager 12 of the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).OtherChargesList()]

Displays a new line with the default formatted text string for each charge in the Other Charges section in Rent Manager 12 of the tenant's most recent loan.

[Tenant().Loan().OtherChargesList("Dues")]

Displays a new line with the default formatted text string for each charge of charge type Dues in the Other Charges section in Rent Manager 12 of the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).OtherChargesList("", "\t$_ChargeType\t$_ChargeTypeDescription\t$_Comment\t$_Amount\n")]

Displays a new line with a customized list of the charge type, charge type description, comment, and amount for each charge in the Other Charges section in Rent Manager 12 of the tenant's most recent loan.

The output displays as shown below:

---

## Owner Last Payment Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Owner-Last-Payment-Amount.htm

This function displays the total amount of the last distribution payment for all ownerships of the selected owner as of the specified date.

Classes that utilize this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Owner | [Owner().OwnerLastPaymentAmount()]  Displays information found on the owner's Checks page. |
| Primary Owner | [Class().PrimaryOwner.OwnerLastPaymentAmount()]  Displays information found on the owner's Checks page of the property's primary owner. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[OwnerLastPaymentAmount("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the last distribution payment amount. If no date is specified, today's date is used by default.

[OwnerLastPaymentAmount("1/31/2026")]

Displays the last distribution payment amount as of January 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Owner().OwnerLastPaymentAmount()]

Displays the total amount of the last distribution payment for the selected owner as of today.

[Property().PrimaryOwner.OwnerLastPaymentAmount()]

Displays the total amount of the last distribution payment for the primary owner on the selected property's Owners page as of today.

[Owner().OwnerLastPaymentAmount("2/1/2026")]

Displays the total amount of the last distribution payment for the selected owner as of February 1, 2026.

---

## Pay Off Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Pay-Off-Amount.htm

This function displays the total payoff amount based on actual payments received as of a specified date for the selected owner-financed loan. Note that the payoff amount considers only payments received and not the payments projected on the amortization schedule. A parent class of Tenant must precede the Loan class to return results.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).PayOffAmount()] Displays information found on the loan's Loan Payoff pop-up.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PayOffAmount("AsOfDate")]

#### AsOfDate

Specify the date for which to begin examining the loan payoff amounts.

[PayOffAmount("8/31/2026")]

Displays the total payoff amount based on actual payments received on or prior to August 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().PayOffAmount()]

Displays the total payoff amount based on actual payments received for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).PayOffAmount("01/01/2026")]

Displays the total payoff amount based on actual payments received as of January 1, 2026 for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).PayOffAmount()]

Displays the total payoff amount based on actual payments received for the tenant's most recent loan.

---

## Payment Amount Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Payment-Amount.htm

This function displays the total payment amount for the specified owner-financed loan's payment number. This is the same value shown in the Payment Due column entry for the selected payment on the Loan Amortization Schedule pop-up.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below:

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentAmount()] Displays information found on the loan's details page.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PaymentAmount("PaymentNumber")]

#### PaymentNumber

Specify the payment number for which to display the payment's amount.

[PaymentAmount("5")]

Displays the payment amount for the fifth payment.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().PaymentAmount()]

Displays the total payment amount for the first payment of the selected tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).PaymentAmount("6")]

Displays the total payment amount for the sixth payment of the selected tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).PaymentAmount()]

Displays the total payment amount for the first payment of the selected tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount - 1).PaymentAmount("9")]

Displays the total payment amount for the ninth payment of the selected tenant's most recent loan.

---

## Payments Received Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Payments-Received.htm

This function displays the total of loan payments received as of a specified date range for the selected owner-financed loan of the selected tenant account. Payments received during the preexisting period of the loan prior to setup in Rent Manager are not included in this total.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount() - 1).PaymentsReceived()]  Displays information found on the loan's Loan Amortization Schedule pop-up.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PaymentsReceived("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine loan payments. If no date is specified, the function uses the beginning of time.

[PaymentsReceived("3/20/2026")]

Displays the loan payments received on or after March 20, 2026.

#### ToDate

Specify the date on or before which to examine loan payments. If no date is specified, the function uses the end of time.

[PaymentsReceived("","3/20/2026")]

Displays the loan payments received on or before March 20, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().PaymentsReceived("1/1/2026")]

Displays the total of loan payments received on or after January 1, 2026 for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount-1).PaymentsReceived()]

Displays the total of loan payments received for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount-1).PaymentsReceived("1/1/2026")]

Displays the total of loan payments received on or after January 1, 2026 for the tenant's most recent loan.

---

## Payments Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Payments.htm

This function displays a list of payments from the selected tenant. The function creates a separate line for each payment that includes the date and amount of each transaction.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().Payments()]  Displays information from the tenant's View Transactions pop-up for the specified lease. |
| Owner | [Owner().Payments()]  Displays information from the owner's Management Company pop-up. |
| PrimaryOwner | [Class().PrimaryOwner.Payments()]  Displays information from the primary owner's Management Company pop-up. |
| Tenant | [Tenant().Payments()]  Displays information from the tenant's View Transactions pop-up. |
| Reservation | [Class().Reservation(ReservationCount - 1).Payments]  Displays a list of payments found on the most recent reservation's Transaction tab.The function creates a separate line for each payment that includes the date and amount of each transaction. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Payments("FromDate","ToDate","Format")]

#### FromDate

Specify the date on or after which to examine payments made. If no date is specified, the function uses the beginning of time.

[Payments("1/1/2026")]

Displays the number of payments made on or after January 1, 2026.

#### ToDate

Specify the date on or before which to examine payments made. If no date is specified, the function uses the end of time.

[Payments("","6/1/2026")]

Displays the number of payments made on or before June 1, 2026.

#### Format

List details of each posted payment using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the dates, descriptions, and amounts of the payments, separated by tabs:

"\t$_Date\t$_ChargeTypeDescription\t$_Amount\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the payment. |
| $_ChargeType | Displays the shortened charge type name if the payment is a credit. |
| $_ChargeTypeDescription | Displays the text in the charge type's Description field if the payment is a credit. |
| $_Comment | Displays the Comment entered on the payment. |
| $_Date | Displays the date the payment was posted. |
| $_Description | Displays the text in the transaction’s Description field if the payment is a credit. |
| $_DepositNumber | Displays the deposit number associated with the transaction. |
| $_Reference | Displays the Reference entered on the transaction. |

Payments("1/1/2026","","$_Comment\t$_Amount\n")

Displays a new line with a customized list of the comment and amount, separated by a tab, for each payment from January 1, 2026 to the end of time.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().Payments()]

Displays the dates and amounts of every payment ever received from the selected tenant lease.

[Owner().Payments("1/1/2026","12/31/2026)"]

Displays the dates and amounts of every payment received in 2026 from the owner.

[Tenant().Payments("","8/1/2026","\t$_Date\t$_Comment\t$_Amount\t$_Reference\n")]

Displays the dates, comments, amounts, and references of every payment received from the beginning of time up to August 1, 2026 from the tenant.

The output displays as shown below:

[Tenant().Reservation(ReservationCount - 1).Payments]

Displays a list of payments made by the guest for the most recent reservation.

---

## Periods Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Periods.htm

This function displays the amortization period (e.g., 6 Years or 60 Months) of a common area maintenance (CAM) expense adjustment for a tenant's specified lease. One-time CAM expense adjustments display as One-time.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().Periods()]  Displays the period of the adjustment found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Periods("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustment periods. If no date is specified, the function defaults to the beginning of time.

[Periods("12/31/2026")]

Displays the period of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustment periods. If no date is specified, the function defaults to the end of time.

[Periods("","12/31/2026")]

Displays the period of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustment periods.

[Periods("","","5101")]

Displays the period of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[Periods("","","","One-time")]

Displays the period (i.e., One-time) of the one-time expense adjustment with the earliest date.

[Periods("","","","Amortization")]

Displays the period of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[Periods("","","","","14")]

If it is a one-time adjustment, displays the period (i.e., One-time) of expense adjustment number 14.

If it is an amortization adjustment, displays the period of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().Periods("01/01/2026","12/31/2026","","One-time")]

Displays the period of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().Periods("06/30/2026")]

Displays the period of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).Periods()]

Displays the period of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).Periods("","","","Amortization")]

Displays the period of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().Periods("","","","","20")]

If CAM expense adjustment number 20 is on the tenant's second-listed lease, displays the period of the adjustment. If CAM expense adjustment 20 is part of a different lease for the tenant, this script is invalid.

[Tenant().Lease().CAMExpenseAdjustment(2).Periods("","","","","15")]

If CAM expense adjustment number 15 is an amortization-type adjustment and is part of the tenant's first-listed lease, displays the period for the amortized adjustment. If CAM expense adjustment 15 is a one-time adjustment, this script is invalid.

---

## Posted Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Posted-Charges.htm

The PostedCharges function applies only to generating calculated amounts when adding or editing a recurring charge on the View Recurring Charges page for properties, tenants, units, or unit types. This function is used as part of a calculation specified on the Calculation field of the recurring charge to generate a charge amount directly related to the recurring charges listed on the account.

This function calculates the total of all active recurring charges, including inherited recurring charges, on the View Recurring Charges page as of the Post Date. If the recurring charge is disabled on the tenant's View Recurring Charges page or the To Date is expired, those recurring charges are no longer calculated in scripts that use the PostedCharges function. The recurring charge utilizing this function automatically adjusts to calculate a new amount reflective of the active recurring charge total. Similarly, if a new recurring charge is added to the tenant's account, the function calculates the addition into the total amount of the recurring charge utilizing this function.

This function is utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.PostedCharges()] |

Warning

This function is a part of the System class even though this function does not display with other System functions in letter templates or Report Writer.

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values as specified below.

[PostedCharges("ChargeType")]

#### ChargeType

Specify the short name code of the charge type to examine. This parameter is only functional with one charge type. If more than one are listed, the function reads the first charge type and disregard the rest. If no parameter is specified, the function examines all charge types.

[PostedCharges("RC")]

Calculates the recurring charges total for the Rent Charges (RC) charge type posted as of today.

### Script Examples

The following scripts show various ways the function can be used.

[PostedCharges()*.05]

Calculates the total of all recurring charges posted as of today and multiplies it by 5%.

[PostedCharges("LC")+10]

Calculates the recurring charges total for the Late Charges (LC) charge type posted as of today and adds 10.

[PostedCharges("GARAGE")/2]

Calculates the recurring charges total for the Garage Fees (GARAGE) charge type posted as of today and divides it by 2.

---

## Previous Recurring Charge Change Date Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Previous-Recurring-Charge-Change-Date.htm

This function displays the date of the previous change to the selected recurring charge on the View Recurring Charges page of the selected tenant as of the specified date.

Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The previous recurring charge change date is the date displayed in that recurring charge's From Date column. For example, if a tenant had the following Rent Charge (RC) charges and today was 11/4/2021, Tenant.Lease.PreviousRecurringChargeChangeDate with default parameters would examine the Rent Charge in effect 01/01/2021 through 12/31/2021 and display From Date 01/01/2021 as the previous change date.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().PreviousRecurringChargeChangeDate()]  Displays information found on the tenant's View Recurring Charges page for the specified lease. |
| Tenant | [Tenant().PreviousRecurringChargeChangeDate()]  Displays information found on the tenant's View Recurring Charges page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PreviousRecurringChargeChangeDate("ChargeType","AsOfDate","Level")]

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines the Rent Charge (RC) charge type.

[PreviousRecurringChargeChangeDate("PETFEE")]

Displays the latest change date for the Pet Fee (PETFEE) charge type.

#### AsOfDate

Specify the date for which to retrieve the recurring charge. If no date is specified, today's date is used by default.

[PreviousRecurringChargeChangeDate("","12/31/2026")]

Displays the latest change date that occurs before December 31, 2026.

#### Level

Examine only the recurring charges of the specified level (Cust for tenant-level, Unit for unit-level, Type for unit type-level, Prop for property-level, or Util for utility) associated with the selected tenant. If no parameter is specified, the function examines all levels.

[PreviousRecurringChargeChangeDate("","","Type")]

Displays only latest change date for unit type-level recurring charges.

More Information

Only one level may be specified if you are not using the default of all levels.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().PreviousRecurringChargeChangeDate()]

Displays the date of the previous change as of today to the Rent Charge (RC) charge type of the current tenant.

[Tenant().Lease(1).PreviousRecurringChargeChangeDate()]

Displays the date of the previous change as of today to the Rent Charge (RC) charge type associated with the tenant's first additional lease listed.

[Tenant().PreviousRecurringChargeChangeDate("PETFEE")]

Displays the date of the previous change as of today to the Pet Fee (PETFEE) charge type of the current tenant.

[Tenant().Lease().PreviousRecurringChargeChangeDate("","7/1/2026")]

Displays the date of the previous change as of July 1, 2026 to the Rent Charge (RC) charge type associated with the tenant's first lease listed.

[Tenant().PreviousRecurringChargeChangeDate("","7/1/2026","Prop")]

Displays the date of the previous change as of July 1, 2026 to the property-level Rent Charge (RC) charge type of the current tenant.

---

## Principal Paid Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Principal-Paid.htm

This function displays the total amount of the principal that has been paid for the selected tenant's owner-financed loan based on actual payments received.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Loan | [Tenant().Loan(Tenant.TenantLoanCount()-1).PrincipalPaid()]  Displays information found on the loan's Loan Amortization Schedule pop-up.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PrincipalPaid("FromDate","ToDate")]

#### FromDate

Specify the date on or after which to examine the amount of loan principal paid. If no date is specified, the function uses the beginning of time.

[PrincipalPaid("7/15/2026")]

Displays the amount of the loan principal paid on or before July 15, 2026.

#### ToDate

Specify the date on or before which to examine the amount of loan principal paid. If no date is specified, the function uses the end of time.

[PrincipalPaid("","7/15/2026")]

Displays the amount of the loan principal paid on or before July 15, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Loan().PrincipalPaid()]

Displays the total amount of the principal paid for the tenant's oldest loan.

[Tenant().Loan().PrincipalPaid("1/1/2026")]

Displays the total amount of the principal paid on or after January 1, 2026 for the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).PrincipalPaid()]

Displays the total amount of the principal paid for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).PrincipalPaid("1/1/2026")]

Displays the total amount of the principal paid on or after January 1, 2026 for the tenant's most recent loan.

[Tenant().Loan(Tenant.TenantLoanCount() - 1).PrincipalPaid("","8/15/2026")]

Displays the total amount of the principal paid on or before August 15, 2026 for the tenant's most recent loan.

---

## Priority Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Priority.htm

This function displays the Priority (e.g., Low) assigned to the service issue of the selected property, tenant, prospect, or unit.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Priority()]  Displays information found on the Details tile of the service issue. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Priority("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Priority("131")]

Displays the Priority of service issue number 131.

### Script Examples

The following scripts show various ways the function can be used:

[Unit().ServiceManager().Priority()]

Displays the Priority of the first service issue associated with the unit.

[Tenant().ServiceManager().Priority("66")]

Displays the Priority of service issue number 66.

[ServiceManager().Priority("102")]

Displays the Priority of service issue number 102.

---

## Project Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Project.htm

This function displays the name selected in the Workflow Project field on the Service Manager Issue details page. In order to select a workflow project name from the list of available workflow projects, the issue must be part of a workflow project defined in workflow projects.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Project()]  Displays information found in the Workflow Project field on the Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Project("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Project("53")]

Displays the Workflow Project name on service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[Property().ServiceManager().Project()]

Displays the Workflow Project name on the first service issue associated with the selected property.

[Tenant().ServiceManager().Project("23")]

Displays the Workflow Project name on service issue number 23 associated with the selected tenant.

---

## Property All Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Property-All-Recurring-Charges.htm

This function displays the total value of all recurring charges in effect for all current tenants of the selected property on the specified date.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.PropertyAllRecurringCharges()]  Displays information found on the Recurring Charges tile of each tenant at the financial property of a selected asset. |
| Property | [Property().PropertyAllRecurringCharges()]  Displays information found on the Recurring Charges tile of each tenant at the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PropertyAllRecurringCharges("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the total value of recurring charges.

If no date is specified, today's date is used by default.

[PropertyAllRecurringCharges("10/31/2026")]

Displays the total value of recurring charges for all tenants at the property as of October 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().PropertyAllRecurringCharges()]

Displays the total value of all recurring charges in effect for all current tenants of the selected property as of today.

[Property().PropertyAllRecurringCharges("3/1/2026")]

Displays the total value of all recurring charges in effect for all current tenants of the selected property as of March 1, 2026.

[Asset().FinancialProperty.PropertyAllRecurringCharges("3/1/2026")]

Displays the total value of all recurring charges in effect for all current tenants of the financial property of the selected asset as ofMarch 1, 2026.

---

## Property Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Property-Recurring-Charges.htm

This function displays the total value of property-level recurring charges in effect on the specified date for the selected property.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.PropertyRecurringCharges()]  Displays information found on the Recurring Charges tile of the asset's financial property. |
| Property | [Property().PropertyRecurringCharges()]  Displays information found on the Recurring Charges tile of the property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[PropertyRecurringCharges("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the total value of recurring charges. If no date is specified, today's date is used by default.

[PropertyRecurringCharges("10/31/2026")]

Displays the total value of property-level recurring charges as of October 31, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Property().PropertyRecurringCharges()]

Displays the total value of all property-level recurring charges in effect at the selected tenant's property as of today.

[Property().PropertyRecurringCharges("3/1/2026")]

Displays the total value of all property-level recurring charges in effect at the selected property on March 1, 2026.

[Asset().FinancialProperty.PropertyRecurringCharges("3/1/2026")]

Displays the total value of all property-level recurring charges in effect at the selected asset's financial property on March 1, 2026.

---

## Prospect Stage Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Prospect-Stage.htm

This function displays the current Stage of a prospect in the leasing process.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.ProspectStage()]  Displays information found on the prospect's Lead Information tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ProspectStage("StageIndex","Format")]

#### StageIndex

Specify the prospect stage to display. By default, the prospect's most recent stage displays.

[ProspectStage("1")]

Displays the second most recent stage assigned to the prospect.

#### Format

List details of each entry using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the name of the prospect stage:

"$_Name"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_CreateDate | Displays the date and time that the stage was assigned. |
| $_CreateUser | Displays the username of the Rent Manager user who assigned the specified stage, or completed the trigger action that assigned the specified stage.  If the stage was set by the prospect (such as when an application is submitted, or a document signed), this displays blank. |
| $_Description | Displays text entered in the Description field of the prospect stage. |
| $_Duration | Displays the amount of time the prospect spent in that stage.  If the stage is currently active, this displays as blank. |
| $_FromDate | Displays the date and time the selected stage was assigned. |
| $_Name | Displays the name of the stage. |
| $_ToDate | Displays the date and time the selected stage was last assigned.  If this is the current stage, the From Date displays. |
| $_UpdateDate | Displays the date and time the selected stage was last updated. |
| $_UpdateUser | Displays the username of the Rent Manager user who last updated the stage, or completed the trigger action that assigned the specified stage.  If the stage was set by the prospect (such as when an application is submitted, or a document signed), this displays blank. |

ProspectStage("","\t$_Name\t$_Duration\n")

Displays a new line with a customized list of the stage name and amount of time spent in the stag, separated by tabs for each prospect stage.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.ProspectStage()]

Displays the stage most recently assigned to the selected prospect.

[Prospect.ProspectStage("2")]

Displays the third most recent stage assigned to the selected prospect.

[Prospect.ProspectStage("","$_Name\t$_Description\t$_UpdateUser\t$_UpdateDate")]

Displays the name, description, user who last updated the stage, and the date and time of the last update (with tabs separating) for the selected prospect's active stage.

---

## Quote Count Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Quote-Count.htm

The QuoteCount function displays the number of rent quotes linked to a prospect account.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.QuoteCount()]  Displays the number of rent quotes associated with the prospect. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.QuoteCount("ExcludeExpired")]

#### ExcludeExpired

Specify True to count only active rent quotes. Specify False to count all rent quotes. If no parameter is specified, all rent quotes are counted.

[Prospect.QuoteCount(False)]

Displays the total number of rent quotes associated with the prospect.

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.QuoteCount()]

Displays the total number of active and expired rent quotes associated with the prospect.

[Prospect.QuoteCount(True)]

Displays the number of active rent quotes associated with the prospect.

---

## Quote List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Quote-List.htm

The QuoteList function displays rent quote information linked to a prospect account, including the property, unit, lease term, and amount.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.QuoteList()]  Displays a list of rent quotes associated with the prospect. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.QuoteList("ExcludeExpired","Format","Index","Currency")]

#### ExcludeExpired

Specify True to examine only active rent quotes. Specify False to examine all rent quotes. If no parameter is specified, all rent quotes are examined.

[Prospect.QuoteList(True)]

Displays information about active rent quotes associated with the prospect.

#### Format

List details of each rent quote using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays the property, unit, date the quote was created, lease term, amount, and expiration date variables separated by tabs:

"\t$_Property\t$_Unit\t$_DateQuoted\t$_LeaseTerm\t$_Rent\t$_AdditionalRecurring\t$_TotalRecurring\t$_ExpirationDate"

Variables

The following variables may be used in the Format parameter.

| Variable | Description |
| --- | --- |
| $_AdditionalRecurring | Displays the dollar amount of any non rent amount recurring charges on the rent quote. |
| $_DateQuoted | Displays the date the quote was created. |
| $_ExpirationDate | Displays the date the quote expired or is set to expire. |
| $_LeaseTerm | Displays the lease term offered for the quote. |
| $_Property | Displays the property associated with the quote. |
| $_Rent | Displays the dollar amount on the associated rent quote. |
| $_TotalRecurring | Displays the total dollar amount of the rent recurring charge and any additional recurring charges on the rent quote. |
| $_Unit | Displays the unit associated with the quote. |

#### Index

An index allows you to return information about a specific rent quote by using a number to identify each rent quote listed. For example, if there are three rent quotes listed, they are referenced by indexes 0, 1, and 2. You can specify which rent quote you want Rent Manager to return information about by referencing an index in your script. If no index is specified, all rent quotes are listed.

#### Currency

Determine if the amounts that display should show as a currency value.

[QuoteList("","","","Currency")]

Display the amounts in the quote list with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $1,650.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.QuoteList(False)]

Displays information about all rent quotes associated with the prospect in the default formatting.

[Prospect.QuoteList(False,"\t$_Unit\t$_DateQuoted\t$_Rent\n")]

Displays a new line with a customized list of the unit name, quote creation date, and rent amount offered (separated by tabs) for all rent quotes associated with the prospect.

[Prospect.QuoteList(True,"\t$_DateQuoted\t$_LeaseTerm\t$_ExpirationDate\n")]

Displays a new line with a customized list of the quote creation date, lease term, and expiration date (separated by tabs) for active rent quotes associated with the prospect.

---

## Recurring Charge List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Recurring-Charge-List.htm

This function displays a list of a tenant's active recurring charges.

The default output of the function displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

This function can be utilized by the following classes:

| Class | Syntax |
| --- | --- |
| Tenant | [Tenant().RecurringChargeList()]  Displays information found on a tenant's Recurring Charges page. |
| Lease | [Tenant().Lease().RecurringChargeList()]  Displays information found on a tenant's Recurring Charges page for the specified lease. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RecurringChargeList("AsOfDate","IncludeChargeTypes","ExcludeChargeTypes","Format")]

#### AsOfDate

Specify the date for which to retrieve active recurring charges. If no date is specified, today's date is used by default.

[RecurringChargeList("2/1/2026")]

Displays active charges as of February 1, 2026.

#### IncludeChargeTypes

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma. If no parameter is specified, the function examines all charge types.

[RecurringChargeList("","PETFEE")]

Displays active charges exclusively for the Pet Fee (PETFEE) charge type.

#### ExcludeChargeTypes

Specify the short name code of the charge type(s) to exclude; each charge type should be separated by a comma. If no parameter is specified, the function examines all charge types.

[RecurringChargeList("","","CAM")]

Displays active charges excluding the Common Area Maintenance (CAM) charge type.

#### Format

List details of each recurring charge using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the charge type names, dates, and amounts of the recurring charges, separated by tabs:

"\n$_ChargeTypeName\t$_FromDate\t$_ToDate\t$_Amount\n"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_Amount | Displays the amount of the recurring charge. |
| $_ChargeTypeName | Displays the name of the recurring charge's charge type. |
| $_ChargeTypeDescription | Displays the description of the recurring charge's charge type. |
| $_Comment | Displays the Comment entered on the recurring charge. |
| $_Frequency | Displays the frequency of the recurring charge. |
| $_FromDate | Displays the start date on which the recurring charge becomes active. |
| $_Level | Displays the level of the recurring charge (e.g., Property) |
| $_Property | Displays the property associated with the recurring charge. |
| $_ToDate | Displays the end date on which the recurring charge ends. |
| $_Unit | Displays the unit associated with the recurring charge. |

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().RecurringChargeList()]

Displays all of the tenant's active recurring charges in the default format.

[Tenant().RecurringChargeList("2/10/2026","","LC,APP")]

Displays all of the tenant's active recurring charges excluding Late Charge (LC) and Application Fee (APP) charge types as of February 10, 2026.

[Tenant().Lease().RecurringChargeList("8/1/2026", "", "", "$_Level\t$_ChargeTypeDescription\t$_Amount\n")]

Displays only the level, charge type description, and amount—separated by tabs—of the recurring charges established in the tenant's first lease. A line break is also added after each recurring charge and amount combination.

The output displays as shown below:

---

## Recurring Charges List Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Recurring-Charges-List.htm

This function displays a list of the recurring charges from the tenant's most recent lease renewal offer or from a prospect's most recent rent quote.

The default output of the function when used in the Renewal Offer class displays below. The Format parameter can be used to customize this output, as shown in the last example in this topic.

The default output of the function when used in the Rent Quotes class displays below.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Renewal Offer | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringChargesList()]  Displays information found in the tenant's Renewal Offer Information page.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant. |
| Rent Quotes | [Prospect().RentQuotes().RecurringChargesList()] Displays information found on the prospect's Rent Quotes tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

#### Format

[RecurringChargesList("Format")]

More Information

The Format parameter is available for this function only when used in the Renewal Offer class.

List details of each recurring charge using a special format sequence.

Use \t to insert a tab.

Use \n to insert a new line.

Default Format

If no custom format is specified, Rent Manager's default formatting displays a list of the charge types, amounts, dates, and comments of the recurring charges, separated by tabs:

"\n$_ChargeType\t$_Amount\t$_FromDate\t$_ToDate\t$_Comment"

Variables

The following variables may be used in the Format parameter:

| Variable | Description |
| --- | --- |
| $_ChargeType | Displays the shortened charge type name. |
| $_Amount | Displays the amount of the recurring charge. |
| $_FromDate | Displays the start date on which the recurring charge becomes active. |
| $_ToDate | Displays the end date on which the recurring charge ends. |
| $_Comment | Displays the Comment entered on the recurring charge. |
| $_ChargeTypeDescription | Displays the description of the recurring charge's charge type. |
| $_Level | Displays the level of the recurring charge (e.g., Property). |

[RecurringChargesList("\t$_Amount\t$_ChargeType\n")]

Displays a new line with a customized list of the Amount and Charge Type for each recurring charge.

#### Currency

[RecurringChargesList("Currency")]

More Information

The Currency parameter is only available for this function when used in the Rent Quotes class.

[RecurringChargesList("Currency")]

Display the recurring charge amounts with currency sign and thousands separator (comma) and two digits to the right of the decimal (e.g., $2000.00).

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringChargesList()]

Display the recurring charges established in the tenant's most recent renewal offer.

[Tenant().Lease().RenewalOffer().RecurringChargesList()]

Display the list of recurring charges from the tenant's oldest lease renewal offer.

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringChargesList("$_ChargeType\t$_Amount\n")]

Display only the charge type and amount—separated by a tab—of the recurring charges established in the tenant's most recent renewal offer. A line break is also added after each recurring charge and amount combination.

The output displays as shown below:

[Prospect().RentQuotes().RecurringChargesList()]

Display the list of recurring charges from the prospects oldest rent quote.

---

## Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Recurring-Charges.htm

This function displays the total amount of recurring charges posted to the selected tenant.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().RecurringCharges()]  Displays information found on the tenant's Recurring Charges pop-up. |
| Renewal Offer | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringCharges]  Displays information found on the tenant's Recurring Charges pop-up.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant. |
| Tenant | [Tenant().RecurringCharges()]  Displays information found on the tenant's Recurring Charges pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RecurringCharges("AsOfDate", "Level", "ChargeType", "IgnoreDates", "IgnoreCalculated", "UnitID")]

Warning

The UnitID parameter listed below applies to the function only when it is used with the Tenant class. If using this function with the Lease class, only AsOfDate, Level, ChargeType, IgnoreDates, and IgnoreCalculated parameters are available. If using this function with the RenewalOffer class, there are no available parameters.

#### AsOfDate

Specify the date for which to retrieve the recurring charge.

If no date is specified, today's date is used by default.

[RecurringCharges("12/31/2026")]

Displays the recurring charges amount as of December 31, 2026.

#### Level

Specify the level for the function to examine. Each level should be separated by a comma. Possible values include Tenant, Unit, UnitType, and Property.

[RecurringCharges("","Tenant,Unit")]

Displays tenant and unit recurring charges only.

#### ChargeType

Specify the short name code of the charge type(s) to examine; each charge type should be separated by a comma.

[RecurringCharges("","","RC,LC")]

Displays the recurring charges for Rent Charge (RC) and Late Charge (LC) charge types.

#### IgnoreDates

Specify if charge dates are to be ignored when examining recurring charges associated with the selected tenant.

Specify True to examine the recurring charges of the selected level and charge type for any date range.

Specify False to examine the recurring charges of the selected level and charge type that are active for the AsOfDate.

[RecurringCharges("","","","True")]

Displays the recurring charges for any date range for all levels and charge types associated with the selected tenant.

#### IgnoreCalculated

Specify True if CRE (Commercial Recoverable Expenses) and calculated charges are to be ignored when examining recurring charges associated with the selected tenant. Specify False to include CRE and calculated recurring charges.

[RecurringCharges("","","","","True")]

Ignores CRE and calculated charges when examining the recurring charges for all levels and charge types that are active as of today.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[RecurringCharges("","","","","","585")]

Displays the recurring charges for the unit with the ID number 585 if that unit is associated with one of the tenant's leases.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().RecurringCharges()]

Displays the total of all recurring charges posted as of today to the current tenant.

[Tenant().RecurringCharges("12/31/2026")]

Displays the total of all recurring charges posted as of December 31, 2026 to the current tenant.

[Tenant().Lease(1).RecurringCharges("","UnitType")]

Displays the total of all UnitType recurring charges active as of today for the first additional lease listed for the current tenant.

[Tenant().Lease().RecurringCharges("","","RC,LC,CAM")]

Displays the total of all Rent, Late, and CAM charges of all levels active as of today for the first lease listed for the current tenant.

[Tenant().RecurringCharges("","","","True")]

Displays the total of all recurring charges for any date range for all levels for the current tenant.

[Tenant().Lease().RecurringCharges("","","","","True")]

Displays the total of all recurring charges except CRE and calculated charges for all levels and charge types active as of today for the first lease listed for the current tenant.

[Tenant().RecurringCharges("","","","True","","923")]

Displays the total of all recurring charges for any date range for all levels for the current tenant for the unit with the UnitID number 923, if that unit is associated with one of the tenant's leases. Otherwise, it displays 0.

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringCharges]

Displays the total of all recurring charges established in the tenant's most recent renewal offer.

---

## Reference Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Reference.htm

This function displays the reference number of a common area maintenance (CAM) expense adjustment for an amortization or one time adjustment.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().Reference()]  Displays the reference number of the adjustment found on the CAM expense adjustment's details pop-up. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Reference("FromDate","ToDate","GLAccount","AdjustmentType","Reference")]

#### FromDate

Specify the date on or after which to examine CAM adjustments. If no date is specified, the function defaults to the beginning of time.

[Reference("12/31/2026")]

Displays the reference number of the expense adjustment with the earliest date, starting on or after December 31, 2026.

#### ToDate

Specify the date on or before which to examine CAM adjustments. If no date is specified, the function defaults to the end of time.

[Reference("","12/31/2026")]

Displays the reference number of the expense adjustment with the earliest date, starting on or before December 31, 2026.

#### GLAccount

Enter the number of the general ledger (GL) account for which to examine CAM adjustments.

[Reference("","","5101")]

Displays the reference number of the expense adjustment with the earliest date that expenses GL account number 5101 (e.g., 5101 - Landscaping).

#### AdjustmentType

Specify if you want to examine Amortization or One-time CAM expense adjustments.

[Reference("","","","One-time")]

Displays the reference number of the one-time expense adjustment with the earliest date.

[Reference("","","","Amortization")]

Displays the reference number of the amortization expense adjustment with the earliest date.

#### Reference

Enter the system-generated reference number of the CAM adjustment you wish to examine, as displayed in the Ref# column of the CAM Expense Adjustments page.

[Reference("","","","","14")]

Displays the reference number of expense adjustment number 14.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().Lease().CAMExpenseAdjustment().Reference("01/01/2026", "12/31/2026", "", "One-time")]

Displays the reference number of the one-time CAM expense adjustment with the earliest date in the year 2026 for the tenant's first-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment().Reference("06/30/2026")]

Displays the reference number of the CAM expense adjustment with the earliest date, starting on or after June 30, 2026 for the tenant's second-listed lease.

[Tenant().Lease(1).CAMExpenseAdjustment(2).Reference()]

Displays the reference number of the CAM expense adjustment with the third-earliest date for the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(1).Reference("","","","Amortization")]

Displays the reference number of the amortization-type CAM expense adjustment with the second-earliest date for the tenant's first-listed lease.

---

## Rent Recurring Charges Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Rent-Recurring-Charges.htm

This function displays the total amount of rent recurring charges assigned to the selected tenant.

Classes that utilize this function and the location from which the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant().Lease().RentRecurringCharges()]  Displays information found in the Rent Charge Type field on the property's Other Information tile. |
| Renewal Offer | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RentRecurringCharges]  Displays information found in the tenant's renewal offer details.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant. |
| Tenant | [Tenant().RentRecurringCharges()]  Displays information found in the Rent Charge Type field on the property's Other Information tile. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RentRecurringCharges("AsOfDate","UnitID")]

Warning

The AsOfDate parameter listed below applies to the function only when it is used with the Lease and Tenant classes. The UnitID parameter listed below applies to the function only when it is used with the Tenant class. If using this function with the RenewalOffer class, there are no available parameters.

#### AsOfDate

Specify the date for which to retrieve the recurring charge.

If no date is specified, today's date is used by default.

[RentRecurringCharges("12/31/2026")]

Displays the recurring charges amount for rent charges only as of December 31, 2026.

#### UnitID

Specify the system-generated unit ID number to examine. This number does not display on any window. To learn the ID number of a selected unit, the script [Unit().UnitID] can be used. If no unit ID is specified, it defaults to the tenant's primary leased unit. Only units associated with the tenant's leases display data. Units not associated with the tenant's leases display 0.

[RentRecurringCharges("","585")]

Displays rent recurring charges for the unit with the ID number 585 if that unit is associated with one of the current tenant's leases. If the unit with the ID number of 585 is not linked to the current tenant's leases, this function returns 0.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().RentRecurringCharges()]

Displays the total of all rent recurring charges posted as of today for the current tenant.

[Tenant().Lease(1).RentRecurringCharges()]

Displays the total of all rent recurring charges active as of today for the first additional lease listed for the current tenant.

[Tenant().Lease().RentRecurringCharges("12/31/2026")]

Displays the total of all rent recurring charges active as of December 31, 2026 for the first lease listed for the current tenant.

[Tenant().RentRecurringCharges("12/31/2026","150")]

Displays the total of all rent recurring charges posted as of December 31, 2026 to the current tenant for the unit with the UnitID of 150, if that unit is associated with one of the tenant's leases. Otherwise, it displays 0.

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RentRecurringCharges]

Displays the rent recurring charges established in the tenant's most recent renewal offer.

---

## Rented Square Footage Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Rented-Square-Footage.htm

This function displays the total square footage of all units at the selected property that are currently occupied.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Financial Property | [Class().FinancialProperty.RentedSquareFootage()]  Displays information found in the Square Footage field on the unit's Miscellaneous tile for the financial property of a selected asset. |
| Property | [Property().RentedSquareFootage()]  Displays information found in the Square Footage field on the unit's Miscellaneous tile for the selected property. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RentedSquareFootage("AsOfDate")]

#### AsOfDate

Specify the date for which to retrieve the rented square footage. If no date is specified, today's date is used by default.

[RentedSquareFootage("1/1/2026")]

Displays the rented square footage as of January 1, 2026.

### Script Examples

The following scripts show various ways the function can be used:

[Property().RentedSquareFootage()]

Displays the total square footage of all units at the property that are currently occupied as of today's date.

[Property().RentedSquareFootage("5/1/2026")]

Displays the total square footage of all units at the property that are currently occupied as of May 1, 2026.

[Asset().FinancialProperty.RentedSquareFootage()]

Displays the total square footage of all rented units at the asset's financial property as of today's date.

---

## Requested Time Block Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Requested-Time-Block.htm

This function displays the date and time of the preferred or alternate time blocks chosen for maintenance scheduling. If an issue has only one time block, this function displays the time block. If a tenant chose additional alternate time blocks via Tenant Web Access, this function can also display the alternate times.

The class that utilizes this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().RequestedTimeBlock()]  Displays the date and time of the time block that a tenant requested for maintenance scheduling. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RequestedTimeBlock("Option","ServiceIssueID")]

#### Option

Specify if you want to display the Preferred, Alternate1, or Alternate2 time listed on the issue. If no parameter is set, this function displays the Preferred time block.

[RequestedTimeBlock("Preferred")]

Displays the date and time of the time block listed as Preferred.

[RequestedTimeBlock("Alternate1")]

Displays the date and time of the time block listed as Alternate 1.

#### ServiceIssueID

Display the requested date and time for the issue with this Issue #.

[RequestedTimeBlock("","57")]

Displays the date and time of the preferred time block listed for issue number 57.

### Script Examples

The following scripts show various ways the function can be used:

[Tenant().ServiceManager().RequestedTimeBlock("Alternate1","326")]

If the issue was created by a tenant via Tenant Web Access (TWA), and if they chose an alternate time block in addition to a first choice time, this displays the date and time of the time block listed as Alternate1 of issue number 326.

[Tenant().ServiceManager().RequestedTimeBlock("Preferred","326")]

Displays the date and time of the time block listed as Preferred of issue number 326.

---

## Reserved Quote Additional Recurring Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Reserved-Quote-Additional-Recurring.htm

The ReservedQuoteAdditionalRecurring function displays the total amount of any additional recurring charges associated with a prospect's reserved rent quote, with the ability to select which charge types are examined and if the amount displays as currency. This script evaluates recurring charges associated with any units and other rentable items (ORIs).

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.ReservedQuoteAdditionalRecurring()]  Displays the total amount of any additional recurring charges associated with a prospect's reserved rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.ReservedQuoteAdditionalRecurring("ChargeType","Currency")]

#### ChargeType

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types are examined. Each charge type should be separated by a comma.

[ReservedQuoteAdditionalRecurring("GB,OL")]

Displays the total amount of any additional recurring charges with a charge type of GB and OL associated with a prospect's reserved rent quote.

#### Currency

Determine if the amount that displays should show as a currency value.

[ReservedQuoteAdditionalRecurring("","Currency")]

Display the total amount of any additional recurring charges associated with a prospect's reserved rent quote with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $2,000.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.ReservedQuoteAdditionalRecurring("GB","Currency")]

Displays the total amount of any additional recurring charges with a charge type of GB associated with a prospect's reserved rent quote with the amount formatted as currency.

[Prospect.ReservedQuoteAdditionalRecurring("","Currency")]

Displays the total amount of any additional recurring charges associated with a prospect's reserved rent quote with the amount formatted as currency.

---

## Reserved Quote One-Time Charge Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Reserved-Quote-One-Time-Charge.htm

The ReservedQuoteOneTimeCharge function displays the total amount of all one-time charges associated with a prospect's reserved rent quote, with the ability to select which charge types are examined and if the amount displays as currency.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.ReservedQuoteOneTimeCharge()]  Displays the total amount of all one-time charges associated with a prospect's reserved rent quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.ReservedQuoteOneTimeCharge("ChargeType","Currency")]

#### ChargeType

Specify the charge type(s) you wish to examine. If no charge types are specified, all charge types are examined. Each charge type should be separated by a comma.

[ReservedQuoteOneTimeCharge("RC,DP")]

Displays the total amount of all one-time charges with a charge type of RC and DP associated with a prospect's reserved rent quote.

#### Currency

Determine if the amount that displays should show as a currency value.

[ReservedQuoteOneTimeCharge("","Currency")]

Display the total amount of all one-time charges associated with a prospect's reserved rent quote with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $2,000.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.ReservedQuoteOneTimeCharge("DP","Currency")]

Displays the total amount of all one-time charges with a charge type of DP associated with a prospect's reserved rent quote with the amounts formatted as currency.

[Prospect.ReservedQuoteOneTimeCharge("","Currency")]

Displays the total amount of all one-time charges associated with a prospect's reserved rent quote with the amounts formatted as currency.

---

## Reserved Quote Rent Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Reserved-Quote-Rent.htm

The ReservedQuoteRent function displays the rent amount for a prospect's reserved rent quote, with the ability to select if the amount displays as currency.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Prospect | [Prospect.ReservedQuoteRent()]  Displays the rent quote amount for a reserved prospect quote. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Prospect.ReservedQuoteRent("Currency")]

#### Currency

Determine if the amount that displays should show as a currency value.

[ReservedQuoteRent("Currency")]

Display the rent amount associated with a prospect's reserved rent quote with a currency symbol, comma separators, and two digits to the right of a decimal (e.g., $2,000.00).

### Script Examples

The following scripts show various ways the function can be used:

[Prospect.ReservedQuoteRent("Currency")]

Displays the rent amount associated with a prospect's reserved rent quote and the amount formatted as currency.

---

## Resolution Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Resolution.htm

This function displays the Resolution assigned to the selected service issue on the Service Manager Issue details page. Resolutions describe what action was taken to resolve the service issue.

The class that utilizes this function and the location from where the scripting information is pulled in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Service Manager | [ServiceManager().Resolution()]  Displays information found in the Issue Resolution tile of the Issue details page. |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Resolution("ServiceIssueID")]

#### ServiceIssueID

Select the service issue with this Issue ID. If this parameter is not specified, it defaults to the oldest/first issue on the linked account.

More Information

If ServiceManager is the only class, its parameter is ServiceIssueID. If another class precedes the ServiceManager class, the ServiceManager class instead uses the Index parameter, and the entity of the preceding class must be associated with a service issue in order for the script to return results.

[Resolution("53")]

Displays the Resolution of service issue number 53.

### Script Examples

The following scripts show various ways the function can be used:

[ServiceManager().Resolution()]

Displays the Resolution of the first service issue associated with the selected property, tenant, prospect, or unit.

[Tenant().ServiceManager().Resolution()]

Displays the Resolution of the first service issue associated with the selected tenant.

[ServiceManager().Resolution("12")]

Displays the Resolution of service issue number 12.

---

## Right Trim Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Right-Trim.htm

This function displays a text string with the white space removed from the right side of the string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.RightTrim()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[RightTrim("Value")]

#### Value

Enter the string that should be examined. It can be a literal value or the value returned by another function.

[RightTrim("Space after string ")]

Displays the string without the trailing white space: Space after string.

### Script Examples

The following scripts show various ways the function can be used:

[System.RightTrim("12345 ")]67890

Displays the completed string without the trailing white space: 1234567890.

[System.RightTrim("Carriage returns after string. ")]

Displays the completed string without the trailing white space: Carriage returns after string.

---

## Right Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Right.htm

This function displays a specified number of characters (including white spaces) from the right side of a string.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Right()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[Right("Value","Length")]

#### Value

Enter the string that should be examined. It can be a literal value contained within double quotation marks or the value returned by another script function (with no quotes).

[Right("test string","6")]

Displays part of the literal value test string based on the value in the Length parameter.

[Right(Contact.Birthdate,"4")]

Displays all or part of the primary contact's Birthday based on the value in the Length parameter.

#### Length

Enter the number of characters (including white spaces) to display from the Value parameter.

[Right("test string","6")]

Displays 6 characters from the right of the Value parameter. In this case, string displays.

### Script Examples

The following scripts show various ways the function can be used:

[System.Right("12/24/2026 - Tenant meeting","14")]

Displays a value of Tenant meeting.

[System.Right(Contact.FederalTaxID,"4")]

Displays the last four digits of the Social Security Number or Tax ID of the primary contact of the selected tenant.

[System.Right("5203 Sunrise View Cir., Liberty Twp., OH 45044",System.IndexOf("5203 Sunrise View Cir., Liberty Twp., OH 45044","."))]

Displays Liberty Twp., OH 45044. IndexOf is used as the Length parameter of the Right function, and the period after Cir. is used to locate where to stop returning text.

---

## Round Function (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Round.htm

This function evaluates a number and rounds it to the specified decimal place. Non-numeric values return a value of 0.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.Round()] |

### Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[System.Round("Value","Decimal")]

#### Value

Specify the numeric value to process.

[System.Round("42.357",1)]

This displays the value 42.4.

#### Decimal

This is the number of decimal places in the displayed value. Enter a value between 0 and 28.

### Script Examples

The following scripts show various ways the function can be used:

[System.Round("7.4",0)]

Displays a value of 7.

[System.Round("33.355",2)]

Displays a value of 33.36.

---
