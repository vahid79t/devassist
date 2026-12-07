# DevAssist — Updated Master Roadmap + New-Chat Handoff

## Why this file exists

Keep this file with the project.

If this ChatGPT conversation becomes too long, starts a new chat, or loses context, upload this file and say:

> **Resume my DevAssist project from the checkpoint in this file. Keep the same learning method: give me one step at a time, let me code it, review my code, explain real problems, and do not move on until I say move on. Do not spend time correcting harmless spacing.**

This file contains:

1. What DevAssist is.
2. How we are learning.
3. What has actually been completed.
4. The important current code/design decisions.
5. The exact current checkpoint.
6. The updated roadmap.
7. The newly added control-flow/loops practice section.

---

# 1. What the DevAssist project is

**DevAssist** is an AI-powered IT Support and DevOps Ticket Management Platform.

The goal is not only to learn Python syntax. We are building one project gradually as if it were an internal application in a professional company.

A user will eventually be able to create a support ticket such as:

```text
Title: Kubernetes pod keeps restarting
Description: Pod enters CrashLoopBackOff after deployment
Category: kubernetes
Priority: high
Creator: Alice
Assignee: Bob
Status: in_progress
```

The application will eventually include:

```text
User / Browser
      |
      v
FastAPI + HTML/Jinja
      |
      v
Service layer
      |
      v
Repository layer
      |
      v
PostgreSQL
```

It will also eventually integrate:

```text
AI ticket analysis
Docker/container images
Kubernetes
CI/CD
Monitoring
Logging
Testing
Security
Production troubleshooting
```

The AI portion is planned to help suggest things such as:

- ticket category
- ticket priority
- likely root cause
- troubleshooting suggestions

---

# 2. Our learning method

The user wants to do the coding personally.

The assistant should act as:

- Project Manager
- Python Tech Lead
- Code Reviewer
- DevOps interviewer / mentor

The workflow for every learning step is:

```text
Assistant gives ONE requirement
        |
        v
User writes the code
        |
        v
User sends code/output/error
        |
        v
Assistant reviews it
        |
        v
User fixes it if necessary
        |
        v
Step is confirmed complete
        |
        v
Only move on when user says to move on/resume
```

Important preferences:

- Do not give the entire finished solution immediately unless the user is stuck or explicitly asks for the fixed version.
- Explain why code is wrong, not only what to type.
- Use DevAssist examples instead of unrelated toy examples whenever practical.
- Do not move to the next step automatically.
- The user explicitly requested that harmless spacing/blank-line formatting should not be reviewed because it wastes time.
- Mention formatting only when it actually breaks Python or materially affects the code.
- Useful explanatory comments are okay during learning.
- Remove dead/commented learning code later during code-quality cleanup.

---

# 3. Development / infrastructure context

## Repository

GitHub repository:

```text
https://github.com/vahid79t/devassist.git
```

Branch:

```text
master
```

## Development workflow

```text
Local Windows development machine
        |
        | git push
        v
GitHub
        |
        | git pull
        v
Development/build server
```

Server project directory:

```text
/opt/devassist
```

Python virtual environment:

```text
/opt/devassist/.venv
```

The project also has access to a Kubernetes environment for later deployment work.

---

# 4. Current project structure

Approximately:

```text
devassist/
├── app/
│   ├── __init__.py
│   ├── enums/
│   │   ├── __init__.py
│   │   ├── ticket_status.py
│   │   ├── ticket_priority.py
│   │   └── ticket_category.py
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── ticket_exceptions.py
│   └── models/
│       ├── __init__.py
│       └── ticket.py
├── tests/
├── main.py
├── README.md
└── .gitignore
```

---

# 5. Current Ticket design

The Ticket model currently has these concepts:

```text
Ticket
├── id
├── title
├── description
├── creator
├── status
├── priority
├── category
├── assignee
├── created_at
├── updated_at
├── get_summary()
├── start_progress()
├── resolve()
└── __str__()
```

## Ticket status

```python
from enum import Enum


class TicketStatus(Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
```

Valid lifecycle:

```text
OPEN
  |
  | start_progress()
  v
IN_PROGRESS
  |
  | resolve()
  v
RESOLVED
```

Invalid transitions raise:

```python
InvalidTicketStatusTransitionError
```

## Ticket priority

```python
from enum import Enum


class TicketPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
```

