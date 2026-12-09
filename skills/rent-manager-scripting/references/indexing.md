# Rent Manager Script Class Indexing

Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.

## Address Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Address.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Address class is used as a child class in a script (e.g., Tenant.Address.Function), an index can be specified to uniquely identify addresses that are associated with the preceding class. For example, tenants may have multiple addresses associated with their account, and indexing can be used to identify each of those addresses.

Addresses associated with the account are listed in the Addresses section. The address checked as Default has an index of 0. Following that default address, Rent Manager examines addresses with entries from left to right:

More Information

Marking a different address as Default reorders the index, which would alter the output of an existing script. New address types are added as the rightmost address in the section.

### Address Index Relationships

The Address class may use an index parameter when it is preceded by certain classes. Each class is described below.

#### Contact.Address Indexing

Addresses are associated with each contact on an account. Tenant and prospect contacts have addresses listed on their details page in the Addresses tile.

[Tenant.Contact.Address(0).FullAddress]

Referencing the image above, this returns the full address of the Alternate address, the address with Default selected.

#### Owner.Address Indexing

Owner addresses are listed on their details page in the Addresses tile.

[Owner.Address(0).FullAddress]

Referencing the image above, this returns the full address of the Primary address, the address with Default selected.

#### PrimaryOwner.Address Indexing

A property's Primary Owner is specified on the Owners tab of the property, and owner addresses are listed on their details page in the Addresses tile.

[Property.PrimaryOwner.Address(1).FullAddress]

Referencing the image above, this returns the full address of the Forwarding address, the first non-default address from the left. This pulls from the owner designated as the property's Primary Owner.

#### Property.Address Indexing

Property addresses are listed on the details page in the Primary Address tile.

[Property.Address(1).FullAddress]

Referencing the image above, this returns the full address of the Billing address, the first non-default address from the left.

#### Prospect.Address Indexing

Prospect addresses are listed on their details page in the Addresses tile.

[Prospect.Address(1).FullAddress]

Referencing the image above, this returns the full address of the Secondary address, the first non-default address from the left.

#### Tenant.Address Indexing

Tenant addresses are listed on their details page in the Addresses tile.

[Tenant.Address(0).FullAddress]

Referencing the image above, this returns the full address of the Primary address, the address with Default selected.

#### Unit.Address Indexing

Unit addresses are listed on the details page in the Addresses tile.

[Unit.Address(1).FullAddress]

Referencing the image above, this returns the full address of the Secondary address, the first non-default address from the left.

#### Vendor.Address Indexing

Vendor addresses are listed on their details page in the Addresses tile.

[Vendor.Address(1).FullAddress]

Referencing the image above, this returns the full address of the Billing address, the first non-default address from the left.

---

## CAM Expense Adjustment Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/CAM-Expense-Adjustments.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

The CAMExpenseAdjustment class is used as a child class in a script (e.g., [Tenant().Lease().CAMExpenseAdjustment().Function]), and an index can be specified to uniquely identify the common area maintenance (CAM) expense adjustments that are associated with the preceding class. For example, tenants may have multiple adjustments associated with their lease, and indexing can be used to identify each of those adjustments.

### CAM Expense Adjustment Index Relationships

With CAMExpenseAdjustment scripts, the indexing results vary depending on the index of the preceding Lease class. Additionally, amortization-type expense adjustments share a reference number, but each period in the amortized adjustment has its own index.

#### Single-Lease Adjustment Indexing

CAM expense adjustments are attached to specific leases for a tenant, starting with the individual adjustment with the earliest date.

[Tenant().Lease().CAMExpenseAdjustment(2).GLAccount()]

Using the information in the above image, this returns 5108 Plumbing because adjustment number 17 is the CAM expense adjustment with the second-earliest date for tenant Marco's Bistro's lease at White Oak Shopping Center (OAK).

#### Multiple-Lease Indexing

When it comes to tenants who have CAM expense adjustments applied to multiple leases, you first apply the index to the preceding Lease class. Then the index you apply to the CAMExpenseAdjustment class examines only the expense adjustments associated with that lease.

More Information

Lease indexes are determined by the order in which the tenant's leases are listed on their account's details page on the Leases tile. For example, the first lease in the list is index 0, the second lease listed is index 1, and so on. For more information, refer to Lease Indexing.

[Tenant().Lease(1).CAMExpenseAdjustment(2).AdjustmentAmount()]

Using the information in the above image, this returns 1666.66 because the third period of adjustment number 20 is the CAM expense adjustment with the third-earliest date for tenant Marco's Bistro's third-listed lease, which is associated with property Tri County Mall (TCM).

