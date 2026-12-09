# Rent Manager Script Classes

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Address Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Address.htm

This class examines address information. The class can be preceded by the Owner, Primary Owner, Tenant, Contact, Unit, Property, or Prospect class and can be followed by an address-level scripting function. Addresses are found on the entity's details page for all classes except the Contact class, which is found on the View Contacts page.

|  |  |
| --- | --- |
| Example | [Tenant().Address().FullAddress] |
| Result | Displays the tenant's full address marked as Default on the tenant's Addresses tile. |

|  |  |
| --- | --- |
| Example | [Property().Address().State] |
| Result | Displays the state of the property's address marked as Default on the property's Primary Address tile. |

### Class Parameter

This class can specify a single, optional parameter: a name or an index.

#### Name

Enter the label of the address type in quotes to specify that address in the script. This is the recommended method because if the order of the addresses is changed, the index values also change.

[Prospect.Address("Alternate").FullAddress]

Displays the prospect's address named Alternate.

#### Index

An index allows you to return information about a specific address on an account by using a number to identify each address listed. For example, if there are three addresses listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which address you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the address marked as Default.

Addresses are pulled from different locations for each unique parent class. The following table provides the location from which address information for each parent class is found.

| Class | Location |
| --- | --- |
| Owner | The Owner details page on the Addresses tile. |
| Tenant | The Tenant details page on the Addresses tile. |
| Contact | The View Contacts page in the Addresses section. |
| Unit | The Unit details page on the Addresses tile. |
| Property | The Property details page on the Addresses tile. |
| Prospect | The Prospect details page on the Addresses tile. |
| Vendor | The Vendor details page on the Addresses tile. |

[Tenant().Address(1).City]

Displays the address in the first address type listed on the tenant's account that is not checked as Default.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Warning

The following address functions display only if they are entered on the Address Details pop-up (which is accessed from all accounts by clicking Details in the Address tile):

- City
- City State Postal Code
- Postal Code
- State
- Street 1
- Street 2

| Function | Description |
| --- | --- |
| City | [Class().Address().City]  Displays the city of the default address for the specified class. |
| City State Postal Code | [Class().Address().CityStatePostalCode]  Displays the city, state, and postal code of the default address for the specified class. The output is formatted as displayed below:  Norwood, OH 45212 |
| Full Address | [Class().Address().FullAddress]  Displays the full default address for the specified class. The output is formatted as displayed below:  4600 Hawkins Lane Unit H-13 Norwood, OH 45212 |
| Is Default | [Class().Address().IsDefault]  The default output of this script is always 1, because Rent Manager always pulls the address marked Default. The exception is when a parameter for a different address is specified, in which case the output is 0. |
| Postal Code | [Class().Address().PostalCode]  Displays the postal code of the default address for the specified class. |
| State | [Class().Address().State]  Displays the state of the default address for the specified class. |
| Street 1 | [Class().Address().Street1]  Displays the first line of the street of the default address for the specified class. |
| Street 2 | [Class().Address().Street2]  Displays the second line of the street of the default address for the specified class. |
| Type | [Class().Address().Type]  Displays the address type Label for the default address for the specified class. |

---

## Asset Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Asset.htm

This class examines asset information and can be preceded by a parent class and followed by a scripting function. Functions in this class typically evaluate fields on the details page of the specified asset.

|  |  |
| --- | --- |
| Example | [Unit().Asset().Type] |
| Result | Displays the name of the asset type of the first asset linked to the unit, as shown on the Unit details page. |

|  |  |
| --- | --- |
| Example | [Tenant().Asset().ModelNumber] |
| Result | Displays the model number of the first asset in the tenant's lease list as shown on the asset's details page. |

### Class Parameters

A single, optional parameter can be specified: a name.

#### Name

Enter the Name of the asset, as entered on the asset's details page, in quotes, to specify that asset in the script.

More Information

An asset name should be specified to this class only when Asset is considered the parent class in a script, as shown in the example below.

[Asset("Dryer10").Type]

Displays the asset type for the asset named "Dryer10".

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Financial Property | [Asset().FinancialProperty.Function]  This class retrieves data about an asset's property selected to track financials. |
| Property | [Asset().Property().Function]  This class retrieves data about the property or the unit to which the asset is linked. |
| Unit | [Asset().Unit().Function]  This class retrieves data about the unit to which the asset is linked. |
| Vendor | [Asset().Vendor().Function]  This class retrieves data about the vendor to which the asset is linked. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Aggregate Chart Value | [Asset().AggregateChartValue()]  Displays asset-level financial data related to the selected asset based on the specified general ledger (GL) account number and field.  This scripting function must be used in conjunction with the Asset FillChart function. For more information, refer to Fill Chart Function (Script). |
| Asset ID | [Asset().AssetID]  Displays the system-generated identification number for the asset. This number does not otherwise display in Rent Manager. |
| Asset Image | [Class().Asset().AssetImage()]  Displays an image uploaded to the asset's Images tile. |
| Bathrooms | [Asset().Bathrooms]  Displays the number of bathrooms as entered on the asset's General tile, if the asset is a home-type asset. |
| Bedrooms | [Asset().Bedrooms]  Displays the number of bedrooms as entered on the asset's General tile, if the asset is a home-type asset. |
| Chart Value | [Asset().ChartValue()]  Displays the account data of the specified GL account number and its field.  This scripting function must be used in conjunction with the Asset FillChart function. For more information, refer to Fill Chart Function (Script). |
| Comment | [Asset().Comment]  Displays the text entered in the Comment tile of the Asset details page. |
| Current Location Property | [Asset().CurrentLocationProperty()]  Displays the property to which the asset is currently linked. |
| Current Location Unit | [Asset().CurrentLocationUnit()]  Displays the unit to which the asset is currently linked. |
| Current Status | [Asset().CurrentStatus()]  Displays the status currently assigned to the asset in the Asset Status History tile. |
| Dimensions | [Asset().Dimensions]  Displays the size of the asset. |
| Financial Property ID | [Asset().FinancialPropertyID]  Displays the system-generated ID of the property to which the asset's financials are tracked. |
| Financial Property Name | [Asset().FinancialPropertyName]  Displays the name of the property to which the asset's financials are tracked. |
| Financial Property Short Name | [Asset().FinancialPropertyShortName]  Displays the Short Name of the property to which the asset's financials are tracked. |
| Financial Unit ID | [Asset().FinancialUnitID]  Displays the system-generated ID of the unit to which the asset is linked. |
| History Count | [Asset().HistoryCount()]  Displays the total number of history/notes on the asset's History/Notes pop-up. |
| Image Count | [Asset().ImageCount()]  Displays the total number of images uploaded to the asset's Images tile. |
| Image URL | [Asset().ImageURL()]  Displays the URL address for a selected image uploaded to the asset's Images tile. |
| Image User Defined Field | [Asset().ImageUserDefinedField()]  Displays the image in the specified image UDF for the asset. |
| Is Allowed To Be Rented | [Asset().IsAllowedToBeRented]  Displays True if the asset has Allow asset to be rented checked on the General tile. Otherwise, displays False. |
| Is Home | [Asset().IsHome]  Displays True if asset type has Assets of this type are homes checked on the Asset Type Details pop-up. Otherwise, displays False. |
| Last Maintenance Date | [Asset().LastMaintenanceDate]  Displays the date on which maintenance was last performed on the asset according to the asset's History/Notes pop-up. |
| Lienholder | [Asset().Lienholder]  Displays the name of the financial institution that retains legal claim to the asset until the associated loan is paid off, as set on the asset's Purchase & Loan Information tile. |
| Loan Number | [Asset().LoanNumber]  Displays the issuer-assigned number that identifies the asset's associated loan, as set on the asset's Purchase & Loan Information tile. |
| Location History | [Asset().LocationHistory()]  Displays the current and past properties and units to which the asset is linked in the Asset Location tile. The output is formatted as displayed below: |
| Location History Count | [Asset().LocationHistoryCount()]  Displays the number of properties to which the asset is linked in the Asset Location tile. |
| Maintenance Period | [Asset().MaintenancePeriod]  Displays the Service Period for the asset's maintenance as entered in the asset's Warranty/Maintenance tile. |
| Manufacture Date | [Asset().ManufactureDate]  Displays the Manufacture date as entered on the asset's Details tile. |
| Manufacturer | [Asset().Manufacturer]  Displays the Manufacturer as specified on the asset's Details tile. |
| Manufacturer City | [Asset().ManufacturerCity]  Displays the city as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Comment | [Asset().ManufacturerComment]  Displays the Comment entered on the Asset Manufacturer Details page for the asset's associated manufacturer. |
| Manufacturer Email | [Asset().ManufacturerEmail]  Displays the Email entered on the Asset Manufacturer Details page for the asset's associated manufacturer. |
| Manufacturer Full Address | [Asset().ManufacturerFullAddress]  Displays the address entered in the  Address section of the Asset Manufacturer Details page. The output is formatted as displayed below:  6420 W. Allison Rd. Chandler, AZ 85226 |
| Manufacturer Phone | [Asset().ManufacturerPhone]  Displays the Phone number entered on the Asset Manufacturer Details page for the asset's associated manufacturer. |
| Manufacturer State | [Asset().ManufacturerState]  Displays the state as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Street | [Asset().ManufacturerStreet]  Displays the street as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Website | [Asset().ManufacturerWebsite]  Displays the Website entered on the Asset Manufacturer Details page for the asset's associated manufacturer. |
| Manufacturer Zip | [Asset().ManufacturerZip]  Displays the postal code as entered in the  Address section of the Asset Manufacturer Details page. |
| Market Rent | [Asset().MarketRent]  Displays the Market Rent as entered on the asset's General tile if the asset is rentable. |
| Model Number | [Asset().ModelNumber]  Displays the Model number as entered on the asset's Details tile. |
| Name | [Asset().Name]  Displays the Name as entered on the asset General tile. |
| Next Maintenance Date | [Asset().NextMaintenanceDate]  Displays the date of the Next Maintenance due for the asset, as shown on the asset's Warranty/Maintenance tile. |
| Note | [Asset().History().Note()]  Displays information about the most recent note on the asset's History/Notes tile. |
| Owner Name | [Asset().OwnerName]  Displays the name of the first owner listed on the asset's financial property Owners pop-up. |
| Purchase Date | [Asset().PurchaseDate]  Displays the Purchase Date as entered on the asset's Details tile. |
| Purchase Price | [Asset().PurchasePrice]  Displays the Purchase Price as entered on the asset's Details tile. |
| Rent | [Prospect.RentQuotes().Rent] Displays the dollar amount of the rent quote. |
| Sale Price | [Asset().SalePrice]  Displays the Sale Price as entered on the asset's Details tile. |
| Serial Number | [Asset().SerialNumber]  Displays the Serial Number as entered on the asset's Details tile. |
| Service Agreement | [Asset().ServiceAgreement]  Displays Yes if Service Agreement is checked on the asset's Warranty/Maintenance tile. Otherwise, No displays. |
| Service Agreement Expiration | [Asset().ServiceAgreementExpiration]  Displays the Service Expiration date as entered on the asset's Warranty/Maintenance tile. |
| Service End Date | [Asset().ServiceEndDate]  Displays the Service Life End date as entered on the asset's View Asset Locations pop-up. |
| Service Start Date | [Asset().ServiceStartDate]  Displays the Service Life Start date as entered on the asset's View Asset Locations pop-up. |
| Set History Filter | [Asset().SetHistoryFilter()]  This function is designed to filter the total collection of asset history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Square Footage | [Asset().SquareFootage]  Displays the Square Footage as entered on the asset's Details tile, if the asset is a home-type asset. |
| Status History | [Asset().StatusHistory()]  Displays the current and past statuses as listed on the asset's View Asset Status pop-up. |
| Status History Count | [Asset().StatusHistoryCount()]  Displays the number of current and past statuses as listed on the asset's View Asset Status pop-up. |
| Title Status | [Asset().TitleStatus]  Displays the current and past title statuses for the asset's title. |
| Title Status History | [Asset().TitleStatusHistory()]  Displays the number of current and past title statuses as entered on the asset's Details tile. |
| Track Financials | [Asset().TrackFinancials]  Displays True if Track Financials is checked on the asset's General tile; otherwise, False displays. |
| Type Description | [Asset().TypeDescription]  Displays the Description as entered on the Asset Type Details pop-up. |
| Type | [Asset().Type]  Displays the Type as entered on the asset's General tile. |
| User Defined Field | [Asset().UserDefinedField()]  Displays the value of the asset-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vendor Name | [Asset().VendorName]  Displays the Vendor as entered on the asset's Details tile. |
| Warranty Expiration Date | [Asset().WarrantyExpirationDate]  Displays the Warranty Expiration as entered on the asset's Warranty/Maintenance tile. |
| Warranty Info | [Asset().WarrantyInfo]  Displays the Warranty Information as entered on the asset's Warranty/Maintenance tile. |

---

## Contact by Type Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Contact-by-Type.htm

This class typically examines contacts assigned to the defined Type and can be followed by either a contact-level scripting function or another class associated with the contact. You must have Contact Types set up in Rent Manager to use this script because all of the information is drawn from the Contact Types page.

More Information

The ContactByType class is considered a child class of the Tenant class. If you wish to examine contact-type information for a prospect, you need to use the following syntax in prospect-type letters and reports:

[Tenant().ContactByType().Function]

|  |  |
| --- | --- |
| Example | [Tenant().ContactByType("Cosigner").PhoneNumber().FullNumber] |
| Result | Displays the full Default phone number of the tenant's first contact assigned the Cosigner contact type. |

### Class Parameter

A single parameter should be specified for this class: a name.

#### Name

Enter the name of the contact type to examine. Optionally, add an index to the name to further specify which of a contact type to examine. Index is a value that relates to the number of instances the same contact type appears in a list of contacts. If no index is passed, Rent Manager defaults to 0, which represents the first instance of the contact type in the list.

[Tenant().ContactByType("Caretaker").FullName]

Displays the full name of the tenant's first contact assigned the Caretaker contact type.

[Tenant().ContactByType("Caretaker,1").FullName]

Displays the full name of the tenant's first additional contact assigned the Caretaker contact type.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Tenant().ContactByType().Address().Function]  This class retrieves address data for a contact Type from the Addresses section on the View Contacts pop-up for the tenant account. |
| Phone Number | [Tenant().ContactByType.PhoneNumber().Function]  This class retrieves phone number data for a contact Type listed on the View Contacts pop-up for the tenant account. |
| Screening | [Tenant().ContactByType().Screening.Function]  This class retrieves screening data for a contact Type listed on the View Contacts pop-up for the tenant account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Age | [Tenant().ContactByType().Age]  Displays the age of the tenant contact based on the Birthday field. |
| Annual Income | [Tenant().ContactByType().AnnualIncome]  Displays the Annual Income of the tenant contact as entered on the View Contacts pop-up. |
| Birth Date | [Tenant().ContactByType().BirthDate]  Displays the tenant contact's Birthday as entered on the View Contacts pop-up. |
| Car | [Tenant().ContactByType().Car]  Displays the Vehicle as entered on the tenant contact's View Contacts pop-up. |
| Contact ID | [Tenant().ContactByType().ContactID]  Displays the system-generated identification number of the tenant contact. |
| Email | [Tenant().ContactByType().Email]  Displays the Email as entered on the tenant contact's View Contacts pop-up. |
| Employer | [Tenant().ContactByType().Employer]  Displays the Employer as entered on the tenant contact's View Contacts pop-up. |
| Federal Tax ID | [Tenant().ContactByType().FederalTaxID]  Displays the Soc Sec # on the tenant contact's View Contacts pop-up. |
| First Name | [Tenant().ContactByType().FirstName]  Displays the First Name as entered on the contact's View Contacts pop-up. |
| Full Name | [Class().ContactByType().FullName()]  Displays information from the specified contact type's View Contacts pop-up. |
| Greeting Name | [Tenant().ContactByType().GreetingName]  Displays the First Name and Last Name as entered on the specified contact type's View Contacts pop-up. |
| Image Path | [Tenant().ContactByType().ImagePath]  Displays the file path of the image uploaded to the specified contact type's View Contacts pop-up. |
| Is Primary | [Tenant().ContactByType().IsPrimary]  Displays 1 if the selected contact type is checked as Primary on the View Contacts pop-up. Otherwise, displays 0. |
| Last Name | [Tenant().ContactByType().LastName]  Displays the Last Name as entered on the specified contact type's View Contacts pop-up. |
| License | [Tenant().ContactByType().License]  Displays the License as entered on the specified contact type's View Contacts pop-up. |
| Middle Name | [Tenant().ContactByType().MiddleName]  Displays the Middle Name as entered on the specified contact type's View Contacts pop-up. |
| Show On Bill | [Tenant().ContactByType().ShowOnBill]  Displays 1 if Show On Statement/Labels is checked on the specified contact type's View Contacts pop-up. Otherwise, 0displays. |
| Type Description | [Tenant().ContactByType().TypeDescription]  Displays the Description as entered on the Contact Types Details pop-up. |
| Type Name | [Tenant().ContactByType().TypeName]  Displays the Type name selected on the specified contact type's View Contacts pop-up. |

---

## Contact Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Contact.htm

This class examines contacts on tenant, prospect, or vendor accounts. When this class is preceded by the Tenant, Prospect, or Vendor class, it can be followed either by a contact-level scripting function or another class associated with the contact. This class can also be preceded by the Owner class. However, these classes can only use a subset of the available functions.

|  |  |
| --- | --- |
| Example | [Tenant().Contact().Email] |
| Result | Displays the Email address of the first contact listed on the tenant's account. |

|  |  |
| --- | --- |
| Example | [Prospect().Contact().FirstName] |
| Result | Displays the First Name of the first contact listed on the prospect's account. |

|  |  |
| --- | --- |
| Example | [Prospect().Contact().IncomeVerification().Status] |
| Result | Displays the income verification Status for the first contact listed on the prospect's account. |

### Class Parameter

This class can be passed a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific contact on an account by using a number to identify each contact listed. For example, if there are three contacts listed on a tenant's account, they are referenced by indexes 0, 1, and 2. You can specify which contact you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first contact in the list.

More Information

An index can be specified only for the Contact class if it is preceded by the Tenant, Vendor, or Prospect class. If it is preceded by the Owner class, no index can be specified.

[Tenant().Contact(1).FirstName]

Displays the First Name of the second contact listed on the tenant's account.

[Tenant().Contact(2).LastName]

Display the Last Name of the third contact listed on the tenant's account.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

More Information

If the class is preceded by the Owner class, you can only follow with the PhoneNumber class.

| Class | Description |
| --- | --- |
| Address | [Class().Contact().Address().Function]  This class retrieves address data from the Addresses section on the View Contacts pop-up for the tenant or prospect account. |
| Income Verification | [Class().Contact().IncomeVerification().Function]  This class retrieves income verification data from a contact listed on the View Contacts pop-up for the tenant or prospect account. |
| Phone Number | [Class().Contact().PhoneNumber().Function]  This class retrieves phone number data for vendor or owner account, or from a contact listed on the View Contacts pop-up for the tenant or prospect account. |
| Screening | [Class().Contact().Screening.Function]  This class retrieves screening data for a contact listed on the View Contacts pop-up for the tenant or prospect account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

More Information

If you are using an owner-type letter template, the Contact class can either be followed by the PhoneNumber class or the Email function.

| Function | Description |
| --- | --- |
| Active | [Class().Contact().Active]  Displays whether the contact has Active checked on the View Contacts pop-up. The function displays True if the contact is active. Otherwise, False displays.  Warning  The Active function applies only when it is used with the Tenant or Prospect classes. |
| Address Count | [Class().Contact().AddressCount]  Displays the total number of addresses entered on the View Contacts pop-up. |
| Age | [Class().Contact().Age]  Displays the age of the contact based on the Birthday field. |
| Annual Income | [Class().Contact().AnnualIncome]  Displays the Annual Income of the contact as entered on the View Contacts pop-up. |
| Birth Date | [Class().Contact().BirthDate]  Displays the contact's Birthday as entered on the View Contacts pop-up. |
| Board Member Status | [Class().Contact().BoardMemberStatus()]  Displays whether or not the association board member is currently active, was active, or will be active. |
| Board Role | [Class().Contact().BoardRole()]  Displays the role of the association board member. |
| Board Term End | [Class().Contact().BoardTermEnd()]  Displays the term end date of the association board member. |
| Board Term Start | [Class().Contact().BoardTermStart()]  Displays the term start date of the association board member. |
| Car | [Class().Contact().Car]  Displays the Vehicle as entered on the contact's View Contacts pop-up. |
| Comment | [Class().Contact().Comment()]  Displays the text entered in the Comment section of the vendor's contact. |
| Committee Name | [Class().Contact().CommitteeName()]  Displays the name of the committee to which the contact was added. |
| Contact ID | [Class().Contact().ContactID]  Displays the system-generated identification number of the contact. |
| Email | [Class().Contact().Email]  Displays the Email as entered on the contact's View Contacts pop-up. |
| Employer | [Class().Contact().Employer]  Displays the Employer as entered on the contact's View Contacts pop-up. |
| Federal Tax ID | [Class().Contact().FederalTaxID]  Displays the Soc Sec# on the contact's View Contacts pop-up. |
| First Name | [Class().Contact().FirstName]  Displays the First Name as entered on the contact's View Contacts pop-up. |
| Full Name | [Class().Contact().FullName()]  Displays information from the contact's View Contacts pop-up. |
| Greeting Name | [Class().Contact().GreetingName]  Displays the First Name and Last Name as entered on the contact's View Contacts pop-up. |
| Image | [Class().Contact().Image(Contact.ImagePath)]  Displays the image uploaded to the contact's View Contacts pop-up. |
| Image Path | [Class().Contact().ImagePath]  Displays the file path of the image uploaded to the contact's View Contacts pop-up. |
| Image User Defined Field | [Class().Contact().ImageUserDefinedField()]  Displays the image in the specified image UDF for the contact. |
| Is Board Member | [Class().Contact().IsBoardMember()]  Displays whether or not the contact is an active association board member in Rent Manager 12. |
| Is Committee Member | [Class().Contact().IsCommitteeMember]  Displays whether or not the contact is an association committee member in Rent Manager 12. |
| Is Primary | [Class().Contact().IsPrimary]  Displays 1 if the contact is checked as Primary on the View Contacts pop-up. Otherwise, displays 0. |
| Last Name | [Class().Contact().LastName]  Displays the Last Name as entered on the contact's View Contacts pop-up. |
| License | [Class().Contact().License]  Displays the License number as entered on the contact's View Contacts pop-up. |
| Middle Name | [Class().Contact().MiddleName]  Displays the Middle Name as entered on the contact's View Contacts pop-up. |
| Name | [Class().Contact().Name]  Displays the Name as entered on the contact. |
| Phone Number Count | [Class().Contact().PhoneNumberCount]  Displays the total count of phone numbers as entered on contact's View Contacts pop-up. |
| Screening Count | [Class().Contact().ScreeningCount]  Displays the number of screening reports on the contact’s History/Notes pop-up. |
| Show On Bill | [Class().Contact().ShowOnBill]  Displays 1 if Show On Statement/Labels is checked on the contact's View Contacts pop-up. Otherwise, 0displays. |
| Type Description | [Class().Contact().TypeDescription]  Displays the Description as entered on the Contact Types Details pop-up. |
| Type Name | [Class().Contact().TypeName]  Displays the Type name selected on the contact's View Contacts pop-up. |
| User Defined Field | [Class().Contact().UserDefinedField()]  Displays the value of a contact-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Current User Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Current-User.htm

This class examines the user currently logged in to Rent Manager. It is preceded by the system class and can be followed by a scripting function associated with the user.

|  |  |
| --- | --- |
| Example | [System.CurrentUser.UserName] |
| Result | Displays the username of the user currently logged in to Rent Manager. |

|  |  |
| --- | --- |
| Example | [System.CurrentUser.UserDefinedField()] |
| Result | Displays the value of the specified user defined field for the user currently logged in to Rent Manager. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Image User Defined Field | [CurrentUser.ImageUserDefinedField()]  Displays the image in the specified image UDF for the current user. |
| User Defined Field | [System.CurrentUser.UserDefinedField()]  Displays the value of the user defined field (UDF) for the user currently logged in to Rent Manager. The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| User Full Name | [System.CurrentUser.UserFullName]  Displays the first and last name of the user currently logged in to Rent Manager. |
| User Name | [System.CurrentUser.UserName]  Displays the username of the user currently logged in to Rent Manager. |

---

## Eviction Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Evictions.htm

The Eviction class examines eviction process information on a tenant account and is preceded by the Tenant class.

|  |  |
| --- | --- |
| Example | [Tenant().Eviction().CurrentStage] |
| Result | Displays the stage of the first eviction process listed on the tenant's account. |

### Class Parameter

This class can be passed a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific eviction process on an account by using a number to identify each process listed. For example, if there are three eviction processes listed on a tenant's account, they are referenced by indexes 0, 1, and 2. You can specify which process you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the eviction process with the most recent Start Date.

[Tenant().Eviction(1).DateSentToAttorney]

Displays the date a notice was sent to your attorney indicating that the eviction process with the second most recent Start Date on the tenant's account was beginning.

[Tenant().Eviction(2).Outcome]

Displays the outcome of the eviction process with the third most recent Start Date on the tenant's account.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Case Number | [Tenant().Eviction().CaseNumber]  Displays the court-assigned number for the tenant's eviction case. |
| Close Date | [Tenant().Eviction().CloseDate]  Displays the date that the tenant's eviction case was resolved. |
| Court Date | [Tenant().Eviction().CourtDate]  Displays the date on which the tenant is due to appear in court to address the case. |
| Current Stage | [Tenant().Eviction().CurrentStage]  Displays the current step in the eviction workflow for a tenant's eviction process. For more information, refer to Eviction Workflow Setup. |
| Date Sent to Attorney | [Tenant().Eviction().DateSentToAttorney]  Displays the date notice was sent to your attorney that a tenant's eviction process was beginning. |
| Evicted | [Tenant().Eviction().Evicted]  Displays the category of process (Evicted or Not Evicted) represented by a tenant's eviction outcome. For more information, refer to Eviction Outcomes (Page). |
| Eviction Filed Date | [Tenant().Eviction().EvictionFiledDate]  Displays the date that a tenant's eviction case was filed with a court. |
| Eviction Reason | [Tenant().Eviction().EvictionReason]  Displays the reason that the tenant's eviction process began. For more information, refer to Eviction Reasons (Page). |
| History Count | [Tenant().Eviction().HistoryCount()]  Displays the number of history/note items for the tenant's eviction process based on the parameters selected. |
| Image User Defined Field | [Eviction.ImageUserDefinedField()]  Displays the image in the specified UDF for the eviction. |
| Judgment Amount | [Tenant().Eviction().JudgmentAmount]  Displays the balance the tenant owes after a judgment is rendered in court. |
| Last Stage Change Date | [Tenant().Eviction().LastStageChangeDate]  Displays the date that the eviction stage for a tenant's eviction process was updated by a user. |
| Lockout Date | [Tenant().Eviction().LockoutDate]  Displays the date after which the tenant is locked out of the unit by law enforcement. |
| Note | [Eviction().History().Note()]  Displays information about the most recent history/note item on the eviction's Eviction Notes tile. |
| Notice Date | [Tenant().Eviction().NoticeDate]  Displays the date on which an eviction notice was sent to the tenant. |
| Outcome | [Tenant().Eviction().Outcome]  Displays the court decision and resulting action against the tenant. |
| Set History Filter | [Tenant().Eviction().SetHistoryFilter()]  This function is designed to filter the total collection of eviction history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Start Date | [Tenant().Eviction().StartDate]  Displays the date on which the eviction process began for this tenant. |
| User Defined Field | [Tenant().Eviction().UserDefinedField()]  Displays the value of the eviction-type user defined field (UDF). The name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vacate Date | [Tenant().Eviction().VacateDate]  Displays the date by which the tenant must vacate the unit after a judgment is rendered in the eviction case. |
| Writ Date | [Tenant().Eviction().WritDate]  Displays the date that the eviction case was ruled in favor of the landlord, if applicable. |

