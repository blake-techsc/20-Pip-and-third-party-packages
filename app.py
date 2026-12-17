"""
Python has a large standard library with packages such as random, os, time, math, datetime, tkinter
There are some third party packages that need installed first
This requires PIP (Package Installer for Python)
pip is Python's package manager - it allows devs to install, update, and remove third-party packages
Most are distributed through Pyhton Package Index (https://pypi.org)

Example 3rd party packages commonly used:
Pygame (game development with python)
Requests (pulls data from the web)
Colorama (colors terminal text)
PyQT5 (GUI)
Selenium (automating web browsing)
PIL (imaging)

Pulling down a third party library
In the terminal run:
pip install requests
- Installs in the global environment, NOT GOOD, - could lead to conflicts (two version of the same thing)

Globally, BAD, we don't want to do that.
Enter VENV
Venv allows each project to have its own copy of python and maintains it's own packages and package versions
To create a VENV (virtual environment)
python -m venv venv
This will make a folder called venv
Important: immediately .gitignore venv

Activate the virtual environment
/venv/Scripts/activate
You should see (venv) in front of your working directory

To stop working in venv, just type deactivate

To make a file that tracks what dependancies this project is using type:
pip freeze > requirements.txt
This creates a requirements.txt file with current dependancies
IF you pull this down from github, you can install those dependancies (in a venv) with
pip install -r requirements.txt
"""

# requests lets us to communicate with web servers
import requests

url = "example url"
response = requests.get(url, timeout=10)

print(response.status_code)
# print(response.json())
data = response.json()

# while True:
#     name = input("Enter a user's name: ")
#     for rec in data:
#         if name.lower() in rec["assembler"].lower():
#             print(f"{rec["name"]} | {rec["assembler"]}")

# write a report that prints the name of the student and a list

students = {rec["assembler"] for rec in data}
for student in students:
    print(student+"\n"+"-"*len(student))
    for rec in data:
        if rec["assembler"] == student:
            print(rec["name"])
    print("")