---

## Contact Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Contact.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Contact class is used as a child class in a script (e.g., Tenant.Contact.Function), an index can be specified to uniquely identify contacts that are associated with the preceding class. For example, tenants can be associated with multiple contacts, and indexing can be used to identify each of those contacts.

More Information

Owner accounts within Rent Manager do not have multiple contacts, so functions with the Contact child class refer to the owner's contact information on the owner's details page.

The index parameter for the Contact child class when used with the Owner parent class returns Invalid contact index on any value other than the default value of 0.

### Contact Index Relationships

The Contact class may use an index parameter when it is preceded by certain classes. Each class is described below.

Contacts associated with a prospect, tenant, or vendor are organized by the primary contact first, while the remaining contacts are indexed alphabetically by last name. The contact with Primary checked in the contact's details has an index of 0, and the first additional contact has an index of 1, and so on.

#### Prospect.Contact Indexing

You can view a contact's index for a prospect by viewing the order in which the contacts display on the View Contacts pop-up.

[Prospect.Contact(0).PhoneNumber.FullNumber]

Using the information in the above image, this returns the full phone number (including extension, if applicable) of Allison Beech, the Primary contact of the prospect.

#### Tenant.Contact Indexing

You can view a contact's index for a tenant by viewing the order in which the contacts display on the View Contacts pop-up.

[Tenant.Contact(1).Email]

Using the information in the above image, this returns the email address of Alfred Pennyworth, the first additional contact of the tenant.

#### Vendor.Contact Indexing

You can view a contact's index for a vendor by viewing the order in which the contacts display on the View Contacts pop-up.

[Vendor.Contact(0).Email()]

Using the information in the above image, this returns the email address of Nancy Adams, the primary contact of the vendor.

---

## Lease Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Lease.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Lease class is used as a child class in a script (e.g., Tenant().Lease().Function), an index can be specified to uniquely identify leases that are associated with the tenant. Tenants may have multiple leases associated with their account, and indexing can be used to identify each of those leases.

### Lease Index Relationships

The Lease class may use an index parameter when it is preceded by certain classes. Each class is described below.

#### Tenant.Lease Indexing

The Lease class may use an index parameter when it is preceded by the Tenant class.

Leases associated with the tenant are indexed based upon the order in which the leases appear on the tenant's details page in the Leases tile. The topmost lease has an index of 0, the lease immediately below has an index of 1, and so on.

Warning

Units can be reordered on the Leases tile by clicking and using to move units up and down the list. Reordering the list alters the output of existing scripts. New units are added to the bottom of the section.

[Tenant.Lease(1).Unit.Name]

Using the information in the above image, this returns SW003, the name of the second lease listed.

---

## Owner Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Owner.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Owner class is used as a child class in a script (e.g., Property.Owner.Function), an index can be specified to uniquely identify owners that are associated with the preceding class. For example, a property can be associated with multiple owners, and indexing can be used to identify each of those owners.

### Owner Index Relationships

Owners associated with the property are indexed based upon when the owner was added as an owner on the property. The first owner added to the property has an index of 0, and the second owner added has an index of 1, and so on.

#### Property.Owner Indexing

To determine an owner's index in relation to a property, go to  > Rental Info > General > Properties and select the property. Then on the action bar to the right, select > Owners.

[Property.Owner("2").Address.FullAddress]

Using the information in the above image, this returns the full address of Eric Farfal, the third owner associated with the property.

---

## Phone Number Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Phone-Number.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

The PhoneNumber class is used as a child class in a script (e.g., [Tenant().Contact().PhoneNumber().Function]), and an index can be specified to uniquely identify the phone numbers that are associated with the preceding class. For example, tenant contacts may have multiple phone numbers associated with their account, and indexing can be used to identify each of those phone numbers.

The phone number checked as Default has an index of 0. Following that default phone number, Rent Manager examines phone numbers with entries from top to bottom. Entering an additional phone number or marking another number as Default reorders the index.

### Phone Number Index Relationships

The PhoneNumber class may use an index parameter when it is preceded by certain classes. Each class is described below.

#### Contact.PhoneNumber Indexing

Phone numbers are associated with each contact on an account. Tenant, prospect, and vendor phone numbers are listed on the View Contacts pop-up of the account. Owner phone numbers are listed on the Phone Numbers tile.

[Tenant().Contact().PhoneNumber(2).FullNumber]

Using the information in the above image, this returns (513)555-6125, the second phone number not marked as Default from the top.

#### Property.PhoneNumber Indexing

Property phone numbers are listed on the details page in the Phone Numbers tile.

[Property().PhoneNumber(0).FullNumber]