Default:

```text
MEDIUM
```

Runtime validation currently uses:

```python
if not isinstance(priority, TicketPriority):
    raise TypeError("priority must be a TicketPriority")
```

Important lesson:

```text
priority: TicketPriority
```

is a type hint.

The `isinstance()` check is what actually enforces the type at runtime.

## Ticket category

```python
from enum import Enum


class TicketCategory(Enum):
    GENERAL = "general"
    NETWORK = "network"
    SERVER = "server"
    KUBERNETES = "kubernetes"
    ACCESS = "access"
```

Default:

```text
GENERAL
```

## ID

Every ticket creates its own UUID inside `__init__`:

```python
self.id: UUID = uuid4()
```

The ID is not passed by the caller.

## Timestamps

The ticket records:

```text
created_at
updated_at
```

At creation, both represent the current time.

When a valid status change occurs:

```text
status changes
then
updated_at changes
```

An invalid transition must not update `updated_at`.

A clean creation pattern discussed was:

```python
now = datetime.now()
self.created_at: datetime = now
self.updated_at: datetime = now
```

## Creator

`creator` is required.

This taught the Python parameter-order rule:

```text
required parameters first
parameters with defaults after
```

So conceptually:

```python
def __init__(
    self,
    title: str,
    description: str,
    creator: str,
    priority=...,
    category=...,
    assignee=...,
):
```

## Assignee

Assignee is optional:

```python
assignee: str | None = None
```

Meaning:

```text
assignee may contain a string
OR
None
```

## `__str__`

`__str__()` was added so:

```python
print(ticket)
```

can produce useful human-readable text instead of:

```text
<app.models.ticket.Ticket object at 0x...>
```

The tested result was:

```text
Kubernetes pod is restarting - low - open
```

The key lesson:

```text
print()
→ displays something

__str__()
→ defines how an object should be represented as human-readable text
```

`__str__()` must **return** a string. A previous test produced:

```text
TypeError: __str__ returned non-string (type NoneType)
```

because the method did not return the string. Adding `return` fixed it.

---

# 6. Important Python concepts already practiced

The project has already covered/practiced:

- package vs module
- `__init__.py`
- imports
- `main()`
- `if __name__ == "__main__"`
- class vs object / instance
- `__init__`
- `self`
- object attributes
- instance methods
- type hints
- `-> None`
- `return` vs `print`
- f-strings
- Enum
- Enum `.name`
- Enum `.value`
- default constructor arguments
- required vs default constructor parameters
- inheritance through `Exception`
- `raise`
- custom exceptions
- tracebacks
- `try`
- `except`
- `as error`
- guard clauses
- `isinstance()`
- `not`
- `TypeError`
- UUID / `uuid4()`
- `datetime`
- `None`
- union type hints such as `str | None`
- first dunder-method work with `__str__`

---

# 7. Completed roadmap status

Completed:

```text
1. Environment and project setup          ✅
2. Python project structure               ✅
3. Application entry point                ✅
4. First OOP model — Ticket               ✅
5. Methods and object behavior            ✅
6. Enums and ticket lifecycle             ✅
7. Business rules and exceptions          ✅
8. Ticket priority                        ✅
9. More ticket domain fields              ✅
```

Current Step 10 status:

```text
10A. Review __init__                       ✅
10B. Add __str__                           ✅
10C. Add __repr__                          ⏳ NEXT
10D. Add __eq__
10E. Learn when to use each
10F. Compare object identity vs equality
10G. Interview questions around dunder methods
```

**Do not automatically start 10C. Wait until the user says `resume` or `move on`.**

---

# 8. Newly added learning section

The previous roadmap did not have a dedicated block for `for`, `while`, `break`, `continue`, and related control-flow practice.

A dedicated section has now been inserted as:

```text
17.5. Python control flow and loops practice
```

The number `17.5` is intentional.

We keep the original later numbering unchanged, so previous references remain true:

```text
Threading    → Step 22
FastAPI      → Step 32
```

The new control-flow section will include real DevAssist exercises such as:

```text
loop through tickets
count OPEN tickets
find CRITICAL tickets
find unassigned tickets
stop when a ticket ID is found
skip resolved tickets
repeat work with while until a condition changes
```

---

# 9. Important future topics already confirmed

Yes, this project will explicitly cover:

