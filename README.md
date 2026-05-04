# Q&A Manager
See README in prior message.
# Q&A Manager (CLI Application)

A Python-based command-line application that allows service-providers to manage a list of Questions and Answers (Q&A).  
The app supports adding, removing, listing, importing from CSV, debugging mode, and unit testing.

---

## Features

### ✔ For Service-Providers
- Add new questions and answers via CLI  
- Remove existing questions  
- Import Q&A from CSV files  
- View all stored questions  
- Enable debugging mode  
- Run unit tests to verify app stability  

### ✔ For Users
- App gracefully handles crashes  
- Protects data from file-related issues  
- Catches errors such as:
  - Invalid CSV path  
  - Insufficient access permissions  
  - Unsupported file type  
  - Corrupted CSV  
  - Invalid CSV format  

---


# list questions
python3 main.py --list  

# add only questions
python3 main.py --add --question "what is Java?" --answer "Programming language"


# edit only questions
python3 main.py --edit --old-question "what is Java?" --new-question "About  Java?" --new-answer "Object oriented langauge"

# edit both
python3 main.py --edit --old-question "what is Java?" --new-question "what is Java?" --new-answer "Object oriented langauge"

# remove question
python3 main.py --remove --question "About Java?"

 

# handle csv if not exists
python3 main.py --import-csv notafile.csv

# only csv allow
python3 main.py --import-csv test.txt 

# when csv format not valid
python3 main.py --import-csv bad.csv  


# debug mode Unit-testing
python3 test_app.py 





