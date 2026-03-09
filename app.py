"""
Task Management API - Production Ready Application
A simple REST API for managing tasks with database persistence.
"""
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import logging
from logging.handlers import RotatingFileHandler

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL', 
    'postgresql://taskuser:taskpass@localhost:5432/taskdb'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False

# Initialize database
db = SQLAlchemy(app)

# Configure logging
if not os.path.exists('logs'):
    os.mkdir('logs')

file_handler = RotatingFileHandler('logs/app.log', maxBytes=10240, backupCount=10)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
))
file_handler.setLevel(logging.INFO)
app.logger.addHandler(file_handler)
app.logger.setLevel(logging.INFO)
app.logger.info('Task Management API startup')

# Database Models
class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='pending')  # pending, in_progress, completed
    priority = db.Column(db.String(20), default='medium')  # low, medium, high
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'priority': self.priority,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for load balancers and monitoring"""
    try:
        # Check database connection
        db.session.execute(db.text('SELECT 1'))
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'database': 'connected'
        }), 200
    except Exception as e:
        app.logger.error(f'Health check failed: {str(e)}')
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.utcnow().isoformat(),
            'error': 'Database connection failed'
        }), 503

@app.route('/ready', methods=['GET'])
def readiness_check():
    """Readiness check for Kubernetes"""
    return jsonify({'status': 'ready'}), 200

# API Endpoints
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks with optional filtering"""
    try:
        status = request.args.get('status')
        priority = request.args.get('priority')
        
        query = Task.query
        if status:
            query = query.filter_by(status=status)
        if priority:
            query = query.filter_by(priority=priority)
        
        tasks = query.order_by(Task.created_at.desc()).all()
        
        app.logger.info(f'Retrieved {len(tasks)} tasks')
        return jsonify({
            'success': True,
            'count': len(tasks),
            'tasks': [task.to_dict() for task in tasks]
        }), 200
    except Exception as e:
        app.logger.error(f'Error retrieving tasks: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve tasks'
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    try:
        task = Task.query.get_or_404(task_id)
        app.logger.info(f'Retrieved task {task_id}')
        return jsonify({
            'success': True,
            'task': task.to_dict()
        }), 200
    except Exception as e:
        app.logger.error(f'Error retrieving task {task_id}: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Task not found'
        }), 404

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json()
        
        if not data or 'title' not in data:
            return jsonify({
                'success': False,
                'error': 'Title is required'
            }), 400
        
        task = Task(
            title=data['title'],
            description=data.get('description', ''),
            status=data.get('status', 'pending'),
            priority=data.get('priority', 'medium')
        )
        
        db.session.add(task)
        db.session.commit()
        
        app.logger.info(f'Created task {task.id}: {task.title}')
        return jsonify({
            'success': True,
            'message': 'Task created successfully',
            'task': task.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        app.logger.error(f'Error creating task: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Failed to create task'
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    try:
        task = Task.query.get_or_404(task_id)
        data = request.get_json()
        
        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'status' in data:
            task.status = data['status']
        if 'priority' in data:
            task.priority = data['priority']
        
        task.updated_at = datetime.utcnow()
        db.session.commit()
        
        app.logger.info(f'Updated task {task_id}')
        return jsonify({
            'success': True,
            'message': 'Task updated successfully',
            'task': task.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        app.logger.error(f'Error updating task {task_id}: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Failed to update task'
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    try:
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        
        app.logger.info(f'Deleted task {task_id}')
        return jsonify({
            'success': True,
            'message': 'Task deleted successfully'
        }), 200
    except Exception as e:
        db.session.rollback()
        app.logger.error(f'Error deleting task {task_id}: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Failed to delete task'
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get task statistics"""
    try:
        total = Task.query.count()
        pending = Task.query.filter_by(status='pending').count()
        in_progress = Task.query.filter_by(status='in_progress').count()
        completed = Task.query.filter_by(status='completed').count()
        
        return jsonify({
            'success': True,
            'stats': {
                'total': total,
                'pending': pending,
                'in_progress': in_progress,
                'completed': completed
            }
        }), 200
    except Exception as e:
        app.logger.error(f'Error retrieving stats: {str(e)}')
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve statistics'
        }), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Resource not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

# Initialize database tables
with app.app_context():
    db.create_all()
    app.logger.info('Database tables created')

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
