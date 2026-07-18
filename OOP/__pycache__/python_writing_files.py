#python writing files (.txt, .json, .csv)

txt_data = "I like pizza!"


employees = [" Eugene", "Squidward", "Spongebob", "Patrick"]
file_path = "/home/junaid/Desktop/output.txt" #absolute  file path
#file_path = "output.txt" relative


print("_____________________________________________________________")
print("____________________CREATION AND WRITE MODE")
with open(file_path, mode="w") as file: #open returns a file object
    file.write(txt_data)
    print(f"txt file '{file_path}' was created ")

#write a file 
#if file already exists 
# 
print("_______________________________________________________________")
print("____________CHECK IF FILE ALREADY EXISTS_______________")  
try: 
    with open(file_path, mode="x") as file: #open returns a file object
        file.write(txt_data)
        print(f"txt file '{file_path}' was created ")
except FileExistsError: 
    print(f"That file already exists.")

# w: overwrite a file
print("_______________________________________________________________")
print("______APPENDING A FILE____________________")

with open(file_path, mode="a") as file: #open returns a file object
    file.write("\n" + txt_data)
    print(f"txt file '{file_path}' was appended ")

print("____________________________________________________________")
print("_____________WRITING A LSIT INTO FILE ______________________")

try: 
    with open(file_path, mode="a") as file: #open returns a file object
        for employee in employees:

            file.write(employee + "\n")
        print(f"txt file '{file_path}' was created ")
except TypeError: 
    print(f"List can't be written directly, use iterable operation.")


print("____________________________________________________________")

print("________JSON FILE: KEY:VALYE PAIR FILE________________")
import json
employee_data = {
    "name":"Muhammad Idrees",
    "age":23,
    "job":"AI Engineer"
}

file_path = "/home/junaid/Desktop/output.json"
try: 
    with open(file_path, mode="w") as file: #open returns a file object
        json.dump(employee_data, file, indent=4)# converts dictionary to json
        
        print(f"Json file '{file_path}' was created ")
except TypeError: 
    print(f"List can't be written directly, use iterable operation.")


print("____________________________________________________________")


print("_________________________________________________________________")

print("_____________CSV FILE: COMMA SEPRATED VALUES __________________________")

import csv

all_employee = [["Name", "Age", "Job"],
                ["Muhammad Idrees", 30, "AI Engineer"],
                ["Muhammad Adeel", 23, "Unemployeed"],
                ["Muhammad Qasim", 67, "Finance Manager"]
                ]

file_path = "/home/junaid/Desktop/output.csv"

try: 
    with open(file_path, mode="w", newline="") as file: #open returns a file object
        writer = csv.writer(file) #writer is an object ,it provides methods to write data into csv file
        for row in all_employee:
            writer.writerow(row)
        print(f"CSV file '{file_path}' was created ")
except TypeError: 
    print(f"List can't be written directly, use iterable operation.")