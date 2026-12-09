<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Commercial-User-Defined-Field.htm -->
# Commercial User-Defined Field Function (Script)

This function displays the information defined for the Commercial Lease user-defined field (UDF) of the selected entity, as shown on the lease details pop-up's User Defined Fields tile.

Classes that utilize this function and the location where the scripting information is pulled from in Rent Manager can be found in the table below.

| Class | Syntax |
| --- | --- |
| Lease | [Tenant.Lease.CommercialUserDefinedField()]  Displays the information in the specified UDF for the tenant's commercial lease. |
| Renewal | [Tenant.Lease.Renewal(Tenant.Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField()]  Displays the information in the specified UDF found on the tenant's most recent commercial lease.  More Information  If you insert a function from the Insertable Fields list in a letter template, the index automatically populates with a scripted formula: (Lease.LeaseRenewalCount() - 1). This allows you to return data for the most recent lease renewal created for the tenant. |

## Parameters

Parameters change what the function examines and/or how it displays results. The parameters available to this function are indicated below and must be specified in the order listed in the following syntax. Required parameters must be assigned values for the function to work. For Optional parameters, if no value is provided in the script, Rent Manager uses default values.

[CommercialUserDefinedField("Name")]

### Name

Specify the name of the commercial lease UDF to display.

CommercialUserDefinedField("Commercial Lease Comments")]

Displays the information defined in the Commercial Lease Comments commercial lease UDF.

## Script Examples

The following scripts show various ways the function can be used:

[Tenant.Lease.Renewal(Lease.LeaseRenewalCount() - 1).CommercialUserDefinedField("Attached Documents")]

Displays the information in the commercial lease-type UDF Attached Documents on the User Defined Fields tile of the current tenant's most recent commercial lease.

[Tenant.Lease.CommercialUserDefinedField("Link to Advertised Unit")]

Displays the information in the commercial lease-type UDF Link to Advertised Unit on the User Defined Fields tile of the current tenant's most recent commercial lease.
