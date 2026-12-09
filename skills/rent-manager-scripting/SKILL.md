---
name: rent-manager-scripting
description: Write, explain, debug and review Rent Manager (RMX / Rent Manager 12 / Express) scripts, the bracketed [Class.Function()] merge-field language used in letter and email templates, Report Writer, automated notifications, Script Builder, user-defined fields, Apply Now verification emails, Metered Utilities Plus calculations, surveys and web-service/online-application notifications. Use whenever the user mentions Rent Manager scripting, Script Builder, insertable fields, RM letter templates, or pastes text like [Tenant.Balance], [System.If(...)], [While(...)], $_asof or Lease.Unit.
---

# Rent Manager Scripting

Rent Manager scripting is a read-only, bracket-delimited expression language that merges live
database values into letters, emails, texts, reports and other features. This skill bundles the
complete scripting section of the official Rent Manager Express help
(https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Scripting.htm), converted to Markdown
under `references/`.

## How to work

1. **Look things up and don't guess.** Function names, which classes support them, and parameter order
   vary widely. Before writing or correcting a script, confirm every class and function:
   - `grep -i "<keyword>" references/function-index.md` finds a function, its valid
     class paths (syntax), a one-line description and where its full page is
     (e.g. `→ functions-m-r.md § "Market Rent Function (Script)"`).
   - Then grep that file for the page heading, e.g. `grep -n "^## Market Rent" references/functions-m-r.md`,
     and read from that line on for parameters, defaults, `$_` format variables and examples.
   - Class pages are in `references/classes.md` and index-order rules are in `references/indexing.md`.
     Search everything with `grep -rn "<term>" references/`.
   - **If the `references/` files aren't available** (some uploads sync only SKILL.md), don't stop.
     The **Built-in function list** at the end of this file gives every function's valid class paths.
     For parameters and examples, fetch the official pages directly. They're the same content:
     - Function: `https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/<Name-With-Hyphens>.htm`
       (e.g. `Total-Charged.htm`, `Date-Add.htm`, `If.htm`)
     - Class: `https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/<Name>.htm` (e.g. `Tenant.htm`, `Unit-Type.htm`)
     - Indexing: `https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/<Class>.htm`
     - Catalogs: `.../Scripts/Functions.htm` (all functions with class syntax), `.../Scripts/Classes.htm`,
       `.../Scripts/System-Variables.htm`, `.../Scripts/Scripting.htm`, `.../Scripts/Functions-Tool-Specific.htm`
     - Tool-specific: `.../Scripts/Apply-Now.htm`, `Late-Fee-Posting.htm`, `Metered-Utilities-Plus.htm`,
       `Surveys.htm`, `Web-Service.htm`, `Amenity-Reservation-Request.htm`, `Architectural-Request.htm`
2. **Know the context (the assumed class).** Ask or infer where the script will run: a tenant letter, a
   property letter, Report Writer, an automated notification, a UDF and so on. The template type
   sets the default parent class. (See "Assumed classes" below.)
3. **Write the script**, then explain briefly what each part does and what it will display.
   Point out anything the user must fill in, such as charge type codes, UDF names, address and phone type names, or contact types.
   Those are database-specific.
4. **Tell the user to test it in Script Builder** against a real account. You can't run the script yourself.
5. If a function's page says documentation is pending (for example `Country`), say that the docs don't cover it yet.

## Reference map