---

## CAM Expense Adjustment Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Expense-Adjustment.htm

This class examines active (non-canceled) CAM expense adjustments for a tenant's lease. After declaring the Lease class, a CAM expense adjustment–level scripting function can be specified.

Most of the information retrieved by the scripting functions can be found on the adjustment's details pop-up for the CAM expense adjustment.

|  |  |
| --- | --- |
| Example | [Tenant().Lease().CAMExpenseAdjustment(1).GLAccount()] |
| Result | Displays the general ledger account selected on the second-listed CAM expense adjustment for the tenant's first-listed lease. |

### Class Parameter

A single, optional parameter can be specified for this class: an index.

#### Index

An index allows you to return information about a specific CAM expense adjustment on a tenant account by using a number to identify each adjustment listed for the specified lease in your script. For example, if there are three expense adjustments associated with a lease, they are referenced from oldest to newest with indexes 0, 1, and 2. If no index is specified, Rent Manager defaults to an index of 0, which represents the first expense adjustment added to the original lease.

More Information

For amortized CAM expense adjustments, each individual entry on the CAM Expense Adjustmentspage counts as its own, singular expense adjustment in scripting. For more information, refer to CAM Expense Adjustment Indexing.

[Tenant().Lease(1).CAMExpenseAdjustment().Reference()]

Displays the Reference # for the first-listed CAM expense adjustment of the tenant's second-listed lease.

[Tenant().Lease().CAMExpenseAdjustment(3).Type()]

Displays the Type of CAM expense adjustment (One-time or Amortization) for the fourth-listed adjustment of the tenant's first-listed lease.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

The following examples reflect the syntax that displays when you double-click the functions in the Insertable Fields section.

| Function | Description |
| --- | --- |
| Adjustment Amount | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentAmount()]  Displays the dollar amount in the Adj. Amount column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |
| Adjustment Date | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentDate()]  Displays the date in the Adj. Date column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |
| Adjustment List | [Tenant().Lease().CAMExpenseAdjustment().AdjustmentList()]  Displays a detailed list of all CAM expense adjustments applied to the lease, including the reference number, type, GL account, date, amount, and notes. |
| Count | [Tenant().Lease().CAMExpenseAdjustment().Count()]  Displays the number of CAM expense adjustments applied to the lease. |
| Final Date | [Tenant().Lease().CAMExpenseAdjustment().FinalDate()]  Examines the lease's first-listed adjustment on the CAM Expense Adjustments page. The data displayed varies depending on the adjustment's Type, as detailed below.  For one-time adjustments, displays the date in the Adj. Date field on the One-time Adjustment Details pop-up.  For amortized adjustments, displays the date in the Adjustment Date column for the last Period listed on the Amortization Details pop-up. |
| GL Account | [Tenant().Lease().CAMExpenseAdjustment().GLAccount()]  Displays the general ledger account in the GL Account column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |
| Internal Note | [Tenant().Lease().CAMExpenseAdjustment().InternalNote()]  Displays the text in the Internal Note column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |
| Periods | [Tenant().Lease().CAMExpenseAdjustment().Periods()]  Examines the lease's first-listed adjustment on the CAM Expense Adjustments page. The data displayed varies depending on the adjustment's Type, as detailed below.  For one-time adjustments, displays the output One-time.  For amortized adjustments, displays the number entered in the Periods field, followed by Months or Years depending on the selection in the Amortization Details pop-up (e.g., 3 Years, 6 Months). |
| Reference | [Tenant().Lease().CAMExpenseAdjustment().Reference()]  Displays the reference number in the Ref# column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |
| Set Adjustment Filter | [Tenant().Lease().CAMExpenseAdjustment().SetAdjustmentFilter()]  Removes any filters applied to CAM expense adjustments associated with the lease. Parameters can be used to establish filters for CAM expense adjustments in scripting. |
| Start Date | [Tenant().Lease().CAMExpenseAdjustment().StartDate()]  Examines the lease's first-listed adjustment on the CAM Expense Adjustments page.  For one-time adjustments, displays the date in the Adj. Date field on the One-time Adjustment Details pop-up.  For amortized adjustments, displays the date in the Start Date field on the Amortization Details pop-up. |
| Tenant Note | [Tenant().Lease().CAMExpenseAdjustment().TenantNote()]  Examines the lease's first-listed adjustment on the CAM Expense Adjustments page. Displays the text in the Tenant Note section in the details of the Note field on the Amortization Details pop-up. |
| Total Amount | [Tenant().Lease().CAMExpenseAdjustment().TotalAmount()]  Examines the lease's first-listed adjustment on the CAM Expense Adjustments page.  For one-time adjustments, displays the dollar amount in the Adj. Amount field on the One-time Adjustment Details pop-up.  For amortized adjustments, displays the dollar amount in the Total Amount field on the Amortization Details pop-up. |
| Type | [Tenant().Lease().CAMExpenseAdjustment().Type()]  Displays the type of adjustment (Amortization or One-time) in the Type column of the lease's first-listed adjustment on the CAM Expense Adjustments page. |

---

## Financial Property Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Financial-Property.htm

This class examines information specific to the property assigned to track financial and reporting activity for an asset. It is preceded by the Asset class or Home class and can be followed by a financial property-level scripting function or another class associated with the financial property.

|  |  |
| --- | --- |
| Example | [Asset().FinancialProperty.ManagerName] |
| Result | Displays the Manager of the asset's financial property. |

