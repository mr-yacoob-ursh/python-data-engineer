import sys
total_records = int(sys.argv[1])
batch_size = int(sys.argv[2])
age = int(sys.argv[3])
has_ID = sys.argv[4]
completed_batch = total_records // batch_size
remaining_records = total_records % batch_size
divisible = remaining_records == 0
if  (age >= 18 and
    has_ID == "True"  and
    0 < total_records and
    batch_size > 0):
    print("-"*45)
    print("         BATCH REPORT")
    print("-"*45)
    print(f"Total records               : {total_records}")
    print(f"Batch size                  : {batch_size}")
    print(f"No.of completed batches     : {completed_batch}")
    print(f"Remaining records           : {remaining_records}")
    print(f"Employee elegible checks    : Eligible employee")
    if divisible:
        print(f"Perfect Divisible Yes/No    : Yes")
    else:
        print(f"Perfect Divisible Yes/No    : No")
else :
    print("Employee not eligible")