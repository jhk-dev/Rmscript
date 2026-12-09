<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Image-User-Defined-Field.htm -->
# Image User Defined Field Function (Script)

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

## Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[ImageUserDefinedField("Name")]

### Name

Specify the name of the image UDF to display.

[ImageUserDefinedField("Pet Photo")]

Displays the image in the Pet Photo image UDF.

## Script Examples

The following scripts show various ways the function can be used:

[ServiceManager.ImageUserDefinedField("Before Image")]

Displays the image in the issue-type image UDF Before Image for the associated issue.

[Tenant.Contact(1).ImageUserDefinedField("Pet")]

Displays the image in the contact-type image UDF Pet for the tenant's second contact.

[Vendor.ImageUserDefinedField("Vendor Logo")]

Displays the image in the vendor-type image UDF Vendor Logo for the vendor.