|  |  |
| --- | --- |
| Example | [Tenant().Home.FinancialProperty.OpenCharges()] |
| Result | Displays the total value of all open charges at the financial property of the tenant's home. |

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Class().FinancialProperty.Address().Function]  This class retrieves address data from the Primary Address tile on the Property details page for the financial property of the asset or home. |
| Owner | [Class().FinancialProperty.Owner().Function]  This class retrieves data about an owner for the financial property of the asset or home. |
| Ownership | [Class().FinancialProperty.Ownership().Function]  This class retrieves data from the Owners pop-up of the financial property. |
| Phone Number | [Class().FinancialProperty.PhoneNumber().Function]  This class retrieves phone number data for the financial property of the asset or home. |
| Primary Owner | [Class().FinancialProperty.PrimaryOwner.Function]  This class retrieves data about the owner on the Primary Owner summary card for the financial property. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Amount Charged | [Class().FinancialProperty.AmountCharged()]  Displays the total amount of charges posted on a specified date for the asset's financial property. |
| Amount Paid | [Class().FinancialProperty.AmountPaid()]  Displays the total amount paid by tenants at the asset's financial property for a specified date. |
| Apply Now URL | [Class().FinancialProperty.ApplyNowURL]  Displays the Apply Now URL at which an application can be submitted for the asset's financial property. |
| Asset Count | [Class().FinancialProperty.AssetCount]  Displays the total number of assets with the same financial property as the selected asset. |
| Asset List | [Class().FinancialProperty.AssetList]  Displays a list of asset names (separated by commas) with the same financial property as the selected asset. |
| Available Unit Count | [Class().FinancialProperty.AvailableUnitCount()]  Displays the total number of available units at the asset's financial property. |
| Available Unit List | [Class().FinancialProperty.AvailableUnitList()]  Displays a list of names (separated by commas) of every available unit at the asset's financial property. |
| Billing Name 1 | [Class().FinancialProperty.BillingName1]  Displays the Billing Name 1 field as entered on the Other Information tile for the asset's financial property. |
| Billing Name 2 | [Class().FinancialProperty.BillingName2]  Displays the Billing Name 2 field as entered on the Other Information tile for the asset's financial property. |
| Board Member List | [Class().FinancialProperty.BoardMemberList()]  Displays the full name of every board member at the asset's financial property. The output is formatted as displayed below:  Carl Branson Bridgett Hargitae Devin Lautner Bruce Shultz |
| Calculated Square Footage | [Class().FinancialProperty.CalculatedSquareFootage()]  Displays the total Square Footage of all active units at the asset's financial property. |
| Comment | [Class().FinancialProperty.Comment]  Displays the text entered in the Comments field of the asset's financial property Other Information tile. |
| Committee Member List | [Class().FinancialProperty.CommitteeMemberList()]  Displays the full name of every committee member at the asset's financial property. The output is formatted as displayed below:  Gemma Gates Erica Baddam Muhammad Abadi Jocelyn Jones |
| Current Tenant Count | [Class().FinancialProperty.CurrentTenantCount]  Displays the number of tenants currently occupying the asset's financial property. |
| Default Bank Name | [Class().FinancialProperty.DefaultBankName]  Displays the Default Bank selected on the asset's financial property Other Information tile. |
| Default Bank Number | [Class().FinancialProperty.DefaultBankNumber]  Displays the GL account number of the Default Bank selected on the property Other Information. |
| Default Service Issue User | [Class().FinancialProperty.DefaultServiceIssueUser]  Displays the user selected in the Assign Service Issues field on the asset's financial property Other Information. If <System Default> is selected, nothing displays. |
| Display Color | [Class().FinancialProperty.DisplayColor]  Displays the name of the color selected in the Display Color field of the financial property's General tile. |
| Display Color Code | [Class().FinancialProperty.DisplayColorCode]  Displays the hexadecimal code of the color selected in the Display Color field of the financial property's General tile. |
| Display Color ID | [Class().FinancialProperty.DisplayColorID]  Displays the internal Rent Manager color ID of the color selected in the Display Color field of the financial property's General tile. |
| Email | [Class().FinancialProperty.Email]  Displays the Email as entered on the asset's financial property General tile. |
| Fiscal Year End | [Class().FinancialProperty.FiscalYearEnd]  Displays the End date selected on the asset's financial property Fiscal Year tile. |
| Fiscal Year Start | [Class().FinancialProperty.FiscalYearStart]  Displays the Start date selected on the asset's financial property Fiscal Year tile. |
| Flat Fee | [Class().FinancialProperty.FlatFee]  Displays the Monthly Flat Fee as entered on the asset's financial property Fees Setup pop-up. |
| Image | [Class().FinancialProperty.Image(Property.LogoPath)]  Displays the image uploaded to the asset's financial property Property Logo tile. |
| Image Count | [Class().FinancialProperty.ImageCount()]  Displays the total number of images uploaded to the asset's financial property details page. |
| Image URL | [Class().FinancialProperty.ImageURL()]  Displays the URL address for a selected image uploaded to the asset's financial property details page. |
| Is Active | [Class().FinancialProperty.IsActive]  Displays True if Active is enabled on the asset's financial property General tile; otherwise, displays False. |
| Is Commercial | [Class().FinancialProperty.IsCommercial]  Displays True if the asset's financial property has Commercial as the selected property type on the General tile. Otherwise, False displays. |
| Is Property Level Online Listings | [Class().FinancialProperty.IsPropertyLevelOnlineListings]  Displays True if the Property Level Online Listings option on the asset's financial property Other Information tile is checked; otherwise, False displays. |
| Last Management Fee Post | [Class().FinancialProperty.LastManagementFeePost]  Displays the date of the most recent management fee posting, as shown on the asset's financial property Property Fee pop-up. |
| Last Posted | [Class().FinancialProperty.LastPosted]  Displays the most recent post date of recurring charges at the asset's financial property. |
| Logo Image URL | [Class().FinancialProperty.LogoImageURL]  Displays the URL address of the image uploaded to the asset's financial property Property Logo tile. |
| Logo Path | [Class().FinancialProperty.LogoPath]  Displays the file path of the image uploaded to the asset's financial property Property Logo tile. |
| Manager Name | [Class().FinancialProperty.ManagerName]  Displays the name of the Manager as entered on the asset's financial property General tile. |
| Market Rent | [Class().FinancialProperty.MarketRent()]  Displays the total amount of Market Rent for all units at the asset's financial property, as entered on each unit's View Market Rent pop-up. |
| Maximum Fee | [Class().FinancialProperty.MaximumFee]  Displays the Per Post Max Fee for advanced fee setups, the Monthly Max Fee for standard fee setups, or the Per Unit Max Fee for fee setups with the Post Per Unit option enabled, as listed on the asset's financial property Fees Setup pop-up. |
| Minimum Fee | [Class().FinancialProperty.MinimumFee]  Displays the Per Post Min Fee for advanced fee setups, the Monthly Min Fee for standard fee setups, or the Per Unit Max Fee for fee setups with the Post Per Unit option enabled, as listed on the asset's financial property Fees Setup pop-up. |
| Name | [Class().FinancialProperty.Name]  Displays the Full Name as entered on the asset's financial property General tile. |
| Occupancy Count | [Class().FinancialProperty.OccupancyCount()]  Displays the total number of contacts on the tenant's View Contacts pop-up for each tenant at the asset's financial property. |
| Occupied Unit Count | [Class().FinancialProperty.OccupiedUnitCount()]  Displays the total number of occupied units at the asset's financial property. |
| Occupied Unit List | [Class().FinancialProperty.OccupiedUnitList()]  Displays a list of all occupied units (separated by commas) at the asset's financial property. |
| One Month Only | [Class().FinancialProperty.OneMonthOnly]  Displays True if One Month Only is checked in the Per Day Options section on the property Late Fees pop-up. Otherwise, displays False. |
| Open Charges | [Class().FinancialProperty.OpenCharges()]  Displays the total value of all open charges at the asset's financial property. |
| Open Credits | [Class().FinancialProperty.OpenCredits()]  Displays the total value of all open credits at the asset's financial property. |
| Percent Net Income | [Class().FinancialProperty.PercentNetIncome]  Displays the value entered in the % of Net Income field on the asset's financial property Fees Setup pop-up. |
| Percent Total Income | [Class().FinancialProperty.PercentTotalIncome]  Displays the value entered in the % of Total Income field on the asset's financial property Fees Setup pop-up. |
| Property All Recurring Charges | [Class().FinancialProperty.PropertyAllRecurringCharges()]  Displays the total value of all recurring charges in effect for the current tenants of the asset's financial property. |
| Property ID | [Class().FinancialProperty.PropertyID]  Displays the system-generated ID number for the asset's financial property. |
| Property Image | [Class().FinancialProperty.PropertyImage]  Displays a selected image uploaded to the asset's financial property details page. |
| Property Recurring Charges | [Class().FinancialProperty.PropertyRecurringCharges()]  Displays the total value of property-level recurring charges, as specified on the asset's financial property View Recurring Charges pop-up. |
| Property Type | [Class().FinancialProperty.PropertyType]  Displays the Property Type as entered on the asset's financial property General tile. |
| Recurring Charge Posting Day | [Class().FinancialProperty.RecurringChargePostingDay]  Displays the Posting Day as entered on the asset's financial property Other Information tile. |
| Rent Charge Type | [Class().FinancialProperty.RentChargeType]  Displays the name of every Rent Charge Type selected on the asset's financial property Other Information tile. |
| Rented Square Footage | [Class().FinancialProperty.RentedSquareFootage()]  Displays the total Square Footage as entered on the unit Miscellaneous tile for of all rented units at the asset's financial property. |
| Security Deposit Charged | [Class().FinancialProperty.SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants associated with the asset's financial property. |
| Security Deposit Held | [Class().FinancialProperty.SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants associated with the asset's financial property. |
| Security Deposit Received | [Class().FinancialProperty.SecurityDepositReceived()]  Displays the total amount of security deposits paid by all tenants associated with the asset's financial property. |
| Security Deposit Refunded | [Class().FinancialProperty.SecurityDepositRefunded()]  Displays the total amount of security deposits refunded to tenants associated with the asset's financial property. |
| Short Name | [Class().FinancialProperty.ShortName]  Displays the Short Name as entered on the asset's financial property General tile. |
| Square Footage | [Class().FinancialProperty.SquareFootage]  Displays the Total Sq Ft as entered on the asset's financial property Other Information tile. |
| Tax ID | [Class().FinancialProperty.TaxID]  Displays the Property Tax ID as entered on the asset's financial property Other Information tile. |
| Tenant Count | [Class().FinancialProperty.TenantCount()]  Displays the total number of tenants associated with the asset's financial property. |
| Tenant List | [Class().FinancialProperty.TenantList]  Displays the full names of all current tenants, past tenants, prospects, and lost prospects associated with the asset's financial property. |
| Total Allocations | [Class().FinancialProperty.TotalAllocations()]  Displays the total value of paid allocations for all tenants associated with the asset's financial property. |
| Total Credits | [Class().FinancialProperty.TotalCredits()]  Displays the total amount of credits posted for all tenants associated with the asset's financial property. |
| Total Prepay Allocations | [Class().FinancialProperty.TotalPrepayAllocations()]  Displays the total value of prepayments and/or credits that are unapplied to charges at the asset's financial property. |
| Unit Count | [Class().FinancialProperty.UnitCount()]  Displays the total number of active and inactive units associated with the asset's financial property. |
| Unit List | [Class().FinancialProperty.UnitList()]  Displays the Name of every active and inactive unit associated with the asset's financial property. |
| Vacant Unit Count | [Class().FinancialProperty.VacantUnitCount()]  Displays the total number of vacant units associated with the asset's financial property. |
| Vacant Unit List | [Class().FinancialProperty.VacantUnitList()]  Displays the Name of every vacant unit associated with the asset's financial property. |

---

## Home Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Home.htm

This class examines home-type asset information. It is preceded by the Tenant or Property parent class and can be followed by the FinancialProperty subclass or a home-level scripting function. Functions in this class typically evaluate fields on the details page of the specified home-type asset.

More Information

If you are scripting an asset-type letter template, the letter template automatically examines whether or not the selected asset is a home-type asset when running scripts. For asset- and unit-type letters, you must either use the Asset class or leave the class blank. For example, to display the number of bathrooms in a home on an asset- or unit-type letter, you must enter [Asset.Bathrooms()] or [Bathrooms()], and not [Home.Bathrooms()] since using the Home class on asset- or unit-type letters outputs no data. For more information, refer to Asset Class (Script) and Unit Class (Script).

|  |  |
| --- | --- |
| Example | [Tenant().Home().CurrentLocationUnit] |
| Result | Displays the unit to which the tenant's home-type asset is currently linked on the asset's Asset Location tile. |

|  |  |
| --- | --- |
| Example | [Tenant().Home().Manufacturer] |
| Result | Displays the manufacturer of the tenant's home-type asset as listed on the asset's Details tile. |

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Financial Property | [Class().Home().FinancialProperty.Function]  This class retrieves data about the property selected to track the home's financials. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Bathrooms | [Class().Home().Bathrooms]  Displays the number of bathrooms as entered on the home-type asset's General tile. |
| Bedrooms | [Class().Home().Bedrooms]  Displays the number of bedrooms as entered on the home-type asset's General tile. |
| Comment | [Class().Home().Comment]  Displays the text entered in the Comment tile of the Asset details page for the home-type asset. |
| Current Location Property | [Class().Home().CurrentLocationProperty()]  Displays the property to which the home-type asset is currently linked. |
| Current Location Unit | [Class().Home().CurrentLocationUnit()]  Displays the unit to which the home-type asset is currently linked. |
| Current Status | [Class().Home().CurrentStatus()]  Displays the status currently assigned to the home-type asset in the Asset Status History tile. |
| Dimensions | [Class().Home().Dimensions]  Displays the size of the home. |
| Financial Property ID | [Class().Home().FinancialPropertyID]  Displays the system-generated ID of the property to which the home-type asset's financials are tracked. |
| Financial Property Name | [Class().Home().FinancialPropertyName]  Displays the name of the property to which the home-type asset's financials are tracked. |
| Financial Property Short Name | [Class().Home().FinancialPropertyShortName]  Displays the Short Name of the property to which the home-type asset's financials are tracked. |
| Financial Unit ID | [Class().Home().FinancialUnitID]  Displays the system-generated ID of the unit to which the home-type asset is linked. |
| History Count | [Class().Home().HistoryCount()]  Displays the total number of history/notes on the home-type asset's History/Notes pop-up. |
| Home ID | [Class().Home().HomeID]  Displays the system-generated ID of the home-type asset. |
| Home Image | [Class().Home().HomeImage()]  Displays a selected image uploaded to the home-type asset's details page. |
| Homeowner Status | [Class().Home().HomeownerStatus()]  Displays the current homeowner status of a home-type asset. |
| Homeowner Status Count | [Class().Home().HomeownerStatusCount()]  Displays the total number of homeowner statuses that were assigned to the home-type asset. |
| Homeowner Status List | [Class().Home().HomeownerStatusList()]  Displays a list of all homeowner statuses for the home-type asset. |
| Image Count | [Class().Home().ImageCount()]  Displays the total number of images uploaded to the home-type asset's Images tile. |
| Image URL | [Class().Home().ImageURL()]  Displays the URL address for a selected image uploaded to the home-type asset's Images tile. |
| Image User Defined Field | [Class().Home().ImageUserDefinedField()]  Displays the image in the specified image UDF for the home-type asset. |
| Is Allowed To Be Rented | [Class().Home().IsAllowedToBeRented]  Displays True if the home-type asset has Allow asset to be rented checked on the General tile. Otherwise, it displays False. |
| Is Home | [Class().Home().IsHome]  This function always display True. |
| Last Maintenance Date | [Class().Home().LastMaintenanceDate]  Displays the date on which maintenance was last performed on the home according to the home-type asset's History/Notes pop-up. |
| Location History | [Class().Home().LocationHistory()]  Displays the current and past properties and units to which the home-type asset is linked in the Asset Location tile. The output is formatted as displayed below: |
| Location History Count | [Class().Home().LocationHistoryCount()]  Displays the number of properties to which the home-type asset is linked in the Asset Location tile. |
| Maintenance Period | [Class().Home().MaintenancePeriod]  Displays the Service Period for the asset's maintenance as entered in the home-type asset's Warranty/Maintenance tile. |
| Manufacture Date | [Class().Home().ManufactureDate]  Displays the Manufacture date as entered on the home-type asset's Details tile. |
| Manufacturer | [Class().Home().Manufacturer]  Displays the Manufacturer as specified on the home-type asset's Details tile. |
| Manufacturer City | [Class().Home().ManufacturerCity]  Displays the city as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Comment | [Class().Home().ManufacturerComment]  Displays the Comment entered on the Asset Manufacturer Details page for the home-type asset's associated manufacturer. |
| Manufacturer Email | [Class().Home().ManufacturerEmail]  Displays the Email entered on the Asset Manufacturer Details page for the home-type asset's associated manufacturer. |
| Manufacturer Full Address | [Class().Home().ManufacturerFullAddress]  Displays the address entered in the  Address section of the Asset Manufacturer Details page. The output is formatted as displayed below:  6420 W. Allison Rd. Chandler, AZ 85226 |
| Manufacturer Phone | [Class().Home().ManufacturerPhone]  Displays the Phone number entered on the Asset Manufacturer Details page for the home-type asset's associated manufacturer. |
| Manufacturer State | [Class().Home().ManufacturerState]  Displays the state as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Street | [Class().Home().ManufacturerStreet]  Displays the street as entered in the  Address section of the Asset Manufacturer Details page. |
| Manufacturer Website | [Class().Home().ManufacturerWebsite]  Displays the Website entered on the Asset Manufacturer Details page for the home-type asset's associated manufacturer. |
| Manufacturer Zip | [Class().Home().ManufacturerZip]  Displays the postal code as entered in the  Address section of the Asset Manufacturer Details page. |
| Market Rent | [Class().Home().MarketRent]  Displays the Market Rent as entered on the home-type asset's General tile. |
| Model Number | [Class().Home().ModelNumber]  Displays the Model number as entered on the home-type asset's Details tile. |
| Name | [Class().Home().Name]  Displays the Name as entered on the home-type asset General tile. |
| Next Maintenance Date | [Class().Home().NextMaintenanceDate]  Displays the date of the Next Maintenance due for the home-type asset, as shown on the asset's Warranty/Maintenance tile. |
| Note | [Class().Home().History().Note()]  Displays information about the most recent note on the home-type asset's History/Notes tile. |
| Owner Name | [Class().Home().OwnerName]  Displays the name of the first owner listed on the home-type asset's financial property Owners pop-up. |
| Purchase Date | [Class().Home().PurchaseDate]  Displays the Purchase Date as entered on the home-type asset's Details tile. |
| Purchase Price | [Class().Home().PurchasePrice]  Displays the Purchase Price as entered on the home-type asset's Details tile. |
| Sale Price | [Class().Home().SalePrice]  Displays the Sale Price as entered on the home-type asset's Details tile. |
| Serial Number | [Class().Home().SerialNumber]  Displays the Serial Number as entered on the home-type asset's Details tile. |
| Service Agreement | [Class().Home().ServiceAgreement]  Displays Yes if Service Agreement is checked on the home-type asset's Warranty/Maintenance tile. Otherwise, No displays. |
| Service Agreement Expiration | [Class().Home().ServiceAgreementExpiration]  Displays the Service Expiration date as entered on the home-type asset's Warranty/Maintenance tile. |
| Service End Date | [Class().Home().ServiceEndDate]  Displays the Service Life End date as entered on the home-type asset's View Asset Locations pop-up. |
| Service Start Date | [Class().Home().ServiceStartDate]  Displays the Service Life Start as entered on the home-type asset's View Asset Locations pop-up. |
| Set History Filter | [Class().Home().SetHistoryFilter()]  This function is designed to filter the total collection of home-type asset history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Square Footage | [Class().Home().SquareFootage]  Displays the Square Footage as entered on the home-type asset's Details tile. |
| Status History | [Class().Home().StatusHistory()]  Displays the current and past statuses as listed on the home-type asset's View Asset Status pop-up. |
| Status History Count | [Class().Home().StatusHistoryCount()]  Displays the number of current and past statuses as listed on the home-type asset's View Asset Status pop-up. |
| Title Status | [Class().Home().TitleStatus]  Displays the current and past title statuses for the home's title. |
| Title Status History | [Class().Home().TitleStatusHistory()]  Displays the number of current and past title statuses as entered on the home-type asset's Details tile. |
| Track Financials | [Class().Home().TrackFinancials]  Displays True if Track Financials is checked on the home-type asset's General tile; otherwise, False displays. |
| Type Description | [Class().Home().TypeDescription]  Displays the Description as entered on the Asset Type Details pop-up. |
| Type | [Class().Home().Type]  Displays the Type as entered on the home-type asset's General tile. |
| User Defined Field | [Class().Home().UserDefinedField()]  Displays the value of the asset-type user defined field (UDF) for the home-type asset. The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vendor Name | [Class().Home().VendorName]  Displays the Vendor as entered on the home-type asset's Details tile. |
| Warranty Expiration Date | [Class().Home().WarrantyExpirationDate]  Displays the Warranty Expiration as entered on the home-type asset's Warranty/Maintenance tile. |
| Warranty Info | [Class().Home().WarrantyInfo]  Displays the Warranty Information as entered on the home-type asset's Warranty/Maintenance tile. |

---

## Income Verification Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Income-Verification.htm

The Income Verification class examines details on a contact's income verification request. It is preceded by the tenant- or prospect-level Contact class and can be followed by a scripting function associated with the verification request.

More Information

To use this feature, you must have a contract with AmRent and enter income verification credentials in system preferences. For more information, refer to Set Up Income and ID Verification.

|  |  |
| --- | --- |
| Example | [Tenant().Contact().IncomeVerification.ApplicantType] |
| Result | Displays the Applicant Type of the first contact on the tenant's income verification request. |

|  |  |
| --- | --- |
| Example | [Prospect().Contact(1).IncomeVerification.FullName] |
| Result | Displays the first and last name of the second contact on the prospect's income verification request. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

The following examples reflect the syntax that displays when you double-click the functions in the Insertable Fields section.

| Function | Description |
| --- | --- |
| Applicant Type | [Class().Contact().IncomeVerification.ApplicantType]  Displays the applicant type for the contact as listed in the income verification request. Possible values include: Applicant, Co-Applicant, Guarantor, Occupant, Partner, Primary, or Spouse. |
| Birth Date | [Class().Contact().IncomeVerification.BirthDate]  Displays the birth date in the associated income verification request for the specified contact. |
| City | [Class().Contact().IncomeVerification.City]  Displays the city in the associated income verification request for the specified contact's current address. |
| City State Postal Code | [Class().Contact().IncomeVerification.CityStatePostalCode]  Displays the city, state, and postal code in the associated income verification request for the specified contact's current address. The output is formatted as displayed below:  Norwood, OH 45212 |
| Email | [Class().Contact().IncomeVerification.Email]  Displays the Email as entered on the Run Income Verification pop-up. |
| First Name | [Class().Contact().IncomeVerification.FirstName]  Displays the first name in the associated income verification request for the specified contact. |
| Full Name | [Class().Contact().IncomeVerification.FullName]  Displays the first and last name in the associated income verification request for the specified contact. |
| Last Name | [Class().Contact().IncomeVerification.LastName]  Displays the last name in the associated income verification request for the specified contact. |
| Phone Number | [Class().Contact().IncomeVerification.PhoneNumber]  Displays the Phone Number as entered on the Run Income Verification pop-up. |
| Postal Code | [Class().Contact().IncomeVerification.PostalCode]  Displays the postal code in the associated income verification for the specified contact. |
| State | [Class().Contact().IncomeVerification.State]  Displays the two-letter state abbreviation in the associated income verification request for the specified contact. |
| Status | [Class().Contact().IncomeVerification.Status]  Displays the current Status of the income verification request for the specified contact. |
| Street | [Class().Contact().IncomeVerification.Street]  Displays the street in the associated income verification for the specified contact. |
| Submitted Date | [Class().Contact().IncomeVerification.SubmittedDate]  Displays the submitted date in the associated income verification for the specified contact. |

---

## Insurance Class (Scripting)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Insurance.htm

This class is preceded by the Lease class and provides functions for retrieving insurance information for tenant leases as well as manufactured home owners. You can view this information by going to the tenant's profile, and on the Leases tile, click and select a lease to view the lease's details. The insurance information is in the Insurance section of the lease's details.

More Information

In order for these scripting functions to display results, you must have the upgraded insurance integration from LeaseTrack. For more information, refer to LeaseTrack Insurance.

|  |  |
| --- | --- |
| Example | [Tenant().Lease(1).Insurance().EndDate] |
| Result | Displays the insurance End Date associated with the tenant's first additional lease. |

### Class Parameter

A single, optional parameter can be specified for this class: an index.

#### Index

An index allows you to return information about a specific insurance policy on an account by using a number to identify each policy listed. For example, if there are three insurance policies listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which policy you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first policy in the list.

[Tenant().Lease().Insurance(1).AdditionalInsured]

Displays the names of the Additional Insured individuals on the tenant's first additional insurance policy.

[Tenant().Lease().Insurance(2).Insurer]

Displays the name of the Insurer on the tenant's second additional insurance policy.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Additional Insured | [Tenant().Lease().Insurance().AdditionalInsured]  Displays a comma separated list containing the names entered as the Additional Insured on the insurance policy. |
| End Date | [Tenant()Lease().Insurance().EndDate]  Displays the End Date associated with the policy on the tenant's primary lease in the m/d/yyyy format. |
| Has Insurance | [Tenant().Lease().Insurance().HasInsurance]  If the tenant has an insurance policy associated with their account, the function displays True; otherwise, displays False. |
| Insurance Policy Count | [Tenant().Lease().Insurance().InsurancePolicyCount]  Displays the tenant's total number of active policies and policies with start dates that occur in the future. |
| Insurer | [Tenant().Lease().Insurance().Insurer]  Displays the name of the insurance provider associated with the policy on the tenant's primary lease. |
| Start Date | [Tenant().Lease().Insurance().StartDate]  Displays the Start Date associated with the policy on the tenant's primary lease in the m/d/yyyy format. |
| Type | [Tenant().Lease().Insurance().Type]  Displays the policy type (Master Policy or HO4) associated with the tenant's primary lease. |

---

## Job Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Job.htm

This class examines job information and can be followed by a job-level scripting function.

Related Preferences

In order to use the job costing tool in Rent Manager, Enable job costing must be checked in system preferences. For more information, refer to General Options (System Preferences).

|  |  |
| --- | --- |
| Example | [Job().EndDate] |
| Result | Displays the End Date entered on the job's details page in the General section. If no end date was specified, the function displays a blank. |

|  |  |
| --- | --- |
| Example | [Job().ShortName] |
| Result | Displays the Short Name entered on the job's details page. |

### Class Parameters

A single, optional parameter can be specified for this class: an ID.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the job's Create Date. This number does not display on any window but may be used in scripting. If no ID is specified, Rent Manager defaults to using the ID of the job selected before running the script.

Entering a distinct ID in this class parameter allows you to specify the job that the following function examines.

[Job(102).HistoryCount()]

Displays the number of history notes on the History/Notes pop-up of the job with the system-generated ID number of 102.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Aggregate Budget Value | [Job().AggregateBudgetValue()]  Displays job-level financial data related to the budget of the selected job.  This scripting function must be used in conjunction with the Job FillBudget function. For more information, refer to Fill Budget Function (Script). |
| Aggregate Chart Value | [Job().AggregateChartValue()]  Displays job-level financial data related to the selected job based on the specified general ledger (GL) account number and field.  This scripting function must be used in conjunction with the Job FillChart function. For more information, refer to Fill Chart Function (Script). |
| Budget Comment | [Job().BudgetComment]  Displays the Comment entered on the job's Budget pop-up. |
| Budget Value | [Job().BudgetValue()]  Displays the value entered on the job's Budget pop-up, based on the specified GL account number and field.  This scripting function must be used in conjunction with the Job FillBudget function. For more information, refer to Fill Budget Function (Script). |
| Chart Value | [Job().ChartValue()]  Displays the account data of the specified GL account number and its field.  This scripting function must be used in conjunction with the Job FillChart function. For more information, refer to Fill Chart Function (Script). |
| Description | [Job().Description]  Displays the text entered in the Description field of the job's General tile. |
| End Date | [Job().EndDate]  Displays the End Date entered on the job's General tile. If no end date was specified, the function displays nothing. |
| Expected End Date | [Job().ExpectedEndDate]  Displays the Expected End Date entered on the job's General tile. If no date was specified, the function displays nothing. |
| Fill Budget | [Job().FillBudget()]  Displays a collection of job-specific GL account data related to the job's budget.  This scripting function must be used in conjunction with the other Job BudgetValue functions. For more information, refer to Budget Value Function (Script). |
| Fill Chart | [Job().FillChart()]  Displays a collection of job-specific GL account data related to the job.  This scripting function must be used in conjunction with the other Job ChartValue functions. For more information, refer to Chart Value Function (Script) and Aggregate Chart Value Function (Script). |
| History Count | [Job().HistoryCount()]  Displays the total number of history/notes on the job's History/Notes pop-up. |
| Image User Defined Field | [Job().ImageUserDefinedField()]  Displays the image in the specified image UDF for the current job. |
| Is Active | [Job().IsActive]  Displays True if Active is checked on the job's General tile; otherwise, displays False. |
| Job Type | [Job().JobType]  Displays the name of the Job Type as selected on the job's General tile. |
| Link | [Job().Link]  Displays the name of the Property, Unit, or Asset selected in the job's Link tile. |
| Link Type | [Job().LinkType]  Displays the link type (Property, Unit, or Asset) selected in the job's Link tile. |
| Name | [Job().Name]  Displays the Name as entered on the job General tile. |
| Note | [Job().History().Note()]  Displays information about the most recent note on the job's History/Notes tile. |
| Set History Filter | [Job().SetHistoryFilter()]  This function is designed to filter the total collection of job history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Short Name | [Job().ShortName]  Displays Short Name as entered on the job's General tile. |
| Start Date | [Job().StartDate]  Displays the Start Date as entered on the job's General tile. If no start date was specified, the function displays nothing. |
| User Defined Field | [Job().UserDefinedField()]  Displays the value of the user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Lease Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Lease.htm

This class examines lease information on a tenant account and is preceded by the Tenant class. The class can be followed by either a lease-level scripting function or another class associated with the lease.

|  |  |
| --- | --- |
| Example | [Tenant().Lease().LastPaymentDate] |
| Result | Displays the date of the last payment linked to the first lease listed on the tenant's account. |

|  |  |
| --- | --- |
| Example | [Tenant().Lease().CAMExpenseAdjustment(1).GLAccount()] |
| Result | Displays the general ledger account selected on the second-listed CAM expense adjustment for the tenant's first-listed lease. |

### Class Parameter

This class can specify a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific lease on an account by using a number to identify each lease listed. For example, if there are three leases listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which lease you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first lease in the list.

[Tenant().Lease(1).Balance]

Displays the balance as of today of the first additional lease listed for the current tenant.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Asset | [Tenant().Lease().Asset().Function]  This class retrieves data about an asset specified in the tenant's lease. |
| CAM Expense Adjustment | [Tenant().Lease().CAMExpenseAdjustment().Function]  This class retrieves data on CAM expense adjustments made on a tenant's lease. |
| Insurance | [Tenant().Lease().Insurance().Function]  This class retrieves data on insurance information for tenant leases as well as manufactured home owners. |
| Property | [Tenant().Lease().Property().Function]  This class retrieves data from the Property details page for the property specified in the tenant's lease. |
| Renewal | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).Function]  This class retrieves data about a renewal of the tenant's lease. |
| Renewal Offer | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Function]  This class retrieves data about an offered renewal of the tenant's lease. |
| Unit | [Tenant().Lease().Unit().Function]  This class retrieves data from the Unit details page for the unit specified in the tenant's lease. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Balance | [Tenant().Lease().Balance()]  Displays the tenant's balance for the selected lease as of a specified date. |
| Charges List | [Tenant().Lease().ChargesList()]  Displays each charge linked to the tenant's specified lease within a specified date range. |
| Commercial User Defined Field | [Tenant.Lease.CommercialUserDefinedField()]  Displays the information in the specified UDF for the tenant's commercial lease. |
| Do Not Require Insurance | [Tenant().Lease().DoNotRequireInsurance()]  Displays whether or not the selected lease of the selected tenant account has the option Don't require insurance checked. This function outputs True if the option is checked and False if it is not. |
| Expected Move Out Date | [Tenant().Lease().ExpectedMoveOutDate]  Displays the Expected Move Out date on the selected lease of the tenant account. |
| Is Current | [Tenant().Lease().IsCurrent]  Displays whether the selected lease of the selected tenant account is current based on the Move In and Move Out dates. This function outputs True if there is a move in date but no move out date (or a move out date is in the future) and False in all other cases. |
| Is Future | [Tenant().Lease().IsFuture]  Displays whether the selected lease of the tenant account is in the future based on the Move In date entered on the Tenant details page. This function outputs True if there is a move in date in the future and False in all other cases. |
| Is Past | [Tenant().Lease().IsPast]  Displays whether the selected lease of the tenant account is in the past based on the Move Out date entered on the Tenant details page. This function outputs True if there is a move out date that has passed and False in all other cases. |
| Last Payment Amount | [Tenant().Lease().LastPaymentAmount]  Displays the amount of the last payment linked to the selected lease of the selected tenant. |
| Last Payment Date | [Tenant().Lease().LastPaymentDate]  Displays the date of the last payment linked to the selected lease of the selected tenant. |
| Lease End Date | [Tenant().Lease().LeaseEndDate]  Displays the Lease End date of the selected lease on the tenant's View Leases pop-up. |
| Lease ID | [Tenant().Lease().LeaseID]  Displays the internally generated lease ID for the selected lease of tenant. |
| Lease Renewal Count | [Tenant().Lease().LeaseRenewalCount]  Displays the number of renewals on a selected lease, including the very first lease, for the tenant. |
| Lease Renewal Offer Count | [Tenant().Lease().LeaseRenewalOfferCount]  Displays the number of renewal offers on a selected lease for the tenant. |
| Lease Sign Date | [Tenant().Lease().LeaseSignDate]  Displays the Lease Sign date on the selected lease for the tenant. |
| Lease Start Date | [Tenant().Lease().LeaseStartDate]  Displays the Lease Start date on the selected lease for the tenant. |
| Lease Term | [Tenant().Lease().LeaseTerm]  Displays the Lease Term entry for the selected lease on the tenant's View Leases pop-up. |
| Move In Date | [Tenant().Lease().MoveInDate]  Displays the Move In date of the selected lease on the tenant's View Leases pop-up. If the tenant is a guest with a short term rental reservation, the most recent Arrival date entered on the tenant's Reservations tile displays. |
| Move Out Date | [Tenant().Lease().MoveOutDate]  Displays the Move Out date of the selected lease on the tenant's View Leases pop-up. If the tenant is a guest with a short term rental reservation, the most recent Departure date entered on the tenant's Reservations tile displays. |
| Next Recurring Charge Change Date | [Tenant().Lease().NextRecurringChargeChangeDate()]  Displays the date of the next scheduled change to the recurring charge on the tenant's View Recurring Charges pop-up for the selected lease. Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The next recurring charge change date is one day after that recurring charge's To Date. |
| Oldest Active Charge Age | [Tenant().Lease().OldestActiveChargeAge]  Displays the age, in days, of the oldest unpaid charge for the selected lease on the tenant's account. |
| Open Charges Amount | [Tenant().Lease().OpenChargesAmount()]  Displays the total amount of open charges as listed on the tenant's View Transactions pop-up for the selected lease. |
| Open Charges List | [Tenant().Lease().OpenChargesList()]  Displays a list of each of open charge on the tenant's View Transactions pop-up for the selected lease. |
| Payments | [Tenant().Lease().Payments()]  Displays a list of payments made by the tenant for the selected lease. The function creates a separate line for each payment that includes the date and amount of each transaction. |
| Previous Recurring Charge Change Date | [Tenant().Lease().PreviousRecurringChargeChangeDate()]  Displays the date of the previous scheduled change to the recurring charge on the tenant's  View Recurring Charges pop-up for the selected lease. Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The next recurring charge change date is one day after that recurring charge's From Date. |
| Recurring Charge List | [Tenant().Lease().RecurringChargeList()]  Displays a list of all active recurring charges as listed on the tenant's View Recurring Charges pop-up for the specified lease. |
| Recurring Charges | [Tenant().Lease().RecurringCharges()]  Displays the total sum of active recurring charges as listed on the tenant's View Recurring Charges pop-up for the specified lease. |
| Rent Recurring Charges | [Tenant().Lease().RentRecurringCharges()]  Displays the total amount of active rent recurring charges as listed on the tenant's View Recurring Charges pop-up for the specified lease. Charge types that are designated as rent charges are specified for each property in the Rent Charge Type field on the property Other Information tile. |
| Sales | [Tenant().Lease().Sales()]  Displays the total sales Amount as entered on the Retail Sales pop-up of the commercial lease for the month immediately preceding the specified or calculated date. If no retail sales exist for that month, Rent Manager continues looking at prior month(s) until it finds a month with sales data. If none is found, it displays nothing.  Related Preferences  In order to track tenant retail sales, the Track tenant retail sales option must be enabled in Commercial (System Preferences). |
| Sales Month | [Tenant().Lease().SalesMonth()]  Displays the most recent month with data entered on the Retail Sales pop-up of the commercial lease immediately preceding the specified or calculated date.  Related Preferences  In order to track tenant retail sales, the Track tenant retail sales option must be enabled in Commercial (System Preferences). |
| Sales Year | [Tenant().Lease().SalesYear()]  Displays the year with data entered on the Retail Sales pop-up of the commercial lease immediately preceding the specified or calculated date.  Related Preferences  In order to track tenant retail sales, the Track tenant retail sales option must be enabled in Commercial (System Preferences). |
| Security Deposit Held | [Tenant().Lease().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for the tenant's selected lease. |
| Total Allocations | [Tenant().Lease().TotalAllocations()]  Displays the total value of paid allocations associated with a tenant's specified lease. |
| Total Charged | [Tenant().Lease().TotalCharged()]  Displays the total amount of charges posted to the lease for the selected tenant. |
| Total Credits | [Tenant().Lease().TotalCredits()]  Displays the total amount of credits posted to the lease for the selected tenant. |
| Total Payments | [Tenant().Lease().TotalPayments()]  Displays the total amount of payments received on selected charge types within a specified date range for the selected tenant lease. |
| Total Prepay Allocations | [Tenant().Lease().TotalPrepayAllocations()]  Displays the total value of prepayments and/or credits that are unapplied to charges at the specified tenant lease. |
| Transactions | [Tenant().Lease().Transactions()]  Displays each transaction linked to the selected lease of the selected tenant within a specified date range. Each transaction can be displayed on a separate line and shown as a string of one or more specified transaction data fields. If no fields are specified in the Format parameter, the results display by default the transaction date, description, and amount separated by tabs.  A new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the first lease listed for the current tenant displays, as shown below. |
| User Defined Field | [Tenant().Lease().UserDefinedField()]  Displays the value of the lease-type user defined field (UDF) defined. The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Loan Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Loan.htm

This class provides functions for retrieving data about a tenant's owner-financed loans. The class is preceded by the Tenant class and can be followed by a loan-level scripting function.

|  |  |
| --- | --- |
| Example | [Tenant().Loan().Principal] |
| Result | Displays the original principal of the tenant's oldest owner-financed loan. |

### Class Parameter

This class can specify a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific loan on an account by using a number system to identify each loan listed. For example, if there are three loans listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which loan you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first loan in the list.

More Information

If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant.

[Tenant().Loan().CurrentBalance]

Displays the current balance of the tenant's oldest loan.

[Tenant().Loan(Tenant.TenantLoanCount-1).CurrentBalance]

Displays the current balance of the tenant's most recent loan.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

The following examples reflect the syntax that displays when you double-click the functions in the Insertable Fields section.

| Function | Description |
| --- | --- |
| Adjusted Principal | [Tenant().Loan(Tenant.TenantLoanCount()-1).AdjustedPrincipal]  Displays—for the most recent preexisting loan that was established prior to being tracked and managed in Rent Manager 12—the outstanding remaining principal as it displays in the Adjusted Principal field in the loan’s scoreboard and when the loan is printed. |
| Adjusted Start Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).AdjustedStartDate]  Displays—for the most recent preexisting loan that was established prior to being tracked and managed in Rent Manager 12—the projected date of the first payment to be collected as it displays in the Adjusted Start Date field in the loan’s scoreboard and when the loan is printed. |
| Current Balance | [Tenant().Loan(Tenant.TenantLoanCount()-1).CurrentBalance()]  Displays the principal balance of the tenant's loan. |
| Days In Year Divisor | [Tenant().Loan(Tenant.TenantLoanCount()-1).DaysInYearDivisor]  Displays the number of days in a year used to calculate the daily interest of the tenant's loan. This value (360 or 365) is defined when the daily interest loan is created. If the loan is not a daily interest loan, the function outputs 0. |
| Image User Defined Field | [Tenant().Loan(Tenant.TenantLoanCount()-1).ImageUserDefinedField()]  Displays the image in the specified image UDF for the tenant's loan.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |
| Insurance Expiration Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).InsuranceExpirationDate]  Displays the Insurance Expiration date for the loan as entered on the General tile of the loan receivable's details page. |
| Interest Method | [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestMethod]  Displays the method used to calculate interest for the loan as shown on the Loans Receivable page. By default, some columns display only by using .  Possible values include: Principal Balance, Straight (straight amortization), and Daily. |
| Interest Paid | [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestPaid()]  Displays the interest paid during a specified date range for the tenant's loan. Any interest paid prior to the loan being tracked in Rent Manager 12 is not included in this total. |
| Interest Rate | [Tenant().Loan(Tenant.TenantLoanCount()-1).InterestRate()]  Displays the Current Interest Rate (%) on the loan's scoreboard in Rent Manager 12. |
| Is Defaulted | [Tenant().Loan(Tenant.TenantLoanCount()-1).IsDefaulted]  Displays True if the remainder of the loan was defaulted; otherwise, displays False. |
| Is Open | [Tenant().Loan(Tenant.TenantLoanCount()-1).IsOpen]  Displays True if the loan is open and False if it is closed. |
| Is Preexisting | [Tenant().Loan(Tenant.TenantLoanCount()-1).IsPreexisting]  Displays True if the loan was established prior to setup in Rent Manager and False if it was not. |
| Last Charge Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).LastChargeDate()]  Displays the date of the last posted recurring loan charges on the tenant's View Transactions pop-up. If there are no charges posted as of the specified date, the function returns nothing. |
| Last Preexisting Payment Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).LastPreexistingPaymentDate]  Displays the date of the last preexisting loan payment of the loan prior to setup in Rent Manager.  This function returns a value only if the preexisting loan uses the Daily Interest interest method. If the selected loan is not preexisting or uses another interest method, this function returns nothing. You can test for these values using the IsPreexisting and InterestMethod functions. |
| Loan ID | [Tenant().Loan(Tenant.TenantLoanCount()-1).LoanID]  Displays the internally generated loan ID for the tenant's loan. |
| Maturity Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).MaturityDate]  Displays the Maturity Date as listed on the loan receivable's details page on the scoreboard. |
| Notice Date | [Tenant().Lease().NoticeDate]  Displays the move out Notice date of the selected lease on the tenant's View Leases pop-up. |
| Origination Date | [Tenant().Loan(Tenant.TenantLoanCount()-1).OriginationDate]  Displays theOrigination Date as listed on the Loans Receivable page. |
| Other Charges Charge Amount | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeAmount]  Displays theAmount of a charge listed on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges. |
| Other Charges Charge Type | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeType]  Displays theCharge Type name for a charge listed on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges. |
| Other Charges Charge Type Description | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesChargeTypeDescription]  Displays the description of the charge type for a charge listed on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges. |
| Other Charges Comment | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesComment]  Displays theComment for a charge listed on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges. |
| Other Charges Count | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesCount]  Displays the number of charges listed on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges. |
| Other Charges List | [Tenant().Loan(Tenant.TenantLoanCount()-1).OtherChargesList()]  Displays the list of charges on the Other Charges pop-up. You can view this information on the loan receivable's details page by going to > Other Charges.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Tenant.TenantLoanCount()-1). This allows you to return data for the most recent loan created for the tenant. |
| Pay Off Amount | [Tenant().Loan(Tenant.TenantLoanCount()-1).PayOffAmount()]  Displays the total payoff amount based on payments received as of a specified date for the loan.  More Information  This function considers only payments received, and not the payments projected on the amortization schedule. |
| Payment Amount | [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentAmount()]  Displays the total payment amount for the specified payment number of the loan. This value displays in the Payment Due column as listed on the loan receivable's details page on the Amortization Schedule tile. |
| Payment Day | [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentDay]  Displays thePayment Day as listed on the loan receivable's details page on the General tile. |
| Payments Received | [Tenant().Loan(Tenant.TenantLoanCount()-1).PaymentsReceived()]  Displays the total loan payments received as of a specified date range for the loan. Payments received during the preexisting period of the loan prior to setup in Rent Manager are not included in this total. |
| Principal | [Tenant().Loan(Tenant.TenantLoanCount()-1).Principal]  Displays the Original Principal of the loan receivable. |
| Principal Paid | [Tenant().Loan(Tenant.TenantLoanCount()-1).PrincipalPaid()]  Displays the total of principal paid as of a specified date range for the loan based on actual payments received. Principal paid during the preexisting period of the loan prior to setup in Rent Manager is not included in this total. |
| Reference | [Tenant().Loan(Tenant.TenantLoanCount()-1).Reference]  Displays the unique Reference value as entered on the loan receivable's details page on the General tile. This value defaults to the Loan ID but may be edited. |
| Sale Amount | [Tenant().Loan(Tenant.TenantLoanCount()-1).SaleAmount]  Displays the Sale Amount as listed on the Loans Receivable page. |
| Starting Payment Number | [Tenant().Loan(Tenant.TenantLoanCount()-1).StartingPaymentNumber]  Displays the Starting Payment # for the loan receivable.  If the loan is preexisting, this function returns the number of the first payment collected using Rent Manager. If the loan is not preexisting, this function displays 0. |
| Term | [Tenant().Loan(Tenant.TenantLoanCount()-1).Term]  Displays the number of months in the Term as listed on the loan receivable's scoreboard. |
| Total Other Charges | [Tenant().Loan(Tenant.TenantLoanCount()-1).TotalOtherCharges()]  Displays the total amount of all charges listed in the loan's Loan Other Charges pop-up. |
| User Defined Field | [Tenant().Loan(Tenant.TenantLoanCount()-1).UserDefinedField()]  Displays the value of the loan-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Marketing Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Marketing.htm

This class examines data about property or unit marketing, such as online listing information. The class can be preceded by the Property class or the Unit class and can be followed by a marketing-level scripting function. Functions in this class typically evaluate fields on the Marketing Setup pop-up of the specified property or unit.

More Information

The parent class for Marketing functions must match the level in which online listings are enabled. For example, if you wanted to generate the Feed Type within a unit-type letter template for a unit with property marketing enabled, you would use the following script:

[Property().Marketing.FeedType]

To generate information for a unit when property-level marketing is enabled, Property must be the parent class.

|  |  |
| --- | --- |
| Example | [Property().Marketing.Laundry] |
| Result | Displays the selection(s), separated by commas, checked in the Laundry drop-down list on the property's Marketing Setup pop-up in the Features section. |

