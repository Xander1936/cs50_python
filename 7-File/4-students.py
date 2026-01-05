# (07:00:22) to (08:32:32) Lecture 6 - File I/O 
# docs.python.org/3/library/functions.html#open
# mkdir create a new folder, rm names.txt removes the file
# Write a file


import csv

name = input("What's your name? ")
home = input("Where's your home? ")

""" with open("write.csv", "a") as file:
    writer  = csv.writer(file)
    writer.writerow([name, home]) """
    
with open("write.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home":home})