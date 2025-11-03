# Todo App - Desktop Application

A feature-rich task management desktop application built with Flask and PyWebView.

## Features

- ✅ Create, read, update, and delete tasks
- 🎯 Set task priorities (high, medium, low)
- 📁 Organize tasks by categories
- 🔍 Search and filter tasks
- 📊 View task statistics
- ⏰ Set deadlines and reminders
- 🏷️ Add tags to tasks
- ✔️ Track subtasks
- 📝 Add notes to tasks
- 📤 Export tasks to JSON
- 🔐 User authentication (register/login)

## Running the Application

### Option 1: Run the Executable (Easiest)
Simply double-click `TodoApp.exe` to launch the application.

### Option 2: Run from Source
1. Install Python 3.8 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the desktop app:
   ```bash
   python desktop.py
   ```
   Or run the web version:
   ```bash
   python app.py
   ```
   Then open http://127.0.0.1:5000 in your browser.

## Building the Executable

To rebuild the executable from source:

```bash
pip install -r requirements.txt
python -m PyInstaller --onefile --windowed --add-data "templates;templates" --name "TodoApp" desktop.py
```

The executable will be created in the `dist` folder.

## API Endpoints

- `POST /api/tasks` - Create a new task
- `GET /api/tasks` - Get all tasks
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task
- `PATCH /api/tasks/<id>/toggle` - Toggle task completion
- `GET /api/tasks/filter` - Filter tasks by priority, category, or status
- `GET /api/tasks/search?q=<query>` - Search tasks
- `GET /api/tasks/sort?by=<field>&order=<asc|desc>` - Sort tasks
- `GET /api/tasks/export` - Export all tasks
- `GET /api/tasks/stats` - Get task statistics
- `POST /api/register` - Register a new user
- `POST /api/login` - Login

## Data Storage

Tasks are stored in `tasks.json` and users in `users.json` in the application directory.

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Desktop UI**: PyWebView (native window wrapper)
- **Packaging**: PyInstaller (convert to executable)
- **Frontend**: HTML/CSS/JavaScript

## Requirements

- Python 3.8+
- Flask 3.0.0
- flask-cors 4.0.0
- pywebview 4.4.1
- pyinstaller 6.3.0

## License

This project is open source and available for personal and educational use.