|  |  |
| --- | --- |
| Example | [Unit().Marketing.CompanyName] |
| Result | Displays the Company Info as entered on the unit's Marketing Setup pop-up in the Contact Information section. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Agent Email | [Class().Marketing.AgentEmail]  Displays the leasing agent's Email Address as entered in the Marketing Setup pop-up's Advanced Settings. |
| Agent First Name | [Class().Marketing.AgentFirstName]  Displays the leasing agent's First Name as entered in the Marketing Setup pop-up's Advanced Settings. |
| Agent Last Name | [Class().Marketing.AgentLastName]  Displays the leasing agent's Last Name as entered in the Marketing Setup pop-up's Advanced Settings. |
| Agent Phone | [Class().Marketing.AgentPhone]  Displays the leasing agent's Phone Number as entered in the Marketing Setup pop-up's Advanced Settings. |
| Company City | [Class().Marketing.CompanyCity]  Displays the company's City as entered on the Marketing Setup pop-up in the Contact Information section. |
| Company Info | [Class().Marketing.CompanyInfo]  Displays the Company Name as entered on the Marketing Setup pop-up in the Contact Information section. |
| Company State | [Class().Marketing.CompanyState]  Displays the company's State as entered on the Marketing Setup pop-up in the Contact Information section. |
| Company Street Address | [Class().Marketing.CompanyStreetAddress]  Displays the company's Street address as entered on the Marketing Setup pop-up in the Contact Information section. |
| Company Website | [Class().Marketing.CompanyWebsite]  Displays the Company Website as entered on the Marketing Setup pop-up in the Contact Information section. |
| Company ZIP | [Class().Marketing.CompanyZIP]  Displays the company's Postal Code as entered on the Marketing Setup pop-up in the Contact Information section. |
| Contact Email | [Class().Marketing.ContactEmail]  Displays the Contact Email as entered on the Marketing Setup tab in the Contact Information section. |
| Contact Phone | [Class().Marketing.ContactPhone]  Displays the Contact Phone as entered on the Marketing Setup pop-up in the Contact Information section. |
| Deposit Fees | [Class().Marketing.DepositFees]  Displays the security Deposit Fee(s) required for rental as entered on the Marketing Setup pop-up in the Listing Details section. |
| Feed Type | [Class().Marketing.FeedType]  Displays the Feed Type as entered in the Marketing Setup pop-up's Advanced Settings. |
| Image Count | [Class().Marketing.ImageCount()]  Displays the number of images assigned to the Images section. Only images associated with the image type(s) specified on the Marketing Setup pop-up in the Unit Images or Property Images drop-down list. |
| Image URL | [Class().Marketing.ImageURL()]  Displays the file path to the source file of the selected image on the Images section. Only images associated with the type(s) specified on the Marketing Setup pop-up in the Unit Images or Property Images drop-down list. |
| Images | [Class().Marketing.Images()]  Displays the image from the property or unit Images section. Only images of the type(s) specified on the Marketing Setup pop-up in the Unit Images or Property Images drop-down list are evaluated. |
| Incl. Utilities | [Class().Marketing.Incl.Utilities]  Displays the selection(s), separated by commas, checked in the Incl. Unities drop-down list on the Marketing Setup pop-up in the Features section. |
| Latitude Coordinate | [Class().Marketing.LatitudeCoordinate]  Displays the Latitude as entered in the Marketing Setup pop-up's Advanced Settings. |
| Laundry | [Class().Marketing.Laundry]  Displays the selection(s), separated by commas, checked in the Laundry drop-down list on the Marketing Setup pop-up in the Features section. |
| Lease Terms | [Class().Marketing.LeaseTerms]  Displays the selection(s), separated by commas, checked in the Lease Terms drop-down list on the Marketing Setup pop-up in the Listing Details section. |
| Listing URL | [Class().Marketing.ListingURL]  Displays the Listing URL as entered in the Marketing Setup pop-up's Advanced Settings. |
| Longitude Coordinate | [Class().Marketing.LongitudeCoordinate]  Displays the Longitude as entered in the Marketing Setup pop-up's Advanced Settings. |
| Marketing Description | [Class().Marketing.MarketingDescription]  Displays the text or value as entered on the Marketing Setup pop-up in the Marketing Description section. |
| Marketing Name | [Class().Marketing.MarketingName()]  Displays the Marketing Name as entered in the Marketing Setup pop-up's Advanced Settings. |
| Named Insured | [Tenant().Lease().Insurance().NamedInsured]  Displays the full name of the Named Insured associated with the policy on the tenant's primary lease. |
| Pets | [Class().Marketing.Pets]  Displays the selection(s), separated by commas, checked in the Pets drop-down list on the Marketing Setup pop-up in the Features section. |
| Price | [Class().Marketing.Price]  Displays Price as entered on the Marketing Setup pop-up in the Listing Details section. |
| Property Type | [Class().Marketing.PropertyType]  Displays the Property Type as entered in Marketing Setup pop-up's Advanced Settings. |
| Rental Classification | [Class().Marketing.RentalClassification]  Displays the Rental Classification as entered in the Marketing Setup pop-up's Advanced Settings. |
| Rental Type | [Class().Marketing.RentalType]  Displays the Rental Type as entered in the Marketing Setup pop-up's Advanced Settings. |
| Status | [Class().Marketing.Status]  Displays the selection in the Status field in Rent Manager. |
| Unit Number | [Class().Marketing.UnitNumber]  Displays the Unit Number as entered on the Marketing Setup pop-up in the Listing Details section. |
| Virtual Tour URL/ Filepath | [Class().Marketing.VirtualTourURL_Filepath]  Displays the Virtual Tour URL as entered in the Marketing Setup pop-up's Advanced Settings. |

---

## Owner Prospect Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Owner-Prospect.htm

This class examines owner prospect account information and can be followed by either an owner prospect–level scripting function or another class associated with the owner prospect.

|  |  |
| --- | --- |
| Example | [OwnerProspect().Address().PostalCode()] |
| Result | Displays the postal code of the address marked as Default for the owner prospect. |

|  |  |
| --- | --- |
| Example | [OwnerProspect().HistoryCount()] |
| Result | Displays the number of history items associated with the owner prospect. |

### Class Parameters

This class can be passed a single, optional parameter: an ID.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the account's creation date. This number does not display on any window but may be used within scripting. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Owner().OwnerProspectID] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

More Information

An ID may be passed to this class only when OwnerProspect is considered the parent class in a script as shown in the below example.

[OwnerProspect(252).Address().City]

Displays the city of the address checked Default for the owner prospect with the system-generated account ID number 252.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [OwnerProspect().Address().Function]  This class retrieves address data from the Addresses tile on the Owner Prospect details page. |
| Contact | [OwnerProspect().Contact().Function]  This class retrieves contact information for the owner prospect. |
| Owner | [OwnerProspect().Owner().Function]  This class retrieves data about an owner that was converted from an owner prospect. |
| Phone Number | [OwnerProspect().PhoneNumber().Function]  This class retrieves phone number data for the owner prospect. |
| Property | [OwnerProspect().Property().Function]  This class retrieves data from the Properties pop-up for the owner prospect account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Address Count | [OwnerProspect().AddressCount]  Displays the number of addresses entered on the Addresses tile for the owner prospect. |
| Application Date | [OwnerProspect().ApplicationDate]  Displays the Application Date entered into the Lead Information tile for the owner prospect. |
| Comment | [OwnerProspect().Comment]  Displays the text entered in the Comment tile of the Owner prospect details page. |
| Display Color | [OwnerProspect().DisplayColor]  Displays the name of the color selected in the Display Color field of the owner prospect's Miscellaneous tile. |
| Display Name | [OwnerProspect().DisplayName]  Displays the Display Name entered on the owner prospect's Account tile. |
| Email | [OwnerProspect().Email]  Displays the Email Address as entered on the owner prospect's Miscellaneous tile. |
| History Count | [OwnerProspect().HistoryCount()]  Displays the total number of history/notes on the prospect's History/Notes pop-up. |
| Image User Defined Field | [OwnerProspect().ImageUserDefinedField()]  Displays the image in the specified image UDF for the owner prospect. |
| Interest Level | [OwnerProspect().InterestLevel]  Displays the ranking from 1–10 (with 10 being the highest) to measure the level of interest that the owner prospect has in owning your property as entered on the owner prospect's Lead Information tile. |
| Lead Source | [OwnerProspect().LeadSource]  Displays the name of the marketing lead source as entered on the owner prospect's Lead Information tile. |
| Name | [OwnerProspect().Name]  Displays the Name as entered on the owner prospect Account tile. |
| Note | [OwnerProspect().History().Note()]  Displays information about the most recent note on the owner prospect's History/Notes tile. |
| Owner Prospect ID | [OwnerProspect().OwnerProspectID]  Displays the system-generated ID number for the owner prospect. |
| Phone Number Count | [OwnerProspect().PhoneNumberCount]  Displays the total count of phone numbers as entered on the owner prospect's Phone Numbers tile. |
| Property Count | [OwnerProspect().PropertyCount]  Displays the number of properties on the owner prospect's Properties pop-up. |
| Property List | [OwnerProspect().PropertyList]  Displays the list of properties (separated by commas) on the owner prospect's Properties pop-up. |
| Sales Rep | [OwnerProspect().SalesRep]  Displays the name of the Sales Representative as selected on the owner prospect's Lead Information tile. |
| Sales Rep Email | [OwnerProspect().SalesRepEmail]  Displays the email address of the sales representative selected on the prospect's Lead Information tile. The sales representative's email address is entered on the user's Contact Information tile. |
| Sales Rep Fax Number | [OwnerProspect().SalesRepFaxNumber]  Displays the fax number of the sales representative selected on the prospect's Lead Information tile. The sales representative's fax number is entered on the user's Contact Information tile. |
| Sales Rep Phone Number | [OwnerProspect().SalesRepPhoneNumber]  Displays the phone number of the sales representative selected on the prospect's Lead Information tile. The sales representative's phone number is entered on the user's Contact Information tile. |
| Set History Filter | [OwnerProspect().SetHistoryFilter()]  This function is designed to filter the total collection of owner prospect history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Status | [OwnerProspect().Status]  Displays the current Status as listed on the owner prospect's scoreboard. |
| Unit Count | [OwnerProspect().UnitCount()]  Displays the number of units at each property, as entered in the Unit Count column for each Property defined on the owner prospect Properties pop-up. |
| User Defined Field | [OwnerProspect().UserDefinedField()]  Displays the value of the owner prospect-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Owner Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Owner.htm

This class typically examines owner account information and can be followed by either an owner-level scripting function or another class associated with the owner.

|  |  |
| --- | --- |
| Example | [Owner().BankBalance()] |
| Result | Displays the total balance of the owner's bank account(s) as shown in the Balance field on the owner's scoreboard. |

|  |  |
| --- | --- |
| Example | [Owner().Address().FullAddress] |
| Result | Displays the full address of the owner's default address. |

|  |  |
| --- | --- |
| Example | [Owner().Contact().PhoneNumber().FullNumber] |
| Result | Displays the full number and extension of the owner's default phone number. |

### Class Parameters

This class can specify a single, optional parameter: an ID.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the account's creation date. This number does not display on any page but may be used within scripting. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Owner().OwnerID] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

[Owner(402).DisplayName]

Displays the Display Name of the owner with the system-generated ID of 402.

#### Index

