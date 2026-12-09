# Rent Manager Tool-Specific Script Functions

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Amenity Reservation Request Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Amenity-Reservation-Request.htm

There are several automated notifications which can be configured to send an email or text message when an amenity reservation request is submitted via Tenant Web Access (TWA) or updated. Reservation request scripting functions allow you to pull data entered in Rent Manager or Tenant Web Access directly into the body of the email or text you are sending via automated notifications.

### Available Functions

From an amenity reservation automated notification, update the Email Body and Text Message fields to include the desired reservation request script functions from the table below.

| Function | Description |
| --- | --- |
| Description | [Description]  The details entered in the Description field of the reservable amenity. |
| Display Name | [DisplayName]  The display name of the amenity the tenant is requesting to reserve, as it displays in both Rent Manager and Tenant Web Access (TWA). |
| Name | [Name]  The name of the reservable amenity the tenant is requesting to reserve, as it displays in Rent Manager. |
| Reason | [Reason]  The reason that the Status of the amenity reservation request was changed. Only amenity reservation requests that were denied or canceled display a reason. |
| Request Date | [RequestDate]  The date on which the tenant has requested the reservable amenity. |
| Request Time | [RequestTime]  The time for which the tenant has requested the reservable amenity. |
| Tenant First Name | [TenantFirstName]  The first name of the tenant making the amenity reservation request. |
| Tenant Last Name | [TenantLastName]  The last name of the tenant making the amenity reservation request. |
| Web User Email Address | [WebUserEmailAddress]  The email address associated with the Tenant Web Access account of the tenant who submitted the amenity reservation request. |
| Web User First Name | [WebUserFirstName]  The first name associated with the Tenant Web Access account of the tenant who submitted the amenity reservation request. |
| Web User Last Name | [WebUserLastName]  The last name associated with the Tenant Web Access account of the tenant who submitted the amenity reservation request. |

---

## Apply Now Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Apply-Now.htm

Apply Now scripting functions are used when customizing the Apply Now verification email, found in system web preferences. These functions return data based on information in applications submitted through Apply Now. The Apply Now functions allow for a more detailed verification email to be sent to the applicant.

To use these functions in your Apply Now verification emails, go to  > Administration, then go to Preferences > System Web Preferences > Tenant Web Access > Apply Now > General > Apply Now Verification Email > Customize Apply Now Verification Email.

### Available Functions

Update the email body fields to include the desired Apply Now script functions from the table below.

| Function | Description |
| --- | --- |
| Applicant Email Address | [ApplicantEmailAddress]  Displays the applicant's email address.  More Information  If the applicant signs up for Apply Now through Tenant Web Access, this function displays the email address entered when creating the user account.  If the applicant has an existing prospect account and the application was emailed through the prospect account, this function displays the To email address in the composed email. |
| Applicant First Name | [ApplicantFirstName]  Displays the first name of the applicant.  More Information  If the applicant signs up for Apply Now through Tenant Web Access, this function displays the first name entered when creating the user account.  If the applicant has an existing prospect account and the application was emailed through the prospect account, this function displays the First Name entered on the prospect account. |
| Applicant Last Name | [ApplicantLastName]  Displays the last name of the applicant.  More Information  If the applicant signs up for Apply Now through Tenant Web Access, this function displays the last name entered when creating the user account.  If the applicant has an existing prospect account and the application was emailed through the prospect account, this function displays the Last Name entered on the prospect account. |
| Property Email Address | [PropertyEmailAddress]  Displays the Email Address on the General section of the property to which the applicant applied. |
| Property Management Company | [PropertyManagementCompany]  Displays the Full Name on the General section of the management company property. For more information, refer to Management Company (System Preferences). |
| Property Management Company Email Address | [PropertyManagementCompanyEmailAddress]  Displays the Email Address on the General section of the management company property. For more information, refer to Management Company (System Preferences). |
| Property Manager | [PropertyManager]  Displays the name of the Manager on the General section of the property to which the applicant applied. |
| Property Name | [PropertyName]  Displays the Full Name on the General section of the property to which the applicant applied. |

