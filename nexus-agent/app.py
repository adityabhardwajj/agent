from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import logging
import os
from datetime import datetime
from hypothesis import HypothesisGenerator
from orchestrator import Orchestrator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'service': 'Nexus Web App'
    })

@app.route('/api/tasks', methods=['GET', 'POST'])
def tasks():
    if request.method == 'GET':
        tasks_data = [
            {'id': 1, 'title': 'Build web application', 'completed': True},
            {'id': 2, 'title': 'Add API endpoints', 'completed': True},
            {'id': 3, 'title': 'Create frontend interface', 'completed': False}
        ]
        logger.info("Retrieved tasks")
        return jsonify(tasks_data)
    
    elif request.method == 'POST':
        data = request.get_json()
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        new_task = {
            'id': 4,
            'title': data['title'],
            'completed': False
        }
        logger.info(f"Created new task: {new_task['title']}")
        return jsonify(new_task), 201

@app.route('/api/hypotheses', methods=['POST'])
def generate_hypotheses():
    data = request.get_json()
    if not data or 'goal' not in data:
        return jsonify({'error': 'Goal is required'}), 400

    goal = data['goal']
    try:
        hyp_gen = HypothesisGenerator()
        hypotheses = hyp_gen.generate_hypotheses(goal, 3)
        logger.info(f"Generated hypotheses for goal '{goal}': {hypotheses}")
        return jsonify({'hypotheses': hypotheses})
    except Exception as e:
        logger.error(f"Error generating hypotheses: {e}")
        return jsonify({'error': 'Failed to generate hypotheses'}), 500

@app.route('/api/develop', methods=['POST'])
def develop_hypothesis():
    data = request.get_json()
    if not data or 'hypothesis' not in data:
        return jsonify({'error': 'Hypothesis is required'}), 400

    hypothesis = data['hypothesis']
    try:
        orchestrator = Orchestrator()
        # Run the orchestrator with the hypothesis as goal
        orchestrator.run(hypothesis)
        logger.info(f"Developed hypothesis: {hypothesis}")
        return jsonify({'status': 'success', 'message': 'Hypothesis development completed'})
    except Exception as e:
        logger.error(f"Error developing hypothesis: {e}")
        return jsonify({'error': 'Failed to develop hypothesis'}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {error}")
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    logger.info(f"Starting server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=False)