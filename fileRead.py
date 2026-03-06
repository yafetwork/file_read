"""
Program: fileRead.py
Chapter 4 example (pages 102 - 103)
2/27/26

App
"""

import os

# Get the directory where this script is located
scriptDir = os.path.dirname(os.path.abspath(__file__))

# Prompt the user for a filename
fileName = input("Which file would you like to read? >>")
filePath = os.path.join(scriptDir, fileName)

# WHILE loop that keeps checking until a valid file is entered
while not os.path.isfile(filePath):
    fileName = input(f"Sorry! {fileName} is NOT a valid file name. Try again >>")
    filePath = os.path.join(scriptDir, fileName)
    

# We have a valid file name, open the file
aFile = open(filePath, "r")

# FOR loop to print each line in the file
for eachLine in aFile:
    print(eachLine, end="")

print("\n\nEnd of content")

# Close the file
aFile.close()

input("Press ENTER to exit")