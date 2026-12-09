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
   - **If the `references/` files aren't available** (some uploads sync only SKILL.md), fetch the
     official pages directly. They're the same content:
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
