"""
total_records = 257, batch_size = 20.
Find the number of full batches and leftover records using operators.
"""
Total_records = 257
Batch_size = 20
full_batches = Total_records // Batch_size
leftover_records = Total_records % Batch_size
print(f"Number of full batches is {full_batches}")
print(f"Balance records of full batches {leftover_records}")