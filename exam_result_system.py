"""
Exam Result Management System
PS No. 28 - Programming Fundamentals and Logic Building Using Python
Rungta International Skills University, Bhilai, CG

Stores student records (Maths, Physics, Chemistry), calculates total,
percentage and result, and shows a rank list sorted by total marks.
Records are saved in results.txt (one line per record:
roll|name|maths|physics|chemistry).
"""

import os

DATA_FILE = "results.txt"
PASS_MARK = 40
MAX_MARK = 100
SUBJECTS = ["Maths", "Physics", "Chemistry"]


def calculate_total(marks):
    return sum(marks)


def calculate_percentage(total):
    return total / (len(SUBJECTS) * MAX_MARK) * 100


def get_result(marks):
    return "Pass" if all(m >= PASS_MARK for m in marks) else "Fail"


def make_record(roll, name, marks):   # record = dictionary
    total = calculate_total(marks)
    return {"roll": roll, "name": name, "marks": marks, "total": total,
            "percentage": calculate_percentage(total),
            "result": get_result(marks)}


def load_records():
    records = []
    if not os.path.exists(DATA_FILE):
        return records
    with open(DATA_FILE, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) != 5:
                continue
            try:
                roll = int(parts[0])
                marks = [int(parts[2]), int(parts[3]), int(parts[4])]
            except ValueError:
                continue
            records.append(make_record(roll, parts[1], marks))
    return records


def save_records(records):
    with open(DATA_FILE, "w") as f:
        for r in records:
            m = r["marks"]
            f.write(f"{r['roll']}|{r['name']}|{m[0]}|{m[1]}|{m[2]}\n")


def roll_exists(records, roll):
    return any(r["roll"] == roll for r in records)


def valid_marks(marks):
    return all(0 <= m <= MAX_MARK for m in marks)


def add_student(records):
    try:
        roll = int(input("Enter roll number: ").strip())
    except ValueError:
        print("Roll number must be a number.")
        return

    if roll_exists(records, roll):                # condition: unique roll number
        print(f"Roll number {roll} already exists.")
        return

    name = input("Enter student name: ").strip()
    if name == "" or "|" in name:
        print("Name cannot be empty or contain '|'.")
        return

    marks = []
    try:
        for subject in SUBJECTS:
            marks.append(int(input(f"Enter {subject} marks: ").strip()))
    except ValueError:
        print("Marks must be numbers.")
        return

    if not valid_marks(marks):                    # condition: marks in 0-100
        print("Marks must be between 0 and 100.")
        return

    record = make_record(roll, name, marks)
    records.append(record)
    save_records(records)
    print(f"Record added: {record['roll']} | {record['name']}")
    print(f"Total: {record['total']} | {record['percentage']:.2f}% | "
          f"{record['result']}")


def view_all(records):
    if not records:
        print("No records found.")
        return
    print(f"{'Roll':<6}{'Name':<15}{'Maths':>6}{'Phy':>6}{'Chem':>6}"
          f"{'Total':>7}{'Percent':>10}  Result")
    print("-" * 68)
    for r in records:
        m = r["marks"]
        print(f"{r['roll']:<6}{r['name']:<15}{m[0]:>6}{m[1]:>6}{m[2]:>6}"
              f"{r['total']:>7}{r['percentage']:>9.2f}%  {r['result']}")


def rank_list(records):
    if not records:
        print("No records found.")
        return
    ranked = sorted(records, key=lambda r: r["total"], reverse=True)   # sorting
    for i, r in enumerate(ranked, start=1):                           # loop
        print(f"Rank {i} | {r['roll']} | {r['name']} | {r['total']} | "
              f"{r['percentage']:.2f}% | {r['result']}")


def main():
    records = load_records()
    while True:
        print("\n===== EXAM RESULT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all records")
        print("3. Rank list")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            view_all(records)
        elif choice == "3":
            rank_list(records)
        elif choice == "4":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