---

## Architectural Request Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Architectural-Request.htm

There are several automated notifications which can be configured to send an email or text message when an architectural request is submitted via Tenant Web Access (TWA) or updated. Architectural request scripting functions allow you to pull data entered in Rent Manager or Tenant Web Access directly into the body of the email or text you are sending via automated notifications.

### Available Functions

From an architectural request automated notification, update the Email Body and Text Message fields to include the desired architectural request script functions from the table below.

| Function | Description |
| --- | --- |
| Comments | [Comments]  Any comments entered with the most recent status change to the architectural request. |
| Create Date | [CreateDate]  The date on which the architectural request was created. |
| Description | [Description]  The details entered in the Description field of the architectural request. |
| Request | [Request]  The details entered in the Request field of the architectural request. |
| Status | [Status]  The current status of the architectural request. |
| Tenant First Name | [TenantFirstName]  The first name of the tenant making the architectural request. |
| Tenant Last Name | [TenantLastName]  The last name of the tenant making the architectural request. |
| Web User Email Address | [WebUserEmailAddress]  The email address associated with the Tenant Web Access account of the tenant who submitted the architectural request. |
| Web User First Name | [WebUserFirstName]  The first name associated with the Tenant Web Access account of the tenant who submitted the architectural request. |
| Web User Last Name | [WebUserLastName]  The last name associated with the Tenant Web Access account of the tenant who submitted the architectural request. |

---

## Late Fee Posting Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Late-Fee-Posting.htm

When posting late fees, you can set up an automated notifications to be sent via email or text message. The communication sent can include additional information by using late fee posting scripting functions that pull data from the posted late fees directly into the body of the email or text you are sending via automated notifications.

### Available Functions

From the Late Fee Posting automated notification, update the Email Body and Text Message fields to include the desired architectural request script functions from the table below.

| Function | Description |
| --- | --- |
| Comment | [LateFee().Comment()]  Displays the text entered in the Comment field when posting late fees. |
| Create Date | [LateFee().CreateDate()]  Displays the date and time the late fee charge was created. |
| Late Fee Amount | [LateFee().LateFeeAmount()]  Displays the date and time the late fee charge was created. |
| Post Date | [LateFee().PostDate()]  Displays the date on the late fee charge. |

---

## Metered Utilities Plus Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Metered-Utilities-Plus.htm

Rent Manager Metered Utilities Plus (MU-Plus) allows you to bill tenants for usage of utilities such as gas, electric, water, and sewer. Metered Utilities Plus is a meter type which has its own scripting functions.

From a meter type with the Type of MU-Plus, use the Statements tile and Calculations tile in the Calculation field to add script functions.

More Information

The following scripting rules are unique to the Calculations tile of Metered Utilities Plus (MU-Plus).

