# -Traffic-Violation-Penalty-Calculator
# Traffic Violation Penalty Calculator

## Student Information

- **Name:** P.Sowmya
- **Roll Number:** N26V01A0316
- **Branch:** CSE
- **Section:**section-4
- **Case Study:** Traffic Violation Penalty Calculator

## 1. Problem Statement

Develop a Python program to process multiple traffic violations based on vehicle category, offence type, and repeat-offence status. The program calculates individual fines using predefined rules, determines the total penalty, and identifies whether the specified disqualification conditions have been satisfied.

## 2. Objectives

1. Accept vehicle category and registration number.
2. Process multiple traffic violations.
3. Identify different types of traffic offences.
4. Calculate fines for first and repeat offences.
5. Calculate total penalty points.
6. Calculate the final penalty amount.
7. Identify disqualification conditions.
8. Generate a formatted penalty statement.

## 3. Assumptions

- Three vehicle categories are considered: Two-wheeler, Four-wheeler, and Heavy vehicle.
- Each offence has a predefined fine.
- Repeat offences have higher fines.
- Every offence carries specific penalty points.
- Drunk driving and driving without a licence trigger disqualification in this academic model.
- Accumulation of 10 or more penalty points also triggers disqualification.
- All entered violations are processed independently.
- The fine amounts and disqualification rules are illustrative academic assumptions, not official legal rules.

## 4. Algorithm

1. Start the program.
2. Display the available vehicle categories.
3. Accept the vehicle category and registration number.
4. Read the number of violations.
5. Initialize total fine and penalty points to zero.
6. Repeat for each violation:
   - Display offence types.
   - Accept the offence type.
   - Check whether it is a repeat offence.
   - Calculate the applicable fine.
   - Retrieve penalty points.
   - Add the fine and points to their respective totals.
   - Store violation details.
7. Check disqualification conditions.
8. Display all violations and individual fines.
9. Display total fine and penalty points.
10. Display disqualification status.
11. Stop.

## 5. Flowchart

```text
           +----------------+
           |     START      |
           +----------------+
                   |
                   v
       +------------------------+
       | Enter vehicle details  |
       +------------------------+
                   |
                   v
       +------------------------+
       | Enter number of        |
       | violations             |
       +------------------------+
                   |
                   v
       +------------------------+
       | Initialize total fine  |
       | and penalty points     |
       +------------------------+
                   |
                   v
       +------------------------+
       | Select offence type    |
       +------------------------+
                   |
                   v
       +------------------------+
       | Check repeat offence   |
       +------------------------+
                   |
                   v
       +------------------------+
       | Calculate applicable   |
       | fine and penalty points|
       +------------------------+
                   |
                   v
       +------------------------+
       | Update total fine and  |
       | total penalty points   |
       +------------------------+
                   |
                   v
       +------------------------+
       | More violations?       |
       +------------------------+
            |             |
           Yes            No
            |              |
            v              v
        Repeat       +----------------------+
        process      | Check disqualification|
                     | conditions            |
                     +----------------------+
                                |
                                v
                     +----------------------+
                     | Display final penalty|
                     | and status            |
                     +----------------------+
                                |
                                v
                         +-------------+
                         |    STOP     |
                         +-------------+
```

## 6. Pseudocode

```text
START

READ vehicle category
READ vehicle registration number
READ number of violations

total_fine = 0
total_points = 0

FOR each violation:

    DISPLAY offence types
    READ offence type
    READ repeat offence status

    IF repeat offence:
        fine = repeat offence fine
    ELSE:
        fine = first offence fine

    points = penalty points for offence

    total_fine = total_fine + fine
    total_points = total_points + points

    STORE violation details

END FOR

IF any disqualifying offence exists:
    disqualification = YES

ELSE IF total_points >= 10:
    disqualification = YES

ELSE:
    disqualification = NO

DISPLAY total fine
DISPLAY total points
DISPLAY disqualification status

STOP
```

## 7. Python Source Code

The complete source code is available in `traffic_penalty.py`.

Python concepts used:

- Variables and data types
- Dictionaries and lists
- Functions
- Conditional statements
- For and while loops
- Arithmetic operators
- User input and formatted output

No external libraries are required.

## 8. Execution Instructions

**Requirement:** Python 3.

Run the following command in the terminal:

```bash
python traffic_penalty.py
```

Enter the vehicle category, registration number, number of violations, offence types, and repeat-offence status.

The program displays the complete penalty statement.

## 9. Test Cases

| Test | Input | Expected result |
|---|---|---|
| 1 | Two-wheeler, first No helmet | Fine ₹500 |
| 2 | Four-wheeler, first Overspeeding | Fine ₹2,000 |
| 3 | Two-wheeler, repeat Overspeeding | Fine ₹2,000 |
| 4 | Four-wheeler, first Drunk driving | Disqualification YES |
| 5 | Heavy vehicle, first Driving without licence | Disqualification YES |
| 6 | Five offences totalling 10 points | Disqualification YES |
| 7 | Four-wheeler, first No seat belt | Fine ₹1,000 |
| 8 | Two-wheeler, first Signal violation and repeat No helmet | Total fine ₹2,000 |

## 10. Sample Output

**Input:**

- Vehicle number: AP01AB1234
- Vehicle category: Four-wheeler
- Number of violations: 3

| Offence | Repeat status | Fine |
|---|---|---:|
| Overspeeding | No | ₹2,000 |
| Signal violation | Yes | ₹2,000 |
| Drunk driving | No | ₹10,000 |

**Expected result:**

- Total violations: 3
- Total penalty points: 10
- Total fine: ₹14,000
- Disqualification status: YES

Reasons:
- Drunk driving is a disqualifying offence.
- Accumulated penalty points reached 10 or more.

## 11. Conclusion

The Traffic Violation Penalty Calculator successfully processes multiple traffic offences based on vehicle category, offence type, and repeat-offence status. It calculates individual fines, total penalty amounts, and accumulated penalty points. It also identifies disqualification conditions and generates a formatted penalty statement.

This project demonstrates the practical application of Python dictionaries, lists, functions, loops, and conditional statements in solving a real-world calculation problem.

## 12. Repository Structure

```text
Python-Activity-Based-Learning/
|
+-- Traffic-Violation-Penalty-Calculator/
|   |
|   +-- traffic_penalty.py
|   +-- README.md
|   +-- sample_output.txt
|   +-- output_screenshot.png
|
+-- README.md
+-- consolidated_report.pdf
```

**Submission reminder:** Add your personal details, capture an actual execution screenshot, and include this case study in your consolidated PDF report.
