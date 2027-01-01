
raw_file = "   CUSTOMER_SALES_2026.CSV   ".strip().lower()
file_extension = raw_file[20:]
file_year = raw_file[15:-4]
raw_file = raw_file.replace("customer","processed")

print("FILE PROCESSING REPORT")
print(f"File name    :   {raw_file}")
print(f"Extension    :   {file_extension}")
print(f"Year         :   {file_year}") 