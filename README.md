# DevAssist

**AI-Powered IT Support & DevOps Ticket Management Platform**

![DevAssist](docs/images/devassist-banner.png)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Architecture](https://img.shields.io/badge/Architecture-Modular-blue)

## Overview

DevAssist is an evolving IT service management platform designed to help IT support teams, system administrators, SREs and DevOps engineers manage technical incidents and support requests. Its long-term goal is to combine structured ticket management with AI-assisted incident analysis and cloud-native deployment.

This project demonstrates practical Python software engineering, backend development, infrastructure automation and production-oriented DevOps practices through incremental implementation.

## Features

### Implemented

- Ticket creation with UUIDs, priorities, categories and timestamps.
- Ticket lifecycle: Open → In Progress → Resolved.
- Business rules and custom exceptions for invalid ticket transitions.
- User model with UUIDs and administrator, engineer and requester roles.
- Username, full-name and basic email validation and normalization.
- Account activation and deactivation with controlled state transitions.
- Object-oriented domain models and manual validation tests.

### Planned

- Ticket assignment, comments, service and repository layers.
- PostgreSQL persistence, SQLAlchemy and Alembic migrations.
- FastAPI REST API, Pydantic validation and web interface.
- Authentication, role-based authorization and account access enforcement.
- AI-assisted ticket classification, incident analysis and troubleshooting recommendations.
- Automated testing, Docker images and Kubernetes deployment.
- CI/CD, GitOps, monitoring, logging and security hardening.

## Technology stack

| Layer | Technology | Status |
|---|---|---|
| Domain logic | Python, OOP, Enum, UUID | Implemented |
| Version control | Git, GitHub | In use |
| API | FastAPI, Pydantic | Planned |
| Database | PostgreSQL, SQLAlchemy, Alembic | Planned |
| Web interface | HTML, CSS, Jinja2 | Planned |
| AI integration | Provider-independent AI service | Planned |
| Testing | pytest | Planned |
| Containers | Docker, Docker Compose | Planned |
| Orchestration | Kubernetes, Helm | Planned |
| Delivery | CI/CD, Argo CD | Planned |
| Observability | Prometheus, Grafana | Planned |

## Target architecture

```mermaid
flowchart TD
    UI[Web Interface] --> API[FastAPI REST API]
    API --> AUTH[Authentication and RBAC]
    AUTH --> SVC[Service Layer]
    SVC --> DOMAIN[Python Domain Models]
    SVC --> REPO[Repository Layer]
    REPO --> DB[(PostgreSQL)]
    SVC --> AI[AI Analysis Service]
```

This diagram represents the intended architecture, not the current running system.

## Current project structure

```text
devassist/
├── app/
│   ├── __init__.py
│   ├── enums/
│   │   ├── __init__.py
│   │   ├── ticket_status.py
│   │   ├── ticket_priority.py
│   │   ├── ticket_category.py
│   │   └── user_role.py
│   ├── exceptions/
│   │   ├── __init__.py
│   │   ├── ticket_exceptions.py
│   │   └── user_exceptions.py
│   └── models/
│       ├── __init__.py
│       ├── ticket.py
│       └── user.py
├── tests/
├── main.py
├── .gitignore
└── README.md
```

## Getting started

Requirements: Python 3.11 or newer and Git.

```bash
git clone https://github.com/vahid79t/devassist.git
cd devassist
python3 -m venv .venv
source .venv/bin/activate
python main.py
```

On Windows PowerShell, create and activate the environment with:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python main.py
```

The current domain-model implementation uses Python's standard library. The entry point runs manual examples; it does not start a web server yet.

## Usage examples

```python
from app.models.ticket import Ticket
from app.enums.ticket_priority import TicketPriority
from app.models.user import User

ticket = Ticket(
    title="Kubernetes pod is restarting",
    description="The pod enters CrashLoopBackOff after deployment.",
    creator="Vahid",
    priority=TicketPriority.HIGH,
)
ticket.start_progress()
ticket.resolve()

user = User("alex", "Alex Smith", "alex@example.com")
user.deactivate()
user.activate()
```

## Development roadmap

- [x] Project setup and Python domain foundations
- [x] Ticket model and lifecycle
- [x] User validation and account lifecycle
- [ ] User model completion and comment model
- [ ] Service layer, repository layer and configuration
- [ ] Advanced Python and concurrency
- [ ] Database integration and migrations
- [ ] REST API, web UI and authentication
- [ ] AI integration
- [ ] Automated testing
- [ ] Containerization and Kubernetes deployment
- [ ] CI/CD, observability and production hardening

## Engineering principles

Separation of concerns, explicit domain rules, meaningful exceptions, modular architecture, secure configuration, automated testing and reproducible deployments.

## Current limitations

DevAssist is under active development. Data is currently stored in memory. Account activation status does not yet enforce login restrictions. Manual tests cover selected scenarios; comprehensive automated tests, AI functionality and production deployment are planned rather than implemented.

## Author

**Vahid Tavakoli** — [GitHub](https://github.com/vahid79t)

## License

A license has not yet been confirmed for this project.