| Path | Contents |
|---|---|
| `references/function-index.md` | One line per function (≈680): name, syntax by class, description, where its full page is. **Start here.** |
| `references/functions-a-c.md`, `-d-l`, `-m-r`, `-s-z` | ~270 detailed function pages (parameters, operators, examples), one `## <Name> Function (Script)` section each |
| `references/classes.md` | 36 class pages (Tenant, Lease, Unit, Property, Owner, Vendor, ServiceManager, …) |
| `references/indexing.md` | How each child class is indexed (order of index 0, 1, 2…) |
| `references/tool-specific.md` | Apply Now, Amenity Reservation Request, Architectural Request, Late Fee Posting, Metered Utilities Plus, Surveys, Web Service (online applications) |
| `references/guide-Scripting.md` | Language fundamentals: structure, classes, IDs, indexes, names, parameters, variables |
| `references/guide-Classes.md` | All classes with their valid parent→child paths |
| `references/guide-Functions.md` | Complete function catalog (large: grep it, don't read it whole) |
| `references/guide-Functions-Tool-Specific.md` | Catalog of tool-specific functions |
| `references/guide-System-Variables.md` | `$_` system variables (Report Writer and per-function format variables) |
| `references/guide-Orion-Script-Assistant.md` | The AI script assistant built into Script Builder |

## Language cheat sheet (summarized from the docs)

**Structure.** `[Class.Function]`: brackets start and end a script, and periods separate path segments.
Class and function names are **not** case-sensitive. **Variable names are case-sensitive.**

```
[Tenant.Balance]                      tenant ledger balance
[Tenant.Lease.Unit.SquareFootage]     tenant → first lease → its unit → square footage
```
Each class in a path must relate directly to the previous one. `[Tenant.Vendor.Balance]` is invalid.

**Assumed classes.** When a script starts with a function or a child class, Rent Manager prepends the
template's type: a tenant template assumes `Tenant`, a property template assumes `Property`, and so on.
*Exception:* prospect-type templates assume `Tenant`, not `Prospect`. `System` functions
(If, While, Echo, Format, DateAdd, Date, …) work anywhere, with or without the `System.` prefix.

**Class parameters.**
- *ID* (parent class only): `[Tenant(101).Balance]` targets account 101. If you omit it, the current account is used.
- *Index* (child class): zero-based, defaults to 0. `[Tenant.Lease(1).Balance]` is the second lease.
  Ordering rules differ by relationship, so see `references/indexing/`.
  The "most recent" idiom is `Renewal(Lease.LeaseRenewalCount() - 1)`.
- *Name* (some child classes): `[Tenant.Address("Forwarding").FullAddress]`,
  `[Property.PhoneNumber("Office").Number]`.

**Function parameters.** These are positional and comma-separated. Quote literal strings and dates. Skip a
middle optional parameter with `""` and simply omit trailing ones:
```
[Tenant.TotalCharged("RC","1/1/2026","12/31/2026")]
[Tenant.TotalCharged("","","12/31/2026")]      only ToDate
[Tenant.TotalCharged("12/31/2026")]            WRONG: treated as a charge type
```
Functions can be nested as parameters. **Do not quote** them, or they're read as literal text:
```
[TotalCharged("RC",FirstDayOfMonth(DateAdd("m",-1)),LastDayOfMonth(DateAdd("m",-1)))]
```

**Variables.** `$name` user variables must be initialized. Don't quote a variable when you use it.
System variables start with `$_` (`$_asof`, `$_createdate`, `$_proplist` in Report Writer, plus
per-function format variables like `$_Amount` and `$_ChargeType`). See `references/guide-System-Variables.md`.
A script outputs the value of its last statement. End with `""` to set a variable silently:
```
[$chargetype="RC" ; ""]
[TotalCharged($chargetype,"1/1/2026","12/31/2026")]
[Tenant.Balance($_asof)]
```

**Statements and operators.** Separate statements with `;`. Comparison operators are `< <= > >= == !=`, logic
operators are `&& ||`, arithmetic operators are `+ - * /`, and `++` and `--` increment and decrement. Inside nested If/While loops, write
`$i=$i++`. A condition that evaluates to 0 or "false" is false, and anything greater than 0 or "true" is true.

**Control flow.**
```
[If(Balance>0,"You have an outstanding balance.","You have no open charges.")]
[$i=0 ; ""]
[While($i<ContactCount,
  echo(Contact($i).Email) ;
  echo(LineFeed) ;
  $i=$i+1;
)]
```
Every While loop **must** move toward a false condition. An infinite loop crashes Rent Manager and forces the user to sign in again.
Inside a loop, use `Echo()` to emit output and `LineFeed` for new lines.

**Handy System functions.** These include `Format(value,"Currency"|"Short Date"|"Long Date"|"Percent"|"mm/dd/yyyy"|">"|"<")`,
`DateAdd("d"|"w"|"ww"|"m"|"q"|"y"|"h"|"n"|"s",count,date)`, `DateDifference`, `Date`, `FirstDayOfMonth`,
`LastDayOfTheMonth`, `Round(value,decimals)`, `Abs`, `Compare`, `IndexOf`, `Left/Mid/Right/Trim`,
`Upper/LowerCase`, `NumberAsText`, `Ask("Question",ref)` (prompts the user at merge time), and
`SetScriptInvalid("True")` (suppresses the letter or notification, for example inside an If).
Check exact names in `function-index.md`. Some docs names differ from the callable name, for example
"Last Day of The Month" is `LastDayOfMonth`.

**List functions with Format strings.** Many `…List`/`History`/`Charges` functions take a Format
parameter that uses `$_` variables and the escapes `\n` and `\t`, e.g.
`"\n$_ChargeType\t$_Amount\t$_FromDate\t$_ToDate\t$_Comment"`. The variables available
are listed on each function's page and in `references/guide-System-Variables.md`.

## Answer style

- Return scripts in fenced code blocks, exactly as they'd be pasted into Script Builder.
- State the assumed template type or parent class and any placeholders to replace, such as charge types or UDF names.
- When a function supports several classes, make sure the class path you use is one listed for it.
- Cite the reference page you relied on (e.g. `references/functions-s-z.md`, section "Total Charged"). Each page section
  starts with a `Source:` URL you can give the user.

<!-- BEGIN FUNCTION LIST (generated by tools/embed.py) -->
## Built-in function list

All 674 documented functions with their valid class paths (up to 5 shown). `Class()` means a parent class chosen by context. † means there is a detailed page with parameters and examples: in `references/functions-*.md`, or online at `https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/<Name-With-Hyphens>.htm`. For functions without †, the full per-class notes are in `references/guide-Functions.md` or online at `https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions.htm`.

- †Abs: [System.Abs()]
- Account Name: [Tenant().AccountName]
- Account Number: [Tenant().AccountNumber] [Vendor().AccountNumber]
- Action: [Violation().Stage().Action]
- Active: [Class().Contact().Active]
- Active End Date: [Tenant().ActiveEndDate]
- Active Start Date: [Tenant().ActiveStartDate]
- Additional Insured: [Tenant().Lease().Insurance().AdditionalInsured]
- †Additional Recurring: [Prospect.RentQuotes().AdditionalRecurring()]
- Address Count: [Class().Contact().AddressCount] [Owner().AddressCount] [OwnerProspect().AddressCount] [Property().AddressCount] [Prospect.AddressCount] …
- Adjusted Principal: [Tenant().Loan(Tenant.TenantLoanCount()-1).AdjustedPrincipal]
- Adjusted Start Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).AdjustedStartDate]
- †Adjustment Amount: [Tenant().Lease().CAMExpenseAdjustment().AdjustmentAmount()]
- †Adjustment Date: [Tenant().Lease().CAMExpenseAdjustment().AdjustmentDate()]
- †Adjustment List: [Tenant().Lease().CAMExpenseAdjustment().AdjustmentList()]
- Adults: [Class().Reservation(ReservationCount - 1).Adults]
- Age: [Class().Contact().Age] [Tenant().ContactByType().Age] [Tenant().Pet().Age]
- Agent Email: [Class().Marketing.AgentEmail]
- Agent First Name: [Class().Marketing.AgentFirstName]
- Agent Last Name: [Class().Marketing.AgentLastName]
- Agent Phone: [Class().Marketing.AgentPhone]
- †Aggregate Budget Value: [Job().AggregateBudgetValue()] [Property().AggregateBudgetValue()]
- †Aggregate Chart Value: [Asset().AggregateChartValue()] [Job().AggregateChartValue()] [Property().AggregateChartValue()] [Unit().AggregateChartValue()]
- †Allowed To Enter: [ServiceManager().AllowedToEnter()]
- †Amenity: [Prospect().Amenity()] [Unit().Amenity()] [Property().Amenity()] [Amenity("","Comment")] [Amenity("","Name")] …
- Amenity Reservation Request: 
- Amount: [Violation().Stage().Amount]
- †Amount Charged: [Class().FinancialProperty.AmountCharged()] [Property().AmountCharged()]
- †Amount Paid: [Class().FinancialProperty.AmountPaid()] [Property().AmountPaid()]
- Annual Income: [Class().Contact().AnnualIncome] [Tenant().ContactByType().AnnualIncome] [Class().Contact().Screening.AnnualIncome]
- Applicant Type: [Class().Contact().Screening.ApplicantType] [Class().Contact().IncomeVerification.ApplicantType]
- Application Date: [OwnerProspect().ApplicationDate] [Prospect.ApplicationDate]
- Apply Now: 
- Architectural Request: 
- Arrival Date: [Class().Reservation(ReservationCount - 1).ArrivalDate]
- †Ask: [System.Ask()]
- Asset Count: [Class().FinancialProperty.AssetCount] [Property().AssetCount] [Unit().AssetCount]
- Asset ID: [Asset().AssetID]
- †Asset Image: [Class().Asset().AssetImage()]
- Asset List: [Class().FinancialProperty.AssetList] [Property().AssetList] [Unit().AssetList]
- †Assigned Closed Date: [ServiceManager().AssignedClosedDate()]
- †Assigned Open Date: [ServiceManager().AssignedOpenDate()]
- †Assignee: [ServiceManager().Assignee()]
- Auto Fill Checks: [Vendor().AutoFillChecks]
- †Availability: [Unit().Availability()]
- †Available: [Unit().Available()]
- †Available Unit Count: [Class().FinancialProperty.AvailableUnitCount()] [Property().AvailableUnitCount()]
- †Available Unit List: [Class().FinancialProperty.AvailableUnitList()] [Property().AvailableUnitList()]
- †Balance: [Owner().Balance()] [Class().PrimaryOwner.Balance()] [Tenant().Lease().Balance()] [Tenant().Balance()] [Vendor().Balance()] …
- Balance 1099: [Vendor().Balance1099]
- Balance Due Date: [Class().Reservation(ReservationCount - 1).BalanceDueDate]
- †Bank Balance: [Owner().BankBalance()] [Class().PrimaryOwner.BankBalance()]
- Billing Name 1: [Class().FinancialProperty.BillingName1] [Property().BillingName1]
- Billing Name 2: [Class().FinancialProperty.BillingName2] [Property().BillingName2]
- Birth Date: [Class().Contact().BirthDate] [Tenant().ContactByType().BirthDate] [Class().Contact().Screening.BirthDate] [Class().Contact().IncomeVerification.BirthDate]
- †Board Member List: [Class().FinancialProperty.BoardMemberList()] [Property().BoardMemberList()]
- †Board Member Status: [Class().Contact().BoardMemberStatus()]
- †Board Role: [Class().Contact().BoardRole()]
- †Board Term End: [Class().Contact().BoardTermEnd()]
- †Board Term Start: [Class().Contact().BoardTermStart()]
- Booking Date: [Class().Reservation(ReservationCount - 1).BookingDate]
- Breed: [Tenant().Pet().Breed]
- †Budget Comment: [Job().BudgetComment] [Property().BudgetComment()]
- †Budget Value: [Job().BudgetValue()] [Property().BudgetValue()]
- †Calc 1099 Checks: [Vendor().Calc1099Checks()]
- †Calculated Square Footage: [Class().FinancialProperty.CalculatedSquareFootage()] [Property().CalculatedSquareFootage()]
- Car: [Class().Contact().Car] [Tenant().ContactByType().Car]
- Case Number: [Tenant().Eviction().CaseNumber]
- CashPay Account Number: [Prospect.CashPayAccountNumber] [Tenant().CashPayAccountNumber]
- †Category: [Vendor().Category] [ServiceManager().Category()]
- Category Description: [Violation().CategoryDescription]
- Category Is Active: [Violation().CategoryIsActive]
- Category Name: [Violation().CategoryName]
- CCR Reference: [Violation().CCRReference]
- †Charge List: [Class().Reservation(ReservationCount - 1).ChargeList()]
- Charge Type: [Violation().Stage().ChargeType]
- †Charges List: [Owner().ChargesList()] [Class().PrimaryOwner.ChargesList()] [Tenant().Lease().ChargesList()] [Tenant().ChargesList()]
- †Chart Value: [Asset().ChartValue()] [Job().ChartValue()] [Property().ChartValue()] [Unit().ChartValue()]
- Check Payee Name: [Vendor().CheckPayeeName]
- Checked In: [Class().Reservation(ReservationCount - 1).CheckedIn]
- Checked In Date: [Class().Reservation(ReservationCount - 1).CheckedInDate]
- †Checklist: [ServiceManager().Checklist()]
- †Checklist Count: [ServiceManager().ChecklistCount()]
- Children: [Class().Reservation(ReservationCount - 1).Children]
- City: [Class().Address().City] [Class().Contact().Screening.City] [Class().Contact().IncomeVerification.City]
- City State Postal Code: [Class().Address().CityStatePostalCode] [Class().Contact().Screening.CityStatePostalCode] [Class().Contact().IncomeVerification.CityStatePostalCode]
- †Close Date: [Tenant().Eviction().CloseDate] [ServiceManager().CloseDate()] [Violation().CloseDate]
- †Closed By: [ServiceManager().ClosedBy()]
- Closing Square Bracket: [System.ClosingSquareBracket]
- Code: [Violation().Code]
- Code Group Name: [Violation().CodeGroupName]
- Color: [Tenant().Pet().Color]
- †Column Value: [System.ColumnValue()]
- †Commercial User Defined Field: [Tenant.Lease.CommercialUserDefinedField()] [Tenant.Lease.Renewal(Tenant.Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField()]
- †Committee Member List: [Class().FinancialProperty.CommitteeMemberList()] [Property().CommitteeMemberList()]
- †Committee Name: [Class().Contact().CommitteeName()]
- Company City: [Class().Marketing.CompanyCity]
- Company Code: [System.CompanyCode]
- Company Info: [Class().Marketing.CompanyInfo]
- Company Name: [Tenant().CompanyName]
- Company State: [Class().Marketing.CompanyState]
- Company Street Address: [Class().Marketing.CompanyStreetAddress]
- Company Website: [Class().Marketing.CompanyWebsite]
- Company ZIP: [Class().Marketing.CompanyZIP]
- †Compare: [System.Compare()]
- Comply Days Actual: [Violation().Stage().ComplyDaysActual]
- Comply Days Original: [Violation().Stage().ComplyDaysOriginal] [Violation().Stage().ComplyDaysActual]
- Confirmation Number: [Class().Reservation(ReservationCount - 1).ConfirmationNumber]
- †Contact Count: [Tenant().ContactCount()] [Vendor().ContactCount()]
- Contact Email: [Class().Marketing.ContactEmail]
- Contact ID: [Class().Contact().ContactID] [Tenant().ContactByType().ContactID]
- †Contact List: [Tenant().ContactList()] [Vendor().ContactList()]
- Contact Phone: [Class().Marketing.ContactPhone]
- Contract From: [Class().Ownership().ContractFrom]
- Contract To: [Class().Ownership().ContractTo]
- Contribution Account Name: [Owner().ContributionAccountName] [Class().PrimaryOwner.ContributionAccountName]
- Contribution Account Number: [Owner().ContributionAccountNumber] [Class().PrimaryOwner.ContributionAccountNumber]
- †Count: [Class().ServiceManager().Count()] [Tenant().Lease().CAMExpenseAdjustment().Count()]
- †Country: 
- Court Date: [Tenant().Eviction().CourtDate]
- †CRE Account: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccount()]
- †CRE Account Administrative Fee: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee()]
- †CRE Account Pro Rata Share: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare()]
- †CRE Charge Type: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeType()]
- †CRE Charge Type Base Amount: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount()]
- †CRE Charge Type Base Term: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm()]
- †CRE Charge Type Base Year: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear()]
- †CRE Charge Type Cap Amount: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount()]
- †CRE Charge Type Cap Increase: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease()]
- †CRE Charge Type Cap Term: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm()]
- CRE Charge Type Count: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCount]
- †CRE Charge Type List: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList()]
- CRE Default Administrative Fee: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREDefaultAdministrativeFee]
- CRE Default Pro Rata Share: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREDefaultProRataShare]
- †CRE Escalation Amount: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount()]
- †CRE Escalation Amount PSF: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF()]
- CRE Escalation Charge Types: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationChargeTypes]
- †CRE Escalation Date: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate()]
- †CRE Escalation List: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList()]
- †CRE Escalation List Count: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationListCount()]
- †CRE Next Escalation Amount: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount()]
- †CRE Next Escalation Amount PSF: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF()]
- †CRE Next Escalation Date: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate()]
- †CRE Previous Escalation Amount: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount()]
- †CRE Previous Escalation Amount PSF: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF()]
- †CRE Previous Escalation Date: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate()]
- CRE Setup Count: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupCount]
- †CRE Setup List: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList()]
- †Create Date: [ServiceManager().CreateDate()] [Tenant().CreateDate] [Vendor().CreateDate] [Violation().CreateDate]
- †Current Balance: [Tenant().Loan(Tenant.TenantLoanCount()-1).CurrentBalance()]
- Current Location: [System.CurrentLocation]
- †Current Location Property: [Asset().CurrentLocationProperty()] [Class().Home().CurrentLocationProperty()]
- †Current Location Unit: [Asset().CurrentLocationUnit()] [Class().Home().CurrentLocationUnit()]
- Current Month: [System.CurrentMonth]
- †Current Occupancy Count: [Tenant().CurrentOccupancyCount()]
- †Current Occupancy List: [Tenant().CurrentOccupancyList()]
- Current Quarter: [System.CurrentQuarter]
- Current Stage: [Tenant().Eviction().CurrentStage]
- Current Stage Index: [Violation().CurrentStageIndex]
- †Current Status: [Asset().CurrentStatus()] [Class().Home().CurrentStatus()]
- Current Tenant Count: [Class().FinancialProperty.CurrentTenantCount] [Property().CurrentTenantCount] [Unit().CurrentTenantCount]
- Current Year: [System.CurrentYear]
- †Date: [System.Date()] [Violation().Stage().Date]
- †Date Add: [System.DateAdd()]
- †Date Compare: [System.DateCompare()]
- †Date Difference: [System.DateDifference()]
- Date Quoted: [Prospect.RentQuotes().DateQuoted]
- Date Sent to Attorney: [Tenant().Eviction().DateSentToAttorney]
- †Day: [System.Day()]
- †Day of Week: [System.DayOfWeek()]
- Days In Year Divisor: [Tenant().Loan(Tenant.TenantLoanCount()-1).DaysInYearDivisor]
- †Days Vacant: [Unit().DaysVacant()]
- Default Account: [Vendor().DefaultAccount]
- Default Bank Name: [Class().FinancialProperty.DefaultBankName] [Property().DefaultBankName]
- Default Bank Number: [Class().FinancialProperty.DefaultBankNumber] [Property().DefaultBankNumber]
- Default Phone Number: [Tenant().DefaultPhoneNumber] [Vendor().DefaultPhoneNumber]
- Default Service Issue User: [Class().FinancialProperty.DefaultServiceIssueUser] [Property().DefaultServiceIssueUser]
- Departure Date: [Class().Reservation(ReservationCount - 1).DepartureDate]
- Deposit Fees: [Class().Marketing.DepositFees]
- †Description: [Job().Description] [Tenant().Pet().Description] [ServiceManager().Description()] [Unit().UnitType.Description] [Violation().Description]
- †Details: [Class().Contact().Screening.Details()]
- Dimensions: [Asset().Dimensions] [Class().Home().Dimensions]
- Display Name: [Owner().DisplayName] [OwnerProspect().DisplayName] [Class().PrimaryOwner.DisplayName]
- Do Not Accept Checks: [Tenant().DoNotAcceptChecks]
- Do Not Accept Partial Payments: [Tenant().DoNotAcceptPartialPayments]
- Do Not Accept Payments: [Tenant().DoNotAcceptPayments]
- Do Not Allow TWA Payments: [Tenant().DoNotAllowTWAPayments]
- Do Not Charge Late Fees: [Tenant().DoNotChargeLateFees]
- Do Not Print Statements: [Tenant().DoNotPrintStatements]
- Do Not Require Insurance: [Tenant().Lease().DoNotRequireInsurance()]
- Do Not Send AR Automation Notifications: [Tenant().DoNotSendARAutomationNotifications]
- Draw Account Name: [Owner().DrawAccountName] [Class().PrimaryOwner.DrawAccountName]
- Draw Account Number: [Owner().DrawAccountNumber] [Class().PrimaryOwner.DrawAccountNumber]
- Due At Booking: [Class().Reservation(ReservationCount - 1).DueAtBooking]
- †Due Date: [ServiceManager().DueDate()] [Violation().Stage().DueDate]
- †Echo: [System.Echo()]
- Email: [Class().Contact().Email] [Tenant().ContactByType().Email] [Class().FinancialProperty.Email] [OwnerProspect().Email] [Property.Email] …
- Employer: [Class().Contact().Employer] [Tenant().ContactByType().Employer]
- †Encrypted Text User Defined Field: [Asset().UserDefinedField()] [Class().Contact().UserDefinedField()] [CurrentUser.UserDefinedField()] [Class().Home().UserDefinedField()] [Job().UserDefinedField()] …
- End Date: [Job().EndDate] [Tenant()Lease().Insurance().EndDate] [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).EndDate] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).EndDate]
- ePay Bank Account Name: [Property().EpayBankAccountName]
- ePay Fee Charge Type: [Property().EpayFeeChargeType]
- ePay Merchant ID: [Property().EpayMerchantID]
- ePay Warning Limit: [Property().EpayWarningLimit]
- †Equal: [System.Equal()]
- Evicted: [Tenant().Eviction().Evicted]
- †Eviction Count: [Tenant().EvictionCount()]
- Eviction Filed Date: [Tenant().Eviction().EvictionFiledDate]
- †Eviction List: [Tenant().EvictionList()]
- Eviction Reason: [Tenant().Eviction().EvictionReason]
- Exclude Holidays: [Property().ExcludeHolidays]
- Exclude Weekends: [Property().ExcludeWeekends]
- Expected End Date: [Job().ExpectedEndDate]
- Expected Move Out Date: [Tenant().Lease().ExpectedMoveOutDate]
- Expiration Date: [Prospect.RentQuotes().ExpirationDate]
- Expired: [Prospect.RentQuotes().Expired]
- Extension: [Class().PhoneNumber().Extension]
- Failed Calls: [Prospect.FailedCalls]
- Federal Tax ID: [Class().Contact().FederalTaxID] [Tenant().ContactByType().FederalTaxID]
- Feed Type: [Class().Marketing.FeedType]
- †Fill Budget: [Job().FillBudget()] [Property().FillBudget()]
- †Fill Chart: [Job().FillChart()] [Property().FillChart()] [Unit().FillChart()]
- †Final Date: [Tenant().Lease().CAMExpenseAdjustment().FinalDate()]
- Financial Property ID: [Asset().FinancialPropertyID] [Class().Home().FinancialPropertyID]
- Financial Property Name: [Asset().FinancialPropertyName] [Class().Home().FinancialPropertyName]
- Financial Property Short Name: [Asset().FinancialPropertyShortName] [Class().Home().FinancialPropertyShortName]
- Financial Unit ID: [Asset().FinancialUnitID] [Class().Home().FinancialUnitID]
- First Contact: [Prospect.FirstContact]
- †First Day of Month: [System.FirstDayOfMonth()]
- †First Day of Year: [System.FirstDayOfYear()]
- First Name: [Class().Contact().FirstName] [Tenant().ContactByType().FirstName] [Class().Contact().Screening.FirstName] [Tenant().FirstName] [Class().Contact().IncomeVerification.FirstName]
- Fiscal Year End: [Class().FinancialProperty.FiscalYearEnd] [Property().FiscalYearEnd]
- Fiscal Year Start: [Class().FinancialProperty.FiscalYearStart] [Property().FiscalYearStart]
- Fixed Amount: [Property().FixedAmount] [Tenant().FixedAmount]
- Fixed Rent Only: [Property().FixedRentOnly]
- Flat Fee: [Class().FinancialProperty.FlatFee] [Property().FlatFee]
- Floor Count: [Prospect.FloorCount]
- Floor List: [Prospect.FloorList]
- †Format: [System.Format()]
- Formatted Workflow Solution Text: [Class().Contact().Screening.FormattedWorkflowSolutionText]
- Full Address: [Class().Address().FullAddress]
- †Full Name: [Class().Contact().FullName()] [Class().ContactByType().FullName()] [Class().Contact().Screening.FullName] [Tenant().FullName] [Class().Contact().IncomeVerification.FullName]
- Full Number: [Class().PhoneNumber().FullNumber]
- †GL Account: [Tenant().Lease().CAMExpenseAdjustment().GLAccount()]
- Grace Period Days: [Property().GracePeriodDays]
- Grace Period Exclude Holidays: [Property().GracePeriodExcludeHolidays]
- Grace Period Exclude Weekends: [Property().GracePeriodExcludeWeekends]
- Grace Period Non Retroactive: [Property().GracePeriodNonRetroactive]
- Greeting Name: [Class().Contact().GreetingName] [Tenant().ContactByType().GreetingName]
- Has Insurance: [Tenant().Lease().Insurance().HasInsurance]
- Has Late Fees: [Property().HasLateFees]
- Has Loan: [Tenant().HasLoan]
- †Has Pets: [ServiceManager().HasPets()]
- †History Count: [Asset().HistoryCount()] [Tenant().Eviction().HistoryCount()] [Class().Home().HistoryCount()] [Job().HistoryCount()] [Owner().HistoryCount()] …
- Home ID: [Class().Home().HomeID]
- †Home Image: [Class().Home().HomeImage()]
- †Homeowner Status: [Class().Home().HomeownerStatus()]
- †Homeowner Status Count: [Class().Home().HomeownerStatusCount()]
- †Homeowner Status List: [Class().Home().HomeownerStatusList()]
- †If: [System.If()]
- †Image: [Class().FinancialProperty.Image(Property.LogoPath)] [Class().Contact().Image(Contact.ImagePath)] [Property.Image(Property.LogoPath)] [System.Image()] [Tenant().Pet().Image()] …
- †Image Count: [Asset().ImageCount()] [Class().FinancialProperty.ImageCount()] [Class().Home().ImageCount()] [Class().Marketing.ImageCount()] [Property().ImageCount()] …
- Image Path: [Class().Contact().ImagePath] [Tenant().ContactByType().ImagePath]
- †Image URL: [Asset().ImageURL()] [Class().FinancialProperty.ImageURL()] [Class().Home().ImageURL()] [Class().Marketing.ImageURL()] [Property().ImageURL()] …
- †Image User Defined Field: [Asset().ImageUserDefinedField()] [Class().Contact().ImageUserDefinedField()] [CurrentUser.ImageUserDefinedField()] [Eviction.ImageUserDefinedField()] [Class().Home().ImageUserDefinedField()] …
- †Images: [Class().Marketing.Images()]
- Incl. Utilities: [Class().Marketing.Incl.Utilities]
- †Index Of: [System.IndexOf()]
- †Individual Hours: [ServiceManager().IndividualHours()]
- †Individual Hours Count: [ServiceManager().IndividualHoursCount()]
- Insurance Expiration Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).InsuranceExpirationDate] [Vendor().InsuranceExpirationDate]
- Insurance Policy Count: [Tenant().Lease().Insurance().InsurancePolicyCount]
- Insurer: [Tenant().Lease().Insurance().Insurer]
- Interest Level: [OwnerProspect().InterestLevel] [Prospect.InterestLevel]
- Interest Method: [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestMethod]
- †Interest Paid: [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestPaid()]
- †Interest Rate: [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestRate()]
- Interested Units: [Prospect.InterestedUnits]
- †Internal Note: [Tenant().Lease().CAMExpenseAdjustment().InternalNote()]
- Internal Notes: [Violation().InternalNotes]
- Is 1099: [Vendor().Is1099]
- Is Active: [Class().FinancialProperty.IsActive] [Job().IsActive] [Property().IsActive] [Vendor().IsActive]
- Is Allowed To Be Rented: [Asset().IsAllowedToBeRented] [Class().Home().IsAllowedToBeRented]
- †Is Board Member: [Class().Contact().IsBoardMember()]
- †Is Closed: [ServiceManager().IsClosed()] [Violation().IsClosed]
- Is Commercial: [Class().FinancialProperty.IsCommercial] [Property().IsCommercial]
- Is Committee Member: [Class().Contact().IsCommitteeMember]
- Is Company: [Tenant().IsCompany]
- Is Confirmed: [ServiceManager().IsConfirmed]
- Is Current: [Tenant().Lease().IsCurrent]
- Is Default: [Class().Address().IsDefault] [Class().PhoneNumber().IsDefault]
- Is Defaulted: [Tenant().Loan(Tenant.TenantLoanCount()-1).IsDefaulted]
- Is Epay Enabled: [Property().IsEpayEnabled]
- Is Future: [Tenant().Lease().IsFuture]
- Is Home: [Asset().IsHome] [Class().Home().IsHome]
- Is Open: [Tenant().Loan(Tenant.TenantLoanCount()-1).IsOpen]
- Is Other Rentable Item: [Unit().UnitType.IsOtherRentableItem]
- Is Past: [Tenant().Lease().IsPast]
- Is Preexisting: [Tenant().Loan(Tenant.TenantLoanCount()-1).IsPreexisting]
- Is Primary: [Class().Contact().IsPrimary] [Tenant().ContactByType().IsPrimary]
- Is Private: [Vendor().IsPrivate]
- Is Property Level Online Listings: [Class().FinancialProperty.IsPropertyLevelOnlineListings] [Property().IsPropertyLevelOnlineListings]
- Is Prospect: [Tenant().IsProspect]
- †Is Read: [ServiceManager().IsRead()]
- Is Text Ready: [Class().Contact().PhoneNumber().IsTextReady]
- Is Weekly: [Tenant().IsWeekly]
- †Issue History: [ServiceManager().IssueHistory()]
- Job Type: [Job().JobType]
- Judgment Amount: [Tenant().Eviction().JudgmentAmount]
- †Last Charge Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).LastChargeDate()]
- Last Contact: [Prospect.LastContact]
- †Last Day Of The Month: [System.LastDayOfMonth()]
- †Last Day Of The Year: [System.LastDayOfYear()]
- †Last Hard Close Date: [Property().LastHardCloseDate()]
- †Last Hard Close Effective Date: [Property().LastHardCloseEffectiveDate()]
- Last History Item: [Prospect.LastHistoryItem]
- Last Maintenance Date: [Asset().LastMaintenanceDate] [Class().Home().LastMaintenanceDate]
- Last Management Fee Post: [Class().FinancialProperty.LastManagementFeePost] [Property().LastManagementFeePost]
- Last Month: [System.LastMonth]
- †Last Move Out: [Unit().LastMoveOut()]
- Last Name: [Class().Contact().LastName] [Tenant().ContactByType().LastName] [Class().Contact().Screening.LastName] [Tenant().LastName] [Class().Contact().IncomeVerification.LastName]
- Last Pay Date: [Owner().LastPayDate] [Class().PrimaryOwner.LastPayDate]
- Last Payment Amount: [Tenant().Lease().LastPaymentAmount] [Tenant().LastPaymentAmount]
- Last Payment Date: [Tenant().Lease().LastPaymentDate] [Tenant().LastPaymentDate]
- Last Posted: [Class().FinancialProperty.LastPosted] [Property().LastPosted]
- Last Preexisting Payment Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).LastPreexistingPaymentDate]
- Last Quarter: [System.LastQuarter]
- Last Stage Change Date: [Tenant().Eviction().LastStageChangeDate]
- Last Year: [System.LastYear]
- †Late Fee Amount: [Tenant().LateFeeAmount()]
- Late Fee Posting: 
- Latitude Coordinate: [Class().Marketing.LatitudeCoordinate]
- Laundry: [Class().Marketing.Laundry]
- Lead Source: [OwnerProspect().LeadSource] [Prospect.LeadSource] [Class().Reservation(ReservationCount - 1).LeadSource]
- Lease Agent: [Prospect.LeaseAgent]
- Lease Agent Email: [Prospect.LeaseAgentEmail]
- Lease Agent Fax Number: [Prospect.LeaseAgentFaxNumber]
- Lease Agent Phone Number: [Prospect.LeaseAgentPhoneNumber]
- Lease Count: [Tenant().LeaseCount]
- Lease End Date: [Tenant().Lease().LeaseEndDate] [Prospect.LeaseEndDate]
- Lease ID: [Tenant().Lease().LeaseID]
- Lease List: [Tenant().LeaseList]
- Lease Renewal Count: [Tenant().Lease().LeaseRenewalCount]
- Lease Renewal Offer Count: [Tenant().Lease().LeaseRenewalOfferCount]
- Lease Sign Date: [Tenant().Lease().LeaseSignDate]
- Lease Signed Date: [Prospect.LeaseSignedDate]
- Lease Start Date: [Tenant().Lease().LeaseStartDate] [Prospect.LeaseStartDate]
- Lease Term: [Tenant().Lease().LeaseTerm] [Prospect.LeaseTerm] [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).LeaseTerm] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).LeaseTerm] [Prospect.RentQuotes().LeaseTerm]
- Lease Terms: [Class().Marketing.LeaseTerms]
- †Left: [System.Left()]
- †Left Trim: [System.LeftTrim()]
- †Length: [System.Length()]
- Letter Template: [Violation().Stage().LetterTemplate]
- License: [Class().Contact().License] [Tenant().ContactByType().License]
- Lienholder: [Asset().Lienholder]
- †Line Feed: [System.LineFeed]
- Link: [Job().Link]
- Link Type: [Job().LinkType]
- †Links: [ServiceManager().Links()]
- †List: [Class().ServiceManager().List()]
- Listing URL: [Class().Marketing.ListingURL]
- Loan Count: [Tenant().LoanCount]
- Loan ID: [Tenant().Loan(Tenant.TenantLoanCount()-1).LoanID]
- Loan List: [Tenant().LoanList]
- Loan Number: [Asset().LoanNumber]
- †Location History: [Asset().LocationHistory()] [Class().Home().LocationHistory()]
- †Location History Count: [Asset().LocationHistoryCount()] [Class().Home().LocationHistoryCount()]
- Lockbox ID: [Tenant().LockboxID]
- Lockout Date: [Tenant().Eviction().LockoutDate]
- Logo Image URL: [Class().FinancialProperty.LogoImageURL] [Property().LogoImageURL]
- Logo Path: [Class().FinancialProperty.LogoPath] [Property().LogoPath]
- Long Term Rental: [Class().Reservation(ReservationCount - 1).LongTermRental]
- Longitude Coordinate: [Class().Marketing.LongitudeCoordinate]
- †Lost Reason: [Prospect.LostReason()]
- †Lower Case: [System.LowerCase()]
- Maintenance Period: [Asset().MaintenancePeriod] [Class().Home().MaintenancePeriod]
- Manager Name: [Class().FinancialProperty.ManagerName] [Property().ManagerName]
- Manufacture Date: [Asset().ManufactureDate] [Class().Home().ManufactureDate]
- Manufacturer: [Asset().Manufacturer] [Class().Home().Manufacturer]
- Manufacturer City: [Asset().ManufacturerCity] [Class().Home().ManufacturerCity]
- Manufacturer Comment: [Asset().ManufacturerComment] [Class().Home().ManufacturerComment]
- Manufacturer Email: [Asset().ManufacturerEmail] [Class().Home().ManufacturerEmail]
- Manufacturer Full Address: [Asset().ManufacturerFullAddress] [Class().Home().ManufacturerFullAddress]
- Manufacturer Phone: [Asset().ManufacturerPhone] [Class().Home().ManufacturerPhone]
- Manufacturer State: [Asset().ManufacturerState] [Class().Home().ManufacturerState]
- Manufacturer Street: [Asset().ManufacturerStreet] [Class().Home().ManufacturerStreet]
- Manufacturer Website: [Asset().ManufacturerWebsite] [Class().Home().ManufacturerWebsite]
- Manufacturer Zip: [Asset().ManufacturerZip] [Class().Home().ManufacturerZip]
- †Market Rent: [Asset().MarketRent] [Class().FinancialProperty.MarketRent()] [Class().Home().MarketRent] [Property().MarketRent()] [Unit().MarketRent()]
- Marketing Description: [Class().Marketing.MarketingDescription]
- Marketing Name: [Class().Marketing.MarketingName()]
- Maturity Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).MaturityDate]
- †Maximum: [System.Maximum()]
- Maximum Fee: [Class().FinancialProperty.MaximumFee] [Property().MaximumFee]
- Metered Utilities Plus: 
- †Mid: [System.Mid()]
- Middle Name: [Class().Contact().MiddleName] [Tenant().ContactByType().MiddleName] [Class().Contact().Screening.MiddleName]
- †Minimum: [System.Minimum()]
- Minimum Balance: [Property().MinimumBalance]
- Minimum Fee: [Class().FinancialProperty.MinimumFee] [Property().MinimumFee]
- Model Number: [Asset().ModelNumber] [Class().Home().ModelNumber]
- †Month: [System.Month()]
- Monthly Rent: [Class().Contact().Screening.MonthlyRent]
- †Move In Count: [Unit().MoveInCount()]
- Move In Date: [Tenant().Lease().MoveInDate] [Prospect.MoveInDate] [Prospect.RentQuotes().MoveInDate]
- †Move Out Count: [Unit().MoveOutCount()]
- Move Out Date: [Tenant().Lease().MoveOutDate] [Prospect.MoveOutDate]
- Named Insured: [Tenant().Lease().Insurance().NamedInsured]
- †Next Hard Close Date: [Property().NextHardCloseDate()]
- †Next Hard Close Effective Date: [Property().NextHardCloseEffectiveDate()]
- Next Maintenance Date: [Asset().NextMaintenanceDate] [Class().Home().NextMaintenanceDate]
- Next Month: [System.NextMonth]
- Next Quarter: [System.NextQuarter]
- †Next Recurring Charge Change Date: [Tenant().Lease().NextRecurringChargeChangeDate()] [Tenant().NextRecurringChargeChangeDate()]
- Next Year: [System.NextYear]
- Nights: [Class().Reservation(ReservationCount - 1).Nights]
- †Note: [Asset().History().Note()] [Eviction().History().Note()] [Class().Home().History().Note()] [Job().History().Note()] [Owner().History().Note()] …
- Notice Date: [Tenant().Lease().NoticeDate] [Tenant().Eviction().NoticeDate]
- †Number: [Class().PhoneNumber().Number] [ServiceManager().Number()]
- †Number As Text: [System.NumberAsText()]
- †Number Suffix: [System.NumberSuffix()]
- †Occupancy Count: [Class().FinancialProperty.OccupancyCount()] [Property().OccupancyCount()]
- †Occupied Unit Count: [Class().FinancialProperty.OccupiedUnitCount()] [Property().OccupiedUnitCount()]
- †Occupied Unit List: [Class().FinancialProperty.OccupiedUnitList()] [Property().OccupiedUnitList()]
- Oldest Active Charge Age: [Tenant().Lease().OldestActiveChargeAge] [Tenant().OldestActiveChargeAge]
- One Month Only: [Class().FinancialProperty.OneMonthOnly] [Property().OneMonthOnly]
- †One-Time Charge Amount: [Prospect.RentQuotes().OneTimeChargeAmount()]
- One-Time Charge Count: [Prospect.RentQuotes().OneTimeChargeCount]
- †One-Time Charges List: [Prospect.RentQuotes().OneTimeChargesList()]
- †Open Charges: [Class().FinancialProperty.OpenCharges()] [Property().OpenCharges()]
- †Open Charges Amount: [Owner().OpenChargesAmount()] [Class().PrimaryOwner.OpenChargesAmount()] [Tenant().Lease().OpenChargesAmount()] [Tenant().OpenChargesAmount()]
- †Open Charges List: [Owner().OpenChargesList()] [Class().PrimaryOwner.OpenChargesList()] [Tenant().Lease().OpenChargesList()] [Tenant().OpenChargesList()] [Prospect().OpenChargesList()]
- †Open Credits: [Class().FinancialProperty.OpenCredits()] [Property().OpenCredits()]
- Opening Square Bracket: [System.OpeningSquareBracket]
- †ORI Property: [Prospect.RentQuotes().ORIProperty()]
- †ORI Unit: [Prospect.RentQuotes().ORIUnit()]
- Origination Date: [Tenant().Loan(Tenant.TenantLoanCount()-1).OriginationDate]
- Other Charges Charge Amount: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeAmount]
- Other Charges Charge Type: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeType]
- Other Charges Charge Type Description: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeTypeDescription]
- Other Charges Comment: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesComment]
- Other Charges Count: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesCount]
- †Other Charges List: [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesList()]
- Outcome: [Tenant().Eviction().Outcome]
- Owner Contract ID: [Class().Ownership().OwnerContractID]
- Owner Count: [Property().OwnerCount]
- Owner ID: [Owner().OwnerID] [Class().PrimaryOwner.OwnerID]
- †Owner Last Payment Amount: [Owner().OwnerLastPaymentAmount()] [Class().PrimaryOwner.OwnerLastPaymentAmount()]
- Owner List: [Property().OwnerList]
- Owner Name: [Asset().OwnerName] [Class().Home().OwnerName]
- Owner Prospect ID: [OwnerProspect().OwnerProspectID]
- Owner Prospect Property ID: [OwnerProspect().Property().OwnerProspectPropertyID()]
- Ownership Count: [Owner().OwnershipCount] [Property().OwnershipCount]
- Ownership List: [Owner().OwnershipList] [Property().OwnershipList]
- Page Break: [System.PageBreak]
- Partner Count: [Owner().PartnerCount] [Class().PrimaryOwner.PartnerCount]
- Partner List: [Owner().PartnerList] [Class().PrimaryOwner.PartnerList]
- †Pay Off Amount: [Tenant().Loan(Tenant.TenantLoanCount()-1).PayOffAmount()]
- †Payment Amount: [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentAmount()]
- Payment Day: [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentDay]
- Payment Method: [Owner().PaymentMethod] [Owner().Partner().PaymentMethod] [Class().PrimaryOwner.PaymentMethod] [Vendor().PaymentMethod]
- †Payments: [Owner().Payments()] [Class().PrimaryOwner.Payments()] [Tenant().Lease().Payments()] [Tenant().Payments()] [Class().Reservation(ReservationCount - 1).Payments]
- †Payments Received: [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentsReceived()]
- Per Date Late Fee Amount: [Tenant().PerDateLateFeeAmount]
- Per Day Amount: [Property().PerDayAmount]
- Per Day Limit Amount: [Property().PerDayLimitAmount]
- Percent Amount: [Property().PercentAmount]
- Percent Fee On Full Charge: [Property().PercentFeeOnFullCharge]
- Percent Net Income: [Class().FinancialProperty.PercentNetIncome] [Property().PercentNetIncome]
- Percent Rent Only: [Property().PercentRentOnly]
- Percent Total Income: [Class().FinancialProperty.PercentTotalIncome] [Property().PercentTotalIncome]
- Percentage Owned: [Class().Ownership().PercentageOwned]
- †Periods: [Tenant().Lease().CAMExpenseAdjustment().Periods()]
- Pet Count: [Tenant().PetCount]
- Pet Type: [Tenant().Pet().PetType]
- Pets: [Class().Reservation(ReservationCount - 1).Pets] [Class().Marketing.Pets]
- Phone Number: [Class().Contact().Screening.PhoneNumber] [Class().Contact().IncomeVerification.PhoneNumber]
- Phone Number Count: [Class().Contact().PhoneNumberCount] [OwnerProspect().PhoneNumberCount] [Property().PhoneNumberCount]
- Portal User Name: [Owner().PortalUserName] [Owner().Partner().PortalUserName] [Class().PrimaryOwner.PortalUserName] [Tenant().PortalUserName]
- Postal Code: [Class().Address().PostalCode] [Class().Contact().Screening.PostalCode] [Class().Contact().IncomeVerification.PostalCode]
- †Posted Charges: [System.PostedCharges()]
- †Previous Recurring Charge Change Date: [Tenant().Lease().PreviousRecurringChargeChangeDate()] [Tenant().PreviousRecurringChargeChangeDate()]
- Price: [Class().Marketing.Price]
- Principal: [Tenant().Loan(Tenant.TenantLoanCount()-1).Principal]
- †Principal Paid: [Tenant().Loan(Tenant.TenantLoanCount()-1).PrincipalPaid()]
- †Priority: [ServiceManager().Priority()]
- Prohibited Equipment: [Unit().ProhibitedRVs]
- †Project: [ServiceManager().Project()]
- †Property All Recurring Charges: [Class().FinancialProperty.PropertyAllRecurringCharges()] [Property().PropertyAllRecurringCharges()]
- Property Count: [OwnerProspect().PropertyCount]
- Property ID: [Class().FinancialProperty.PropertyID] [Property().PropertyID]
- Property Image: [Class().FinancialProperty.PropertyImage] [Property().PropertyImage]
- Property List: [OwnerProspect().PropertyList]
- †Property Recurring Charges: [Class().FinancialProperty.PropertyRecurringCharges()] [Property().PropertyRecurringCharges()]
- Property Type: [Class().FinancialProperty.PropertyType] [Class().Marketing.PropertyType] [Property().PropertyType]
- †Prospect Stage: [Prospect.ProspectStage()]
- Purchase Date: [Asset().PurchaseDate] [Class().Home().PurchaseDate]
- Purchase Price: [Asset().PurchasePrice] [Class().Home().PurchasePrice]
- †Quote Count: [Prospect.QuoteCount()]
- †Quote List: [Prospect.QuoteList()]
- Recurring Charge Count: [Prospect.RentQuotes().RecurringChargeCount]
- †Recurring Charge List: [Tenant().Lease().RecurringChargeList()] [Tenant().RecurringChargeList()]
- Recurring Charge Posting Day: [Class().FinancialProperty.RecurringChargePostingDay] [Property().RecurringChargePostingDay]
- †Recurring Charges: [Tenant().Lease().RecurringCharges()] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringCharges] [Tenant().RecurringCharges()]
- †Recurring Charges List: [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringChargesList()] [Prospect().RentQuotes().RecurringChargesList()]
- †Reference: [Tenant().Loan(Tenant.TenantLoanCount()-1).Reference] [Tenant().Lease().CAMExpenseAdjustment().Reference()]
- Renewal ID: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).RenewalID]
- Renewal Offer ID: [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount - 1).RenewalOfferID]
- Renewal Pricing: [Tenant().RenewalPricing()]
- Renewal Pricing List: [Tenant().RenewalPricingList()]
- Rent: [Prospect.RentQuotes().Rent]
- Rent Charge Type: [Class().FinancialProperty.RentChargeType] [Property().RentChargeType]
- Rent Due Date: [Prospect.RentDueDate]
- Rent Due Day: [Tenant().RentDueDay]
- Rent Maximum: [Prospect.RentMaximum]
- Rent Minimum: [Prospect.RentMinimum]
- Rent Period: [Prospect.RentPeriod] [Tenant().RentPeriod]
- Rent Quote Property: [Prospect.RentQuotes().RentQuoteProperty]
- Rent Quote Unit: [Prospect.RentQuotes().RentQuoteUnit]
- †Rent Recurring Charges: [Tenant().Lease().RentRecurringCharges()] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RentRecurringCharges] [Tenant().RentRecurringCharges()]
- Rental Classification: [Class().Marketing.RentalClassification]
- Rental Type: [Class().Marketing.RentalType]
- †Rented Square Footage: [Class().FinancialProperty.RentedSquareFootage()] [Property().RentedSquareFootage()]
- †Requested Time Block: [ServiceManager().RequestedTimeBlock()]
- Reservation Count: [Class().ReservationCount]
- Reservation Property: [Class().Reservation(ReservationCount - 1).ReservationProperty]
- Reservation Unit Name: [Class().Reservation(ReservationCount - 1).ReservationUnitName]
- Reserve: [Class().Ownership().Reserve]
- Reserved: [Prospect.RentQuotes().Reserved]
- Reserved Move In Date: [Prospect.ReservedMoveInDate]
- Reserved Move Out Date: [Prospect.ReservedMoveOutDate]
- †Reserved Quote Additional Recurring: [Prospect.ReservedQuoteAdditionalRecurring()]
- †Reserved Quote One-Time Charge: [Prospect.ReservedQuoteOneTimeCharge()]
- †Reserved Quote Rent: [Prospect.ReservedQuoteRent()]
- †Resolution: [ServiceManager().Resolution()]
- Resolve Action: [Violation().ResolveAction]
- †Right: [System.Right()]
- †Right Trim: [System.RightTrim()]
- †Round: [System.Round()]
- Sale Amount: [Tenant().Loan(Tenant.TenantLoanCount()-1).SaleAmount]
- Sale Price: [Asset().SalePrice] [Class().Home().SalePrice]
- †Sales: [Tenant().Lease().Sales()]
- †Sales Month: [Tenant().Lease().SalesMonth()]
- Sales Rep: [OwnerProspect().SalesRep]
- Sales Rep Email: [OwnerProspect().SalesRepEmail]
- Sales Rep Fax Number: [OwnerProspect().SalesRepFaxNumber]
- Sales Rep Phone Number: [OwnerProspect().SalesRepPhoneNumber]
- †Sales Year: [Tenant().Lease().SalesYear()]
- †Scheduled Date: [ServiceManager().ScheduledDate()]
- Screening Count: [Tenant().ScreeningCount] [Class().Contact().ScreeningCount]
- †Security Deposit Charged: [Class().FinancialProperty.SecurityDepositCharged()] [Owner().SecurityDepositCharged()] [Owner().Partner().SecurityDepositCharged()] [Class().PrimaryOwner.SecurityDepositCharged()] [Property().SecurityDepositCharged()] …
- †Security Deposit Held: [Class().FinancialProperty.SecurityDepositHeld()] [Tenant().Lease().SecurityDepositHeld()] [Owner().SecurityDepositHeld()] [Owner().Partner().SecurityDepositHeld()] [Class().PrimaryOwner.SecurityDepositHeld()] …
- †Security Deposit Received: [Class().FinancialProperty.SecurityDepositReceived()] [Owner().SecurityDepositReceived()] [Owner().Partner().SecurityDepositReceived()] [Class().PrimaryOwner.SecurityDepositReceived()] [Property().SecurityDepositReceived()] …
- †Security Deposit Refunded: [Class().FinancialProperty.SecurityDepositRefunded()] [Owner().SecurityDepositRefunded()] [Owner().Partner().SecurityDepositRefunded()] [Class().PrimaryOwner.SecurityDepositRefunded()] [Property().SecurityDepositRefunded()] …
- Serial Number: [Asset().SerialNumber] [Class().Home().SerialNumber]
- Service Agreement: [Asset().ServiceAgreement] [Class().Home().ServiceAgreement]
- Service Agreement Expiration: [Asset().ServiceAgreementExpiration] [Class().Home().ServiceAgreementExpiration]
- Service End Date: [Asset().ServiceEndDate] [Class().Home().ServiceEndDate]
- Service Start Date: [Asset().ServiceStartDate] [Class().Home().ServiceStartDate]
- †Set Adjustment Filter: [Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter()]
- Set Contact Type Filter: [Tenant().SetContactTypeFilter] [Vendor().SetContactTypeFilter]
- †Set History Filter: [Asset().SetHistoryFilter()] [Tenant().Eviction().SetHistoryFilter()] [Class().Home().SetHistoryFilter()] [Job().SetHistoryFilter()] [Owner().SetHistoryFilter()] …
- †Set Script Invalid: [System.SetScriptInvalid()]
- Short Name: [Class().FinancialProperty.ShortName] [Job().ShortName] [Property().ShortName]
- Short Term Reservation ID: [Class().Reservation(ReservationCount - 1).ShortTermReservationID]
- Show On Bill: [Class().Contact().ShowOnBill] [Tenant().ContactByType().ShowOnBill]
- Sign Date: [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).SignDate] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).SignDate]
- †Signature On File: [ServiceManager().SignatureOnFile()]
- †Site Classification: [Class().Unit().SiteClassification()]
- †Site Classification Count: [Class().Unit().SiteClassificationCount()]
- †Site Classification List: [Class().Unit().SiteClassificationList()]
- Size: [Tenant().Pet().Size]
- Slide Outs: [Unit().SlideOuts]
- Source: [Class().Reservation(ReservationCount - 1).Source]
- †Stage Count: [Prospect.StageCount()] [Violation().StageCount]
- †Stage List: [Prospect.StageList()]
- Stage Number: [Violation().Stage().StageNumber]
- †Start Date: [Tenant().Lease().Insurance().StartDate] [Job().StartDate] [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).StartDate] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).StartDate] [Tenant().Eviction().StartDate] …
- Starting Payment Number: [Tenant().Loan(Tenant.TenantLoanCount()-1).StartingPaymentNumber]
- State: [Class().Address().State] [Class().Contact().Screening.State] [Class().Contact().IncomeVerification.State]
- †Status: [ServiceManager().Status()] [Class().Marketing.Status] [OwnerProspect().Status] [Prospect.Status] [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Status] …
- †Status History: [Asset().StatusHistory()] [Class().Home().StatusHistory()]
- †Status History Count: [Asset().StatusHistoryCount()] [Class().Home().StatusHistoryCount()]
- STR Marketing Description: [Unit().STRMarketingDescription]
- Street: [Class().Contact().Screening.Street] [Class().Contact().IncomeVerification.Street]
- Street 1: [Class().Address().Street1]
- Street 2: [Class().Address().Street2]
- Submitted Date: [Class().Contact().Screening.SubmittedDate] [Class().Contact().IncomeVerification.SubmittedDate]
- Surveys: 
- Tab: [System.Tab]
- Tax ID: [Class().FinancialProperty.TaxID] [Owner().TaxID] [Class().PrimaryOwner.TaxID] [Property().TaxID] [Vendor().TaxID]
- †Tenant Count: [Class().FinancialProperty.TenantCount()] [Property().TenantCount()] [Unit().TenantCount()] [Tenant().Unit().TenantCount()]
- Tenant List: [Class().FinancialProperty.TenantList] [Property().TenantList] [Unit().TenantList]
- Tenant Loan Count: [Tenant().TenantLoanCount]
- †Tenant Note: [Tenant().Lease().CAMExpenseAdjustment().TenantNote()]
- Term: [Tenant().Loan(Tenant.TenantLoanCount()-1).Term]
- †Time: [System.Time()]
- †Title: [ServiceManager().Title()]
- Title Status: [Asset().TitleStatus] [Class().Home().TitleStatus]
- †Title Status History: [Asset().TitleStatusHistory()] [Class().Home().TitleStatusHistory()]
- †Total Accounts: [Unit().TotalAccounts()]
- †Total Allocations: [Class().FinancialProperty.TotalAllocations()] [Tenant().Lease().TotalAllocations()] [Property().TotalAllocations()] [Tenant().TotalAllocations()] [Unit().TotalAllocations()]
- †Total Amount: [Tenant().Lease().CAMExpenseAdjustment().TotalAmount()]
- †Total Bills: [Vendor().TotalBills()]
- Total Calls: [Prospect.TotalCalls]
- †Total Charged: [Class().Reservation(ReservationCount - 1).TotalCharged] [Owner().TotalCharged()] [Class().PrimaryOwner.TotalCharged()] [Tenant().Lease().TotalCharged()] [Tenant().TotalCharged()]
- †Total Credits: [Class().FinancialProperty.TotalCredits()] [Property().TotalCredits()] [Owner().TotalCredits()] [Class().PrimaryOwner.TotalCredits()] [Tenant().Lease().TotalCredits()] …
- Total Emails: [Prospect.TotalEmails]
- Total History Items: [Prospect.TotalHistoryItems]
- †Total Hours: [ServiceManager().TotalHours()]
- †Total Occupants: [Unit().TotalOccupants()]
- †Total Other Charges: [Tenant().Loan(Tenant.TenantLoanCount()-1).TotalOtherCharges()]
- †Total Paid: [Vendor().TotalPaid()]
- Total Payment: [Vendor().TotalPayment]
- †Total Payments: [Owner().TotalPayments()] [Class().PrimaryOwner.TotalPayments()] [Tenant().Lease().TotalPayments()] [Tenant().TotalPayments()]
- †Total Prepay Allocations: [Class().FinancialProperty.TotalPrepayAllocations()] [Tenant().Lease().TotalPrepayAllocations()] [Property().TotalPrepayAllocations()] [Tenant().TotalPrepayAllocations()] [Unit().TotalPrepayAllocations()]
- †Total Reserve: [Owner().TotalReserve()] [Class().PrimaryOwner.TotalReserve()]
- †Total Unit Allocations: [Tenant().Lease().Unit.TotalUnitAllocations()]
- †Total Unit Default Security Deposit: [Unit().TotalUnitDefaultSecurityDeposit()]
- Total Visit: [Prospect.TotalVisit]
- Track Financials: [Asset().TrackFinancials] [Class().Home().TrackFinancials]
- †Transactions: [Owner().Transactions()] [Class().PrimaryOwner.Transactions()] [Tenant().Lease().Transactions()] [Tenant().Transactions()] [Class().Reservation(ReservationCount - 1).Transactions]
- †Trim: [System.Trim()]
- †Type: [Class().Address().Type] [Asset().Type] [Class().Home().Type] [Tenant().Lease().Insurance().Type] [Class().PhoneNumber().Type] …
- Type Description: [Asset().TypeDescription] [Class().Contact().TypeDescription] [Tenant().ContactByType().TypeDescription] [Class().Home().TypeDescription]
- Type Name: [Class().Contact().TypeName] [Tenant().ContactByType().TypeName]
- †Unit Availability: [Unit().UnitAvailability()]
- †Unit Count: [Class().FinancialProperty.UnitCount()] [OwnerProspect().UnitCount()] [Property().UnitCount()] [Tenant().UnitCount]
- †Unit Image: [Unit().UnitImage()]
- Unit Length: [Unit().UnitLength]
- †Unit List: [Class().FinancialProperty.UnitList()] [Property().UnitList()] [Tenant().UnitList]
- Unit Number: [Class().Marketing.UnitNumber]
- †Unit Recurring Charges: [Unit().UnitRecurringCharges()]
- †Unit Rent Recurring Charges: [Unit().UnitRentRecurringCharges()]
- †Unit Status: [Unit().UnitStatus()]
- †Unit Status Information: [Unit().UnitStatusInformation()]
- Unit Type Count: [Prospect.UnitTypeCount]
- Unit Type ID: [Unit().UnitType.UnitTypeID]
- †Unit Type Image: [Unit().UnitType.UnitTypeImage()]
- Unit Type List: [Prospect.UnitTypeList]
- Unit Type Name: [Prospect.UnitTypeName]
- †Unit User Defined Field: [Prospect.UnitUserDefinedField()]
- Unit User Defined Field Count: [Prospect.UnitUserDefinedFieldCount]
- Unit User Defined Field List: [Prospect.UnitUserDefinedFieldList]
- Unit Width: [Unit().UnitWidth]
- †Update Date: [ServiceManager().UpdateDate()] [Tenant().UpdateDate] [Vendor().UpdateDate] [Violation().UpdateDate]
- Update User: [Tenant().UpdateUser]
- †Upper Case: [System.UpperCase()]
- †User Defined Field: [Asset().UserDefinedField()] [Class().Contact().UserDefinedField()] [System.CurrentUser.UserDefinedField()] [Class().Home().UserDefinedField()] [Job().UserDefinedField()] …
- User Full Name: [System.CurrentUser.UserFullName] [System.UserFullName]
- User Name: [System.CurrentUser.UserName] [System.UserName]
- †Utility Readings History: [Tenant().UtilityReadingsHistory()]
- †Vacant Unit Count: [Class().FinancialProperty.VacantUnitCount()] [Property().VacantUnitCount()]
- †Vacant Unit List: [Class().FinancialProperty.VacantUnitList()] [Property().VacantUnitList()]
- Vacate Date: [Tenant().Eviction().VacateDate]
- †Vendor: [ServiceManager().Vendor()]
- Vendor ID: [Vendor().VendorID]
- Vendor Name: [Asset().VendorName] [Class().Home().VendorName]
- Violation Count: [Class().Violation().ViolationCount]
- Violation Date: [Violation().ViolationDate]
- Violation ID: [Violation().ViolationID]
- †Violation List: [Class().Violation().ViolationList()]
- Virtual Tour URL/ Filepath: [Class().Marketing.VirtualTourURL_Filepath]
- Warranty Expiration Date: [Asset().WarrantyExpirationDate] [Class().Home().WarrantyExpirationDate]
- Warranty Info: [Asset().WarrantyInfo] [Class().Home().WarrantyInfo]
- Web Service: 
- †While: [System.While()]
- †Work Order: [ServiceManager().WorkOrder()]
- †Work Order Count: [ServiceManager().WorkOrderCount()]
- Workers Comp Expiration Date: [Vendor().WorkersCompExpirationDate]
- Workflow Solution Code: [Class().Contact().Screening.WorkflowSolutionCode]
- Workflow Solution Text: [Class().Contact().Screening.WorkflowSolutionText]
- Writ Date: [Tenant().Eviction().WritDate]
- †Year: [System.Year()]
<!-- END FUNCTION LIST -->
