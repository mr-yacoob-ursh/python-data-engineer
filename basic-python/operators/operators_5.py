required_columns = ["id","name","email"]
data_set_columns = ["id","name","email","age"]
verify = all(columns in data_set_columns for columns in required_columns)
print(verify)