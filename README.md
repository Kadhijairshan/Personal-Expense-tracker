# Personal Expense Tracker

A Python-based command-line application that helps users record, manage, and monitor their daily expenses. The application uses JSON file storage to preserve expense records between sessions.

## Features

- Add new expenses with descriptions, amounts, categories, and dates.
- View all recorded expenses.
- Search expenses by category.
- Generate monthly expense summaries.
- View spending totals by category.
- Delete existing expense records.
- Automatically generate unique expense IDs.
- Validate user input, including amounts and dates.
- Store expense records locally using JSON.

## Technologies Used

- Python
- JSON
- pathlib
- datetime

## Expense Categories

The application currently supports:

- Food
- Health
- Transport
- Education
- Shopping
- Entertainment
- Bills
- Other

## Project Structure

Personal-Expense-Tracker/
│
├── expense_tracker.py
├── expenses.json
└── README.md

## Getting Started

### Prerequisites

- Python 3 installed on your computer.
- Visual Studio Code or another Python-compatible editor.

### Installation

1. Clone this repository:

   git clone https://github.com/Kadhijairshan/Personal-Expense-tracker.git

2. Navigate to the project directory:

   cd Personal-Expense-tracker

3. Run the application:

   python expense_tracker.py

4. Follow the instructions displayed in the terminal.

## Data Storage

Expense records are stored locally in a JSON file named `expenses.json`.

The application automatically creates this file when the first expense is successfully saved.

Personal expense records are not included in the public repository.

## Learning Objectives

This project was developed to practise Python programming concepts, including:

- Functions and modular programming
- Lists and dictionaries
- File handling
- JSON data serialization
- Exception handling
- Input validation
- Date and time processing
- Basic data management

## Future Improvements

- Graphical user interface.
- Expense visualization and charts.
- Budget tracking.
- Monthly and yearly reports.
- Export expense records to CSV.
- Advanced search and filtering.

## Project Status

Completed beginner-level Python project. Further improvements are planned.

## Author

**Ahmed Irshan Kadhija**

GitHub: https://github.com/Kadhijairshan
# Personal-Expense-tracker