- Variables do not have dollar signs ($) in front of them.
- Variables are not case-sensitive.
- Variables are contained between either single (') or double (") quotes, with the exception of Rate and RateBlend functions which are always contained between single quotes.
- Scripting functions are entered without square brackets.

### Available Functions

The table below lists all the functions available for Metered Utilities Plus. These functions can be used only in the Statements and Calculations sections of an Metered Utilities Plus meter type. Each variable should be contained between either single (') or double (") quotes.

| Function | Description |
| --- | --- |
| Alt Rate Blend | AltRateBlend("RateVariable")  This function allows the blending of multiple rates over different periods. If a reading took place during multiple periods and each period used a different rate, a balanced rate of the relevant days for the consumption period are calculated as the 'blended' rate.  More Information  This script function uses the Low Income rate for standard tenants and the Standard Rate for low-income tenants. Use RateBlend for tenants to use the rate attributed to their income.  For example, use the script: AltRateBlend("Tier1"). There have been thirty days between the last reading date and the current reading date. In the first ten days of this period, Tier1 was defined at a value of 1.2. For the next twenty days in the period, Tier1 changed to 1.3.  Rent Manager takes 1.2 and multiples it by ten days, then takes 1.3 and multiplies it by twenty days, adds up those two totals and divides the result by the full thirty days in the period to come up with a new average (blended) rate.  (1.2 * 10 + 1.3 * 20) / 30 = 1.2667 |
| Cur | Cur("Value")  This function formats the specified numeric value as currency.  The following reserved variables can be used as values:   - BR   (Base Rate) - Other, Other1, Other2, etc… - POST - XR (Excess Rate) - Zone   For detailed descriptions of each, refer to Reserved Variables.  Currency(POST)  Displays the numeric value of the final amount after all other calculations as currency. If the final post amount is calculated at 122, the value $122.00 displays. |
| Day | Day("Value")  This function displays the numeric day from a specified date.  The following reserved variables can be used as values:   - CRD (Current Reading Date) - PRD   (Previous Reading Date)   For detailed descriptions of each, refer to Reserved Variables.  Day(CRD)  Displays the value of the day for the date of the current reading. If the date of the current reading is 6/1/2026, the value 1 displays. |
| Excess | Excess("Value1","Value2")  This function displays the difference in the specified numeric values by subtracting Value2 from Value1.  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| Format | Format("Value","Format")  This function adjusts the formatting of a date, time, or numeric value. For more information, refer to Format Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| If | If("Condition","TruePart","FalsePart")  This function tests a condition parameter and then executes one of two specified statements. If the condition is true, the TruePart parameter displays. Otherwise, the FalsePart parameter displays. Various operators can be used in this function's parameters. For more information, refer to If Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables.  Discount Rate = If(RC == "Standard","","-5")  If the tenant uses the Standard (S) rate class, no discount rate displays.  If the tenant does not use the Standard (S) rate class, the discount rate of -5 displays. |
| Index Of | IndexOf("Value1","Value2")  This function finds the first occurrence of the Value2 parameter within the Value1 parameter and returns the index value of Value2's place in the string. If Value2 is not found, the function displays a value of 0. This can be used with Left, Right, or Mid as a parameter in those functions, allowing you to find the correct place to separate text.  This function is generally used in addition to other scripts. For more information, refer to Index Of Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| Int | Int("Value")  Enter the value that should be examined. It can be a literal value or the value returned by another function.  This function verifies that the value entered is an integer (number) and displays the value. If the value entered is not an integer, you will receive an error message when attempting to save the meter type.  The following reserved variables can be used as values:   |  |  | | --- | --- | | - BL (Base Line) - BR   (Base Rate) - C (Consumption) - CR   (Current Reading) - Days | - Other, Other1, Other2, etc… - POST - PR   (Previous Reading) - XR (Excess Rate) - Zone |   For detailed descriptions of each, refer to Reserved Variables.  Int("4")  Displays the value of 4, as this is a valid integer.  Int("Four")  Displays an error message when attempting to save the meter type as the word Four is not an integer.  Int("4.1")  Displays an error message when attempting to save the meter type as 4.1 is not an integer.  Int(C)  Displays the total Consumption of the meter reading (e.g., 1000), if it is an integer. |
| Left | Left("Value","Length")  This function displays a specified number of characters (including white spaces) from the left side of a string. For more information, refer to Left Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| Lower Case | LowerCase("Value")  This function displays a text string in lowercase. For more information, refer to Lower Case Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables.  LowerCase(RC)  Displays the value in lowercase. If the Rate Class is Standard, the value standard displays. |
| Maximum | Maximum("Value1","Value2")  This function compares two numeric values and displays the larger value. If neither of the values are numeric, it displays 0.  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables.  This variable can also be shortened to Max("Value1","Value2").  Maximum("100",BR)  Displays the larger value after comparing the value 100 and the current Base Rate amount. |
| Mid | Mid("Value","Start","Length")  This function displays a portion of a given value starting at a specified character and continuing for a specified number of characters. For more information, refer to Mid Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| Minimum | Minimum("Value1","Value2")  This function compares two numeric values and displays the smaller value. If neither of the values are numeric, it displays 0.  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables.  This variable can also be shortened to Min("Value1","Value2").  Minimum("100",BL)  Displays the smaller value after comparing the value 100 and the current Base Line amount. |
| Month | Month("Value")  This function displays the month component of a date value. A non-date returns a value of 1. For more information, refer to Month Function (Script).  The following reserved variables can be used as values:   - CRD (Current Reading Date) - PRD   (Previous Reading Date)   For detailed descriptions of each, refer to Reserved Variables.  Month(CRD)  Displays the month component of the current reading date. If the current reading date is December 1, 2026, the value 12 displays. |
| Rate | Rate("RateVariable")  This function uses the most current value for the specified variable regardless of recent changes to the rate.  Rate("Tier1")  For example, use the script: Rate("Tier1"). There were thirty days between the last reading date and the current reading date. In the first ten days of this period, Tier1 was defined at a value of 1.5. For the next 20 days in the period, Tier1 changed to 1.6.  With this function, Rent Manager ignores the change and uses 1.6 in any subsequent formulas that use the Tier1 variable. |
| Rate Blend | RateBlend("RateVariable")  This function allows the blending of multiple rates over different periods. For example, if a reading took place during multiple periods and each period used a different rate, an balanced rate of the relevant days for the consumption period are calculated as the 'blended' rate.  RateBlend("Tier1")  For example, use the script: RateBlend("Tier1"). There were thirty days between the last reading date and the current reading date. In the first ten days of this period, Tier1 was defined at a value of 1.5. For the next twenty days in the period, Tier1 changed to 1.6.  Rent Manager takes 1.5 and multiples it by ten days, then takes 1.6 and multiplies it by twenty days, adds up those two totals and divides the result by the full thirty days in the period to come up with a new average (blended) rate.  (1.5 * 10 + 1.6 * 20) / 30 = 1.5667 |
| Rate Date | RateDate("RateVariable")  This function displays the date on which the current rate became active.  RateDate("Tier1")  Displays the date on which the current rate for Tier1 became active. |
| Right | Right("Value","Length")  This function displays a specified number of characters (including spaces) from the right side of a string. Fore more information, refer to Right Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables. |
| Round | Round("Value","Decimals")  This function evaluates a number and rounds it to the specified decimal place. Non-numeric values return a value of 0. For more information, refer to Round Function (Script).  The following reserved variables can be used as values:   |  |  | | --- | --- | | - BL (Base Line) - BR   (Base Rate) - C (Consumption) - CR   (Current Reading) - CRD (Current Reading Date) - Days | - Other, Other1, Other2, etc… - POST - PR   (Previous Reading) - PRD   (Previous Reading Date) - XR (Excess Rate) - Zone |   For detailed descriptions of each, refer to Reserved Variables.  Round(BR,0)  Displays the amount of the fixed base rate, rounded to the nearest whole number. If the fixed Base Rate is 7.12, the function displays a value of 7. |
| Upper Case | Uppercase("Value")  This function returns a text string converted to upper case text. For more information, refer to Upper Case Function (Script).  You can use reserved variables for the values in this function. For detailed descriptions of each, refer to Reserved Variables.  UpperCase(RC)  Displays the value in uppercase. If the Rate Class is Standard, the value STANDARD displays. |
| Val | Val("Value")  This function returns the numbers in a string, up until the first character that is not one of the following:   - Numeric digits (e.g., 1, 2, 3) - Numeric modifiers (e.g., +, -) - Numeric punctuation (e.g., commas, decimals) - White/blank space (e.g., a space)   The following reserved variables can be used as values:   |  |  | | --- | --- | | - BL (Base Line) - BR   (Base Rate) - C (Consumption) - CR   (Current Reading) - Days | - Other, Other1, Other2, etc… - POST - PR   (Previous Reading) - XR (Excess Rate) - Zone |   For detailed descriptions of each, refer to Reserved Variables.  Val("405 2nd Street")  Displays the value 4052.  Val(CRD)  If the Current Reading Date is 4/12/2026, displays the value 4. |
| Year | Year("Value")  This function returns the year component of a date value. A non-date value returns a value of 1. For more information, refer to Year Function (Script).  The following reserved variables can be used as values:   - CRD (Current Reading Date) - PRD   (Previous Reading Date)   For detailed descriptions of each, refer to Reserved Variables.  Year(CRD)  Displays the year component of the current reading date. If the current reading date is December 1, 2026, the value 2026 displays. |

### Rate Variables

Some Metered Utilities Plus scripts use a Rate Variable parameter to establish the standard rate, date the rate begins, description of the rate, and the rate for low income tenants. These variables are established on the Rate Variables tile of the Metered Utilities Plus meter type. For more information refer to, Set Up MU-Plus Rate Variables.

### Reserved Variables

Additionally, reserved variables can be used with this function. Reserved variables are predetermined variables which pull specific information. When using reserved variables, they should not be contained in quotes.

The following variables can be used as values:

| Variables | Description |
| --- | --- |
| BL (Base Line) | The fixed Base Line, which is the allotted amount the tenant can use for the specified utility. This variable should not be used with rate blends. |
| BR (Base Rate) | The fixed Base Rate, which is the standard rate for billing the tenant for their consumption of the utility. This variable should not be used with rate blends. |
| C (Consumption) | The total Consumption of the utility based on the meter readings. |
| CR (Current Reading) | The meter's total units from the Current Reading. |
| CRD (Current Reading Date) | The date of the current meter reading. |
| Days | The number of days in the billing cycle from the Prior Reading Date (PRD) to the Current Reading Date (CRD). |
| Low | This variable returns a True or False value. The value is True if the Rate Class (RC) is Low Income (L), and False if it is not. |
| Med | This variable returns a True or False value. The value is True if the Rate Class Code (RCC) is Medical (M), and False if it is not. |
| Other, Other1, Other2, etc… | Like Metered Utilities user defined fields, these variables can represent any value you define. To define a custom variable, enter the name and value in the Calculations section. |
| POST | The final calculation of the amount of the tenant's utility charge to be posted based on consumption. |
| PR (Previous Reading) | The meter's total units from the Previous Reading. |
| PRD (Previous Reading Date) | The date of the previous meter reading. |
| RC (Rate Class) | This variable indicates whether the Rate Class is Standard (S) or Low Income (L). |
| RCC (Rate Class Code) | This variable indicates the Rate Class Code, such as Medical (M). |
| Std (Standard) | This variable returns a True or False value. The value is True if the Rate Class (RC) is Standard (S), and False if it is not. |
| XR (Excess Rate) | The fixed Excess Rate, which is the value to be billed if the tenant uses more than the allotted amount established in Base Line (BL). This variable should not be used with rate blends. |
| Zone | Like Metered Utilities user defined fields, this variable can represent any value you define. To define a custom variable, enter the name and value in the Calculations section. |

---

## Survey Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Surveys.htm

There are several areas of Rent Manager where you can use survey-specific scripts, such as survey automated notifications and the Add Survey pop-up. These scripts allow you to pull in data from your surveys directly into the body of the email, text, or page as needed.

### Available Functions

When adding scripts to surveys or automated notifications, the function is always preceded by the Survey class. The available survey scripts are described in the table below.

| Function | Description |
| --- | --- |
| Description | [Survey.Description]  The details entered in the Description field of the survey. |
| Display Name | [Survey.DisplayName]  The name of the survey that displays to recipients as entered in the Display Name field. |
| End Date | [Survey.EndDate]  The date on which the survey expires as entered in the End Date field.  This script applies only to surveys published to Tenant Web Access (TWA). Surveys sent via email and/or text message return no result. |
| Expiration Date | [Survey.ExpirationDate]  The relative date (in mm/dd/yy format) on which the link to the survey will expire based on the current date and the number entered in the Link will expire X days after it is sent field. For example, if the current date is 1/1/26 and the link is set to expire in 7 days, the date that displays is 1/8/26.  This script applies only to surveys sent via email and/or text message. Surveys published to TWA return no result. |
| Name | [Survey.Name]  The internal name of the survey that displays to Rent Manager users, as entered in the Name field. |
| Response Property | [Survey.ResponseProperty]  The name of the property associated with the survey response. |
| Responses | [Survey.Responses]  Displays a list of the responses to each question on the survey. The output returned displays in the format below:  1. Were you satisfied with the time it took to resolve your issue? No  2. How did you submit your issue? *** No Response ***  3. Please rate your overall experience: 2 stars  This script applies only to surveys sent via email and/or text message. Surveys published to TWA return no results. |
| Send Date | [Survey.SendDate]  For surveys sent via email and/or text message, the date on which the survey was sent to the recipient in mm/dd/yy format.  For surveys published to TWA, the date on which the survey was published to TWA in mm/dd/yy format. |
| Start Date | [Survey.StartDate]  For surveys published to TWA, the date on which the survey was published to TWA in mm/dd/yy format. |

---

## Web Service Scripts

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Web-Service.htm

Web service scripting functions pull data directly from the values entered and submitted through an online application. This is particularly useful when creating automated notifications for submitted online applications because you can provide a personalized email and/or text notification using specific information from the prospect or tenant application.

From the email or text message section of an automated notification for Application Submitted, click > Script Builder for web service scripting. For more information, refer to Scripting.

Scripting functions for online applications are available in the Insertable Fields panel for the following:

- Contact
- Prospect
- Tenant
- User Defined Field

Warning

In order for the following web service scripting functions to contain data, the online application field from which the script is pulling must be matched to the corresponding Rent Manager field.

### Contact Scripts

Web service scripting functions for contacts are used to pull data for a selected contact directly from a submitted online application.

Web service scripts for contacts are inserted as *{rmwebsvc_people_fieldname_#}* where people indicates contacts and # refers to the index for additional contacts listed after the primary tenant/prospect. When using these scripts, you must replace # with a numeric index. For example, entering 1 selects the first additional contact listed after the primary tenant or prospect.

| Function | Description |
| --- | --- |
| Birthday | *{rmwebsvc_people_bdate_#}*  The data the applicant entered for the contact's Birthday on the online application. |
| Email | *{rmwebsvc_people_email_#}*  The data the applicant entered for the contact's Email on the online application. |
| Employer | *{rmwebsvc_people_employer_#}*  The data the applicant entered for the contact's Employer on the online application. |
| First Name | *{rmwebsvc_people_fname_#}*  The data the applicant entered for the contact's First Name on the online application. |
| Last Name | *{rmwebsvc_people_lname_#}*  The data the applicant entered for the contact's Last Name on the online application. |
| License | *{rmwebsvc_people_license_#}*  The data the applicant entered for the contact's License on the online application. |
| Soc Sec # | *{rmwebsvc_people_ssn_#}*  The data the applicant entered for the contact's Soc Sec # on the online application. |
| Vehicle | *{rmwebsvc_people_car_#}*  The data the applicant entered for the contact's Vehicle on the online application. |
| User Defined Field | *{rmwebsvc_eudf_fieldname_#}*  The data the applicant entered for the contact-type user defined field (UDF) on the online application.  Web service scripts for contact UDFs are inserted as *{rmwebsvc_eudf_fieldname_#}* where # refers to the index for additional contacts listed after the primary tenant/prospect. When using these scripts, you must replace # with a numeric index. For example, entering 1 selects the first additional contact listed after the primary tenant or prospect.  More Information  In order for the UDF web service scripting fields to contain data, the online application fields from which the script is pulling must be matched to the corresponding Rent Manager UDF.  *{rmwebsvc_eudf_minor_1}*  The data for the Minor user defined field of the first additional contact listed after the primary tenant or prospect. |

### Prospect Scripts

Web service scripting functions for prospects are used to pull data for a primary prospect directly from a submitted online application.

More Information

Note that similar to other areas of Rent Manager where tenants and prospects have certain fields in common, a tenant web service script may provide data for the same field if the applicant is a prospect.

| Function | Description |
| --- | --- |
| # People | *{rmwebsvc_num_of_people}*  The data the applicant entered for their # People on the online application. |
| Application Date | *{rmwebsvc_applicationdate}*  The data the applicant entered for their Application Date on the online application. |
| Birthday | *{rmwebsvc_bdate}*  The data the applicant entered for their Birthday on the online application. |
| Comment | *{rmwebsvc_comment}*  The data the applicant entered for their Comment on the online application. |
| Display Color | *{rmwebsvc_display}*  The data the applicant entered for their Display on the online application. |
| Email | *{rmwebsvc_email}*  The data the applicant entered for their Email on the online application. |
| Employer | *{rmwebsvc_employer}*  The data the applicant entered for their Employer on the online application. |
| First Name | *{rmwebsvc_fname}*  The data the applicant entered for their First Name on the online application. |
| Interest Level | *{rmwebsvc_interest_level}*  The data the applicant entered for their Interest Level on the online application. |
| Last Name | *{rmwebsvc_lname}*  The data the applicant entered for their Last Name on the online application. |
| License | *{rmwebsvc_license}*  The data the applicant entered for their License on the online application. |
| Soc Sec # | *{rmwebsvc_ssn}*  The data the applicant entered for their Soc Sec # on the online application. |
| Vehicle | *{rmwebsvc_car}*  The data the applicant entered for their Vehicle on the online application. |
| User Defined Field | *{rmwebsvc_pudf_fieldname}*  The data the applicant entered for prospect-type user defined field (UDF) on the online application.  More Information  In order for the UDF web service scripting fields to contain data, the online application fields from which the script is pulling must be matched to the corresponding Rent Manager UDF.  *{rmwebsvc_pudf_driver's_license_photo}*  The data the applicant entered for the Driver's License Photo user defined field on the online application. |

### Tenant Scripts

Web service scripting functions for tenants are used to pull data for a primary tenant directly from a submitted online application.

More Information

Note that similar to other areas of Rent Manager where tenants and prospects have certain fields in common, a tenant web service field may provide data for the same field if the applicant is a prospect.

| Function | Description |
| --- | --- |
| Birthday | *{rmwebsvc_bdate}*  The data the applicant entered for their Birthday on the online application. |
| Default City | *{rmwebsvc_pcity}*  The data the applicant entered for their City on the online application. |
| Default Phone | *{rmwebsvc_phone_primary}*  The data the applicant entered for their Phone on the online application. |
| Default State | *{rmwebsvc_pstate}*  The data the applicant entered for their State on the online application. |
| Default Street 1 | *{rmwebsvc_pstreet1}*  The data the applicant entered for their Street1 on the online application. |
| Default Street 2 | *{rmwebsvc_pstreet2}*  The data the applicant entered for their Street2 on the online application. |
| Default ZIP | *{rmwebsvc_pzip}*  The data the applicant entered for their Postal Code on the online application. |
| Display Color | *{rmwebsvc_display}*  The data the applicant entered for their Display on the online application. |
| Email | *{rmwebsvc_email}*  The data the applicant entered for their Email on the online application. |
| Employer | *{rmwebsvc_employer}*  The data the applicant entered for their Employer on the online application. |
| First Name | *{rmwebsvc_fname}*  The data the applicant entered for their First Name on the online application. |
| Last Name | *{rmwebsvc_lname}*  The data the applicant entered for their Last Name on the online application. |
| License | *{rmwebsvc_license}*  The data the applicant entered for their License on the online application. |
| Move In Date | *{rmwebsvc_movein}*  The data the applicant entered for their Move In on the online application. |
| Move Out Date | *{rmwebsvc_moveout}*  The data the applicant entered for their Move Out on the online application. |
| Soc Sec # | *{rmwebsvc_ssn}*  The data the applicant entered for their Soc Sec # on the online application. |
| Vehicle | *{rmwebsvc_car}*  The data the applicant entered for their Vehicle on the online application. |
| User Defined Field | *{rmwebsvc_cudf_fieldname}*  The data the applicant entered for the tenant-type user defined field (UDF) on the online application.  More Information  In order for the UDF web service scripting fields to contain data, the online application fields from which the script is pulling must be matched to the corresponding Rent Manager UDF.  *{rmwebsvc_cudf_permission_to_send_texts}*  The data the applicant entered for the Permission to Send Texts user defined field on the online application. |

---