Using the information in the above image, this returns (513)555-6524, the default phone number of the property.

---

## Property Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Property.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Property class is used as a child class in a script (e.g., [OwnerProspect().Property().Function]), an index can be specified to uniquely identify properties that are associated with the preceding class. For example, owner prospects can be associated with multiple properties, and indexing can be used to identify each of those properties.

### Property Index Relationships

The Property class may use an index parameter when it is preceded by certain classes. A few example classes are described below.

#### OwnerProspect.Property Indexing

Properties associated with an owner prospect are indexed based on alphabetical order. The property linked to the owner prospect that is alphabetically first has an index of 0, the next property alphabetically has an index of 1, and so on.

You can view a property's index on an owner prospect by viewing the Properties section.

[OwnerProspect().Property(2).UnitCount()]

Using the information in the above image, this script returns the Unit Count for the property Shoreside Apartments, the third property alphabetically.

#### ServiceManager.Property Indexing

Properties associated with a service issue are indexed based on the order they are linked to the issue. The first property linked on the issue has an index of 0, the second property has an index of 1, and so on.

You can view a property's index on an issue by viewing the order in which the properties display on the Issue Links tile.

[ServiceManager().Property(1).Comment()]

Using the information in the above image, this script returns the Comment on the Other Information tile of the Ocean Breeze ABNB property, the second property linked to the service issue.

---

## Service Manager Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Service-Manager.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Service Manager class is used as a child class in a script (e.g., Tenant().ServiceManager().Function), an index can be specified to uniquely identify service issues that are associated with the preceding class. For example, tenants may have multiple issues associated with their account, and indexing can be used to identify each of those issues.

Issues are tied to tenants, units, or properties in the Issue Links section of the issue.

### Service Manager Index Relationships

Issues associated with a tenant, property, or unit are indexed based upon the system-generated time when the issue was created, from earliest to most recent. The first issue linked to the entity has an index of 0, and the second issue has an index of 1, and so on.

#### Tenant.ServiceManager Indexing

All issues linked to a tenant display on the History/Notes pop-up, with the prefix Tenant added to Ticket.

[Tenant.ServiceManager(1).Title]

Referencing the image above, this would return Lights in kitchen went out, the second oldest issue linked to the tenant.

#### Property.ServiceManager Indexing

All issues linked to a property display on the History/Notes pop-up, with the prefix Property added to Ticket.

[Property.ServiceManager(0).Number]

Referencing the image above, this returns 494, the ID number of the oldest issue linked to the property.

#### Unit.ServiceManager Indexing

All issues linked to a unit display on the History/Notes tab, with the prefix Unit added to Ticket.

[Unit.ServiceManager(2).AssignedOpenDate]

Referencing the image above, this returns 1/25/2026 10:41 AM, the date and time the third oldest issue linked to the unit was opened.

---

## Tenant Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Tenant.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Tenant class is used as a child class in a script (e.g., Unit().Tenant().Function), an index can be specified to uniquely identify tenants that are associated with the preceding class. For example, units can be associated with multiple past, current, or future tenants, and indexing can be used to identify each of those tenants.

### Tenant Index Relationships

Tenants are indexed based upon when their account was created, from earliest to most recent, regardless of past, current, or future status. The oldest tenant has an index of 0, and the second oldest tenant account has an index of 1, and so on.

#### Property.Tenant Indexing

When tenants are created in Rent Manager, a property must be selected. This selection establishes the relationship between the property and the tenant.

To determine a tenant's index in relation to a property, do the following:

1. Go to  > Rental Info > General > Tenants.  
   The Tenants page displays.
2. Click We usuall.  
   The Filter Detail pop-up displays.
3. In the General Information section, enter the property you want to examine and click Apply.  
   The Filter Detail pop-up closes and the filtered list of tenants displays.
4. Click the header Account # to sort by that column.

Once you filter and sort the tenants, you are able to see the tenants for a specific property ordered by when they were created.

More Information

Using the property filter ensures you see all tenants for a specified property. In the above image, the list is filtered for Riverview Apartments but shows one tenant, Fred Gregory, at the property Safe & Secure Storage. This is because this tenant has more than one lease, one of which is for Riverview Apartments. You can see the additional leases by clicking the drop-down next to the Unit name.

[Property.Tenant(3).FullName]

Using the information in the above image, this script returns Kate Welsh's full name, the fourth oldest tenant account at Riverview Apartments.

While this example illustrates the indexing relationship between a property and tenant, it is unlikely you would use a script to index in this way. A more realistic script would use a While loop to cycle through all tenants at a property and an If statement to filter the list of tenants to only examine current tenants at that property.

