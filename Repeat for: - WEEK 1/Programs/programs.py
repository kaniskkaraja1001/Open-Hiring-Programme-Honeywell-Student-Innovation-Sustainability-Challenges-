import platform

print("SYSTEM INFORMATION")

print("Operating System:", platform.system())
print("System Version:", platform.release())
print("Machine:", platform.machine())
print("Python Version:", platform.python_version())


import os

print("Current Directory:")
print(os.getcwd())

print("\nFiles and Folders:")

for item in os.listdir():
    print(item)


import os

name = input("Enter folder name: ")

if not os.path.exists(name):
    os.mkdir(name)
    print("Folder created successfully")
else:
    print("Folder already exists")


import os

name = input("Enter file name: ")

if os.path.isfile(name):
    print("File exists")
else:
    print("File does not exist")


name = input("Enter student name: ")
department = input("Enter department: ")
year = input("Enter year: ")

file = open("student.txt", "w")

file.write("Student Name: " + name + "\n")
file.write("Department: " + department + "\n")
file.write("Year: " + year)

file.close()

print("Student record saved successfully")