## Threading / concurrency

Still Step 22:

```text
process vs thread
Thread
start()
join()
race conditions
Lock
thread safety
ThreadPoolExecutor
GIL
I/O-bound vs CPU-bound
```

## FastAPI

Still begins at Step 32:

```text
FastAPI
Uvicorn
/health
REST endpoints
Pydantic
HTTP errors
Swagger
```

## Databases

The project will cover:

```text
PostgreSQL
SQL
SQLAlchemy
relationships
Alembic migrations
repository pattern
transactions
```

## DevOps

Later:

```text
Docker
Docker Compose
container registry
Kubernetes
ConfigMap / Secret
storage
health probes
resources
scaling
rolling updates
Ingress
CI
CD
Prometheus
Grafana
production troubleshooting
security
```

---

# 10. Exact checkpoint for a new conversation

If a new chat starts right now, the assistant should know:

```text
Project: DevAssist
Current phase: Python/OOP foundation
Steps 1–9: complete
Step 10A: complete
Step 10B (__str__): complete
Next planned item: Step 10C (__repr__)
```

But:

> **Do not begin Step 10C unless the user says `resume`, `move on`, or otherwise explicitly asks to continue.**

The most recent conceptual discussion was:

```text
Why use __str__ instead of only print()?
```

Answer already learned:

```text
print() displays a value.
__str__ defines the standard human-readable string representation of the object.
```

The user then asked whether loops (`for`, `while`, etc.) would be practiced.

A dedicated **Step 17.5** was added for that purpose.

---

# 11. UPDATED MASTER ROADMAP

Below is the original master roadmap with the new **Step 17.5 control-flow section inserted**. Original numbering after it is intentionally preserved.

1\. Environment and project setup

   - 1A. Check Python, pip, Git, Docker, Kubernetes

   - 1B. Install missing Python tooling

   - 1C. Create GitHub repository

   - 1D. Clone/pull repository on the server

   - 1E. Create Python virtual environment

   - 1F. Create .gitignore

   - 1G. Verify Git workflow

   - 1H. Understand local PC → GitHub → server workflow

2\. Python project structure

   - 2A. Create main.py

   - 2B. Create app/

   - 2C. Understand \_\_**init**\_\_.py

   - 2D. Understand module vs package

   - 2E. Create models/

   - 2F. Create enums/

   - 2G. Create exceptions/

   - 2H. Create tests/

3\. Application entry point

   - 3A. Create main()

   - 3B. Add -> None

   - 3C. Understand \_\_**name**\_\_

   - 3D. Understand \_\_**main**\_\_

   - 3E. Use execution guard

   - 3F. Understand import vs direct execution

4\. First OOP model — Ticket

   - 4A. Create Ticket class

   - 4B. Learn class vs object

   - 4C. Learn \_\_**init**\_\_

   - 4D. Learn self

   - 4E. Add title

   - 4F. Add description

   - 4G. Add type hints

   - 4H. Create first Ticket object

   - 4I. Access object attributes

5\. Methods and object behavior

   - 5A. Add get_summary()

   - 5B. Learn instance methods

   - 5C. Learn return vs print

   - 5D. Call methods from main.py

   - 5E. Understand object state and behavior

6\. Enums and ticket lifecycle

   - 6A. Create TicketStatus

   - 6B. Learn what Enum is

   - 6C. Learn .name

   - 6D. Learn .value

   - 6E. Default new tickets to OPEN

   - 6F. Add start_progress()

   - 6G. Add resolve()

   - 6H. Test OPEN → IN_PROGRESS → RESOLVED

7\. Business rules and exceptions

   - 7A. Create custom exception

   - 7B. Learn inheritance through Exception

   - 7C. Learn raise

   - 7D. Protect start_progress()

   - 7E. Protect resolve()

   - 7F. Learn guard clauses

   - 7G. Trigger an uncaught exception

   - 7H. Learn traceback reading

   - 7I. Learn try

   - 7J. Learn except

   - 7K. Learn as error

   - 7L. Test valid and invalid transitions

8\. Ticket priority

   - 8A. Create TicketPriority

   - 8B. Add priority to Ticket

   - 8C. Learn default constructor arguments

   - 8D. Default priority to MEDIUM

   - 8E. Allow custom priority

   - 8F. Test LOW, MEDIUM, HIGH, CRITICAL

   - 8G. Validate allowed priority values

