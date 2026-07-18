import os #operating system

file_path = "/home/junaid/Desktop/OOP/__pycache__/test.txt"

file_path_folder = "/home/junaid/Desktop/OOP/__pycache__/stuff/file_test.txt"

#absolute path
file_path_absolute = "/home/junaid/Desktop/test1"
if os.path.exists(file_path_absolute): #retrun boolean value if file exists
    print(f"The location '{file_path_absolute}' exists.")

    if os.path.isfile(file_path_absolute):
        print(f"Tha path {file_path_absolute} is a file.")
    elif os.path.isdir(file_path_absolute):
        print(f"That location is a {file_path_absolute} is directory.")

else:
    print(f"That location {file_path_absolute} does not exists")