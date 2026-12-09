<!-- Source: https://rmxhelp.rentmanager.com/Topics/Express/Scripts/Functions/Line-Feed.htm -->
# Line Feed Function (Script)

This function adds a line break to the output in certain scripts, such as the While function (also known as a While loop) when displaying a list of information. By default, the output of the While loop inserts each item of information as a string, which can be difficult to read. Using the Echo function, you can opt to insert a separation method between the output of information (such as a comma). Using the LineFeed function within the Echo function separates each item of information on a new line, presenting it as a clean list.

This function can be utilized by the following class:

| Class | Syntax |
| --- | --- |
| System | [System.LineFeed] |

## Script Examples

The following scripts show various ways the function can be used:

[$i=0 ; ""]

[While($i<AmenitiesCount,

echo(amenity($i));

echo(linefeed);

$i=$i+1;

)]

This example displays the name of each amenity on the specified unit account. The script examines the number of amenities on the unit, and completes loops of the cycle until there are no more amenities associated with the unit. The inclusion of the function echo(linefeed) ensures each amenity displays on a new line.

Without the line for echo(linefeed), the output would display as follows:

PoolGym/Workout FacilityCable ReadyWIFILaundry FacilitySecurity SystemGated

By including the line for echo(linefeed), the output displays as follows:

Pool  
Gym/Workout Facility  
Cable Ready  
WIFI  
Laundry Facility  
Security System  
Gated

[$i=0;

while($i<contactcount,

if(Contact($i).ShowOnBill()==1,echo (Contact($i).GreetingName() & linefeed),””);

$i=$i+1)]

This example uses an If function to only conditionally show results for contact names marked as Show on Statement/Labels for the selected tenant(s). The While function loops in a cycle until reaching the total number of contacts on the account, then the script finishes. For each contact that applies to the If statement's criteria, Rent Manager outputs that contact's greeting name and starts a new line with linefeed.

The resulting output of this script displays as follows:

Charlie Apegian  
Alfred Pennywise

[$i = 0;

$output="";

While($i<Property.TenantCount(),

If(Tenant($i).Status() == "Current", $output = $output & Tenant($i).Contact.FullName() & linefeed, "");

$i=$i+1);

$output]

This example uses an If function to only conditionally show results for tenants with a status of Current associated with the selected property account. The While function loops in a cycle until reaching the total number of tenants on the account, then the script finishes. For each tenant that applies to the If statement's criteria, Rent Manager outputs that tenant's full name in Last Name, First Name format and starts a new line with linefeed.

The resulting output of this script displays as follows:

Clark, Marcia  
Gregory, Fred  
Lee, Meehee  
Villa, Laura  
Angelini, Mateo