9\. More ticket domain fields

   - 9A. Add ticket ID

   - 9B. Add category

   - 9C. Add creation timestamp

   - 9D. Learn datetime

   - 9E. Add updated timestamp

   - 9F. Add assignee

   - 9G. Add creator

   - 9H. Think about optional values

   - 9I. Learn None and Optional

10\. Dunder methods

    - 10A. Review \_\_**init**\_\_

    - 10B. Add \_\_**str**\_\_

    - 10C. Add \_\_**repr**\_\_

    - 10D. Add \_\_**eq**\_\_

    - 10E. Learn when to use each

    - 10F. Compare object identity vs equality

    - 10G. Interview questions around dunder methods

11\. Validation

    - 11A. Reject empty title

    - 11B. Reject empty description

    - 11C. Create validation exceptions

    - 11D. Learn ValueError vs custom exception

    - 11E. Validate title length

    - 11F. Validate description length

    - 11G. Keep validation out of main.py

12\. User model

    - 12A. Create User

    - 12B. Add name

    - 12C. Add email

    - 12D. Add role

    - 12E. Create UserRole Enum

    - 12F. Learn composition between User and Ticket

    - 12G. Assign ticket to user

13\. Comment model

    - 13A. Create Comment

    - 13B. Link comment to ticket

    - 13C. Link comment to user

    - 13D. Add comment timestamp

    - 13E. Learn object relationships

14\. Service layer

    - 14A. Create services/

    - 14B. Create TicketService

    - 14C. Move workflow logic out of main.py

    - 14D. Learn service responsibility

    - 14E. Learn separation of concerns

    - 14F. Learn dependency injection basics

15\. Repository layer

    - 15A. Create repositories/

    - 15B. Create in-memory repository first

    - 15C. Add create ticket

    - 15D. Add get ticket

    - 15E. Add list tickets

    - 15F. Add update ticket

    - 15G. Add delete ticket

    - 15H. Learn repository pattern

16\. Logging

    - 16A. Learn Python logging

    - 16B. Add logger configuration

    - 16C. Learn INFO

    - 16D. Learn WARNING

    - 16E. Learn ERROR

    - 16F. Learn exception logging

    - 16G. Learn what not to log

    - 16H. Avoid secrets in logs

17\. Configuration

    - 17A. Create config module

    - 17B. Learn environment variables

    - 17C. Create .env.example

    - 17D. Understand real .env

    - 17E. Learn development vs production config

    - 17F. Validate required config

    - 17G. Never commit secrets


17.5. Python control flow and loops practice

   - 17.5A. Review boolean conditions and truthiness
   - 17.5B. Practice if / elif / else
   - 17.5C. Learn and practice for loops
   - 17.5D. Learn range()
   - 17.5E. Learn and practice while loops
   - 17.5F. Learn break
   - 17.5G. Learn continue
   - 17.5H. Practice nested loops
   - 17.5I. Practice enumerate()
   - 17.5J. Loop through lists, tuples, and sets
   - 17.5K. Loop through dictionaries with keys(), values(), items()
   - 17.5L. Loop through Ticket objects
   - 17.5M. Count OPEN / IN_PROGRESS / RESOLVED tickets
   - 17.5N. Find CRITICAL and unassigned tickets
   - 17.5O. Use any() and all()
   - 17.5P. Practice list comprehensions with tickets
   - 17.5Q. DevAssist mini-lab using if, for, while, break, continue

18\. Python collections and useful language features

    - 18A. Lists

    - 18B. Dictionaries

    - 18C. Sets

    - 18D. Tuples

    - 18E. List comprehensions

    - 18F. Dictionary comprehensions

    - 18G. enumerate

    - 18H. zip

    - 18I. sorted

    - 18J. lambda

    - 18K. Use them inside DevAssist naturally

19\. Decorators

    - 19A. Understand functions as objects

    - 19B. Create simple decorator

    - 19C. Learn @decorator

    - 19D. Add timing/logging decorator

    - 19E. Learn functools.wraps

    - 19F. Understand where decorators appear in FastAPI

20\. Context managers

    - 20A. Learn with

    - 20B. Understand file handling

    - 20C. Learn \_\_**enter**\_\_

    - 20D. Learn \_\_**exit**\_\_

    - 20E. Connect context managers to database sessions