[$i = 0;  
$output="";  
While($i<Property.TenantCount(),  
If(Tenant($i).Status() == "Current", $output = $output & Tenant($i).Contact.FullName() & linefeed, "");  
$i=$i+1);  
$output]

When finished, the script displays the full name of each current tenant, in the order their account was created from earliest to most recent. One tenant name displays per line.

#### ServiceManager.Tenant Indexing

You can view a tenant's index on an issue by viewing the order in which the tenants display on the Issue Links tile in the Tenants section.

[ServiceManager.Tenant(1).DefaultPhoneNumber]

Using the information in the above image, this script returns the phone number of Amy Webb, the second tenant linked to the service issue.

#### Unit.Tenant Indexing

Tenants associated with a unit are indexed based on their occupancy. The most recent (or current) tenant to occupy the unit has an index of 0, the tenant who lived there immediately before the current tenant has an index of 1, and the tenant before that has an index of 2.

You can determine a tenant's index at a unit from the unit's Occupancy tab.

[Unit.Tenant(2).AccountNumber]

Using the information in the above image, this script returns the account number of Walela Sullicooie, the third oldest tenant lease at the unit.

Related Preferences

If the system preferences option to Allow multiple tenants to occupy the same unit (roommates) is checked and the current roommates moved in on the same day, the account created first has an index of 0, the account created next has an index of 1, and so on. For more information, refer to General Options (System Preferences).

---

## Unit Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Unit.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Unit class is used as a child class in a script (e.g., Tenant.Unit.Function), an index can be specified to uniquely identify units that are associated with the preceding class. For example, tenants can be associated with multiple units, and indexing can be used to identify each of those units.

### Unit Index Relationships

The Unit class may use an index parameter when it is preceded by certain classes. Each class is described below.

#### Property.Unit Indexing

Units associated with a property are indexed based upon when the unit was created. The first unit created for the property has an index of 0, and the second unit has an index of 1, and so on.

You can view a unit's index for a property by viewing the order in which the units display on the Unit ID Listing report based on the numbers in the Unit ID column. This report can be obtained by downloading it from the Online Template Library. For more information, refer to Online Template Library (Page).

[Property.Unit(3).UnitID]

Using the information in the above image, this returns 245, the Unit ID of the unit H-04, the fourth oldest unit at the property.

#### ServiceManager.Unit Indexing

Units associated with a service issue are indexed based on the order they are linked to the issue. The first unit linked on the issue has an index of 0, and the second unit has an index of 1, and so on.

You can view a unit's index on an issue by viewing the order in which the units display on the Issue Links tile.

[ServiceManager.Unit(1).Address.FullAddress]

Using the information in the above image, this returns the full address of unit CC1127 at Clearcreek Condominiums, the second unit linked to the service issue.

#### Tenant.Unit Indexing

Units associated with the tenant are indexed based upon the order in which the units appear on the Leases tile of the tenant details page. The topmost unit has an index of 0, and the second unit has an index of 1, and so on.

Warning

Units can be reordered on the Leases tile by clicking and using to move units up and down the list. Reordering the list alters the output of existing scripts. New units are added to the bottom of the section.

[Tenant.Unit(1).Address.Street1]

Using the information in the above image, this returns the first line of the street address of unit SW003, the second-listed unit linked to the tenant.

---

## Violation Indexing

Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Index/Violation.htm

In scripting, an index is how instances of an entity or other record are counted in a script. Indexing manages the one-to-many relationship that occurs between two classes.

When the Violation class is used as a child class in a script (e.g., Tenant().Violation().Function), an index can be specified to uniquely identify violations that are associated with the preceding class. For example, tenants can be associated with multiple past or current violations, and indexing can be used to identify each of those violations.

### Violation Index Relationships

The Violation class may use an index parameter when it is preceded by certain classes. Each class is described below.

Violations are indexed by Violation Date, from most recent to oldest. The most recent violation has an index of 0, the second most recent violation has an index of 1, and so on. To examine the oldest violation, enter an index of ViolationCount-1, as in Violation(ViolationCount-1).

#### Tenant.Violation Indexing

You can determine a violation's index for a tenant from the Violations page.

[Tenant.Violation(2).ViolationDate]

Using the information in the above image, this returns 08/02/2022, the violation date of the third most recent violation for the tenant Alexander Shore.

#### Unit.Violation Indexing

You can determine a violation's index for a unit from the Violations page.

[Unit.Violation(1).ViolationDate]

Using the information in the above image, this returns 08/09/2022, the violation date of the second most recent violation at the unit CC1141.

---
