from flask import Flask, jsonify, request

app = Flask(__name__)

# Basic data for the example
tasks = [
    {"id": 1, "title": "Setup Flask", "done": True},
    {"id": 2, "title": "Create example app", "done": False},
]

@app.route('/')
def hello_world():
    """Default route returning a welcome message."""
    return "Hello, World! Welcome to your Flask Application!"

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """API endpoint to get the list of tasks."""
    return jsonify({"tasks": tasks})

@app.route('/api/tasks', methods=['POST'])
def add_task():
    """API endpoint to add a new task."""
    if not request.json or 'title' not in request.json:
        return jsonify({"error": "Missing title"}), 400
    
    new_task = {
        "id": len(tasks) + 1,
        "title": request.json['title'],
        "done": False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

@app.errorhandler(404)
def not_found(error):
    """Custom 404 error handler."""
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    # Running in debug mode for development
    app.run(debug=True, port=5000)