An index allows you to return information about a specific owner by using a number to identify each owner listed. For example, if there are three owners listed, they are referenced by indexes 0, 1, and 2. You can specify which owner you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first owner added to the property.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Owner().Address().Function]  This class retrieves address data from the Addresses tile on the Owner details page. |
| Contact | [Owner().Contact().Function]  This class retrieves contact information for the owner. |
| Owner Prospect | [Owner().OwnerProspect().Function]  This class retrieves data about an owner who was converted from an owner prospect. |
| Ownership | [Owner().Ownership().Function]  This class retrieves data from the Ownership pop-up of the owner account. |
| Partner | [Owner().Partner().Function]  This class retrieves data about an owner who is a partner of the specified owner. |
| Phone Number | [Owner().Contact().PhoneNumber().Function]  This class retrieves phone number data for the owner. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Address Count | [Owner().AddressCount]  Displays the number of addresses entered on the owner's details page. |
| Balance | [Owner().Balance()]  Displays the owner's account balance as of a specified date. |
| Bank Balance | [Owner().BankBalance()]  Displays the total balance of the owner's bank account(s) as displayed in the Balance field on the owner's scoreboard. |
| Charges List | [Owner().ChargesList()]  Displays each charge linked to the selected owner within a specified date range. |
| Comment | [Owner().Comment]  Displays the text entered in the Comment tile of the Owner details page. |
| Contribution Account Name | [Owner().ContributionAccountName]  Displays the Contribution Account entered on the Owner details page. |
| Contribution Account Number | [Owner().ContributionAccountNumber]  Displays the GL account number for the owner's contribution account. |
| Display Name | [Owner().DisplayName]  Displays the Display Name entered on the owner's Generaltile. |
| Draw Account Name | [Owner().DrawAccountName]  Displays the Draw Account entered on the Owner details page. |
| Draw Account Number | [Owner().DrawAccountNumber]  Displays the GL account number for the owner's draw account. |
| History Count | [Owner().HistoryCount()]  Displays the total number of history/notes on the owner's History/Notes pop-up. |
| Image User Defined Field | [Owner().ImageUserDefinedField()]  Displays the image in the specified image UDF for the owner. |
| Last Pay Date | [Owner().LastPayDate]  Displays the date the owner was last paid as shown on the owner's Checkspop-up. |
| Name | [Owner().Name]  Displays the Name as entered on the owner General tile. |
| Note | [Owner().History().Note()]  Displays information about the most recent note on the owner's History/Notes tile. |
| Open Charges Amount | [Owner().OpenChargesAmount()]  Displays the total amount of open charges as listed on the owner's Management Company pop-up. |
| Open Charges List | [Owner().OpenChargesList()]  Displays a list of each of open charge on the owner's Management Company pop-up. |
| Owner ID | [Owner().OwnerID]  Displays the system-generated ID for the owner. |
| Owner Last Payment Amount | [Owner().OwnerLastPaymentAmount()]  Displays the dollar amount the owner was last paid as shown on the owner's Checks pop-up. |
| Ownership Count | [Owner().OwnershipCount]  Displays the total number of properties owned by the owner. |
| Ownership List | [Owner().OwnershipList]  Displays a list of short name(s) (separated by commas) for each of the owner's properties. |
| Partner Count | [Owner().PartnerCount]  Displays the number of unique partners the owner has across all their ownerships, as listed on each property's Owners pop-up. |
| Partner List | [Owner().PartnerList]  Displays a list of names (separated by commas) for each unique partners the owner has across all their ownerships, as listed on each property's Owners pop-up. The output is formatted as displayed below:  Emily Welsh, Clarkson Inc. |
| Payment Method | [Owner().PaymentMethod]  Displays the Payment Method entered on the owner's Miscellaneous tile. |
| Payments | [Owner().Payments()]  Displays a list of payments for the selected owner. The function creates a separate line for each payment that includes the charge type, name, and date the payment was posted to the owner's account. |
| Portal User Name | [Owner().PortalUserName]  Displays the Username for the owner's Owner Web Access account. |
| Security Deposit Charged | [Owner().SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants across all the owner's properties. |
| Security Deposit Held | [Owner().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants across all the owner's properties. |
| Security Deposit Received | [Owner().SecurityDepositReceived()]  Displays the total amount of all security deposits paid by all tenants across all the owner's properties. |
| Security Deposit Refunded | [Owner().SecurityDepositRefunded()]  Displays the total amount of all security deposits refunded to all tenants across all the owner's properties. |
| Set History Filter | [Owner().SetHistoryFilter()]  This function is designed to filter the total collection of owner history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Tax ID | [Owner().TaxID]  Displays the Tax ID as entered on the owner's General tile. |
| Total Charged | [Owner().TotalCharged()]  Displays the total amount of charges posted to the owner's Management Company pop-up. |
| Total Credits | [Owner().TotalCredits()]  Displays the total amount of credits posted to the owner's Management Company pop-up. |
| Total Payments | [Owner().TotalPayments()]  Displays the total amount of payments posted to the owner's Management Company pop-up. |
| Total Reserve | [Owner().TotalReserve()]  Displays the total Reserve amount as entered on the owner's Ownerships pop-up. |
| Transactions | [Owner().Transactions()]  Displays each transaction associated with the owner within a specified date range. Each transaction can be displayed on a separate line and shown as a string of one or more specified transaction data fields. If no fields are specified in the Format parameter, the results default to the transaction date, description, and amount separated by tabs.  A new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the current owner displays, as shown below. |
| User Defined Field | [Owner().UserDefinedField()]  Displays the value of the owner-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Ownership Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Ownership.htm

This class examines an owner's ownership as displayed on the Ownership page. It is preceded by the Owner, Financial Property, or Property classes and can be followed by either an ownership-level scripting function or another class associated with the ownership of the owner.

|  |  |
| --- | --- |
| Example | [Owner().Ownership().ContractFrom] |
| Result | Displays the date on which the contract starts for the first ownership listed on the Ownership page for the owner. |

|  |  |
| --- | --- |
| Example | [Property().Ownership().Reserve] |
| Result | Displays the reserve amount required for the ownership. |

### Class Parameter

This class can specify a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific ownership on an account by using a number to identify each ownership listed. For example, if there are three ownerships listed on a owner’s account, they are referenced by indexes 0, 1, and 2. You can specify which ownership you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first ownership in the list.

[Owner.Ownership(1).Reserve]

Displays the reserve amount required for the first additional ownership listed for the current owner.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Property | [Class().Ownership().Property().Function]  This class retrieves data about the Property listed on the Ownership pop-up for the owner account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Contract From | [Class().Ownership().ContractFrom]  Displays the date the owner became a client of the management company for the ownership. This corresponds to the Contract Start date on the owner Ownership pop-up. |
| Contract To | [Class().Ownership().ContractTo]  Displays the date the owner stopped being a client of the management company for the ownership. This corresponds to the Contract End date on the owner Ownership pop-up. |
| Owner Contract ID | [Class().Ownership().OwnerContractID]  Displays the system-generated contract ID number of the ownership. |
| Percentage Owned | [Class().Ownership().PercentageOwned]  Displays the percentage of ownership as entered on the owner's Ownership pop-up. |
| Reserve | [Class().Ownership().Reserve]  Displays the Reserve amount required for the ownership as listed on the owner's Ownership pop-up. |

---

## Partner Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Partner.htm

This class examines partner account information located on the owner Ownership page. It is preceded by the Owner class and can be followed by a partner-level scripting function or an other class associated with the partner.

|  |  |
| --- | --- |
| Example | [Owner().Partner().SecurityDepositHeld()] |
| Result | Displays the total amount of all security deposits currently held for all tenants across all the properties of the partner who shares ownership with the selected owner. |

### Class Parameter

This class can specify a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific partner on an owner account by using a number to identify each partner listed. For example, if there are three partners listed on a owner’s account, they are referenced by indexes 0, 1, and 2. You can specify which partner you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first partner in the list.

[Owner().Partner(1).PaymentMethod]

Displays the Payment Method of the first additional partner who shares ownership in the properties owned by the selected owner as entered on the owner's Miscellaneous tile.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Owner().Partner().Address().Function]  This class retrieves address data from the Addresses tile on the Owner details page for the owner's partner. |
| Contact | [Owner().Partner().Contact().Function]  This class retrieves contact information for the partner. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Payment Method | [Owner().Partner().PaymentMethod]  Displays the Payment Method entered on the owner's Miscellaneous tile for the partner who shares ownership in the properties. |
| Portal User Name | [Owner().Partner().PortalUserName]  Displays the Username for the owner partner's Owner Web Access account. |
| Security Deposit Charged | [Owner().Partner().SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants across all the properties of the partner who shares ownership with the selected owner. |
| Security Deposit Held | [Owner().Partner().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants across all the properties of the partner who shares ownership with the selected owner. |
| Security Deposit Received | [Owner().Partner().SecurityDepositReceived()]  Displays the total amount of all security deposits paid by all tenants across all the properties of the partner who shares ownership with the selected owner. |
| Security Deposit Refunded | [Owner().Partner().SecurityDepositRefunded()]  Displays the total amount of all security deposits refunded to all tenants across all the properties of the partner who shares ownership with the selected owner. |

---

## Pet Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Pet.htm

This class examines the pet(s) of tenants and prospects as displayed on their details page on the Petstile.

More Information

The Pet class is considered a child class of the Tenant class. If you wish to examine pet information for a prospect, you need to use the following syntax in prospect-type letters and reports:

[Tenant().Pet().Function]

|  |  |
| --- | --- |
| Example | [Tenant().Pet().Breed] |
| Result | Displays the breed of the first listed pet of the tenant. |

### Class Parameter

This class can specify a single, optional parameter: a pet type or an index.

#### Pet Type

Specify the Pet Type of the pet to examine as displayed on the tenant or prospect's details page on the Petstile.

[Tenant().Pet("Cat").Image()]

Displays the image on file of the tenant's first pet with the pet type of Cat.

#### Index

An index allows you to return information about a specific pet on an account by using a number to identify each pet listed. For example, if there are three pets listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which pet you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first pet listed on the tenant's account.

[Tenant().Pet(1).Breed]

Displays the breed of the first additional pet listed on the tenant or prospect's details page on the Petstile.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Age | [Tenant().Pet().Age]  Displays the Age of the pet entered on the tenant or prospect's details page on the Pets tile. |
| Breed | [Tenant().Pet().Breed]  Displays the Breed of the pet entered on the tenant or prospect's details page on the Pets tile. |
| Color | [Tenant().Pet().Color]  Displays the Color of the pet entered on the tenant or prospect's details page on the Pets tile. |
| Description | [Tenant().Pet().Description]  Displays the text entered in the Description field of the tenant's View Pets pop-up. |
| Image | [Tenant().Pet().Image()]  Displays the image uploaded to the tenant's *View Pets* pop-up. |
| Name | [Tenant().Pet().Name]  Displays the Name entered on the tenant or prospect's details page on the Pets tile. |
| Pet Type | [Tenant().Pet().PetType]  Displays the Pet Type entered on the tenant or prospect's details page on the Pets tile. |
| Size | [Tenant().Pet().Size]  Displays the Size entered on the tenant or prospect's details page on the Pets tile. |

---

## Phone Number Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Phone-Number.htm

This class provides functions for retrieving data about a phone number for a specified class. Phone numbers are found on the details pages for tenants, properties, units, owners, and vendors. Phone numbers for contacts are found on the View Contacts page of the tenant for whom they are contacts.

|  |  |
| --- | --- |
| Example | [Tenant().Contact(1).PhoneNumber().Number] |
| Result | Displays the Default phone number (excluding the extension) for the first additional contact of the tenant as listed on the tenant's View Contacts page. |

|  |  |
| --- | --- |
| Example | [Property().PhoneNumber().Type] |
| Result | Displays the Default phone number's type for the selected property as listed on the Property details page. |

### Class Parameter

This class can specify a single, optional parameter: a name or an index.

#### Name

Specify the name of the phone number type to examine.

[Prospect().Contact().PhoneNumber("Work").Extension]

Displays the extension defined for the phone number with the "Work" phone number type.

#### Index

An index allows you to return information about a specific phone number on an account by using a number to identify each phone number listed. For example, if there are three phone numbers listed on a contact’s account, they are referenced by indexes 0, 1, and 2. You can specify which phone number you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the phone number marked as Default.

More Information

Refer to Phone Number Indexing for a complete explanation of how phone numbers are indexed.

Phone numbers are pulled from different locations for each unique parent class. The following table provides the location from which phone number information for each parent class is found.

| Class | Location |
| --- | --- |
| Owner | The Owner details page on the Phone Numbers tile. |
| Tenant | The Tenant details page on the Phone Numbers tile. |
| Contact | The tenant's View Contacts page in the Phone Numbers section. |
| Property | The Property details page on the Phone Numbers tile. |
| Prospect | The Prospect details page on the Contacts tile. |
| Vendor | The Vendor details page on the Phone Numbers tile. |

[Tenant().Contact().PhoneNumber(1).Number]

Displays the tenant's first additional phone number as defined from the top of the Phone numbers section on the View Contacts page.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Extension | [Class().PhoneNumber().Extension]  Displays the extension of the phone number for the specified class. |
| Full Number | [Class().PhoneNumber().FullNumber]  Displays the full phone number (including the extension) for the specified class. |
| Is Default | [Class().PhoneNumber().IsDefault]  Displays 1 if the phone number is checked as Default; otherwise, 0 displays. |
| Is Text Ready | [Class().Contact().PhoneNumber().IsTextReady]  Displays 1 if the contact's the phone number has T (SMS/Text Ready) checked on the View Contacts pop-up. Otherwise, displays 0. |
| Number | [Class().PhoneNumber().Number]  Displays the phone number (excluding extension) for the specified class. |
| Type | [Class().PhoneNumber().Type]  Displays the phone number's type for the specified class. |

---

## Primary Owner Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Primary-Owner.htm

This class examines primary owner data on a property account. The primary owner is specified on the property's details page. The class is preceded by the Property class or Financial Property class and can be followed by a primary owner-level scripting function or another class associated with the primary owner.

|  |  |
| --- | --- |
| Example | [Property().PrimaryOwner.PaymentMethod] |
| Result | Displays the Payment Method of the primary owner on the owner's details page on the Miscellaneous tile. |

|  |  |
| --- | --- |
| Example | [Property().PrimaryOwner.PartnerCount] |
| Result | Displays the number of additional owners in the property's ownership. |

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Class().PrimaryOwner.Address().Function]  This class retrieves address data from the Addresses tile on the Owner details page for the primary owner. |
| Contact | [Class().PrimaryOwner.Contact().Function]  This class retrieves contact information for the primary owner. |
| Ownership | [Class().PrimaryOwner.Ownership().Function]  This class retrieves data about the Primary Owner listed on the Primary Owner summary card of the property. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Address Count | [Class().PrimaryOwner.AddressCount]  Displays the number of addresses entered on the details page for the primary owner. |
| Balance | [Class().PrimaryOwner.Balance()]  Displays the primary owner's account balance as of a specified date. |
| Bank Balance | [Class().PrimaryOwner.BankBalance()]  Displays the total balance of the primary owner's bank account(s) as displayed in the Balance field on the primary owner's scoreboard. |
| Charges List | [Class().PrimaryOwner.ChargesList()]  Displays each charge linked to the selected primary owner within a specified date range. |
| Comment | [Class().PrimaryOwner.Comment]  Displays the text entered in the Comment tile of the Owner details page for the primary owner. |
| Contribution Account Name | [Class().PrimaryOwner.ContributionAccountName]  Displays the Contribution Account entered on the Owner details page for the primary owner. |
| Contribution Account Number | [Class().PrimaryOwner.ContributionAccountNumber]  Displays the GL account number for the primary owner's contribution account. |
| Display Name | [Class().PrimaryOwner.DisplayName]  Displays the Display Name entered on the primary owner's Generaltile. |
| Draw Account Name | [Class().PrimaryOwner.DrawAccountName]  Displays the Draw Account entered on the Owner details page for the primary owner. |
| Draw Account Number | [Class().PrimaryOwner.DrawAccountNumber]  Displays the GL account number for the primary owner's draw account. |
| Image User Defined Field | [Property().PrimaryOwner.ImageUserDefinedField()]  Displays the image in the specified image UDF for the property's primary owner. |
| Last Pay Date | [Class().PrimaryOwner.LastPayDate]  Displays the date the primary owner was last paid as shown on the primary owner's Checks pop-up. |
| Name | [Class().PrimaryOwner.Name]  Displays the Name as entered on the primary owner's General tile. |
| Open Charges Amount | [Class().PrimaryOwner.OpenChargesAmount()]  Displays the total amount of open charges as listed on the primary owner's Management Company pop-up. |
| Open Charges List | [Class().PrimaryOwner.OpenChargesList()]  Displays a list of each of open charge on the primary owner's Management Company pop-up. |
| Owner ID | [Class().PrimaryOwner.OwnerID]  Displays the system-generated ID for the primary owner. |
| Owner Last Payment Amount | [Class().PrimaryOwner.OwnerLastPaymentAmount()]  Displays the dollar amount the owner was last paid as shown on the primary owner's Checks pop-up. |
| Partner Count | [Class().PrimaryOwner.PartnerCount]  Displays the number of unique partners the primary owner has across all their ownerships, as listed on each property's Owners pop-up. |
| Partner List | [Class().PrimaryOwner.PartnerList]  Displays a list of names (separated by commas) for each unique partners the primary owner has across all their ownerships, as listed on each property's Owners pop-up. The output is formatted as displayed below:  Emily Welsh, Clarkson Inc. |
| Payment Method | [Class().PrimaryOwner.PaymentMethod]  Displays the Payment Method entered on the primary owner's Miscellaneous tile. |
| Payments | [Class().PrimaryOwner.Payments()]  Displays a list of payments for the selected primary owner. The function creates a separate line for each payment that includes the charge type, name, and date the payment was posted to the primary owner's account. |
| Portal User Name | [Class().PrimaryOwner.PortalUserName]  Displays the Username for the primary owner's Owner Web Access account. |
| Security Deposit Charged | [Class().PrimaryOwner.SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants across all the primary owner's properties. |
| Security Deposit Held | [Class().PrimaryOwner.SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants across all the primary owner's properties. |
| Security Deposit Received | [Class().PrimaryOwner.SecurityDepositReceived()]  Displays the total amount of all security deposits paid by all tenants across all the primary owner's properties. |
| Security Deposit Refunded | [Class().PrimaryOwner.SecurityDepositRefunded()]  Displays the total amount of all security deposits refunded to all tenants across all the primary owner's properties. |
| Tax ID | [Class().PrimaryOwner.TaxID]  Displays the Tax ID as entered on the primary owner's General tile. |
| Total Charged | [Class().PrimaryOwner.TotalCharged()]  Displays the total amount of charges posted to the primary owner's Management Company pop-up. |
| Total Credits | [Class().PrimaryOwner.TotalCredits()]  Displays the total amount of credits posted to the primary owner's Management Company pop-up. |
| Total Payments | [Class().PrimaryOwner.TotalPayments()]  Displays the total amount of payments posted to the primary owner's Management Company pop-up. |
| Total Reserve | [Class().PrimaryOwner.TotalReserve()]  Displays the total Reserve amount as entered on the primary owner's Ownerships pop-up. |
| Transactions | [Class().PrimaryOwner.Transactions()]  Displays each transaction associated with the owner within a specified date range. Each transaction can be displayed on a separate line and shown as a string of one or more specified transaction data fields. If no fields are specified in the Format parameter, the results default to the transaction date, description, and amount separated by tabs.  A new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the primary owner displays, as shown below. |
| User Defined Field | [Class().PrimaryOwner.UserDefinedField()]  Displays the value of the specified owner-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Property Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Property.htm

This class retrieves data about the properties you have entered for the property in Rent Manager and can be followed by either a property-level scripting function or another class associated with the property.

|  |  |
| --- | --- |
| Example | [Tenant().Property().Email] |
| Result | Displays the email address for the tenant's default property as listed on the Property details page in the General tile. |

|  |  |
| --- | --- |
| Example | [Property().Address().State] |
| Result | Displays the state of the property address marked as Default on the Property details page in the Primary Address tile. |

More Information

To examine information for your management company's property, replace the Property class with the ManagementCompany class. It can be utilized in any template type and followed by either a property-level scripting function or another class associated with the property designated as the management company in Management Company (System Preferences).

The following are examples of this class in scripts:

[Tenant().ManagementCompany.Address().CityStatePostalCode]

Displays the city, state, and postal code of the address marked as Default for the management company's property.

[Owner().ManagementCompany.DefaultBankName]

Displays the name of the default bank for the management company's property as entered on the property Other Information tile.

### Class Parameters

A single, optional parameter may be specified for this class: an ID or index.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the account Create Date. This number does not display on any window but may be used within scripting. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Property().PropertyID] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

[Property(30).ManagerName]

Displays the Manager entered for the property with the ID of 30.

#### Index

An index allows you to return information about a specific property on an account by using a number to identify each property listed. For example, if there are three properties listed on an owner’s account, they are referenced by indexes 0, 1, and 2. You can specify which property you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first property in the list.

[OwnerProspect.Property(1).Name]

Displays the name of the first additional property of the selected owner prospect.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Property().Address().Function]  This class retrieves address data from the Primary Address tile on the Property details page. |
| Asset | [Property().Asset().Function]  This class retrieves data about assets assigned to the property. |
| Home | [Property().Home().Function]  This class retrieves data about assets designated as homes for the property. |
| Marketing | [Property().Marketing.Function]  This class retrieves data from the property's Marketing Setup pop-up. |
| Owner | [Property().Owner().Function]  This class retrieves data about an owner of the property. |
| Ownership | [Property().Ownership().Function]  This class retrieves data from the Owners pop-up for the property. |
| Phone Number | [Property().PhoneNumber().Function]  This class retrieves phone number data for the property. |
| Primary Owner | [Property().PrimaryOwner.Function]  This class retrieves data about the owner listed on the Primary Owner summary card for the property. |
| Service Manager | [Property().ServiceManager().Function]  This class retrieves data from issues linked to a property. |
| Tenant | [Property().Tenant().Function]  This class retrieves data about past, current, and future tenants of the property. |
| Unit | [Property().Unit().Function]  This class retrieves data about a unit at the property. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Address Count | [Property().AddressCount]  Displays the total number of addresses listed for the property. |
| Aggregate Budget Value | [Property().AggregateBudgetValue()]  Displays property-level financial data related to the budget of the selected property.  This scripting function must be used in conjunction with the Property FillBudget function. For more information, refer to Fill Budget Function (Script). |
| Aggregate Chart Value | [Property().AggregateChartValue()]  Displays property-level financial data related to the selected property based on the specified field.  This scripting function must be used in conjunction with the Property FillChart function. For more information, refer to Fill Chart Function (Script). |
| Amenities Count | [Property().AmenitiesCount]  Displays the total number of checked amenities available at the property. |
| Amenities List | [Property().AmenitiesList]  Displays a list of amenities (separated by commas) available at the property. |
| Amenity | [Property().Amenity()]  Displays the name of the first checked amenity available at the property. |
| Amount Charged | [Property().AmountCharged()]  Displays the total amount of charges posted on a specified date for the property. |
| Amount Paid | [Property().AmountPaid()]  Displays the total amount paid by tenants at property for a specified date. |
| Apply Now URL | [Property().ApplyNowURL]  Displays the Apply Now URL at which an application can be submitted for the property. |
| Asset Count | [Property().AssetCount]  Displays the number of assets assigned to the property. |
| Asset List | [Property().AssetList]  Displays a list of asset names (separated by commas) assigned to the property. |
| Available Unit Count | [Property().AvailableUnitCount()]  Displays the total number of available units at the property. |
| Available Unit List | [Property().AvailableUnitList()]  Displays a list of names (separated by commas) of every available unit at the property. |
| Billing Name 1 | [Property().BillingName1]  Displays the Billing Name 1 field as entered on the Other Information tile for the property. |
| Billing Name 2 | [Property().BillingName2]  Displays the Billing Name 2 field as entered on the Other Information tile for the property. |
| Board Member List | [Property().BoardMemberList()]  Displays the full name of every board member at an association-type property. The output is formatted as displayed below:  Carl Branson Bridgett Hargitae Devin Lautner Bruce Shultz |
| Budget Comment | [Property().BudgetComment()]  Displays the comment entered for a cell on the Budget pop-up for the property, based on the specified GL account number and field. |
| Budget Value | [Property().BudgetValue()]  Displays the value entered for a cell on the Budget pop-up for the property, based on the specified GL account number and field.  This scripting function must be used in conjunction with the Property FillBudget function. For more information, refer to Fill Budget Function (Script). |
| Calculated Square Footage | [Property().CalculatedSquareFootage()]  Displays the total Square Footage of all active units at the property. |
| Chart Value | [Property().ChartValue()]  Displays the account data of the specified GL account number and its field.  This scripting function must be used in conjunction with the Property FillChart function. For more information, refer to Fill Chart Function (Script). |
| Comment | [Property().Comment]  Displays the text entered in the Comments field of the property Other Information tile. |
| Committee Member List | [Property().CommitteeMemberList()]  Displays the full name of every committee member at an association-type property. The output is formatted as displayed below:  Gemma Gates Erica Baddam Muhammad Abadi Jocelyn Jones |
| Current Tenant Count | [Property().CurrentTenantCount]  Displays the number of tenants currently occupying the property. |
| Default Bank Name | [Property().DefaultBankName]  Displays the Default Bank entered on the property Other Information tile. |
| Default Bank Number | [Property().DefaultBankNumber]  Displays the GL account number of the Default Bank selected on the property Other Information. |
| Default Service Issue User | [Property().DefaultServiceIssueUser]  Displays the user selected in the Assign Service Issues field on the property Other Information. If <System Default> is selected, nothing displays. |
| Display Color | [Property().DisplayColor]  Displays the name of the color selected in the Display Color field of the property's General tile. |
| Display Color Code | [Property().DisplayColorCode]  Displays the hexadecimal code of the color selected in the Display Color field of the property's General tile. |
| Display Color ID | [Property().DisplayColorID]  Displays the internal Rent Manager color ID of the color selected in the Display Color field of the property's General tile. |
| Email | [Property.Email]  Displays the Email as entered on the property General tile. |
| ePay Bank Account Name | [Property().EpayBankAccountName]  Displays the name of the Bank Account selected on the property ePay Settings pop-up. |
| ePay Fee Charge Type | [Property().EpayFeeChargeType]  Displays the name of the Fee Type selected on the property ePay Settings pop-up. |
| ePay Merchant ID | [Property().EpayMerchantID]  Displays the account identifier provided by Zego as entered on the System Preferences: ePay General page. |
| ePay Warning Limit | [Property().EpayWarningLimit]  Displays the amount entered in the ePay Warning Limit field on the property ePay Settings pop-up. |
| Exclude Holidays | [Property().ExcludeHolidays]  Displays True if Exclude Holidays is checked on the property's Late Fees pop-up; otherwise, displays False. |
| Exclude Weekends | [Property().ExcludeWeekends]  Displays True if Exclude Weekends is checked on the property's Late Fees pop-up; otherwise, displays False. |
| Fill Budget | [Property().FillBudget()]  Displays a collection of property-specific GL account data related to the property budget.  This must be used in conjunction with the other Property BudgetValue functions. For more information, refer to Budget Value Function (Script). |
| Fill Chart | [Property().FillChart()]  Displays a collection of property-specific GL account data related to the job.  This scripting function must be used in conjunction with the other Property ChartValue functions. For more information, refer to Chart Value Function (Script) and Aggregate Chart Value Function (Script). |
| Fiscal Year End | [Property().FiscalYearEnd]  Displays the End date selected on the property Fiscal Year tile. |
| Fiscal Year Start | [Property().FiscalYearStart]  Displays the Start date selected on the property Fiscal Year tile. |
| Fixed Amount | [Property().FixedAmount]  Displays the value entered in the Fixed Amount field of the property Late Fees pop-up. |
| Fixed Rent Only | [Property().FixedRentOnly]  Displays True if On Rent Only is checked on the property Late Fees pop-up. Otherwise, displays False. |
| Flat Fee | [Property().FlatFee]  Displays the Monthly Flat Fee as entered on the property Fees Setup pop-up. |
| Grace Period Days | [Property().GracePeriodDays]  Displays the Days field in the Grace Period section on the property's Late Fees pop-up. |
| Grace Period Exclude Holidays | [Property().GracePeriodExcludeHolidays]  Displays True if Exclude Holidays is checked in the Grace Period section on the property Late Fees pop-up. Otherwise, displays False. |
| Grace Period Exclude Weekends | [Property().GracePeriodExcludeWeekends]  Displays True if Exclude Weekends is checked in the Grace Period section on the property Late Fees pop-up. Otherwise, displays False. |
| Grace Period Non Retroactive | [Property().GracePeriodNonRetroactive]  Displays True if Non Retroactive is checked in the Grace Period section on the property Late Fees pop-up. Otherwise, displays False. |
| Has Late Fees | [Property().HasLateFees]  Displays True if Enable Special Late Charge is checked on the property Late Fees pop-up. Otherwise, displays False. |
| History Count | [Property().HistoryCount()]  Displays the total number of history/notes on the property's History/Notes pop-up. |
| Image | [Property.Image(Property.LogoPath)]  Displays the image uploaded to the property's Property Logo tile. |
| Image Count | [Property().ImageCount()]  Displays the total number of images uploaded to the property details page. |
| Image URL | [Property().ImageURL()]  Displays the URL address for a selected image uploaded to the property details page. |
| Image User Defined Field |  |
| Is Active | [Property().IsActive]  Displays True if Active is enabled on the property General tile; otherwise, displays False. |
| Is Commercial | [Property().IsCommercial]  Displays True if the property has Commercial as the selected property type on the General tile. Otherwise, False displays. |
| Is Epay Enabled | [Property().IsEpayEnabled]  Displays True if Enable ePay is checked on the property ePay Settings pop-up. Otherwise, displays False. |
| Is Property Level Online Listings | [Property().IsPropertyLevelOnlineListings]  Displays True if the Property Level Online Listings option on the property Other Information tile is checked; otherwise, False displays. |
| Last Hard Close Date | [Property().LastHardCloseDate()]  Displays the accounting close date for the previous period. |
| Last Hard Close Effective Date | [Property().LastHardCloseEffectiveDate()]  Displays the accounting close effective date for the previous period. |
| Last Management Fee Post | [Property().LastManagementFeePost]  Displays the date of the most recent management fee posting, as shown on the property Property Fee pop-up. |
| Last Posted | [Property().LastPosted]  Displays the most recent post date of recurring charges at the property. |
| Logo Image URL | [Property().LogoImageURL]  Displays the URL address of the image uploaded to the property Property Logo tile. |
| Logo Path | [Property().LogoPath]  Displays the file path of the image uploaded to the property Property Logo tile. |
| Manager Name | [Property().ManagerName]  Displays the name of the Manager as entered on the property General tile. |
| Market Rent | [Property().MarketRent()]  Displays the total amount of Market Rent for all units at the property, as entered on each unit's View Market Rent pop-up. |
| Maximum Fee | [Property().MaximumFee]  Displays the Per Post Max Fee for advanced fee setups, the Monthly Max Fee for standard fee setups, or the Per Unit Max Fee for fee setups with the Post Per Unit option enabled, as listed on the asset's financial property Fees Setup pop-up. |
| Minimum Balance | [Property().MinimumBalance]  Displays the Minimum Balance as entered in the Per Day section of the property Late Fees pop-up. |
| Minimum Fee | [Property().MinimumFee]  Displays the Per Post Min Fee for advanced fee setups, the Monthly Min Fee for standard fee setups, or the Per Unit Max Fee for fee setups with the Post Per Unit option enabled, as listed on the property Fees Setup pop-up. |
| Name | [Property().Name]  Displays the Full Name as entered on the property General tile.  More Information  If preceded by the OwnerProspect class (OwnerProspect.Property.Name) in an owner prospect-type letter template or report, this function may also be used retrieve property data associated with a potential owner. |
| Next Hard Close Date | [Property().NextHardCloseDate()]  Displays the accounting close date for the property's current period. |
| Next Hard Close Effective Date | [Property().NextHardCloseEffectiveDate()]  Displays the accounting close effective date for the property's current period. |
| Note | [Property().History().Note()]  Displays information about the most recent note on the property's History/Notes tile. |
| Occupancy Count | [Property().OccupancyCount()]  Displays the total number of contacts on the tenant's View Contacts pop-up for each tenant at the property. |
| Occupied Unit Count | [Property().OccupiedUnitCount()]  Displays the total number of occupied units at the property. |
| Occupied Unit List | [Property().OccupiedUnitList()]  Displays a list of all occupied units (separated by commas) at the asset's financial property. |
| One Month Only | [Property().OneMonthOnly]  Displays True if One Month Only is checked in the Per Day Options section on the property Late Fees pop-up. Otherwise, displays False. |
| Open Charges | [Property().OpenCharges()]  Displays the total value of all open charges at the property. |
| Open Credits | [Property().OpenCredits()]  Displays the total value of all open credits at the property. |
| Owner Count | [Property().OwnerCount]  Displays the number of owners listed on the property's Owners pop-up. |
| Owner List | [Property().OwnerList]  Displays a list of the names for all owners listed on the property's Owners pop-up. |
| Owner Prospect Property ID | [OwnerProspect().Property().OwnerProspectPropertyID()]  Displays the system-generated owner prospect property ID of the selected property  More Information  This function is available only in an owner prospect-type letter template or report where the Property class is a child class. |
| Ownership Count | [Property().OwnershipCount]  Displays the total number of properties owned by the owner. |
| Ownership List | [Property().OwnershipList]  Displays a list of short name(s) (separated by commas) for each of the owner's properties. |
| Per Day Amount | [Property().PerDayAmount]  Displays the Amount as entered in the Per Day Options section on the property Late Fees pop-up. |
| Per Day Limit Amount | [Property().PerDayLimitAmount]  Displays the Late Fee Limit as entered in the Per Day Options section on the property Late Fees pop-up. |
| Percent Amount | [Property().PercentAmount]  Displays the Percent as entered in the Posted Late Fees section on the property Late Fees pop-up. |
| Percent Fee On Full Charge | [Property().PercentFeeOnFullCharge]  Displays True if Full Charge Amount Only is checked in the Posted Late Fees section on the property Late Fees pop-up. Otherwise, displays False. |
| Percent Net Income | [Property().PercentNetIncome]  Displays the value entered in the % of Net Income field on the property Fees Setup pop-up. |
| Percent Rent Only | [Property().PercentRentOnly]  Displays True if On Rent Only is checked for the Percent field in the Posted Late Fees section on the property Late Fees pop-up. Otherwise, displays False. |
| Percent Total Income | [Property().PercentTotalIncome]  Displays the value entered in the % of Total Income field on the property Fees Setup pop-up. |
| Phone Number Count | [Property().PhoneNumberCount]  Displays the total count of phone numbers as entered on the property's Phone Numbers tile. |
| Property All Recurring Charges | [Property().PropertyAllRecurringCharges()]  Displays the total value of all recurring charges in effect for the current tenants of the property. |
| Property ID | [Property().PropertyID]  Displays the system-generated property ID number. |
| Property Image | [Property().PropertyImage]  Displays a selected image uploaded to the property details page. |
| Property Recurring Charges | [Property().PropertyRecurringCharges()]  Displays the total value of property-level recurring charges, as specified on the property View Recurring Charges pop-up. |
| Property Type | [Property().PropertyType]  Displays the Property Type as entered on the property's General tile.  More Information  If preceded by the OwnerProspect class (OwnerProspect.Property.PropertyType) in an owner prospect-type letter template or report, this function may also be used retrieve property data associated with a potential owner. |
| Recurring Charge Posting Day | [Property().RecurringChargePostingDay]  Displays the Posting Day as entered on the property's Other Information tile. |
| Rent Charge Type | [Property().RentChargeType]  Displays the name of every Rent Charge Type selected on the property Other Information tile. |
| Rented Square Footage | [Property().RentedSquareFootage()]  Displays the total Square Footage as entered on the unit Miscellaneous tile for of all rented units at the property. |
| Security Deposit Charged | [Property().SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants associated with the property. |
| Security Deposit Held | [Property().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants associated with the property. |
| Security Deposit Received | [Property().SecurityDepositReceived()]  Displays the total amount of security deposits paid by all tenants associated with the property. |
| Security Deposit Refunded | [Property().SecurityDepositRefunded()]  Displays the total amount of security deposits refunded to tenants associated with the property. |
| Set History Filter | [Property().SetHistoryFilter()]  This function is designed to filter the total collection of property history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Short Name | [Property().ShortName]  Displays the Short Name as entered on the property General tile. |
| Square Footage | [Property().SquareFootage]  Displays the Total Sq Ft as entered on the property Other Information tile. |
| Tax ID | [Property().TaxID]  Displays the Property Tax ID as entered on the property's Other Information tile. |
| Tenant Count | [Property().TenantCount()]  Displays the number of tenants associated with the property. |
| Tenant List | [Property().TenantList]  Displays the full names of all current tenants, past tenants, prospects, and lost prospects associated with the property. |
| Total Allocations | [Property().TotalAllocations()]  Displays the total value of paid allocations for all tenants associated with property. |
| Total Credits | [Property().TotalCredits()]  Displays the total amount of credits posted for all tenants associated with the property. |
| Total Prepay Allocations | [Property().TotalPrepayAllocations()]  Displays the total value of prepayments and/or credits that are unapplied to charges at the property. |
| Unit Count | [Property().UnitCount()]  Displays the total number of active and inactive units associated with the property.  More Information  If preceded by the OwnerProspect class (OwnerProspect.Property.UnitCount) in an owner prospect-type letter template or report, this function may also be used retrieve property data associated with a potential owner. |
| Unit List | [Property().UnitList()]  Displays the Name of every active and inactive unit associated with the property. |
| User Defined Field | [Property().UserDefinedField()]  Displays the value of the property-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vacant Unit Count | [Property().VacantUnitCount()]  Displays the total number of vacant units associated with the property. |
| Vacant Unit List | [Property().VacantUnitList()]  Displays the Name of every vacant unit associated with the property. |

---

## Prospect Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Prospect.htm

This class examines prospect account information and can either be followed by a prospect-level scripting function or another class associated with a prospect.

Prospect accounts represent the people or businesses that are interested in units that you manage. Prospects can be converted into tenant accounts in Rent Manager.

More Information

In prospect-type letters and reports, the Tenant class is considered the default (assumed) class. This is because prospects are considered a type of tenant account.

A prospect account has unique fields that cannot be found on a tenant account, such as Interest Level and First Contact. The values for these fields can be retrieved using the [Prospect.Function] syntax.

Some fields appear on both prospect and tenant accounts, such as First Name. The values for these fields can be retrieved using the [Tenant().Function] syntax.

|  |  |
| --- | --- |
| Example | [Prospect.ApplicationDate] |
| Result | Displays the date the rental application was submitted by the prospect. |

|  |  |
| --- | --- |
| Example | [Prospect().Contact().PhoneNumber().FullNumber] |
| Result | Displays the full number and extension of the prospect's default phone number. |

|  |  |
| --- | --- |
| Example | [Prospect().Reservation().ArrivalDate] |
| Result | Displays the Arrival date listed on the prospect's reservation located on the prospect's Reservation Details page. |

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

More Information

If preceded by the Tenant class in a prospect-type letter template or report the Contact By Type Class, Pet Class, or Service Manager Class may also be used to retrieve prospect data.

| Class | Description |
| --- | --- |
| Address | [Prospect.Address().Function]  This class retrieves address data from the Addresses tile on the Prospect details page. |
| Contact | [Prospect.Contact().Function]  This class retrieves data from the View Contacts pop-up for the prospect account.  More Information  If you want to provide screening information for the prospect, it is recommended that you follow this class with the Screening class. |
| Phone Number | [Prospect().Contact().PhoneNumber().Function]  This class retrieves phone number data for the prospect. |
| Rent Quotes | [Prospect().RentQuotes().Function]  This class retrieves data about rental quotes on a prospect account |
| Reservation | [Prospect().Reservation().Function]  This class retrieves short term rental (STR) reservation data for the prospect. |
| Unit | [Prospect.Unit().Function]  This class retrieves data from the Reserved Unit summary card for the prospect account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

More Information

If you are using a Tenant Class function to return information about a prospect, you need to use the following syntax in prospect-type letters and reports: Tenant.Function

| Function | Description |
| --- | --- |
| Address Count | [Prospect.AddressCount]  Displays the total number of addresses listed for the prospect. |
| Amenities Count | [Prospect.AmenitiesCount]  Displays the number of amenities entered on the prospect's Preferences tile. |
| Amenities List | [Prospect.AmenitiesList]  Displays a list of preferred amenities (separated by commas) as entered on the prospect's Preferences tile. |
| Amenity | [Prospect.Amenity()]  Displays name, comment, or price information associated with a preferred amenity specified on the prospect's  Preferences tile. |
| Amps | [Prospect.Amps]  Displays the number of amperes (amps) the outlet is rated for, which is entered in the STR prospect's Preferences tile. |
| Application Date | [Prospect.ApplicationDate]  Displays Application Date entered into the Lead Information tile for the prospect. |
| CashPay Account Number | [Prospect.CashPayAccountNumber]  Displays the CashPay account number assigned by Zego to the prospect. |
| Display Color | [Prospect.DisplayColor]  Displays the name of the color selected in the Prospect Color field of the prospect's General tile. |
| Display Color Code | [Prospect.DisplayColorCode]  Displays the hexadecimal code of the color selected in the Prospect Color field of the prospect's General tile. |
| Failed Calls | [Prospect.FailedCalls]  Displays the number of failed calls as shown on the prospect's History/Notespop-up. Failed calls are defined as entries on the History/Notes pop-up of the Call type, where the box Spoke with Prospect is unchecked. |
| First Contact | [Prospect.FirstContact]  Displays the date and time of the first contact with a prospect as shown on the prospect History/Notes pop-up. First contact is defined as the earliest email, visit, or call on the prospect's History/Notes pop-up where the checkbox for Spoke with prospect is checked. |
| Floor | [Prospect.Floor]  Displays the names of the Preferred Floors as entered on the prospect's Preferences tile. |
| Floor Count | [Prospect.FloorCount]  Displays the number of Preferred Floors as entered on the prospect's Preferences tile. |
| Floor List | [Prospect.FloorList]  Displays a list of Preferred Floors, separated by commas, as entered on the prospect's Preferences tile. |
| Image User Defined Field | [Prospect.ImageUserDefinedField()]  Displays the image in the specified image UDF for the prospect. |
| Interest Level | [Prospect.InterestLevel]  Displays the ranking from 1 – 10 (with 10 being the highest) to measure the level of interest that the prospect has in renting from you as entered on the prospect's Lead Information tile. |
| Interested Units | [Prospect.InterestedUnits]  Displays a list of property names and, if specified, the associated unit names, on the prospect's Interested Properties/Units tile. |
| Last Contact | [Prospect.LastContact]  Displays the date and time of the last contact with a prospect as shown on the prospect's Last Contact summary card. Last contact is established by the latest email, visit, or call on the prospect's History/Notes pop-up where the checkbox for Spoke with prospect is checked. |
| Last History Item | [Prospect.LastHistoryItem]  Displays the date and time of the last history item, which is the latest entry, as shown on the prospect's History/Notes pop-up. |
| Lead Source | [Prospect.LeadSource]  Displays the name of the marketing lead source as entered on the prospect's Lead Information tile. |
| Lease Agent | [Prospect.LeaseAgent]  Displays the name of the leasing agent as entered on the prospect's Lead Information tile. |
| Lease Agent Email | [Prospect.LeaseAgentEmail]  Displays the email address of the leasing agent selected on the prospect's Lead Information tile. The leasing agent's email address is entered on the user's Contact Information tile. |
| Lease Agent Fax Number | [Prospect.LeaseAgentFaxNumber]  Displays the fax number of the leasing agent selected on the prospect's Lead Information tile. The leasing agent's fax number is entered on the user's Contact Information tile. |
| Lease Agent Phone Number | [Prospect.LeaseAgentPhoneNumber]  Displays the phone number of the leasing agent selected on the prospect's Lead Information tile. The leasing agent's phone number is entered on the user's Contact Information tile. |
| Lease End Date | [Prospect.LeaseEndDate]  Displays the Expected Lease End date as entered in the prospect's Reservation/Expected Lease Information tile. |
| Lease Signed Date | [Prospect.LeaseSignedDate]  Displays the lease signed date for a prospect whose Status has changed to Tenant. |
| Lease Start Date | [Prospect.LeaseStartDate]  Displays the Expected Lease Start date as entered on the prospect's Reservation/Expected Lease Information tile. |
| Lease Term | [Prospect.LeaseTerm]  Displays the Lease Term selection on the prospect's Reservation/Expected Lease Information tile. |
| Length | [Prospect.Length]  Displays the length entered in the STR prospect's Preferences tile. The output is formatted as displayed below:  28 |
| Lost Reason | [Prospect.LostReason()]  Displays the reason the selected prospect was lost as entered in the prospect's Status summary card. |
| Move In Date | [Prospect.MoveInDate]  Displays the Move In date as entered in the prospect's Preferences tile. If the prospect is a guest with a short term rental reservation, the date entered in the Arrival field as entered in the STR prospect's Preferences tile displays. |
| Move Out Date | [Prospect.MoveOutDate]  Displays the Move Out date as entered in the prospect's Preferences tile. If the prospect is a guest with a short term rental reservation, the date entered in the Departure field as entered in the STR prospect's Preferences tile displays. |
| Open Charges List | [Prospect().OpenChargesList()]  Displays information found on the prospect's View Transactions pop-up. |
| Prospect Stage | [Prospect.ProspectStage()]  Displays the current Stage as entered on the prospect's Lead Information tile. |
| Pull Through | [Prospect.PullThrough]  Displays Yes if Pull-Through is checked in the STR prospect's Preferences tile; otherwise, displays No. |
| Quote Count | [Prospect.QuoteCount()]  Displays the number of rent quotes associated with the prospect. |
| Quote List | [Prospect.QuoteList()]  Displays a list of rent quotes associated with the prospect. |
| Rent Due Date | [Prospect.RentDueDate]  Displays the expected rent due date for the prospect as entered in the Reservation/Expected Lease Information tile.  In that section, when the Rent Period is Monthly, this function returns the Due Day value of 1 - 31. When the Rent Period is Weekly, this function returns 0 - 6 for the selected Due Day, with 0 for Sunday, 1 for Monday, 2 for Tuesday, etc. When the Rent Period is Daily, a value of 0 is returned. |
| Rent Maximum | [Prospect.RentMaximum]  Displays the Rent Max as entered on the prospect's Preferences tile. |
| Rent Minimum | [Prospect.RentMinimum]  Displays the Rent Min as entered on the prospect's Preferences tile. |
| Rent Period | [Prospect.RentPeriod]  Displays whether Daily, Weekly, or Monthly is selected for the Rent Period field on the prospect's Reservation/Expected Lease Information tile. |
| Reserved Move In Date | [Prospect.ReservedMoveInDate]  Displays the Reserved Move In date as entered in the prospect's Reservation/Expected Lease Information tile. If the prospect is a guest with a short term rental reservation, the Arrival date as entered in the prospect's Preferences tile displays. |
| Reserved Move Out Date | [Prospect.ReservedMoveOutDate]  Displays the Reserved Move Out date as entered in the prospect's Reservation/Expected Lease Information tile. If the prospect is a guest with a short term rental reservation, the Departure date as entered in the prospect's Preferences tile displays. |
| Reserved Quote Additional Recurring | [Prospect.ReservedQuoteAdditionalRecurring()]  Displays the total of all selected recurring charges in the rent quote with the Reserved status, excluding the Rent amount. |
| Reserved Quote One-Time Charge | [Prospect.ReservedQuoteOneTimeCharge()]  Displays the total amount of all one-time charges in the rent quote with the Reserved status. |
| Reserved Quote Rent | [Prospect.ReservedQuoteRent()]  Displays the Rent amount entered in the rent quote with the Reserved status. |
| Stage Count | [Prospect.StageCount()]  Displays the current stage number of the prospect as they progress through the leasing process. |
| Stage List | [Prospect.StageList()]  Displays the description, date, and time of the current stage as entered on the prospect's Lead Information tile. |
| Status | [Prospect.Status]  Displays the current status as listed on the prospect Status summary card. This function outputs Tenant, Prospect, Lost, or Lost-Rejected. |
| Total Calls | [Prospect.TotalCalls]  Displays the total number of calls as listed on the prospect's History/Notes pop-up. |
| Total Emails | [Prospect.TotalEmails]  Displays the total number of emails as listed on the prospect's History/Notes pop-up |
| Total History Items | [Prospect.TotalHistoryItems]  Displays the total number of notes as listed on the prospect's History/Notes pop-up. |
| Total Visit | [Prospect.TotalVisit]  Displays the total number of visits as listed on the prospect's History/Notes pop-up. |
| Unit Type Count | [Prospect.UnitTypeCount]  Displays the number of preferred unit types as specified on the prospect's Preferences tile. |
| Unit Type List | [Prospect.UnitTypeList]  Displays a list of preferred unit types as specified on the prospect's Preferences tile. |
| Unit Type Name | [Prospect.UnitTypeName]  Displays the name of a preferred unit type as specified on the prospect's Preferences tile. |
| Unit User Defined Field | [Prospect.UnitUserDefinedField()]  Displays the value or name associated with a unit-type user defined field as specified on the prospect's Unit User Defined Information tile. |
| Unit User Defined Field Count | [Prospect.UnitUserDefinedFieldCount]  Displays the number of unit-type user defined fields specified on the prospect's Unit User Defined Information tile. |
| Unit User Defined Field List | [Prospect.UnitUserDefinedFieldList]  Displays a list of unit-type user defined fields (separated by commas) specified on the prospect's Unit User Defined Information tile. |
| User Defined Field | [Prospect.UserDefinedField()]  Displays the value defined for the specified user defined field as shown on the prospect's User Defined Fields pop-up. An example is shown below. |
| Width | [Prospect.Width]  Displays the width listed in the STR prospect's Preferences section. The output is formatted as displayed below:  9 |

---

## Renewal Offer Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Renewal-Offer.htm

This class examines lease renewal offers on tenant accounts. The class is preceded by the Lease class. Then, a renewal offer-level scripting function can be specified.

Most of the information retrieved by the scripting functions can be found in the Renewal Offer Details section the renewal offer.

|  |  |
| --- | --- |
| Example | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).SignDate] |
| Result | Displays the date the tenant signed the renewal offer for their most recent lease. |

|  |  |
| --- | --- |
| Example | [Tenant().Lease().RenewalOffer().LeaseTerm] |
| Result | Displays the Lease Term of the first lease renewal offer on the tenant's account.  If the first lease on the tenant's account does not have an offer that was created with the Generate Renewal Offers feature, nothing is returned. |

### Class Parameter

A single parameter can be specified for this class: an index.

#### Index

An index allows you to return information about a specific renewal offer on a tenant account by using a number to identify each renewal offer listed for the specified lease. For example, if there are three renewal offers listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which renewal offer you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the renewal offer for the original lease.

More Information

If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalOfferCount() - 1). This allows you to return data for the most recent lease renewal offer created for the tenant.

[Tenant().Lease().RenewalOffer().EndDate]

Displays the Lease End date on the renewal offered on the tenant's original lease.

[Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).StartDate]

Displays the Lease Start date on the tenant's most recent renewal offer.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

The following examples reflect the syntax that displays when you double-click the functions in the Insertable Fields section.

| Function | Description |
| --- | --- |
| Comment | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Comment]  Displays the Comment entered by the tenant in Tenant Web Access upon declining their most recent lease renewal offer. |
| End Date | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).EndDate]  Displays the Lease End date on the tenant's most recent lease renewal offer. |
| Lease Term | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).LeaseTerm]  Displays the Renewal Term on the tenant's most recent lease renewal offer. |
| Recurring Charges | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringCharges]  Displays the total sum of active recurring charges specified on the tenant's most recent lease renewal offer. |
| Recurring Charges List | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RecurringChargesList()]  Displays recurring charges and the dates those new charges become active as specified on the tenant's most recent lease renewal offer. |
| Renewal Offer ID | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount - 1).RenewalOfferID]  Displays the system-generated ID number assigned to the most recent lease renewal offer. |
| Rent Recurring Charges | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).RentRecurringCharges]  Displays the total amount of rent recurring charges specified on the tenant's most recent lease renewal offer. Charge types that are designated as rent charges are specified for each property in the Rent Charge Type field on the property Other Information tile. |
| Sign Date | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).SignDate]  Displays the Lease Sign date of the tenant's most recent lease renewal offer. |
| Start Date | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).StartDate]  Displays the Lease Start date of the tenant's most recent lease renewal offer. |
| Status | [Tenant().Lease().RenewalOffer(Lease.LeaseRenewalOfferCount() - 1).Status]  Displays the Renewal Status of the tenant's most recent lease renewal offer. |