21\. Iterators and generators

    - 21A. Learn iterable vs iterator

    - 21B. Learn iter()

    - 21C. Learn next()

    - 21D. Learn yield

    - 21E. Create a generator for ticket results

    - 21F. Discuss memory efficiency

22\. Threading and concurrency

    - 22A. Understand process vs thread

    - 22B. Create first Thread

    - 22C. Learn start()

    - 22D. Learn join()

    - 22E. Run multiple independent tasks

    - 22F. Learn race conditions

    - 22G. Learn Lock

    - 22H. Learn thread safety

    - 22I. Learn ThreadPoolExecutor

    - 22J. Use thread pool for multiple I/O tasks

    - 22K. Learn the GIL

    - 22L. Understand I/O-bound vs CPU-bound

23\. Multiprocessing

    - 23A. Learn process isolation

    - 23B. Create Process

    - 23C. Learn multiprocessing pool

    - 23D. Compare threads vs processes

    - 23E. Use CPU-bound example

    - 23F. Interview questions around GIL

24\. Async Python

    - 24A. Learn async

    - 24B. Learn await

    - 24C. Learn coroutine

    - 24D. Learn event loop

    - 24E. Learn asyncio.gather

    - 24F. Compare async vs threading

    - 24G. Prepare for FastAPI async endpoints

25\. External API calls

    - 25A. Learn HTTP basics

    - 25B. Use httpx

    - 25C. Perform GET request

    - 25D. Perform POST request

    - 25E. Learn timeouts

    - 25F. Learn retries

    - 25G. Learn status codes

    - 25H. Handle API failures

    - 25I. Add one public API integration to DevAssist

26\. PostgreSQL setup

    - 26A. Understand relational databases

    - 26B. Install/run PostgreSQL

    - 26C. Create database

    - 26D. Create database user

    - 26E. Learn connection string

    - 26F. Connect manually

    - 26G. Learn schema basics

27\. SQL fundamentals

    - 27A. CREATE TABLE

    - 27B. INSERT

    - 27C. SELECT

    - 27D. UPDATE

    - 27E. DELETE

    - 27F. Primary key

    - 27G. Foreign key

    - 27H. Constraints

    - 27I. Indexes

    - 27J. Transactions

28\. SQLAlchemy

    - 28A. Install SQLAlchemy

    - 28B. Create engine

    - 28C. Create session

    - 28D. Map Ticket model

    - 28E. Map User model

    - 28F. Map Comment model

    - 28G. Learn ORM

    - 28H. Save ticket

    - 28I. Query ticket

    - 28J. Update ticket

    - 28K. Delete ticket

29\. Database relationships

    - 29A. User → Tickets

    - 29B. Ticket → Comments

    - 29C. Ticket → Assignee

    - 29D. One-to-many

    - 29E. Many-to-one

    - 29F. Lazy/eager loading basics

30\. Migrations

    - 30A. Install Alembic

    - 30B. Initialize Alembic

    - 30C. Create first migration

    - 30D. Upgrade database

    - 30E. Downgrade migration

    - 30F. Learn why production databases need migrations

31\. Repository with database

    - 31A. Replace in-memory repository

    - 31B. Database-backed TicketRepository

    - 31C. Database-backed UserRepository

    - 31D. Learn commit

    - 31E. Learn rollback

    - 31F. Handle database exceptions

32\. FastAPI foundation

    - 32A. Install FastAPI

    - 32B. Install Uvicorn

    - 32C. Create app object

    - 32D. Create /health

    - 32E. Run Uvicorn

    - 32F. Understand 0.0.0.0

    - 32G. Use Swagger UI

33\. REST API

    - 33A. POST /tickets

    - 33B. GET /tickets

    - 33C. GET /tickets/{id}

    - 33D. PATCH /tickets/{id}

    - 33E. DELETE /tickets/{id}

    - 33F. Start progress endpoint

    - 33G. Resolve endpoint

    - 33H. Comments endpoint

34\. Pydantic

    - 34A. Request models

    - 34B. Response models

    - 34C. Validation

    - 34D. Serialization

    - 34E. Optional fields

    - 34F. Enum serialization

    - 34G. Separate database models from API schemas

35\. HTTP error handling

    - 35A. Convert domain exception to HTTP response

    - 35B. 400

    - 35C. 404

    - 35D. 409

    - 35E. 422

    - 35F. 500

    - 35G. Global exception handlers

