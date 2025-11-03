from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime
import hashlib

app = Flask(__name__)
CORS(app)

# Data file path
DATA_FILE = 'tasks.json'
USERS_FILE = 'users.json'

# Initialize data files if they don't exist
def init_files():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'w') as f:
            json.dump({}, f)

def load_tasks():
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(DATA_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def load_users():
    try:
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/')
def index():
    return render_template('index.html')

# Feature 1: Create Task
@app.route('/api/tasks', methods=['POST'])
def create_task():
    data = request.json
    tasks = load_tasks()
    
    new_task = {
        'id': len(tasks) + 1,
        'title': data.get('title'),
        'description': data.get('description', ''),
        'priority': data.get('priority', 'medium'),
        'category': data.get('category', 'general'),
        'deadline': data.get('deadline', ''),
        'completed': False,
        'created_at': datetime.now().isoformat(),
        'tags': data.get('tags', []),
        'subtasks': data.get('subtasks', []),
        'notes': data.get('notes', ''),
        'reminder': data.get('reminder', '')
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    return jsonify(new_task), 201

# Feature 2: Get All Tasks
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = load_tasks()
    return jsonify(tasks)

# Feature 3: Update Task
@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task.update(data)
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404

# Feature 4: Delete Task
@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(tasks)
    return jsonify({'message': 'Task deleted'})

# Feature 5: Mark Task as Complete/Incomplete
@app.route('/api/tasks/<int:task_id>/toggle', methods=['PATCH'])
def toggle_task(task_id):
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404

# Feature 6: Filter Tasks (by priority, category, completion status)
@app.route('/api/tasks/filter', methods=['GET'])
def filter_tasks():
    tasks = load_tasks()
    priority = request.args.get('priority')
    category = request.args.get('category')
    completed = request.args.get('completed')
    
    if priority:
        tasks = [t for t in tasks if t['priority'] == priority]
    if category:
        tasks = [t for t in tasks if t['category'] == category]
    if completed is not None:
        completed_bool = completed.lower() == 'true'
        tasks = [t for t in tasks if t['completed'] == completed_bool]
    
    return jsonify(tasks)

# Feature 7: Search Tasks
@app.route('/api/tasks/search', methods=['GET'])
def search_tasks():
    query = request.args.get('q', '').lower()
    tasks = load_tasks()
    
    filtered = [t for t in tasks if 
                query in t['title'].lower() or 
                query in t['description'].lower() or
                query in ' '.join(t.get('tags', [])).lower()]
    
    return jsonify(filtered)

# Feature 8: Sort Tasks (by date, priority, title)
@app.route('/api/tasks/sort', methods=['GET'])
def sort_tasks():
    tasks = load_tasks()
    sort_by = request.args.get('by', 'created_at')
    order = request.args.get('order', 'asc')
    
    priority_order = {'high': 1, 'medium': 2, 'low': 3}
    
    if sort_by == 'priority':
        tasks.sort(key=lambda x: priority_order.get(x['priority'], 4))
    elif sort_by == 'title':
        tasks.sort(key=lambda x: x['title'].lower())
    elif sort_by == 'deadline':
        tasks.sort(key=lambda x: x.get('deadline', ''))
    else:
        tasks.sort(key=lambda x: x.get('created_at', ''))
    
    if order == 'desc':
        tasks.reverse()
    
    return jsonify(tasks)

# Feature 9: Export Tasks to JSON
@app.route('/api/tasks/export', methods=['GET'])
def export_tasks():
    tasks = load_tasks()
    return jsonify({
        'tasks': tasks,
        'exported_at': datetime.now().isoformat(),
        'total_tasks': len(tasks)
    })

# Feature 10: Statistics
@app.route('/api/tasks/stats', methods=['GET'])
def get_stats():
    tasks = load_tasks()
    
    completed = sum(1 for t in tasks if t['completed'])
    pending = len(tasks) - completed
    
    by_priority = {
        'high': sum(1 for t in tasks if t['priority'] == 'high'),
        'medium': sum(1 for t in tasks if t['priority'] == 'medium'),
        'low': sum(1 for t in tasks if t['priority'] == 'low')
    }
    
    by_category = {}
    for task in tasks:
        cat = task.get('category', 'general')
        by_category[cat] = by_category.get(cat, 0) + 1
    
    return jsonify({
        'total': len(tasks),
        'completed': completed,
        'pending': pending,
        'completion_rate': round((completed / len(tasks) * 100) if tasks else 0, 2),
        'by_priority': by_priority,
        'by_category': by_category
    })

# Feature 11: User Authentication (Bonus)
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    users = load_users()
    
    username = data.get('username')
    password = data.get('password')
    
    if username in users:
        return jsonify({'error': 'User already exists'}), 400
    
    users[username] = {
        'password': hash_password(password),
        'created_at': datetime.now().isoformat()
    }
    save_users(users)
    return jsonify({'message': 'User registered successfully'})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    users = load_users()
    
    username = data.get('username')
    password = data.get('password')
    
    if username in users and users[username]['password'] == hash_password(password):
        return jsonify({'message': 'Login successful', 'username': username})
    
    return jsonify({'error': 'Invalid credentials'}), 401

if __name__ == '__main__':
    init_files()
    app.run(host='127.0.0.1', port=5000, debug=False)