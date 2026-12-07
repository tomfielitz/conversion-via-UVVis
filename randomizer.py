import random
import csv
import pathlib

# Initialize and set default param
destination_wells =[]
csv_path = ""
exp_name = "test"

### Request user inputs
exp_name = input(r"Enter the name/code of the experiment:")
dir_input = input(r"Enter the target directory for the generated .csv. Will default to directory of this script if no input:")
exp_dir = pathlib.Path(dir_input.strip('"\''))
if exp_dir.exists():
    print(f"Valid directory found: {exp_dir}")
else:
    print(f"Directory does not exist, creating it at: {exp_dir}")
    exp_dir.mkdir(parents=True, exist_ok=True)

csv_path = pathlib.Path(exp_dir, exp_name+".csv")
print(csv_path)

# Create full destination plate mapped by well name for .wells_by_name() access in OT2
for letter in ["A","B","C","D","E","F","G","H"]:
    for idx in range(1,13):
        destination_wells.append(letter+str(idx))

randomized_destination_wells = random.sample(destination_wells, len(destination_wells))

# Write to csv
with open(csv_path,"w",newline="") as csvfile:
    w = csv.writer(csvfile)
    w.writerow(randomized_destination_wells)