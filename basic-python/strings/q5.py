
customer_columns = "customer_id,customer_name,email,age"
split_columns = customer_columns.split(",")
first_col = split_columns[0]
last_col = split_columns[-1]
extract_first_and_last_column = first_col +" "+ last_col
complete_split = customer_columns.split(",")
print("extract first and last column".upper(),f"    :   {extract_first_and_last_column}")
print("complete split result".upper(),f"           :   {complete_split}")