36\. HTML/Jinja UI

    - 36A. Create templates

    - 36B. Create dashboard

    - 36C. List tickets

    - 36D. Ticket detail page

    - 36E. Create ticket form

    - 36F. Update status from UI

    - 36G. Add CSS

    - 36H. Add simple navigation

37\. Authentication and authorization

    - 37A. User login concept

    - 37B. Password hashing

    - 37C. Sessions or token basics

    - 37D. Roles

    - 37E. Employee vs engineer

    - 37F. Authorization checks

    - 37G. Protect admin operations

38\. AI abstraction

    - 38A. Create AI provider interface

    - 38B. Fake AI provider

    - 38C. Real AI provider

    - 38D. Dependency injection

    - 38E. Keep vendor logic isolated

    - 38F. Test AI without calling real API

39\. AI ticket analysis

    - 39A. Suggest category

    - 39B. Suggest priority

    - 39C. Suggest root cause

    - 39D. Suggest troubleshooting

    - 39E. Add AI endpoint

    - 39F. Add AI output to HTML UI

    - 39G. Handle AI failures/timeouts

40\. Unit testing

    - 40A. Install pytest

    - 40B. Test Ticket

    - 40C. Test valid transitions

    - 40D. Test invalid transitions

    - 40E. Test priority

    - 40F. Test validation

    - 40G. Learn fixtures

    - 40H. Learn parametrization

41\. Mocking

    - 41A. Learn mock concept

    - 41B. Mock repository

    - 41C. Mock external API

    - 41D. Mock AI provider

    - 41E. Understand unit isolation

42\. Integration testing

    - 42A. Test repository + database

    - 42B. Test service + repository

    - 42C. Test database transactions

    - 42D. Use test database

43\. API testing

    - 43A. FastAPI TestClient

    - 43B. Test create endpoint

    - 43C. Test list endpoint

    - 43D. Test invalid status

    - 43E. Test HTTP error mappings

    - 43F. Test authentication

44\. Dependency management

    - 44A. requirements.txt

    - 44B. Pin versions

    - 44C. Understand dependency upgrades

    - 44D. Separate dev dependencies if useful

    - 44E. Rebuild virtual environment

45\. Containerization

    - 45A. Create Dockerfile

    - 45B. Choose Python base image

    - 45C. Install dependencies

    - 45D. Copy application

    - 45E. Set command

    - 45F. Build image

    - 45G. Run image

    - 45H. Inspect logs

    - 45I. Understand layers

    - 45J. .dockerignore

46\. Docker Compose / local multi-service setup

    - 46A. App container

    - 46B. PostgreSQL container

    - 46C. Environment variables

    - 46D. Volumes

    - 46E. Networks

    - 46F. Health checks

    - 46G. Start full stack

47\. Container registry

    - 47A. Tag image

    - 47B. Push image

    - 47C. Version tags

    - 47D. Avoid latest in production

    - 47E. Registry credentials

48\. Kubernetes deployment

    - 48A. Create namespace

    - 48B. Create Deployment

    - 48C. Set replicas

    - 48D. Create Service

    - 48E. Deploy DevAssist

    - 48F. Inspect pods

    - 48G. Inspect logs

    - 48H. Describe resources

49\. Kubernetes configuration

    - 49A. ConfigMap

    - 49B. Secret

    - 49C. Environment variables

    - 49D. Database credentials

    - 49E. AI credentials

    - 49F. Avoid secrets in Git

50\. Kubernetes storage

    - 50A. PersistentVolume

    - 50B. PersistentVolumeClaim

    - 50C. PostgreSQL persistence

    - 50D. Understand StatefulSet basics

    - 50E. Discuss external managed databases

51\. Kubernetes health and reliability

    - 51A. /health

    - 51B. Readiness probe

    - 51C. Liveness probe

    - 51D. Startup probe if useful

    - 51E. Test application failure

    - 51F. Observe pod restart behavior

52\. Kubernetes resources

    - 52A. CPU requests

    - 52B. Memory requests

    - 52C. CPU limits

    - 52D. Memory limits

    - 52E. Understand scheduling

    - 52F. Understand OOMKilled

