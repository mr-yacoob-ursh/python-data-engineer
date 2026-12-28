"""

age = 21 and has_id = True.
Use logical operators
to check whether the person is eligible: age must be at least 18 and has_id must be True.

"""
age = 21 
has_id = True
if age >= 18 and has_id :
    print("_"*30)
    print("|","     CHECKING CONDITION    ","|")
    print("|","_"*27,"|")
    print("|","     Eligible participant  ","|")
    print("|","_"*27,"|")
else :
    print("Not Eligible ")