---

## Renewal Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Renewal.htm

This class is preceded by the Lease class and provides functions for retrieving data about lease renewals.

Commercial Recoverable Expenses (CRE) functions pull data from a commercial tenant's Lease Details window in Rent Manager 12, while the remaining functions pull data from the tenant's details page.

|  |  |
| --- | --- |
| Example | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).LeaseTerm] |
| Result | Displays the Lease Term of the tenant's most recent renewal. |

|  |  |
| --- | --- |
| Example | [Tenant().Lease().Renewal(1).EndDate] |
| Result | Displays the Lease End date of the first renewal (after the original). |

### Class Parameter

A single parameter should be specified for this class: an index.

#### Index

An index allows you to return information about a specific renewal on an account by using a number to identify each renewal listed on the specific lease. For example, if there are three lease renewals listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which lease renewal you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the renewal of the original lease.

More Information

If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant.

[Tenant().Lease().Renewal.SignDate]

Displays the oldest Lease Sign date of the tenant's first lease.

[Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).SignDate]

Displays the Lease Sign date on the tenant's most recent renewal of their fist lease.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

The following examples reflect the syntax that displays when you double-click the functions in the Insertable Fields section.

| Function | Description |
| --- | --- |
| Commercial User Defined Field | [Tenant.Lease.Renewal(Tenant.Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField()]  Displays the information in the specified UDF found on the tenant's most recent commercial lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |
| CRE Account | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccount()]  Displays the GL Account No and account Name of the CRE Account located on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Account Administrative Fee | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountAdministrativeFee()]  Displays the Administrative Fee % associated with the CRE Account located on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. These accounts are indexed and may be used as parameters for this function. |
| CRE Account Pro Rata Share | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREAccountProRataShare()]  Displays the Pro Rata Share % associated with the CRE Account located on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. These accounts are indexed and may be used as parameters for this function. |
| CRE Charge Type | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeType()]  Displays the Name of the Charge Type located on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. These charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Base Amount | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseAmount()]  Displays the value of the Base Amount for the charge type located on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Base Term | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseTerm()]  Displays the Base Term for the charge type located on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Base Year | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeBaseYear()]  Displays the Base Year Start date for the charge type located in the register on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Cap Amount | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapAmount()]  Displays the value of the Cap Amount for the charge type located in the register on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Cap Increase | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapIncrease()]  Displays the value of the % Cap Increase for the charge type located in the register on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Cap Term | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCapTerm()]  Displays the Cap Term for the charge type located in the register on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. The charge types are indexed and may be used as parameters for this function. |
| CRE Charge Type Count | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeCount]  Displays the total number of charge types located on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Charge Type List | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREChargeTypeList()]  Displays a list of all charge types and associated register data located on the Charge Type Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Default Administrative Fee | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREDefaultAdministrativeFee]  Displays the Default Administrative Fee % on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Default Pro Rata Share | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREDefaultProRataShare]  Displays the Default Pro Rata Share % on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Escalation Amount | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmount()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent commercial lease renewal.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |
| CRE Escalation Amount PSF | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationAmountPSF()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |
| CRE Escalation Charge Types | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationChargeTypes]  Displays the Name and Description of the Charge Type included on the Charge Escalations tab of the commercial tenant's most recent commercial lease renewal. These charge types are indexed and may be used as parameters for this function. |
| CRE Escalation Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationDate()]  Displays the Escalation Date for the Charge Type included on the Charge Escalations tab of the commercial tenant's most recent commercial lease renewal. These are indexed oldest to most recent and may be used as parameters for this function. |
| CRE Escalation List | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationList()]  Displays a list of all escalations and associated register data for all Charge Types on the Charge Escalations tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Escalation List Count | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREEscalationListCount()]  Displays the total number of escalations on the Charge Escalations tab of the commercial tenant's most recent commercial lease renewal in Rent Manager 12. |
| CRE Next Escalation Amount | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmount()]  Displays the Amount of the next scheduled escalation for the Charge Type on the commercial tenant's most recent commercial lease renewal. The available amounts for all charge types are indexed by the order in which they appear in the register and may be used as parameters for this function. |
| CRE Next Escalation Amount PSF | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationAmountPSF()]  Displays the Amount / Sq. Foot of the next scheduled escalation for the Charge Type on the commercial tenant's most recent commercial lease renewal. The available amounts for all charge types are indexed by the order in which they appear in the register and may be used as parameters for this function. |
| CRE Next Escalation Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRENextEscalationDate()]  Displays information found on the Charge Escalations tab of the commercial tenant's most recent commercial lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |
| CRE Previous Escalation Amount | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmount()]  Displays the Amount of the previous escalation for the Charge Type on the commercial tenant's most recent commercial lease renewal. The available amounts for all charge types are indexed by the order in which they appear in the register and may be used as parameters for this function. |
| CRE Previous Escalation Amount PSF | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationAmountPSF()]  Displays the Amount/Sq. Foot of the previous escalation for the Charge Type on the commercial tenant's most recent commercial lease renewal. The available amounts for all charge types are indexed by the order in which they appear in the register and may be used as parameters for this function. |
| CRE Previous Escalation Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CREPreviousEscalationDate()]  Displays the Escalation Date of the previous escalation for the Charge Type on the commercial tenant's most recent commercial lease renewal. These are indexed oldest to most recent and may be used as parameters for this function. |
| CRE Setup Count | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupCount]  Displays the total number of CRE accounts on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. |
| CRE Setup List | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).CRESetupList()]  Displays the GL Account No and account Name, Pro Rata Share %, and Administrative Fee % for each CRE account on the CRE Setup tab of the commercial tenant's most recent commercial lease renewal. |
| End Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).EndDate]  Displays the Lease End date of the tenant's most recent lease renewal. |
| Lease Term | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).LeaseTerm]  Displays the Lease Term selection for the most recent lease renewal on the tenant's View Leases pop-up. |
| Renewal ID | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).RenewalID]  Displays the system-generated renewal ID of the tenant's most recent lease renewal. |
| Sign Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).SignDate]  Displays the Lease Sign date of the tenant's most recent lease renewal. |
| Start Date | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).StartDate]  Displays the Lease Start date of the tenant's most recent lease renewal. |
| User Defined Field | [Tenant().Lease().Renewal(Lease.LeaseRenewalCount() - 1).UserDefinedField()]  Displays the value of the lease-type user defined field (UDF) for the most recent lease renewal. The Name of the desired UDF must be specified as a parameter. Some examples are shown below. |

---

## Rent Quotes Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Rent-Quotes.htm

The RentQuotes class examines rental quote information on a prospect account and is preceded by the Prospect class.

|  |  |
| --- | --- |
| Example | [Prospect.RentQuotes().DateQuoted] |
| Result | Displays the date that the prospect's rent quote was created. |

### Class Parameter

This class can be passed a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific rent quote on an account by using a number to identify each quote listed. For example, if there are three quotes listed on a prospect's account, they are referenced by indexes 0, 1, and 2. You can specify which quote you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first quote in the prospect's Rent Quotes tile.

[Prospect.RentQuotes(1).LeaseTerm]

Displays the lease term of the second rent quote listed on the prospect's account.

[Prospect.RentQuotes(2).ExpirationDate]

Displays the expiration date of the third rent quote listed on the prospect's account.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Additional Recurring | [Prospect.RentQuotes().AdditionalRecurring()]  Displays the total of all selected recurring charges in the rent quote and any included other rentable items (ORIs), excluding the Rent amount. |
| Date Quoted | [Prospect.RentQuotes().DateQuoted]  Displays the date the rent quote was created. |
| Expiration Date | [Prospect.RentQuotes().ExpirationDate]  Displays the date the rent quote expired or is set to expire. |
| Expired | [Prospect.RentQuotes().Expired]  Displays True if the rent quote has passed its expiration date. Otherwise, displays False. |
| Lease Term | [Prospect.RentQuotes().LeaseTerm]  Displays the duration of the lease offered for the rent quote. |
| Move In Date | [Prospect.RentQuotes().MoveInDate]  Displays the Move In date for the rent quote. |
| One-Time Charge Amount | [Prospect.RentQuotes().OneTimeChargeAmount()]  Displays the total amount of all one-time charges in the rent quote. |
| One-Time Charge Count | [Prospect.RentQuotes().OneTimeChargeCount]  Displays the number of one-time charges in the rent quote. |
| One-Time Charges List | [Prospect.RentQuotes().OneTimeChargesList()]  Displays a list with the charge type and amount of all one-time charges in the rent quote. |
| ORI Property | [Prospect.RentQuotes().ORIProperty()]  Displays the name of the property associated with the other rentable item (ORI) unit on the rent quote. |
| ORI Unit | [Prospect.RentQuotes().ORIUnit()]  Displays the unit name of the other rentable item (ORI) associated with the rent quote. |
| Recurring Charge Count | [Prospect.RentQuotes().RecurringChargeCount]  Displays the number of selected recurring charges in the rent quote. |
| Recurring Charges List | [Prospect().RentQuotes().RecurringChargesList()]  Displays information found on the prospect's Rent Quotes tile. |
| Rent | [Prospect.RentQuotes().Rent] Displays the dollar amount of the rent quote. |
| Rent Quote Property | [Prospect.RentQuotes().RentQuoteProperty]  Displays the property that the prospect received the rent quote for. |
| Rent Quote Unit | [Prospect.RentQuotes().RentQuoteUnit]  Displays the unit that the prospect received the rent quote for. |
| Reserved | [Prospect.RentQuotes().Reserved]  Displays True if a unit is reserved in association with this rent quote. Otherwise, displays False. |

---

## Reservation Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Reservation.htm

This class examines information related short-term rental (STR) reservations for guests recorded as tenants or prospects. You can view this information by going to the tenant or prospect's details page and on the Reservations tile, click and select a reservation to open the Reservation Details page.

This class can be preceded by the Tenant class or Prospect class.

|  |  |
| --- | --- |
| Example | [Tenant().Reservation().ReservationProperty] |
| Result | Displays the name of the Property at which the guest's reservation is located on the prospect's Reservation Details page. |

|  |  |
| --- | --- |
| Example | [Prospect().Reservation().ArrivalDate] |
| Result | Displays the Arrival date listed on the prospect's reservation located on the prospect's Reservation Details page. |

### Class Parameters

A single, optional parameter can be specified for this class: an index.

#### Index

An index allows you to return information about a specific reservation on an account by using a number to identify each reservation listed. For example, if there are three reservations listed on a guest’s account, they are referenced by indexes 0, 1, and 2. You can specify which reservation you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first reservation in the list.

More Information

If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: Reservation.(ReservationCount - 1). This allows you to return data for the most recent reservation created for the tenant.

[Tenant().Reservation(ReservationCount - 2).ArrivalDate]

Displays the arrival date of the second reservation listed for the tenant.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Adults | [Class().Reservation(ReservationCount - 1).Adults]  Displays the # of Adults listed on the most recent reservation. |
| Arrival Date | [Class().Reservation(ReservationCount - 1).ArrivalDate]  Displays the Arrival date listed on the most recent reservation entered. |
| Balance | [Class().Reservation(ReservationCount - 1).Balance]  Displays the total of any remaining open charges for the most recent reservation. |
| Balance Due Date | [Class().Reservation(ReservationCount - 1).BalanceDueDate]  Displays the date the remaining balance is due for the most recent reservation. |
| Booking Date | [Class().Reservation(ReservationCount - 1).BookingDate]  Displays the date of the most recently created reservation in Rent Manager. If the reservation was made online, the script displays when the reservation was booked from the STR Online Booking portal. |
| Charge List | [Class().Reservation(ReservationCount - 1).ChargeList()]  Displays a list of charges found on the most recent reservation's Transaction tab. |
| Checked In | [Class().Reservation(ReservationCount - 1).CheckedIn]  Displays the guest check in status of the most recently entered reservation. This function outputs Yes if the guest has a check in date and time or No in all other cases. |
| Checked In Date | [Class().Reservation(ReservationCount - 1).CheckedInDate]  Displays the date and time when Save was clicked upon completing the Check In Registration wizard on the most recent reservation. The output is formatted as displayed below:  12/7/2026*11:48:26 AM* |
| Children | [Class().Reservation(ReservationCount - 1).Children]  Displays the # of Children listed on the most recent reservation. |
| Comment | [Class().Reservation(ReservationCount - 1).Comment]  Displays the Request listed on the most recent reservation. |
| Confirmation Number | [Class().Reservation(ReservationCount - 1).ConfirmationNumber]  Displays the Confirmation # number listed on the most recent reservation. |
| Departure Date | [Class().Reservation(ReservationCount - 1).DepartureDate]  Displays the Departure date listed on the most recent reservation. |
| Due At Booking | [Class().Reservation(ReservationCount - 1).DueAtBooking]  Displays the amount due at time of booking for the tenant or prospect's reservation that occurs last. You can view this information on the tenant or prospect's details page in the Reservations tile by selecting a reservation > Transactions tab > Payment Policy tile. |
| Lead Source | [Class().Reservation(ReservationCount - 1).LeadSource]  Displays the Lead Source for the most recent reservation entered. |
| Long Term Rental | [Class().Reservation(ReservationCount - 1).LongTermRental]  Displays Yes if Long Term Rental is checked on the most recent reservation and No if not. |
| Nights | [Class().Reservation(ReservationCount - 1).Nights]  Displays the # of Nights based on the difference between on the Arrival date and Departure listed on the most recent reservation. |
| Payments | [Class().Reservation(ReservationCount - 1).Payments]  Displays a list of payments made for the most recent reservation. The function creates a separate line for each payment that includes the date and amount of each transaction. |
| Pets | [Class().Reservation(ReservationCount - 1).Pets]  Displays the # of Pets listed on the most recent reservation |
| Reservation Count | [Class().ReservationCount]  Displays the number of recent reservations on the guest's account. |
| Reservation Property | [Class().Reservation(ReservationCount - 1).ReservationProperty]  Displays the name of the Property listed on the most recent reservation. |
| Reservation Unit Name | [Class().Reservation(ReservationCount - 1).ReservationUnitName]  Displays the name of the Unit listed on the most recent reservation. |
| Short Term Reservation ID | [Class().Reservation(ReservationCount - 1).ShortTermReservationID]  Displays the internally generated reservation ID of the most recent reservation. |
| Source | [Class().Reservation(ReservationCount - 1).Source]  Displays the source from which the most recent reservation was made. Reservations can be made from Rent Manager or the STR Online Booking Portal. |
| Total Charged | [Class().Reservation(ReservationCount - 1).TotalCharged]  Displays the total amount of charges, including taxes and fees, due for the most recent reservation. |
| Transactions | [Class().Reservation(ReservationCount - 1).Transactions]  Displays a list of charges, credits, and payments for the most recent reservation. A new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the current owner displays, as shown below. |

---

## Screening Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Screening.htm

This class examines tenant or prospect screening information. The class is preceded by the Contact class and can be followed by a screening-level scripting function, which retrieves data from the screening associated with the entity's account.

|  |  |
| --- | --- |
| Example | [Tenant().Contact().Screening.AnnualIncome] |
| Result | Displays the annual income in the screening for the primary contact of the current tenant account. |

|  |  |
| --- | --- |
| Example | [Prospect().Contact().Screening.BirthDate] |
| Result | Displays the birth date in the screening for the primary contact on the prospect's account. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

| Function | Description |
| --- | --- |
| Annual Income | [Class().Contact().Screening.AnnualIncome]  Displays the annual income of the contact as listed in the screening. |
| Applicant Type | [Class().Contact().Screening.ApplicantType]  Displays the applicant type for the contact as listed in the screening. Possible values include: Applicant, Co-Applicant, Guarantor, Occupant, Partner, Primary, or Spouse. |
| Birth Date | [Class().Contact().Screening.BirthDate]  Displays the birth date in the associated screening for the specified contact. |
| City | [Class().Contact().Screening.City]  Displays the city in the associated screening for the specified contact's current address. |
| City State Postal Code | [Class().Contact().Screening.CityStatePostalCode]  Displays the city, state, and postal code in the associated screening for the specified contact's current address. The output is formatted as displayed below:  Norwood, OH 45212 |
| Details | [Class().Contact().Screening.Details()]  Displays selected details in the associated screening for the specified contact and class. Each block of screening details is shown in a line as a string of one or more specified screening fields. If no fields are specified in the Format parameter, the results display by default the Agency, Score, Date, Min, Max, and Factors separated by spaces. Additional variables are available to display in each line. An example is shown below. |
| First Name | [Class().Contact().Screening.FirstName]  Displays the first name in the associated screening for the specified contact and class. |
| Formatted Workflow Solution Text | [Class().Contact().Screening.FormattedWorkflowSolutionText]  Display the formatted workflow solution text describing the workflow solution code in the associated screening for the specified contact and class. Up to two lines are returned, split with a new line. |
| Full Name | [Class().Contact().Screening.FullName]  Displays information from the screening correlating contact's View Contacts pop-up. |
| Last Name | [Class().Contact().Screening.LastName]  Displays the last name in the associated screening for the specified contact and class. |
| Middle Name | [Class().Contact().Screening.MiddleName]  Displays the middle name in the associated screening for the specified contact and class. |
| Monthly Rent | [Class().Contact().Screening.MonthlyRent]  Displays the monthly rent in the associated screening for the specified contact and class. |
| Phone Number | [Class().Contact().Screening.PhoneNumber]  Displays the phone number in the associated screening for the specified contact and class. |
| Postal Code | [Class().Contact().Screening.PostalCode]  Displays the postal code in the associated screening for the specified contact and class. |
| State | [Class().Contact().Screening.State]  Displays the two-letter state abbreviation in the associated screening for the specified contact and class. |
| Street | [Class().Contact().Screening.Street]  Displays the street in the associated screening for the specified contact and class. |
| Submitted Date | [Class().Contact().Screening.SubmittedDate]  Displays the submitted date in the associated screening for the specified contact and class. |
| Workflow Solution Code | [Class().Contact().Screening.WorkflowSolutionCode]  Displays the workflow solution code in the associated screening for the specified contact and class. Possible values include: No Workflow Solution, Approved, Declined, Warning, Conditional Approval, or Pending. |
| Workflow Solution Text | [Class().Contact().Screening.WorkflowSolutionText]  Displays the workflow solution text explaining the workflow solution code in the associated screening for the specified contact and class. |

---

## Service Manager Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Service-Manager.htm

This class examines service issues and can be followed by either a Service Manager scripting function or another class associated with issues. Functions in this class typically evaluate fields on the service issue.

More Information

If you wish to examine service issue information for a prospect, you need to use the following syntax in prospect-type letters and reports:

[Tenant().ServiceManager().Function]

|  |  |
| --- | --- |
| Example | [ServiceManager().TotalHours()] |
| Result | Displays the number of hours spent on the selected issue on the Details tile, as calculated by time entered through rmAppSuite Pro check-ins or manually on the issue. |

|  |  |
| --- | --- |
| Example | [Tenant().ServiceManager().Count()] |
| Result | Displays the number of service issues linked to the tenant.  Service issues linked to a tenant are found by searching for a specific tenant on the Issuespage or searching for the issue(s) on the tenant's History/Notes pop-up. |

### Class Parameters

A single, optional parameter may be specified for this class: an index.

#### Index

An index allows you to return information about a specific service issue on an account by using a number to identify each issue listed. For example, if there are three service issues listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which issue you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first issue in the list.

More Information

The Service Manager class can be indexed only when it is a child class.

Issues are pulled from different locations for each unique parent class. The following table provides the location from which phone number information for each parent class is found.

| Class | Location |
| --- | --- |
| Tenant | The tenant's History/Notes pop-up. |
| Property | The property's History/Notes pop-up. |
| Unit | The unit's History/Notes pop-up. |

Tenant().ServiceManager(1).Category()]

Displays the Category selected on the second oldest (the oldest service issue has a base index of 0) issue linked to the tenant.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Property | [ServiceManager().Property().Function]  This class retrieves data about the property linked to the service issue. |
| Prospect | [ServiceManager().Prospect().Function]  This class retrieves data about the prospect linked to the service issue. |
| Tenant | [ServiceManager().Tenant().Function]  This class retrieves data about the tenant linked to the service issue. |
| Unit | [ServiceManager().Unit().Function]  This class retrieves data about the unit linked to the service issue. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

Class(). represents a required parent class. If the parent class is not defined at the beginning of your script, Rent Manager defaults to the most appropriate class based on the location of the script.

More Information

Functions in the Service Manager class accept an ID parameter, which allows you to specify a service issue to examine. This ID is the Issue # of an issue.

[ServiceManager.ClosedBy("53")]

Displays the username of the Rent Manager user who marked Issue number 53 as Closed.