53\. Scaling

    - 53A. Scale replicas manually

    - 53B. Understand stateless app design

    - 53C. Load balancing through Service

    - 53D. HPA basics

    - 53E. Discuss session problems when scaling

54\. Rolling updates and rollback

    - 54A. Build new image version

    - 54B. Update Deployment

    - 54C. Observe rolling update

    - 54D. Deployment history

    - 54E. Rollback

    - 54F. Failed rollout troubleshooting

55\. Ingress

    - 55A. Understand Service vs Ingress

    - 55B. Install/use ingress controller if needed

    - 55C. Create Ingress

    - 55D. Hostname routing

    - 55E. TLS basics

    - 55F. DNS discussion

56\. CI

    - 56A. Create pipeline

    - 56B. Install dependencies

    - 56C. Run lint/checks

    - 56D. Run unit tests

    - 56E. Run integration tests

    - 56F. Fail pipeline on broken tests

57\. CD

    - 57A. Build image

    - 57B. Tag image

    - 57C. Push image

    - 57D. Deploy to Kubernetes

    - 57E. Use deployment credentials safely

    - 57F. Rollback strategy

58\. Monitoring

    - 58A. Application metrics

    - 58B. Prometheus basics

    - 58C. Request count

    - 58D. Error count

    - 58E. Latency

    - 58F. Grafana dashboard

    - 58G. Kubernetes metrics

59\. Operational logging

    - 59A. Structured logs

    - 59B. Container logs

    - 59C. Kubernetes logs

    - 59D. Centralized logging concepts

    - 59E. Correlation/request IDs

60\. Production troubleshooting

    - 60A. App won't start

    - 60B. Database unreachable

    - 60C. API returns 500

    - 60D. Pod CrashLoopBackOff

    - 60E. ImagePullBackOff

    - 60F. Readiness failure

    - 60G. DNS failure

    - 60H. ConfigMap/Secret issue

    - 60I. OOMKilled

    - 60J. Slow API

    - 60K. Broken rollout

61\. Security review

    - 61A. Secrets

    - 61B. Password hashing

    - 61C. Input validation

    - 61D. Dependency vulnerabilities

    - 61E. Container user

    - 61F. Least privilege

    - 61G. Kubernetes RBAC basics

    - 61H. Public exposure review

62\. Performance

    - 62A. Database indexes

    - 62B. Query optimization

    - 62C. Connection pooling

    - 62D. Async database discussion

    - 62E. Threading vs async review

    - 62F. Caching concepts

    - 62G. Load testing basics

63\. Code quality

    - 63A. PEP 8 review

    - 63B. Formatter

    - 63C. Linter

    - 63D. Type checker

    - 63E. Refactoring

    - 63F. Remove learning-only commented code

    - 63G. Clean architecture review

64\. Documentation

    - 64A. Improve README

    - 64B. Architecture diagram

    - 64C. Local setup instructions

    - 64D. Environment variables

    - 64E. API documentation

    - 64F. Kubernetes deployment instructions

    - 64G. Troubleshooting guide

65\. Final interview preparation

    - 65A. Explain project architecture

    - 65B. Explain OOP decisions

    - 65C. Explain Enum

    - 65D. Explain exceptions

    - 65E. Explain service/repository pattern

    - 65F. Explain database design

    - 65G. Explain FastAPI

    - 65H. Explain threading/async/GIL

    - 65I. Explain Docker

    - 65J. Explain Kubernetes

    - 65K. Explain CI/CD

    - 65L. Explain monitoring

    - 65M. Troubleshooting interview scenarios

    - 65N. System-design questions

    - 65O. Final mock interview

---

# 12. New-chat copy/paste prompt

If you need to continue in another chat, upload this file and paste:

```text
This is my DevAssist learning project handoff.

Read this file and continue from its exact checkpoint.

Rules:
1. Give me only one implementation step at a time.
2. I write the code myself.
3. I send you my code/output/errors.
4. Review real logic problems and explain why.
5. Do not move on until I say resume/move on.
6. Do not waste time correcting harmless spaces or blank lines.
7. Use DevAssist and real DevOps/company examples.
8. Keep the roadmap in this file as the master plan.
9. We are currently after __str__ and the next roadmap item is __repr__, but wait for me to say resume.
10. A new Step 17.5 for if/for/while/break/continue/control-flow practice has been added without renumbering later steps.
```

---

# End of DevAssist handoff
