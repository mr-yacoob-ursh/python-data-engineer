"""
- Convert it to lowercase.
- Extract "CSV" using slicing.
- Print the last character using negative indexing.

"""
full_name = "CUSTOMER.CSV"
full_name = "CUSTOMER.CSV".lower()
extract_csv = full_name[9:]
last_character = full_name.split(".")[0][-1]

print(last_character)