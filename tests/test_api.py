"""
Tests for Task Management API
Run with: pytest tests/
"""
import pytest
import json
from app.main import app, db, Task

@pytest.fixture
def client():
    """Create a test client"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

@pytest.fixture
def sample_task(client):
    """Create a sample task"""
    response = client.post('/api/tasks',
        data=json.dumps({
            'title': 'Test Task',
            'description': 'Test Description',
            'status': 'pending',
            'priority': 'high'
        }),
        content_type='application/json'
    )
    return json.loads(response.data)['task']

def test_health_check(client):
    """Test health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'

def test_readiness_check(client):
    """Test readiness check endpoint"""
    response = client.get('/ready')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'ready'

def test_create_task(client):
    """Test creating a new task"""
    response = client.post('/api/tasks',
        data=json.dumps({
            'title': 'New Task',
            'description': 'Task Description',
            'priority': 'medium'
        }),
        content_type='application/json'
    )
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['success'] is True
    assert data['task']['title'] == 'New Task'
    assert data['task']['status'] == 'pending'

def test_create_task_without_title(client):
    """Test creating task without required title"""
    response = client.post('/api/tasks',
        data=json.dumps({
            'description': 'Task without title'
        }),
        content_type='application/json'
    )
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] is False

def test_get_all_tasks(client, sample_task):
    """Test retrieving all tasks"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert data['count'] >= 1

def test_get_task_by_id(client, sample_task):
    """Test retrieving a specific task"""
    task_id = sample_task['id']
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert data['task']['id'] == task_id

def test_get_nonexistent_task(client):
    """Test retrieving a non-existent task"""
    response = client.get('/api/tasks/99999')
    assert response.status_code == 404

def test_update_task(client, sample_task):
    """Test updating a task"""
    task_id = sample_task['id']
    response = client.put(f'/api/tasks/{task_id}',
        data=json.dumps({
            'title': 'Updated Task',
            'status': 'completed'
        }),
        content_type='application/json'
    )
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert data['task']['title'] == 'Updated Task'
    assert data['task']['status'] == 'completed'

def test_delete_task(client, sample_task):
    """Test deleting a task"""
    task_id = sample_task['id']
    response = client.delete(f'/api/tasks/{task_id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    
    # Verify task is deleted
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 404

def test_get_stats(client, sample_task):
    """Test getting task statistics"""
    response = client.get('/api/stats')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert 'stats' in data
    assert 'total' in data['stats']

def test_filter_tasks_by_status(client, sample_task):
    """Test filtering tasks by status"""
    response = client.get('/api/tasks?status=pending')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    for task in data['tasks']:
        assert task['status'] == 'pending'

def test_filter_tasks_by_priority(client, sample_task):
    """Test filtering tasks by priority"""
    response = client.get('/api/tasks?priority=high')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    for task in data['tasks']:
        assert task['priority'] == 'high'
