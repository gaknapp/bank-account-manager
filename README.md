# Bank Account Manager

## Overview

The Bank Account Manager is a Python-based graphical application
developed for Introduction to Computer Science II at the University
of Nebraska at Omaha.

The project expands upon Lab 9 by integrating its original account
classes into a graphical user interface and introducing persistent
data storage, transaction tracking, input validation, and exception
handling.

## Features

- Standard and savings account creation
- Deposits and withdrawals
- Automatic savings account interest
- Minimum balance enforcement
- Real-time account balance display
- Transaction history
- CSV account saving and loading
- CSV transaction history exporting
- Input validation and exception handling

## Technologies

- Python
- PyQt6
- Qt Designer
- CSV
- Git and GitHub

## Installation

Install the required external Python library:

    py -m pip install PyQt6

## Running the Application

Navigate to the project directory and execute:

    py main.py

## Project Structure

| File | Purpose |
| --- | --- |
| main.py | Application initialization |
| accounts.py | Account classes and banking operations |
| logic.py | GUI integration and application functionality |
| storage.py | CSV data storage and retrieval |
| gui.py | Generated graphical interface code |
| gui.ui | Original Qt Designer interface |

## Limitations

This application is an educational banking simulation and is not
intended for managing actual financial accounts.

Transaction history is maintained during the current application
session and can be exported separately. Loading a saved account
restores account information but not previous transaction history.

## AI Usage Disclosure

Artificial intelligence (AI) was used throughout the development
of this project in the following capacities:

- **Project Planning:** Assisting with project conceptualization,
  development milestones, and file organization.
- **Code Generation:** Assisting with application implementation,
  including repetitive code, GUI integration, and exception handling.
- **GUI Development:** Using ChatGPT Work to construct and configure
  the graphical interface in Qt Designer.
- **Commit Messages:** Generating descriptive Git commit messages
  through AI-assisted features in Visual Studio Code.
- **Debugging and Testing:** Assisting with integration troubleshooting
  and developing manual testing procedures.
- **Documentation:** Assisting with comments, docstrings, and
  project documentation.
- **Requirement Verification:** Acting as a preliminary evaluator
  of Canvas assignment requirements, with instructions to provide
  only a "Yes" or "No" determination during final requirement
  verification.

The original Account and SavingAccount implementations were adapted
from my Lab 9 submission.

AI-assisted source code is identified through comments within
the relevant files. I retain responsibility for understanding,
testing, and reviewing the application's functionality.