| Function | Description |
| --- | --- |
| Allowed To Enter | [ServiceManager().AllowedToEnter()]  Displays whether the service issue has the Allowed to Enter field checked. The function displays True if the field is checked and False if the field is not checked. |
| Assigned Closed Date | [ServiceManager().AssignedClosedDate()]  Displays either the Closed date of the service issue that was either most recently entered by a user or the original Closed date (if the user has not changed it). |
| Assigned Open Date | [ServiceManager().AssignedOpenDate()]  Displays either the Opened date of the service issue that was either most recently entered by a user or the original Opened date (if the user has not changed it). |
| Assignee | [ServiceManager().Assignee()]  Displays the user selected in the Assigned To User field on the Issue details page. |
| Category | [ServiceManager().Category()]  Displays the Category selected on the Details tile of the service issue. |
| Checklist | [ServiceManager().Checklist()]  Displays the Check List Items tile of the service issue. The output is formatted as displayed below: |
| Checklist Count | [ServiceManager().ChecklistCount()]  Displays the number of items on the Check List Items tile for the issue. |
| Close Date | [ServiceManager().CloseDate()]  Displays the date on which the Close Date box was initially checked on the service issue in the Issue details page. |
| Closed By | [ServiceManager().ClosedBy()]  Displays the user who initially checked Close Date on the service issue in the Issue details page. |
| Count | [Class().ServiceManager().Count()]  Displays the number of service issues (both open and closed, by default) linked to an entity within a specified date range.  To return a value, this function must be used with the Property, Tenant, Prospect, or Unit class preceding the ServiceManager class as represented by .Class in the syntax. |
| Create Date | [ServiceManager().CreateDate()]  Displays the date and time on which the issue was created and first saved. |
| Description | [ServiceManager().Description()]  Displays the text entered in the Description field on the issue's Description tile. |
| Due Date | [ServiceManager().DueDate()]  Displays the Due Date on the Issue details page. |
| Has Pets | [ServiceManager().HasPets()]  Displays whether a service issue linked to a property, tenant, prospect, or unit has the Pets field checked. The function displays True if the field is checked; otherwise displays False. |
| History Count | [ServiceManager().HistoryCount()]  Displays the total number of history/notes on the service issue's History/Notes pop-up. |
| Image User Defined Field | [ServiceManager().ImageUserDefinedField()]  Displays the image in the specified image UDF for the issue. |
| Individual Hours | [ServiceManager().IndividualHours()]  Displays information regarding service tech hours entered on the issue's History/Notes pop-up, including the user who performed the work and the number of hours entered, per line item. The output is formatted as displayed below: |
| Individual Hours Count | [ServiceManager().IndividualHoursCount()]  Displays the number of service tech hours line items listed on the issue's History/Notes pop-up. |
| Is Closed | [ServiceManager().IsClosed()]  Displays True if the service issue of the selected property, tenant, prospect, or unit is closed. Otherwise, False displays. |
| Is Confirmed | [ServiceManager().IsConfirmed]  Displays whether the issue's scheduled date and time block is confirmed on the Maintenance Schedule page in Rent Manager Express. The function displays True if the issue is confirmed and False if the issue is not confirmed. |
| Is Read | [ServiceManager().IsRead()]  Displays whether the service issue has been viewed. The function displays True if the issue has been read and False if it has not been read. |
| Issue History | [ServiceManager().IssueHistory()]  Displays entries from the service issue's Issue History pop-up, which lists other issues associated with any linked entities. |
| Links | [ServiceManager().Links()]  Displays any tenant, prospect, unit, and/or property to which the issue is linked. |
| List | [Class().ServiceManager().List()]  Displays a list of service issues linked to the property, tenant, prospect, or unit within a specified date range. The output is formatted as displayed below: |
| Note | [ServiceManager().History().Note()]  Displays information about the most recent note (including service tech hours) on the issue's History/Notes tile. |
| Number | [ServiceManager().Number()]  Displays the Issue ID assigned to the service issue. |
| Priority | [ServiceManager().Priority()]  Displays the Priority selected on the service issue's Details tile. |
| Project | [ServiceManager().Project()]  Displays the Project selected on the service issue's Details tile. |
| Requested Time Block | [ServiceManager().RequestedTimeBlock()]  Displays the date and time of the time block that a tenant requested for maintenance scheduling. |
| Resolution | [ServiceManager().Resolution()]  Displays the Resolution as entered on the service issue's Description tile. |
| Scheduled Date | [ServiceManager().ScheduledDate()]  Displays the date entered in the Scheduled field of the issue. If the issue was added via the Maintenance Schedule page in Rent Manager Express, the scheduled date and time block displays. |
| Set History Filter | [ServiceManager().SetHistoryFilter()]  This function is designed to filter the total collection of service issue history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Signature On File | [ServiceManager().SignatureOnFile()]  Displays whether a service issue linked to a property, tenant, prospect, or unit has the Signature on file field checked. The function displays True if the field is checked; otherwise displays False. |
| Status | [ServiceManager().Status()]  Displays the Status selected on the service issue's Details tile. |
| Title | |  | | --- | | [ServiceManager().Title()]  Displays the Title as entered on the Issue details page. | |
| Total Hours | [ServiceManager().TotalHours()]  Displays the total hours spent on the service issue as displayed on the Details tile. This number is calculated by adding the amount of time any rmAppSuite Pro user has checked in, any time entered manually, and any time that added in the issue's History/Notes pop-up. |
| Update Date | [ServiceManager().UpdateDate()]  Displays the most recent date and time that the service issue was updated and saved. |
| User Defined Field | [ServiceManager().UserDefinedField()]  Displays the value of the issue-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vendor | [ServiceManager().Vendor()]  Display the Vendor selected on the service issue's Details. |
| Work Order | [ServiceManager().WorkOrder()]  Displays information from a line item on the service issue's Work Orders Table tile. |
| Work Order Count | [ServiceManager().WorkOrderCount()]  Displays the number of line items on the service issue's Work Orders Table tile. |

---

## Stage Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Stage.htm

This class examines data about violation stages. It is always preceded by the Violation class and can be followed by a stage-level scripting function. Violation information is pulled from the Violation details page.

|  |  |
| --- | --- |
| Example | [Violation().Stage().Action] |
| Result | Displays the text of the action defined for the current violation stage of the selected violation as listed on the Violation details page on the Stage Information tile. |

|  |  |
| --- | --- |
| Example | [Tenant().Violation().Stage().LetterTemplate] |
| Result | Displays the name of the letter template for the selected violation's current stage as listed in the violation's code group under Code Group Settings or, if the settings are overridden on a specific code, in the code's details. |

### Class Parameter

This class can specify a single, optional parameter: an index.

#### Index

An index allows you to return information about a specific violation stage on an account by using a number to identify each stage listed for the specified violation. For example, if there are three violation stages listed for a violation on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which violation stage you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first stage in the list for the violation.

[Violation().Stage(1).Name]

Displays the name of the second violation stage listed for the violation.

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Action | [Violation().Stage().Action]  Displays the text of the action defined in the Internal Actions field for the violation stage of the violation. |
| Amount | [Violation().Stage().Amount]  Displays the amount of the fine assessed, as defined in the Charge field for the violation stage of the violation. |
| Charge Type | [Violation().Stage().ChargeType]  Displays the charge type of the fine as defined in the Charge Type field for the violation stage of the violation. |
| Comply Days Actual | [Violation().Stage().ComplyDaysActual]  Displays the number of days the tenant has to remedy the violation before the violation is escalated to the next stage.  More Information  When a violation is escalated to the next violation stage, the stage Due Date can be manually overridden.  This scripting function displays the updated difference between the Due Date and Escalation Date for the stage. The Escalation Date is the date on which the violation advanced to the selected stage and can be viewed on the Escalate Violation pop-up. |
| Comply Days Original | [Violation().Stage().ComplyDaysOriginal]  Displays the default number of days the tenant has to remedy the violation as originally entered in the Days to Comply field when the violation stage was established.  More Information  When a violation is escalated to the next violation stage, the stage Due Date can be manually overridden.  Use [Violation().Stage().ComplyDaysActual] to see the updated difference between the Due Date and the Escalation Date for the stage. |
| Date | [Violation().Stage().Date]  Displays the notice date of the current violation stage. |
| Due Date | [Violation().Stage().DueDate]  Displays the date by which a violation must be resolved to prevent further escalation. By default, the Due Date of the current stage displays. |
| Letter Template | [Violation().Stage().LetterTemplate]  Displays the name of the letter template associated with the violation. Letter templates can be assigned to a violation code group, code, and stage. Rent Manager uses the following hierarchy to determine which letter template name displays for this scripting function:   | Letter Template Location | Order of Importance | | --- | --- | | Stage | Highest priority. If a default letter template is defined for the stage, this letter template displays. | | Code | Next priority. If no specific letter template is set for the stage, the letter template set for the code displays. | | Code Group | Lowest priority. If no specific letter template is set for the stage or code, the letter template set for the code group displays. | |
| Name | [Violation().Stage().Name]  Displays the Current Stage name as listed on the violation's Stage Information tile. |
| Stage Number | [Violation().Stage().StageNumber]  Displays the current stage's sequential number as listed in the # column on the violation's View Stage pop-up. |

---

## System Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/System.htm

This class is at the highest level of classes and can be followed by functions which retrieve system-level data. Additionally, system-level scripting functions can be used to make calculations.

|  |  |
| --- | --- |
| Example | [System.Ask("In what city were you born?")] |
| Result | Prompts the user to type the city where they were born. The result displays. |

