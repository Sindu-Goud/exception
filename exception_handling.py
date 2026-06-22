'''
1.Create a Python program that writes user input to a
file named user_input.txt, allowing the user to save
their input by typing "SAVE" and exit
the program by typing "EXIT".

2.Develop a function that reads the contents of a file named 
example.txt and counts the occurrences of each word, printing 
out the word frequencies.

3.Write a script that creates a backup of a specified file by 
appending "_backup" to the original filename, copying the original 
file's content into the new backup file, and then modifies the
first line of the original file to include the timestamp of when the backup 
was created.'''

# File: user_input_writer.py

file = open("user_input.txt", "a")

print("Type your text.")
print("Type SAVE to save input.")
print("Type EXIT to quit.")

while True:
    text = input("Enter text: ")

    if text.upper() == "SAVE":
        file.flush()
        print("Data saved successfully.")

    elif text.upper() == "EXIT":
        print("Exiting program...")
        break

    else:
        file.write(text + "\n")

file.close()



def count_words(filename):
    file = open(filename, "r")

    text = file.read().lower()
    file.close()

    words = text.split()

    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    print("Word Frequencies:")
    for word, count in frequency.items():
        print(word, ":", count)

count_words("example.txt")

from datetime import datetime
import os

def create_backup(filename):
    # Create backup filename
    name, ext = os.path.splitext(filename)
    backup_file = name + "_backup" + ext

    # Read original file
    with open(filename, "r") as file:
        content = file.readlines()

    # Copy content to backup file
    with open(backup_file, "w") as file:
        file.writelines(content)

    # Current timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Modify first line of original file
    content.insert(0, f"Backup Created On: {timestamp}\n")

    with open(filename, "w") as file:
        file.writelines(content)

    print("Backup file created:", backup_file)

# Example
create_backup("example.txt")