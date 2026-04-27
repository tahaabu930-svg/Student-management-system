# Student Management System

A simple command-line application for managing student records with persistent JSON storage.

## Features

- **Add Student** - Register new students with name, roll number, branch, and marks
- **View Students** - Display all registered student records
- **Search Student** - Find a specific student by roll number
- **Delete Student** - Remove a student record by roll number
- **Persistent Storage** - All data is saved in JSON format for easy retrieval

## Prerequisites

- Python 3.x
- No external dependencies required (uses only built-in libraries)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd student-management-system
```

2. Ensure Python 3.x is installed on your system.

## Usage

Run the application with:
```bash
python "first program.py"
```

### Menu Options

Upon execution, you'll see the following menu:

```
===== Student Management System =====
1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Exit
```

#### 1. Add Student
- Enter student name
- Enter roll number
- Enter branch
- Enter marks
- Student is automatically saved to `students.json`

#### 2. View Students
- Displays all student records in the database
- Shows: Name, Roll Number, Branch, and Marks

#### 3. Search Student
- Enter a roll number to search
- Displays the matching student record if found

#### 4. Delete Student
- Enter the roll number of the student to delete
- Removes the student from the database

#### 5. Exit
- Closes the application safely

## Data Storage

Student data is stored in `students.json` with the following structure:
```json
[
  {
    "Name": "Student Name",
    "Roll": "12345",
    "Branch": "Computer Science",
    "Marks": "95"
  }
]
```

## File Structure

```
.
├── first program.py          # Main application file
├── students.json             # Student database (auto-created)
└── README.md                 # Project documentation
```

## How It Works

1. **Load Data**: On startup, the application loads existing student records from `students.json`
2. **User Interaction**: User selects operations from the menu
3. **CRUD Operations**: 
   - Create: Add new students
   - Read: View or search students
   - Delete: Remove student records
4. **Save Data**: All changes are immediately saved to `students.json`

## Technical Details

- **Language**: Python 3
- **Libraries Used**: 
  - `json` - For data serialization
  - `os` - For file operations

## Future Enhancements

- Add edit/update functionality
- Implement data validation
- Add sorting and filtering options
- Create a graphical user interface (GUI)
- Add database support (SQLite/MySQL)
- Export to CSV or PDF
- Student performance analytics

## Notes

- Roll numbers should be unique for each student
- Data is case-sensitive
- The `students.json` file is created automatically on first run
- Ensure the application has read/write permissions in its directory

## License

This project is open source and available for educational purposes.

## Author

Created as a student management learning project.

---

**Enjoy managing your student records! 📚**
