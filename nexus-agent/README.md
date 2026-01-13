# Nexus Agent & Web Application

A production-ready multi-agent AI system and web application built with Flask backend and vanilla JavaScript frontend.

## System Architecture

```
Nexus Agent System
├── Multi-Agent AI System
│   ├── Planner Agent (AI-powered goal decomposition)
│   ├── Worker Agent (Task execution with code generation)
│   ├── Critic Agent (Result evaluation)
│   ├── Optimizer Agent (Step refinement)
│   └── Orchestrator (Coordination and retry logic)
├── Web Application
│   ├── Flask Backend API
│   │   ├── /api/health (Health check)
│   │   └── /api/tasks (CRUD operations)
│   └── Frontend Interface
│       ├── HTML5/CSS3 (Modern responsive design)
│       └── Vanilla JavaScript (No frameworks)
└── Configuration & Logging
    ├── Environment-based config
    ├── Structured logging
    └── Error handling
```

## Installation

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate the environment: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`

## Configuration

Environment variables in `.env`:

- `OPENAI_API_KEY`: Your OpenAI API key (required if DEMO_MODE=false)
- `OPENAI_MODEL`: Model to use (default: gpt-4)
- `DEMO_MODE`: Set to 'true' to use mocked implementations (default: false)
- `LOG_LEVEL`: Logging level (default: INFO)
- `LOG_FILE`: Log file path (default: nexus_agent.log)
- `MAX_RETRIES`: Maximum retry attempts (default: 3)
- `TIMEOUT`: Request timeout in seconds (default: 30)
- `PORT`: Web server port (default: 5000)

## Running the Applications

### AI Agent System

```bash
# Run the multi-agent AI system
python main.py
```

### Web Application

```bash
# Run the web application
python app.py
```

Then open http://localhost:5000 in your browser.

## API Endpoints

### Health Check
```
GET /api/health
```
Returns system health status.

### Tasks Management
```
GET /api/tasks
```
Returns list of tasks.

```
POST /api/tasks
Content-Type: application/json

{
  "title": "New task title"
}
```
Creates a new task.

## Features

### AI Agent System
- Autonomous goal achievement through coordinated agents
- AI-powered planning, execution, review, and optimization
- Configurable retry logic and error handling
- Demo mode for testing without API costs

### Web Application
- Modern responsive design
- Real-time API interactions
- Error handling and user feedback
- RESTful API architecture
- CORS enabled for cross-origin requests

## Development

- Modular architecture for easy extension
- Comprehensive logging and monitoring
- Type hints and documentation
- Environment-based configuration

## Security

- Environment variable management for secrets
- Input validation and sanitization
- CORS configuration
- No hardcoded sensitive data

## License

[Add your license here]

By default, the system runs in demo mode with mocked AI implementations. To use real AI:

1. Set `DEMO_MODE=false` in `.env`
2. Provide a valid `OPENAI_API_KEY`

Demo mode is useful for testing the orchestration logic without API costs.

## Security

- API keys are stored in environment variables
- Generated code is saved to files but not automatically executed
- All AI interactions are logged for audit purposes

## Monitoring

- Comprehensive logging to file and console
- Execution metrics and error tracking
- Configurable log levels

## Development

- Modular design for easy extension
- Comprehensive error handling
- Type hints and documentation
- Unit tests (planned for future versions)

## License

[Add your license here]