|  |  |
| --- | --- |
| Example | [System.Date] |
| Result | Displays today's date in system default m/d/yyyy format. |

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Current User | [System.CurrentUser.Function]  This class retrieves data about the user currently logged in to Rent Manager. |
| System | [System.Function]  This class retrieves system-level data. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Abs | [System.Abs()]  Displays the absolute value of the given numeric value or the value returned by another script function. If a text value is used, the function returns a value of 0. |
| Ask | [System.Ask()]  Asks the Rent Manager user a question and collects the response. In most cases, the user response is either displayed or stored in a variable. |
| Closing Square Bracket | [System.ClosingSquareBracket]  Inserts a new closing square bracket ] in the results at the location of the statement. This is necessary when combining text with script since a normal closing square bracket is interpreted as ending a script statement. |
| Column Value | [System.ColumnValue()]  Allows columns in Report Writer to reference the results of another, previously-calculated column. This function works only in Report Writer (RW). |
| Company Code | [System.CompanyCode]  Returns the Company Code for your database. Your company code is provided to your company by LCS as an identifier for your database. This code can be used to access your database information from our web products such as Tenant Web Access (TWA), Owner Web Access (OWA), rmAppSuite Pro, and rmResident. |
| Compare | [System.Compare()]  Compares the values of two text strings. It returns 0 if the strings are equal, -1 if "String1" < "String2" alphabetically, and 1 if "String1" > "String2" alphabetically. The case of the characters in the strings is considered in such a way that A-Z > a-z. |
| Current Location | [System.CurrentLocation]  Returns the name of the Rent Manager location in which the tenant's data is stored. |
| Current Month | [System.CurrentMonth]  Displays the date range of the current month (for example, 05/01/2026 - 05/31/2026 for May). |
| Current Quarter | [System.CurrentQuarter]  Displays the date range of the current quarter (for example, 04/01/2026 - 06/30/2026 for Q2). |
| Current Year | [System.CurrentYear]  Displays the date range of the current year (for example, 01/01/2026 - 12/31/2026). |
| Date | [System.Date()]  Displays the current system date in the specified format. |
| Date Add | [System.DateAdd()]  Adjusts a date by adding or subtracting a specified interval of time. |
| Date Compare | [System.DateCompare()]  Compares two dates. It returns 0 if the dates are equal, -1 if "Date1" < "Date2", and 1 if "Date1" > "Date2." |
| Date Difference | [System.DateDifference()]  Calculates the difference between two specified dates as measured in the specified period. The result is the number of periods that "Date2" is greater than or less than "Date1."  The return value is rounded down to the nearest whole number, so fractional differences are not represented. |
| Day | [System.Day()]  Returns the day component of a date value. |
| Day of Week | [System.DayOfWeek()]  Given a value from 1 to 7, this function returns the day of the week, where 1 = Sunday. Values outside this range return Invalid. |
| Echo | [System.Echo()]  Prints a literal value, results of a script function, or a variable value. |
| Equal | [System.Equal()]  Compares the values of two text strings and returns 1 if they match and 0 if they don't match. The case of alphabetic characters must be the same to return a match. |
| First Day of Month | [System.FirstDayOfMonth()]  Returns the first date in a month of the specified date. If no date parameter is specified, it returns the first date of the current month. |
| First Day of Year | [System.FirstDayOfYear()]  Returns the first date in the year of the specified date. If no date parameter is specified, it returns the first date of the current year. |
| Format | [System.Format()]  Adjusts the formatting of a date, time, or numeric value. |
| If | [System.If()]  Tests a "Condition" parameter and then executes one of two specified statements. If the "Condition" is true, the code defined for "TruePart" is executed. Otherwise, the code defined for "FalsePart" is executed. |
| Image | [System.Image()]  Embeds the specified image file. A file path is used to specify the image file. |
| Image User Defined Field | [System.ImageUserDefinedField()]  Displays the image in the specified system-level image UDF. |
| Index Of | [System.IndexOf()]  Finds the first occurrence of "Value2" within "Value1" and returns the one-based index. If "Value2" is not found, it returns a value of 0. |
| Last Day Of The Month | [System.LastDayOfMonth()]  Returns the last date in the month of the specified date. If no date parameter is specified, it returns the last date of the current month. |
| Last Day Of The Year | [System.LastDayOfYear()]  Returns the last date in the year of the specified date. If no date parameter is specified, it returns the last date of the current year. |
| Last Month | [System.LastMonth]  Displays the date range of the previous month (for example, 04/01/2026 - 04/30/2026 if today's month is May). |
| Last Quarter | [System.LastQuarter]  Displays the date range of the previous quarter (for example, 01/01/2026 - 03/31/2026 if today's date is in Q2). |
| Last Year | [System.LastYear]  Displays the date range of the previous year (for example, 01/01/2026 - 03/31/2026). |
| Left | [System.Left()]  Returns a specified number of characters from the left side of a string. |
| Left Trim | [System.LeftTrim()]  Returns a text sting with the white space removed from the left of the first non-whitespace character. |
| Length | [System.Length()]  Returns the number of characters in a text string. |
| Line Feed | [System.LineFeed]  Inserts a new line in the results at the location of the statement. In many cases, LineFeed is used to conjunction with another scripting function. |
| Lower Case | [System.LowerCase()]  Returns a text string converted to lower case. |
| Maximum | [System.Maximum()]  Compares two numeric values and returns the larger value. If neither of the values are numeric, it returns 0. |
| Mid | [System.Mid()]  Returns a portion of a given value starting at the specified character and running for the specified number of characters. |
| Minimum | [System.Minimum()]  Compares two numeric values and returns the smaller value. If neither of the values are numeric, it returns 0. |
| Month | [System.Month()]  Returns the month component of a date value. A non-date returns a value of 1. |
| Next Month | [System.NextMonth]  Displays the date range of the upcoming month (for example, 01/01/2026 - 01/31/2026). |
| Next Quarter | [System.NextQuarter]  Displays the date range of the upcoming quarter (for example, 07/01/2026 - 09/30/2026 if today's date is in Q2). |
| Next Year | [System.NextYear]  Displays the date range of the upcoming year (for example, 01/01/2026 - 12/31/2026). |
| Number As Text | [System.NumberAsText()]  Converts the specified numeric value into written text including decimals represented as xx/100. Non-numeric values return a value of ZERO AND 00/100. |
| Number Suffix | [System.NumberSuffix()]  Returns the correct text suffix for a numeric value. Non-numeric values return nothing. |
| Opening Square Bracket | [System.OpeningSquareBracket]  Inserts a new opening square bracket [ in the results at the location of the statement. This is necessary when combining text with script since a normal opening square bracket is interpreted as starting a script statement. |
| Page Break | [System.PageBreak]  Inserts a page break in the results. Results occurring after the page break appear on a new page. In many cases, PageBreak is used in conjunction with another scripting function. |
| Posted Charges | [System.PostedCharges()]  Calculates the total of all recurring charges posted as of today. This function applies only to calculating recurring charge amounts.  More Information  This function is a part of the System class even though this function does not display with other System functions in letter templates or Report Writer. |
| Right | [System.Right()]  Returns a specified number of characters from the right side of a string. |
| Right Trim | [System.RightTrim()]  Returns a text string with the white space removed from the right of the first non-whitespace character. |
| Round | [System.Round()]  Processes a numeric value and rounds it to a specified level of precision. Non-numeric values return a value of 0. |
| Set Script Invalid | [System.SetScriptInvalid()]  Controls the output of a letter template in which it displays. If the value parameter is set to "True", the letter is not be output. This applies when the letter is output as an individual document or as part of a Document Packet or letter batch. |
| Tab | [System.Tab]  Inserts a tab in the results at the location of the statement. |
| Time | [System.Time()]  Displays the current system time in the specified format. |
| Trim | [System.Trim()]  Returns a text string with the white space removed from the left of the first non-whitespace character and the white space removed from the right of the last non-whitespace character. |
| Upper Case | [System.UpperCase()]  Returns a text string converted to upper case. |
| User Defined Field | [System.UserDefinedField()]  Displays the value system-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| User Full Name | [System.UserFullName]  Returns the first name and last name of the specified user. |
| User Name | [System.UserName]  Displays the username of the specified user. |
| While | [System.While()]  Tests a specified condition and executes a script statement repeatedly in a loop while the condition evaluates as true (or <>0). As soon as the specified condition evaluates as 0 or false, the statement is no longer executed. |
| Year | [System.Year()]  Returns the year component of a date value. A non-date returns a value of 1. |

---

## Tenant Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Tenant.htm

This class examines tenant account information and can either be followed by a tenant-level scripting function or another class associated with the tenant. This class pulls information from tenant accounts.

|  |  |
| --- | --- |
| Example | [Tenant().Balance()] |
| Result | Displays the balance of the tenant as listed on the tenant's Financials card. |

|  |  |
| --- | --- |
| Example | [Tenant().Status()] |
| Result | Displays the lease status of the associated tenant as listed on the tenant's scoreboard. |

|  |  |
| --- | --- |
| Example | [Tenant().Contact().PhoneNumber().FullNumber] |
| Result | Displays the full number and extension of the tenant's default phone number. |

|  |  |
| --- | --- |
| Example | [Tenant().Reservation().ArrivalDate] |
| Result | Displays the Arrival date listed on the tenant's reservation located on the tenant's Reservation Details page. |

### Class Parameters

This class can be passed a single, optional parameter: an ID or an index.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the account Create Date. You can find this ID by looking at the Account Number in the tenant's scoreboard. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Tenant().AccountNumber] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

More Information

A tenant ID may be specified only when Tenant is the parent class in a script as shown in the example below.

[Tenant(101).FirstName]

Displays the first name of the tenant with an account number of 101.

#### Index

An index allows you to return information about a specific tenant by using a number to identify each tenant listed. For example, if there are three tenants listed on a unit, they are referenced by indexes 0, 1, and 2. You can specify which tenant you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first tenant in the list.

More Information

An index may only be passed to this class when Tenant is considered a child class in the script, as shown in the below examples.

[Unit.Tenant(1).Balance()]

Display the balance of the first additional tenant associated with this unit. Since the Unit class indexes tenants based on occupancy, this would display the previous occupant of this unit (unless there are multiple tenants occupying the unit).

[ServiceIssue.Tenant(1).LastName]

Display the last name of the first additional tenant linked to the issue. Service issues index linked tenant accounts based on the order they display in the Links section.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Tenant().Address().Function]  This class retrieves address data from the Addresses tile on the Tenant details page. |
| Asset | [Tenant().Asset().Function]  This class retrieves data about the tenant's assets. |
| Contact | [Tenant().Contact().Function]  This class retrieves data from the View Contacts pop-up for the tenant account. |
| Contact By Type | [Tenant().ContactByType().Function]  This class retrieves data for a contact Type listed on the View Contacts pop-up for the tenant account. |
| Eviction | [Tenant().Eviction().Function]  This class retrieves data about eviction processes linked to a tenant. |
| Home | [Tenant().Home().Function]  This class retrieves data about assets designated as homes from the tenant's details page. |
| Lease | [Tenant().Lease().Function]  This class retrieves data about leases from the Lease Details pop-up for tenant account.  More Information  If you want to provide unit information for this tenant, it is recommended that you follow this class with the Unit class. |
| Loan | [Tenant().Loan().Function]  This class retrieves data about a tenant's owner-financed loans. |
| Pet | [Tenant().Pet().Function]  This retrieves data about a tenant's pets. |
| Phone Number | [Tenant().Contact().PhoneNumber().Function]  This class retrieves phone number data for the tenant. |
| Property | [Tenant().Property().Function]  This class retrieves data about the property marked as Default on the tenant account. |
| Prospect | [Tenant().Prospect().Function]  This class retrieves data from a tenant's prospect account if the tenant was created from a prospect record. |
| Reservation | [Tenant().Reservation().Function]  This class retrieves short term rental (STR) reservation data for the tenant. |
| Service Manager | [Tenant().ServiceManager().Function]  This class retrieves data from issues linked to a tenant. |
| Unit | [Tenant().Unit().Function]  This class retrieves data about the unit linked to a tenant. |
| Violation | [Tenant().Violation().Function]  This class retrieves violation data for the tenant. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Account Name | [Tenant().AccountName]  Displays the full name on the tenant's account.  Related Preferences  By default, the name displays with the First Name first. If Format Names by Last Name, First Name is checked in General Report Options (System Preferences), the name displays with the Last Name first. |
| Account Number | [Tenant().AccountNumber]  Displays the system-generated Account Number in the tenant's scoreboard. |
| Active End Date | [Tenant().ActiveEndDate]  Displays the Move Out date on the tenant's details page on the Leases tile. |
| Active Start Date | [Tenant().ActiveStartDate]  Displays the Move In date on the tenant's details page on the Leases tile. |
| Address Count | [Tenant().AddressCount]  Displays the total number of addresses entered in the Addresses section of the tenant's details page. |
| Balance | [Tenant().Balance()]  Displays the tenant's account balance as of a specific date. |
| CashPay Account Number | [Tenant().CashPayAccountNumber]  Displays the CashPay account number assigned by Zego to the tenant. |
| Charges List | [Tenant().ChargesList()]  Displays each charge linked to the selected tenant within a specified date range. |
| Comment | [Tenant().Comment]  Displays the text entered in the Comment tile of the Tenant details page. |
| Company Name | [Tenant().CompanyName]  Displays the Company Name for tenant accounts that have Is Company checked on the details page. |
| Contact Count | [Tenant().ContactCount()]  Displays the total number of contacts associated with the tenant's account. |
| Contact List | [Tenant().ContactList()]  Displays the names of all contacts listed on the tenant's View Contacts pop-up. |
| Create Date | [Tenant().CreateDate]  Displays the date and time the tenant's account was created and first saved. |
| Current Occupancy Count | [Tenant().CurrentOccupancyCount()]  Displays the total number of contacts listed on the View Contacts pop-up. |
| Current Occupancy List | [Tenant().CurrentOccupancyList()]  Displays the names of all contacts listed on the View Contacts pop-up. |
| Default Phone Number | [Tenant().DefaultPhoneNumber]  Displays the tenant's phone number marked as Default on the View Contacts pop-up. |
| Display Color | [Tenant().DisplayColor]  Displays the name of the color selected in the Display Color field of the tenant's Miscellaneous tile. |
| Display Color Code | [Tenant().DisplayColorCode]  Displays the hexadecimal code of the color selected in the Display Color field of the tenant's Miscellaneous tile. |
| Display Color ID | [Tenant().DisplayColorID]  Displays the internal Rent Manager color ID of the color selected in the Display Color field of the tenant's Miscellaneous tile. |
| Do Not Accept Checks | [Tenant().DoNotAcceptChecks]  Displays True if Don't Accept Checks is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Do Not Accept Payments | [Tenant().DoNotAcceptPayments]  Displays True if Don't Accept Payments is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Do Not Accept Partial Payments | [Tenant().DoNotAcceptPartialPayments]  Displays True if Don't Accept Partial Payments is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Do Not Allow TWA Payments | [Tenant().DoNotAllowTWAPayments]  Displays True if Don't Allow TWA Payments is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Do Not Charge Late Fees | [Tenant().DoNotChargeLateFees]  Displays True if Don't Charge Late Fee is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Do Not Print Statements | [Tenant().DoNotPrintStatements]  Displays True if the tenant's Statement Method field is set to No Statement or <Use Property Default> while the property's Statement Method field is set to No Statement. Otherwise, displays False. |
| Do Not Send AR Automation Notifications | [Tenant().DoNotSendARAutomationNotifications]  Displays True if Don't Send AR Automation Notifications is checked on the tenant's Miscellaneous tile. Otherwise, False displays. |
| Eviction Count | [Tenant().EvictionCount()]  Displays the number of open and closed eviction processes associated with a tenant. |
| Eviction List | [Tenant().EvictionList()]  Displays a tab-separated list of a tenant's eviction process(es) and associated information. |
| First Name | [Tenant().FirstName]  Displays the First Name as entered on the tenant's General tile. |
| Fixed Amount | [Tenant().FixedAmount]  Displays the value entered in the Fixed Amount field of the Late Fees window. |
| Full Name | [Tenant().FullName]  Displays information from the tenant's View Contacts pop-up.  Related Preferences  By default, the name displays with the First Name first. If Format Names by Last Name, First Name is checked in General Report Options (System Preferences), the name displays with the Last Name first. |
| Has Loan | [Tenant().HasLoan]  Displays True if the tenant has any owner-financed loans; otherwise displays False. |
| History Count | [Tenant().HistoryCount()]  Displays the total number of history/notes on the tenant's History/Notes pop-up. |
| Image User Defined Field | [Tenant().ImageUserDefinedField()]  Displays the image in the specified image UDF for the tenant. |
| Is Company | [Tenant().IsCompany]  Displays 1 if Company is checked on the tenant's General tile; otherwise, 0 displays. |
| Is Prospect | [Tenant().IsProspect]  Displays False if used in a tenant letter template. |
| Is Weekly | [Tenant().IsWeekly]  Displays 1 if the Rent Period is Weekly on the tenant's General tile. Otherwise, displays 0. |
| Last Name | [Tenant().LastName]  Displays the Last Name as entered on the tenant's General tile. |
| Last Payment Amount | [Tenant().LastPaymentAmount]  Displays the amount of the last payment made by the tenant. |
| Last Payment Date | [Tenant().LastPaymentDate]  Displays the date of the last payment made by the tenant. |
| Late Fee Amount | [Tenant().LateFeeAmount()]  Displays the total late fees associated with the tenant's account as of the specified date. |
| Lease Count | [Tenant().LeaseCount]  Displays total number of leases listed on the tenant's View Leases pop-up. |
| Lease List | [Tenant().LeaseList]  Displays the unit names associated with the leases on the tenant's View Leases pop-up. |
| Loan Count | [Tenant().LoanCount]  Displays the number of owner-financed loans associated with the tenant's account. Both open and closed loans are included in the count.  If the tenant has never had a loan, this function returns a 0. |
| Loan List | [Tenant().LoanList]  Displays the Reference number of all owner-financed loans associated with the tenant's account. Both open and closed loans are included. The reference numbers are listed in order by origination date, with the oldest first. |
| Lockbox ID | [Tenant().LockboxID]  Displays the Company Code, the number of the tenant's associated Lockbox barcode, and the tenant's account number appended as a string. |
| Next Recurring Charge Change Date | [Tenant().NextRecurringChargeChangeDate()]  Displays the date of the next scheduled change to the recurring charge on the tenant's  View Recurring Charges. Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The next recurring charge change date is one day after that recurring charge's To Date. |
| Note | [Tenant().History().Note()]  Displays information about the most recent note on the tenant's History/Notes tile. |
| Oldest Active Charge Age | [Tenant().OldestActiveChargeAge]  Displays the age, in days, of the oldest unpaid charge on the tenant's account. |
| Open Charges Amount | [Tenant().OpenChargesAmount()]  Displays the total amount of open charges as listed on the tenant's View Transactions pop-up. |
| Open Charges List | [Tenant().OpenChargesList()]  Displays a list of each of open charge on the tenant's View Transactions pop-up. |
| Payments | [Tenant().Payments()]  Displays a list of payments made by the tenant. The function creates a separate line for each payment that includes the date and amount of each transaction.  [Class().Reservation(ReservationCount - 1).Payments]  Displays a list of payments made for the most recent reservation. The function creates a separate line for each payment that includes the date and amount of each transaction. |
| Per Date Late Fee Amount | [Tenant().PerDateLateFeeAmount]  Displays the Amount as entered in the Per Day Options section on the tenant Late Fees pop-up. |
| Pet Count | [Tenant().PetCount]  Displays the total number of pets on the tenant account in the Pets tile. |
| Portal User Name | [Tenant().PortalUserName]  Displays the Username for the tenant's Tenant Web Access account. |
| Previous Recurring Charge Change Date | [Tenant().PreviousRecurringChargeChangeDate()]  Displays the date of the previous scheduled change to the recurring charge on the tenant's  View Recurring Charges pop-up for the selected lease. Based on the value of the parameters, Rent Manager determines which iteration of the recurring charge to examine. The previous recurring charge change date is the date in that recurring charge's From Date. |
| Recurring Charge List | [Tenant().RecurringChargeList()]  Displays a list of all active recurring charges as listed on the tenant's View Recurring Charges pop-up. |
| Recurring Charges | [Tenant().RecurringCharges()]  Displays the total sum of active recurring charges as listed on the tenant's View Recurring Charges pop-up. |
| Renewal Pricing | [Tenant().RenewalPricing()]  Displays the price of the renewal associated with Rainmaker LRO. |
| Renewal Pricing List | [Tenant().RenewalPricingList()]  Displays a list of prices for renewals associated with Rainmaker LRO. |
| Rent Due Day | [Tenant().RentDueDay]  Displays the Due Day value entered on the tenant's General tile.  If the Rent Period is Weekly or Daily, a value of 0 displays. |
| Rent Period | [Tenant().RentPeriod]  Displays whether Daily, Weekly, or Monthly is selected for the Rent Period field on the tenant's General tile. |
| Rent Recurring Charges | [Tenant().RentRecurringCharges()]  Displays the total amount of active rent recurring charges as listed on the tenant's View Recurring Charges pop-up. Charge types that are designated as rent charges are specified for each property in the Rent Charge Type field on the property Other Information tile. |
| Screening Count | [Tenant().ScreeningCount]  Displays the number of screening reports on the tenant’s History/Notes pop-up. |
| Security Deposit Held | [Tenant().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for the tenant. |
| Set Contact Type Filter | [Tenant().SetContactTypeFilter]  This function is designed to filter the total collection of contacts associated with the tenant based on the assigned parameter values. |
| Set History Filter | [Tenant().SetHistoryFilter()]  This function is designed to filter the total collection of tenant history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Status | [Tenant().Status]  Displays the current Status as listed on the tenant's scoreboard. |
| Tenant Loan Count | [Tenant().TenantLoanCount]  Displays the total number of owner-financed loans associated with the tenant's account. |
| Total Allocations | [Tenant().TotalAllocations()]  Displays the total value of paid allocations associated with the tenant. |
| Total Charged | [Tenant().TotalCharged()]  Displays the total amount of charges posted to the tenant's View Transactions pop-up. |
| Total Credits | [Tenant().TotalCredits()]  Displays the total amount of credits posted to the tenant's View Transactions pop-up. |
| Total Payments | [Tenant().TotalPayments()]  Displays the total amount of the tenant's payments received on selected charge types within a specified date range. |
| Total Prepay Allocations | [Tenant().TotalPrepayAllocations()]  Displays the total value of prepayments and/or credits that are unapplied to charges at the specified tenant. |
| Transactions | [Tenant().Transactions()]  Displays each transaction associated with the tenant within a specified date range. Each transaction can be displayed on a separate line and shown as a string of one or more specified transaction data fields. If no fields are specified in the Format parameter, the results default to the transaction date, description, and amount separated by tabs.  A new line with the default formatted text string (date, description, and amount separated by tabs) for each transaction linked to the current tenant displays, as shown below. |
| Unit Count | [Tenant().UnitCount]  Displays the total number of units leased by the tenant. |
| Unit List | [Tenant().UnitList]  Displays the Name of the each unit leased by the tenant. |
| Update Date | [Tenant().UpdateDate]  Displays the most recent date and time that the tenant account was updated and saved. |
| Update User | [Tenant().UpdateUser]  Displays the name of the user who last updated and saved the tenant's account. |
| User Defined Field | [Tenant().UserDefinedField()]  Displays the value of the tenant-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Utility Readings History | [Tenant().UtilityReadingsHistory()]  Displays the tenant's metered utilities information based on the metered utility charge type as of a specified date.  This function retrieves the utility information and stores it in internal variables. Used by itself, this function does not display the value that was stored for each variable. |

---

## Unit Type Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Unit-Type.htm

This class examines unit type data as entered on the unit's details page. It is preceded by the Unit class and can be followed by a unit type-level scripting function.

|  |  |
| --- | --- |
| Example | [Unit().UnitType.Bedrooms] |
| Result | Displays the number of bedrooms for the unit type of the unit. |

|  |  |
| --- | --- |
| Example | [Tenant().Lease().Unit().UnitType.Bathrooms] |
| Result | Displays the number of bathrooms for the unit type of the tenant's leased unit. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Bathrooms | [Unit().UnitType.Bathrooms]  Displays the number of bathrooms as entered on the unit type's General tile. |
| Bedrooms | [Unit().UnitType.Bedrooms]  Displays the number of bedrooms as entered on the unit type's General tile. |
| Description | [Unit().UnitType.Description]  Displays the text entered in the Description field on the unit type's General tile. |
| Is Other Rentable Item | [Unit().UnitType.IsOtherRentableItem]  Displays True if unit type has Other Rentable Item checked on the General tile. Otherwise, displays False. |
| Name | [Unit().UnitType.Name]  Displays the Unit Type name as entered on the unit type General tile. |
| Unit Type ID | [Unit().UnitType.UnitTypeID]  Displays the system generated unit type ID for the unit type. |
| Unit Type Image | [Unit().UnitType.UnitTypeImage()]  Displays a selected image uploaded to the unit type details page. |

---

## Unit Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Unit.htm

This class examines unit information and can be followed by either a unit-level scripting function or another class associated with the unit.

|  |  |
| --- | --- |
| Example | [Unit().Bedrooms] |
| Result | Displays the number of bedrooms in the unit as entered on the Unit details page for the unit. |

|  |  |
| --- | --- |
| Example | [Unit().Address().State] |
| Result | Displays the state of the unit's address marked as Default as entered on the Unit details page for the unit. |

### Class Parameters

This class can specify a single, optional parameter: an ID.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the unit's creation date. This number does not display on any window but may be used in scripting. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Unit().UnitID] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

[Unit(102).Floor]

Displays the Floor as entered on the unit's General tile for the unit with the ID of 102.

#### Index

An index allows you to return information about a specific unit by using a number to identify each unit listed. For example, if there are three units listed, they are referenced by indexes 0, 1, and 2. You can specify which unit you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Unit().Address().Function]  This class retrieves address data from the Addresses tile on the Unit details page. |
| Asset | [Unit().Asset().Function]  This class retrieves asset data from the Assets tile on the Unit details page. |
| Marketing | [Unit().Marketing.Function]  This class retrieves data from the unit's Marketing Setup pop-up. |
| Property | [Unit().Property().Function]  This class retrieves property data for the associated unit. |
| Service Manager | [Unit().ServiceManager().Function]  This class retrieves data from service issues linked to a unit. |
| Tenant | [Unit().Tenant().Function]  This class retrieves data about the tenant occupying the unit. |
| Unit Type | [Unit().UnitType().Function]  This class retrieves data from the Unit Type field on the General tile of the unit. |
| Violation | [Unit().Violation().Function]  This class retrieves violation data for a tenant associated with the unit. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Address Count | [Unit().AddressCount]  Displays the number of addresses entered for the selected unit. |
| Aggregate Chart Value | [Unit().AggregateChartValue()]  Displays unit-level financial data based on the function's required Name parameter.  This scripting function must be used in conjunction with the unit FillChart function, which must be run first to generate the collection of financial data as defined by your parameters (e.g., date range and accounting method). This script can then be used to retrieve a selected value from that data. For more information, refer to Fill Chart Function (Script). |
| Amenities Count | [Unit().AmenitiesCount]  Displays the number of amenities checked on the unit's Amenities tile. |
| Amenities List | [Unit().AmenitiesList]  Displays a list of amenities (separated by commas) as entered on the unit's Amenities tile. |
| Amenity | [Unit().Amenity()]  Displays the name of a checked amenity as listed on the unit's Amenities tile. |
| Amps | [Unit().Amps]  Displays the number of amperes (amps) the outlet is rated for, which is entered on the unit's RV / Campground Information tile. |
| Apply Now URL | [Unit().ApplyNowURL]  Displays the Apply Now URL at which an application can be submitted for the unit. |
| Asset Count | [Unit().AssetCount]  Displays the number of assets assigned to the unit. |
| Asset List | [Unit().AssetList]  Displays a list of asset names (separated by commas) assigned to the unit. |
| Availability | |  | | --- | | [Unit().Availability()]  Displays unit availability data for the selected field. | |
| Available | [Unit().Available()]  Displays True if the unit is available and False if it is not available. |
| Bathrooms | [Unit().Bathrooms]  Displays the number of bathrooms as entered on the unit's Miscellaneous tile. |
| Bedrooms | [Unit().Bedrooms]  Displays the number of bedrooms as entered on the unit's Miscellaneous tile. |
| Chart Value | [Unit().ChartValue()]  Displays unit-level account data based on the function's required GL Account Number and Field parameters.  This scripting function must be used in conjunction with the Unit FillChart function, which must be run first in your scripting to generate the collection of financial data as defined by your parameters (e.g., date range and accounting method). This script can then be used to retrieve a selected value from that data. For more information, refer to Fill Chart Function (Script). |
| Comment | [Unit().Comment]  Displays the text entered in the Comment field of the Unit's General tile. |
| Current Tenant Count | [Unit().CurrentTenantCount]  Displays number of tenants currently occupying the unit. |
| Days Vacant | [Unit().DaysVacant()]  Displays the number of days the unit has been vacant. If the unit it currently occupied or has never been occupied, nothing displays. |
| Display Color | [Unit().DisplayColor]  Displays the name of the color selected in the Display Color field of the unit's General tile. |
| Display Color Code | [Unit().DisplayColorCode]  Displays the hexadecimal code of the color selected in the Display Color field of the unit's General tile. |
| Display Color ID | [Unit().DisplayColorID]  Displays the internal Rent Manager color ID of the color selected in the Display Color field of the unit's General tile. |
| Fill Chart | [Unit().FillChart()]  Displays a collection of unit-specific GL account data related to the unit.  This scripting function must be used in conjunction with the other Unit ChartValue functions. For more information, refer to Chart Value Function (Script) and Aggregate Chart Value Function (Script). |
| Floor | [Unit().Floor]  Displays the Floor as entered on the unit's General tile. |
| History Count | [Unit().HistoryCount()]  Displays the total number of history/notes on the unit's History/Notes pop-up. |
| Image Count | [Unit().ImageCount()]  Displays the total number of images uploaded to the unit details page. |
| Image URL | [Unit().ImageURL()]  Displays the URL address for a selected image uploaded to the unit details page. |
| Image User Defined Field | [Unit().ImageUserDefinedField()]  Displays the image in the specified image UDF for the unit. |
| Is Asset | [Unit().IsAsset]  Displays True if the unit is an asset; otherwise, False displays. |
| Last Move Out | [Unit().LastMoveOut()]  Displays the most recent Move Out Date as specified on the unit's Occupancy tile. |
| Market Rent | [Unit().MarketRent()]  Displays the total amount of Market Rent for the unit, as entered on the View Market Rent pop-up. |
| Max Occupancy | [Unit().MaxOccupancy]  Displays the Max Occupancy of the unit as entered on the unit's Miscellaneous tile. |
| Move In Count | [Unit().MoveInCount()]  Displays the number of move ins as listed on the unit's Occupancy tile. |
| Move Out Count | [Unit().MoveOutCount()]  Displays the number of move outs as listed on the unit's Occupancy tile. |
| Name | [Unit().Name]  Displays the Name as entered on the unit General tile. |
| Note | [Unit().History().Note()]  Displays information about the most recent note on the unit's History/Notes tile. |
| Pricing | |  | | --- | | [Unit().Pricing()]  Displays Rainmaker LRO pricing information. | |
| Pricing List | |  | | --- | | [Unit().PricingList()]  Displays a list of the pricing information for Rainmaker LRO. | |
| Prohibited Equipment | [Unit().ProhibitedRVs]  Displays a list of prohibited RV types and other prohibited equipment as defined on the unit's RV/Campground Information tile. |
| Pull Through | [Unit().PullThrough]  Displays Yes if Pull-Through is checked on the unit's RV / Campground Information tile; otherwise, displays No. |
| Security Deposit Charged | [Unit().SecurityDepositCharged()]  Displays the total amount of all security deposits posted for all tenants associated with the unit. |
| Security Deposit Held | [Unit().SecurityDepositHeld()]  Displays the total amount of all security deposits currently held for all tenants associated with the unit. |
| Security Deposit Received | [Unit().SecurityDepositReceived()]  Displays the total amount of security deposits paid by all tenants associated with the unit. |
| Security Deposit Refunded | [Unit().SecurityDepositRefunded()]  Displays the total amount of security deposits refunded to tenants associated with the unit. |
| Set History Filter | [Unit().SetHistoryFilter()]  This function is designed to filter the total collection of unit history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Site Classification | [Class().Unit().SiteClassification()]  Displays the site classification assigned to the unit, as shown on the unit's details page. |
| Site Classification Count | [Class().Unit().SiteClassificationCount()]  Displays the number of site classifications associated with the home-type asset located at the unit. |
| Site Classification List | [Class().Unit().SiteClassificationList()]  Displays the list of site classifications assigned to the unit, as shown on the unit's details page. |
| Slide Outs | [Unit().SlideOuts]  Displays the value of the RV slide outs allowed at the unit as listed on the unit's RV/Campground Information tile. |
| Square Footage | [Unit().SquareFootage]  Displays the Square Footage as entered on the unit's Miscellaneous tile. |
| STR Marketing Description | [Unit().STRMarketingDescription]  Displays the unit's Marketing Description as entered on the unit's details page in the Miscellaneous section. |
| Tenant Count | [Unit().TenantCount()]  Displays the number of tenants associated with the unit. |
| Tenant List | [Unit().TenantList]  Displays the full names of all current and past tenants associated with the unit. |
| Total Accounts | [Unit().TotalAccounts()]  Displays the number of current occupants for the unit as entered on the unit's Occupancy tile. |
| Total Allocations | [Unit().TotalAllocations()]  Displays the total value of paid allocations for all tenants associated with the unit. |
| Total Occupants | [Unit().TotalOccupants()]  Displays the total number of contacts associated with the unit, as listed on the tenant's View Contacts pop-up. |
| Total Prepay Allocations | [Unit().TotalPrepayAllocations()]  Displays the total value of prepayments and/or credits that are unapplied to charges associated with the specified unit. |
| Total Unit Default Security Deposit | [Unit().TotalUnitDefaultSecurityDeposit()]  Displays the total value of all unit-level security deposits as listed in the unit's Default Security Deposits tile. |
| Unit Availability | [Unit().UnitAvailability()]  Displays Occupied or Vacant according to the unit's status. |
| Unit ID | [Unit().UnitID]  Displays the system-generated ID of the selected unit. |
| Unit Image | [Unit().UnitImage()]  Displays a selected image uploaded to the unit details page. |
| Unit Length | [Unit().UnitLength]  Displays the length listed on the unit's RV / Campground Information tile. The output can include whole numbers and decimals, formatted as displayed below:  33.00 |
| Unit Recurring Charges | [Unit().UnitRecurringCharges()]  Displays the total amount of unit-level recurring charges, as specified on the unit View Recurring Charges pop-up. |
| Unit Rent Recurring Charges | [Unit().UnitRentRecurringCharges()]  Displays the total amount of unit-level rent recurring charges, as specified on the unit View Recurring Charges pop-up. Charge types that are designated as rent charges are specified for each property in the Rent Charge Type field on the property Other Information tile. |
| Unit Status | [Unit().UnitStatus()]  Displays the name of the current status of the unit as listed in the Unit Status tile. |
| Unit Status Information | [Unit().UnitStatusInformation()]  Displays status information of the unit as listed in the Unit Status tile. |
| Unit Width | [Unit().UnitWidth]  Displays the width listed on the unit's RV / Campground Information tile. The output can include whole numbers and decimals, formatted as displayed below:  9.00 |
| User Defined Field | [Unit().UserDefinedField()]  Displays the value of the unit-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |

---

## Vendor Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Vendor.htm

This class examines vendor account information as entered on the vendor's details page. It can either be followed by a vendor-level scripting function or another class associated with a vendor.

|  |  |
| --- | --- |
| Example | [Vendor().Address().FullAddress] |
| Result | Displays the vendor's full address (Street1, Street2, City, State, Postal Code) that is marked as Default on the vendor Addresses tile. |

|  |  |
| --- | --- |
| Example | [Vendor().PaymentMethod] |
| Result | Displays the default payment method to be used when a bill should be paid for the selected vendor as entered in the Payment Method field on the vendor Bill Settings tile. |

|  |  |
| --- | --- |
| Example | [Vendor().Contact().PhoneNumber().FullNumber] |
| Result | Displays the full number and extension of the vendor's default phone number. |

### Class Parameters

This class can specify a single, optional parameter: an ID.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the account Create Date. This number does not display on any page, but may be used within scripting. If no ID is specified, Rent Manager defaults to using the ID of the account selected before running the script.

To learn the ID number of a selected account, the script [Vendor().VendorID] can be used. Entering a distinct ID in this class parameter allows you to specify the account that the following function examines.

[Vendor(223).Balance()]

Displays the balance of the vendor with an account number of 223.

More Information

A vendor ID may be specified only when the Vendor class is considered the parent class in a script as shown in the example.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Address | [Vendor().Address().Function]  This class retrieves address data from the Addresses tile on the Vendor details page. |
| Contact | [Vendor().Contact().Function]  This class retrieves contact information for the vendor. |
| Phone Number | [Vendor().Contact().PhoneNumber().Function]  This class retrieves phone number data for the vendor. |
| Service Manager | [Vendor().ServiceManager().Function]  This class retrieves data from service issues linked to a vendor. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Account Number | [Vendor().AccountNumber]  Displays the Account Number entered on the Bill Settings tile for the vendor. |
| Address Count | [Vendor().AddressCount]  Displays the number of addresses entered for the vendor. |
| Auto Fill Checks | [Vendor().AutoFillChecks]  Displays True if Auto-Fill Check/Bill Information is checked on the vendor's Bill Settings tile and False if unchecked. |
| Balance | [Vendor().Balance()]  Displays the vendor's account balance as of a specified date. |
| Balance 1099 | [Vendor().Balance1099]  Displays the YTD 1099 Balance, which can be entered by clicking the YTD Balances button on the Tax Information tile for the vendor. |
| Calc 1099 Checks | [Vendor().Calc1099Checks()]  Displays the calculated 1099 check balance as of a specified date for the vendor. |
| Category | [Vendor().Category]  Displays the text entered in the Category field on the vendor's details page. |
| Check Payee Name | [Vendor().CheckPayeeName]  Displays the name to use when writing checks for the vendor, as entered in the Payee field on the General tile for the vendor. |
| Comment | [Vendor().Comment]  Displays the text entered in the Comment tile of the Vendor details page. |
| Contact Count | [Vendor().ContactCount()]  Displays the number of contacts associated with the vendor. |
| Contact List | [Vendor().ContactList()]  Displays a list of contacts associated with the vendor. |
| Create Date | [Vendor().CreateDate]  Displays the date the vendor was created and first saved. |
| Default Account | [Vendor().DefaultAccount]  Displays the Default Account selected on the vendor's Bill Settings tile. |
| Default Phone Number | [Vendor().DefaultPhoneNumber]  Displays the vendor's phone number marked as Default on the View Contacts pop-up. |
| History Count | [Vendor().HistoryCount()]  Displays the total number of history/notes on the vendor's History/Notes pop-up. |
| Image User Defined Field | [Vendor().ImageUserDefinedField()]  Displays the image in the specified image UDF for the vendor. |
| Insurance Expiration Date | [Vendor().InsuranceExpirationDate]  Displays the Insurance Expiration Date as entered on the vendor's Miscellaneous tile. |
| Is 1099 | [Vendor().Is1099]  Displays True if 1099 Vendor is checked on the vendor's Tax Information tile; otherwise, displays False. |
| Is Active | [Vendor().IsActive]  Displays True if Active is enabled on the vendor General tile; otherwise, displays False. |
| Is Private | [Vendor().IsPrivate]  Displays 1 if Private is checked on the vendor's General tile; otherwise, displays 0. |
| Name | [Vendor().Name]  Displays the Name as entered on the vendor General tile. |
| Note | [Vendor().History().Note()]  Displays information about the most recent note on the vendor's History/Notes tile. |
| Payment Method | [Vendor().PaymentMethod]  Displays the Payment Method entered on the vendor Bill Settings tile. |
| Set Contact Type Filter | [Vendor().SetContactTypeFilter]  This function is designed to filter the total collection of contacts associated with the vendor based on the assigned parameter values. |
| Set History Filter | [Vendor().SetHistoryFilter()]  This function is designed to filter the total collection of vendor history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Tax ID | [Vendor().TaxID]  Displays the 1099 tax ID as entered on the vendor Tax Information tile. |
| Total Bills | [Vendor().TotalBills()]  Displays the total amount of bills posted to the Vendor Transactions pop-up. |
| Total Credits | [Vendor().TotalCredits()]  Displays the total amount of credits as listed on the Vendor Credits pop-up. |
| Total Paid | [Vendor().TotalPaid()]  Displays the total amount of payments made with a Checks payment method as listed on the Vendor Transactions pop-up. |
| Total Payment | [Vendor().TotalPayment]  Displays the total amount of payments received on specified charge types within a date range for the vendor. |
| Update Date | [Vendor().UpdateDate]  Displays the most recent date and time that the vendor account was updated and saved. |
| User Defined Field | [Vendor().UserDefinedField()]  Displays the value of the vendor-type user defined field (UDF). The Name of the desired UDF must be specified as a parameter. An example is shown below. |
| Vendor ID | [Vendor().VendorID]  Displays the system-generated vendor ID number. |
| Workers Comp Expiration Date | [Vendor().WorkersCompExpirationDate]  Displays the Workers Comp Expiration Date as listed on the vendor Miscellaneous tile. |

---

## Violation Class (Script)

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Class/Violation.htm

This class examines information associated with violations. It can be preceded by a Tenant or Unit class and can be followed by a violation-level scripting function or another class associated with the violation. Violation information is pulled from the Violation details page.

|  |  |
| --- | --- |
| Example | [Violation().Code] |
| Result | Displays the name of the violation code or rule as listed on the violation's scoreboard. |

|  |  |
| --- | --- |
| Example | [Tenant().Violation().ViolationDate] |
| Result | Displays the date on which the violation occurred as displayed on the Violation details page in the Violation Date field. |

### Class Parameters

A single, optional parameter may be specified for this class: an ID or index.

#### ID

The ID is a system-generated, unique number assigned by Rent Manager. The ID is assigned in the order of the violation Create Date. This number does not display on any window but may be used within scripting. If no ID is specified, Rent Manager defaults to using the ID of the violation selected before running the script.

To learn the ID number of a selected violation, the script [Violation().ViolationID] can be used. Entering a distinct ID in this class parameter allows you to specify the violation that the following function examines.

[Violation(23).ViolationUpdateDate]

Displays the date and time of the violation with the system-generated ID of 23 was most recently updated and saved in Rent Manager.

#### Index

An index allows you to return information about a specific violation on an account by using a number to identify each violation listed. For example, if there are three violations listed on a tenant’s account, they are referenced by indexes 0, 1, and 2. You can specify which violation you want Rent Manager to return information about by referencing an index in your script. If no index is specified, Rent Manager defaults to an index of 0, which represents the first violation in the list.

[Tenant().Violation().IsClosed]

Displays True if the tenant's most recent violation has the Closed field on the violation checked and a Closed date is entered. If Closed is not checked, False displays.

More Information

An index may be specified only when the Violation class is considered a child class in the script as shown in the example.

### Recommended Classes

This class is often followed by one of these recommended classes. Adding an additional class lets you use a function in the additional class.

Function represents a scripting function that must be inserted into the script. For a complete list of functions, refer to Script Functions.

| Class | Description |
| --- | --- |
| Stage | [Violation().Stage().Function]  This class retrieves data about violation stages. |

### Available Functions

This class can be followed by any of these scripting functions. Functions with parameters are hyperlinked in the table below.

| Function | Description |
| --- | --- |
| Category Description | [Violation().CategoryDescription]  Displays the description of the violation category associated with the selected violation. |
| Category Is Active | [Violation().CategoryIsActive]  Displays True to indicate that the violation category of the selected violation is available for use, which is determined by a check in the Active field on Violation Categories page. Otherwise, False displays. |
| Category Name | [Violation().CategoryName]  Displays the name of the violation category associated with the selected violation. |
| CCR Reference | [Violation().CCRReference]  Displays the reference for the violation that precedes the text of the associated code as entered in the CC&R Reference field on the Violation details page. |
| Close Date | [Violation().CloseDate]  Displays the date on which the selected violation was closed as entered in the Closed field on the Violation details page. |
| Code | [Violation().Code]  Displays the name of the individual violation code or rule for the selected violation. |
| Code Group Name | [Violation().CodeGroupName]  Displays the name of the violation code group for the selected violation. |
| Create Date | [Violation().CreateDate]  Displays the date and time the violation was created and first saved. |
| Current Stage Index | [Violation().CurrentStageIndex]  Displays the index number for the violation's current stage.  Rent Manager's indexing always starts with 0, so the output is always one less than the current stage of the violation. For example, if you ran this script and selected a violation in stage 3, the script outputs 2. |
| Description | [Violation().Description]  Displays the text entered in the Description field on the violation’s Violation Details tile. |
| History Count | [Violation().HistoryCount()]  Displays the total number of history/notes on the violation's History/Notes pop-up. |
| Image | [Violation().Image()]  Displays the image uploaded to the violation's Violation Image tile. |
| Internal Notes | [Violation().InternalNotes]  Displays the violation code's Internal Notes as displayed on the violation's Violation Details tile. |
| Is Closed | [Violation().IsClosed]  Displays True if the Closed field on the Violation Details tile is checked; otherwise, False displays. |
| Note | [Violation().History().Note()]  Displays information about the most recent note on the violation's History/Notes tile. |
| Resolve Action | [Violation().ResolveAction]  Displays the text that specifies what must be done to remedy the violation as entered in the Action To Resolve field on the Violation Details tile. |
| Set History Filter | [Violation().SetHistoryFilter()]  This function is designed to filter the total collection of violation history/note items based on the assigned parameter values. This filtered collection becomes the data set used by the Note and HistoryCount functions that are run after it is applied. It remains in effect until it is run again with different parameters. |
| Stage Count | [Violation().StageCount]  Displays the number of stages defined for the violation. |
| Update Date | [Violation().UpdateDate]  Displays the most recent date and time that the violation was updated and saved. |
| Violation Count | [Class().Violation().ViolationCount]  Displays the total number of violations associated with the tenant or unit. To return a value, this function must be used with the Tenant or Unit class preceding the Violation class as represented by .Class in the syntax. |
| Violation Date | [Violation().ViolationDate]  Displays the Violation Date date as listed on the Violation Details tile. |
| Violation ID | [Violation().ViolationID]  Displays the system-generated violation ID number. |
| Violation List | [Class().Violation().ViolationList()]  Displays the Code, Category, and Escalation Date for all violations associated with the tenant or unit. To return a value, this function must be used with the Tenant or Unit class preceding the Violation class as represented by .Class in the syntax. |

---
