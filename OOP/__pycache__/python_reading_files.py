#Python reading files (.txt, .json, .csv)
print("_________________________________________________")
print("__________READING TXT FILES______________________")
file_path = "/home/junaid/Desktop/output.txt"
try:
    with open(file_path, mode = "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print(f"That file path '{file_path}' does not exists.")

except PermissionError:
    print(f"You do not have permission to read that file.")

print("_________________________________________________")
print("__________READING JSON FILES______________________")

import json

file_path = "/home/junaid/Desktop/output.json"
try:
    with open(file_path, mode = "r") as file:
        content = json.load(file)
        print(content)
        print(f"Name:{content["name"]}---> \
               Age:{content["age"]} --> \
              Job: {content["job"]}")

except FileNotFoundError:
    print(f"That file path '{file_path}' does not exists.")

except PermissionError:
    print(f"You do not have permission to read that file.")



print("_________________________________________________")
print("__________READING CSV FILES______________________")

import csv

file_path = "/home/junaid/Desktop/output.csv"
try:
    with open(file_path, mode = "r") as file:
        content = csv.reader(file)
        print(content)
        print()
        for line in content:
            #print(line)
            for data in line:
                print(data, end = " ")
            print()

        


except FileNotFoundError:
    print(f"That file path '{file_path}' does not exists.")

except PermissionError:
    print(f"You do not have permission to read that file.")