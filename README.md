# Exam Result Management System

**PS No. 28 | Programming Fundamentals and Logic Building Using Python | Session 2026-27**

A menu-driven console application written in Python 3 that stores student records with marks in Maths, Physics and Chemistry, calculates total, percentage and pass/fail result, and displays a rank list sorted by total marks. All records are saved in `results.txt`, so data stays available after the program is closed.

---

## Project Mentor

**Mentored by:** [Mr. Satyaprakash Sethy](https://github.com/SATYAPRAKASHSETHY)

**GitHub:** [@SATYAPRAKASHSETHY](https://github.com/SATYAPRAKASHSETHY)

**Role:** Python Mentor / Technical Guide

cc: @SATYAPRAKASHSETHY

---

## Submitted By

| | |
|---|---|
| **Name** | Aastha Sinha |
| **ERP No.** | RU-26-02721 |
| **Program** | B.Tech Computer Science & Engineering (CSE Core in association with Google) |
| **School** | School of Computer Science and Engineering |
| **University** | Rungta International Skills University, Bhilai, CG |

---

## Problem Statement

Manual preparation of result sheets is slow and error-prone; roll numbers can be duplicated and marks can be entered wrongly. This project automates the process with the following rules:

- Marks are out of 100 in each of three subjects.
- A student passes only if **every** subject has 40 or more.
- Roll numbers must be unique.
- Records are saved in `results.txt`.

## Features

- Add student records with input validation
- View all records in a table
- Generate a rank list sorted by total marks (descending)
- Reject duplicate roll numbers and marks outside 0–100
- Save and load records using file handling

**Not covered:** GUI, database, editing/deleting records, more than three subjects, multi-user access.

## System Requirements

| Item | Requirement |
|---|---|
| Processor | Dual-core (Intel Core i3 or equivalent) or better |
| RAM / Storage | 2 GB RAM or more; under 1 MB disk space |
| OS | Windows, Linux or macOS |
| Python | 3.8 or later |
| IDE / Editor | IDLE, VS Code, PyCharm, or any console |
| Libraries | Standard library only (`os`), no external packages |

## How to Run

```bash
python exam_result_system.py
```

Menu options:

```
1. Add student
2. View all records
3. Rank list
4. Exit
```

## Project Structure

```
.
├── exam_result_system.py   # Main program (single file)
├── results.txt             # Data file (roll|name|maths|physics|chemistry)
└── README.md
```

## Function Design

| Function | Parameters | Returns | Purpose |
|---|---|---|---|
| `calculate_total` | marks (list) | int | Sum of the three subject marks |
| `calculate_percentage` | total | float | Total / 300 × 100 |
| `get_result` | marks (list) | str | "Pass" if every subject ≥ 40, else "Fail" |
| `make_record` | roll, name, marks | dict | Builds a student record |
| `load_records` | – | list | Reads `results.txt` into a list of dictionaries |
| `save_records` | records | None | Writes all records to `results.txt` |
| `roll_exists` | records, roll | bool | Checks for duplicate roll number |
| `valid_marks` | marks (list) | bool | Checks all marks are between 0 and 100 |
| `add_student` | records | None | Reads input, validates, adds and saves a record |
| `view_all` | records | None | Prints all records in a table |
| `rank_list` | records | None | Sorts by total (descending) and prints ranks |
| `main` | – | None | Shows the menu and calls the chosen feature |

## Algorithm

1. Load existing records from `results.txt` (if it exists).
2. Show the menu: Add, View all, Rank list, Exit.
3. **Add:** read roll number, reject if duplicate; read name and marks, reject if outside 0–100; compute total, percentage and result; append and save.
4. **View all:** print every record in a table.
5. **Rank list:** sort by total (descending) and print ranks.
6. Repeat until the user chooses Exit.

## Sample Test Cases

| Test | Input | Expected Output |
|---|---|---|
| Normal | Add: 101, Aman, 80, 70, 90 | Record added: 101 │ Aman, Total: 240 │ 80.00% │ Pass |
| Boundary | Add: 102, Riya, 40, 40, 40 | Record added: 102 │ Riya, Total: 120 │ 40.00% │ Pass |
| Invalid | (a) Roll 101 again (b) 103, Ravi, 105, 60, 60 | (a) Roll number 101 already exists. (b) Marks must be between 0 and 100. |
| Valid scenario | Records 101 (240), 102 (120), 103 Karan (180); rank list | Rank 1: 101 Aman 240, Rank 2: 103 Karan 180, Rank 3: 102 Riya 120 |

All four test cases produce the expected output.

## Concepts Used

Dictionaries and lists as records, reusable functions, input validation, sorting with a key function, loops and conditions, and file handling.

## Future Work

- Edit and delete records
- Search by roll number
- Support for more subjects
- Grade calculation
- Export to CSV/Excel
- GUI or web interface

## References

- Reema Thareja, *Python Programming Using Problem Solving Approach*, Oxford University Press, 2017.
- Eric Matthes, *Python Crash Course*, No Starch Press.
- [Python 3 Documentation](https://docs.python.org/3/)
- [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python Sorting HOWTO](https://docs.python.org/3/howto/sorting.html)
