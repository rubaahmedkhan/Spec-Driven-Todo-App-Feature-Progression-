# 📝 Todo App – Feature Progression & Phase I Implementation
**From CLI Script → AI-Powered Distributed System**

## 🚀 Project Theme
This project explores how a simple todo application evolves from a basic CLI script into a cloud-native, AI-assisted distributed system.  
Students will act as **Product Architects**, using AI tools (Claude Code + Spec-Kit Plus) to design and build features step-by-step.


# 🧩 Project Overview
This project simulates **real-world software evolution**.  
You will begin with a simple CLI todo app, then progressively build more complex features across multiple phases until it becomes a fully distributed cloud-native system.

---

# ⭐ Feature Progression

## 🔰 Basic Level (Core Essentials)
These features form the foundation of the project:

- **Add Task** – Create new todo items  
- **Delete Task** – Remove tasks from the list  
- **Update Task** – Modify task details  
- **View Task List** – Display all tasks  
- **Mark as Complete** – Toggle completion status  

---

## 🧭 Intermediate Level (Organization & Usability)
These features improve user experience and organization:

- **Priorities & Tags/Categories** (High/Medium/Low, Work/Home)  
- **Search & Filter** (Keyword, status, priority, date)  
- **Sort Tasks** (Due date, priority, alphabetical)

---

## 🤖 Advanced Level (Intelligent Features)
These features provide automation and smart behavior:

- **Recurring Tasks** – Automatically reschedule repeated tasks  
- **Due Dates & Reminders** – Time-based notifications and alerts  

---

# 🏗 Phase Breakdown
| Phase | Description |
|-------|-------------|
| **Phase I** | In-memory CLI todo app built with Claude Code + Spec-Kit Plus |
| **Phase II** | Local database + API implementation |
| **Phase III** | Dockerized microservice architecture |
| **Phase IV** | Distributed cloud-native architecture |
| **Phase V** | AI-driven autonomous features |

> ⚠️ This README focuses only on **Phase I**.

---

# 🟦 Phase I: In-Memory Python Console App

## 🎯 Objectives
Phase I focuses on creating a **command-line todo app** that stores tasks in memory. You will follow **spec-driven development**, using AI tools instead of manually writing boilerplate code.

---

## 📌 Requirements

### ✔ Implement all 5 Basic Level features:
1. Add Task  
2. Delete Task  
3. Update Task  
4. View Tasks  
5. Mark Complete / Incomplete  

### ✔ Spec-Driven Development
- Write a **spec file for every feature**  
- Store specs inside `/specs_history/`  
- Use Claude Code for generating Python code  
- Maintain clean, readable code  

### ✔ Clean Project Structure
- Separate folders for `models`, `services`, and `cli`  
- Follow good coding practices

---

## 🛠 Technology Stack
| Tool | Purpose |
|------|---------|
| **UV** | Dependency & environment manager |
| **Python 3.13+** | Primary programming language |
| **Claude Code** | AI-powered code generation |
| **Spec-Kit Plus** | AI-driven specification system |

---

# 🏃 Quick Start - Running the Todo App

## Prerequisites

- Python 3.13+ installed
- UV package manager installed

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd "Todo App Feature Progression"

# Create virtual environment with UV
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

## Running the Application

```bash
# Run the todo app
python main.py
```

## Quick Tutorial

### Basic Operations
1. **View Tasks** - Select option 1 to see your task list
2. **Add Task** - Select option 2, enter description, priority (H/M/L), and category
3. **Mark Complete** - Select option 3 and enter the task ID
4. **Update Task** - Select option 4, enter task ID and new description
5. **Delete Task** - Select option 5, enter task ID and confirm

### Intermediate Features
6. **Update Priority** - Select option 6 to change a task's priority (High/Medium/Low)
7. **Update Category** - Select option 7 to change a task's category (Work/Personal/etc.)
8. **Search & Filter** - Select option 8 to:
   - Search by keyword
   - Filter by status (complete/incomplete)
   - Filter by priority level
   - Filter by category
9. **Sort Tasks** - Select option 9 to sort by:
   - Priority (High→Low or Low→High)
   - Category (A-Z or Z-A)
   - Creation date (newest/oldest first)
   - Description (A-Z or Z-A)
10. **Exit** - Select option 10 to quit (all tasks will be lost)

**Note**: This is Phase I - tasks are stored in memory only and will be lost when you exit the application.

For detailed usage instructions:
- Basic Level: `specs/001-basic-core-essentials/quickstart.md`
- Intermediate Level: `specs/002-intermediate-organization/quickstart.md`

---

# 📦 Deliverables
Your GitHub repository must contain the following:

### 📁 Required Files & Folders
/src → Python source code
/specs_history → All feature specification files
README.md → Setup & usage documentation
CLAUDE.md → Claude Code instructions
CONSTITUTION.md → System rules & dev principles


---

# 🟩 Phase II: Full-Stack Web Application

## 🎯 Objectives
Phase II expands the CLI app into a **full-stack web application** with:
- **Frontend**: Next.js 15+ with TypeScript and Tailwind CSS
- **Backend**: FastAPI with PostgreSQL database
- **Authentication**: JWT-based secure authentication
- **RESTful API**: Complete CRUD operations via HTTP

---

## 🛠 Technology Stack

### Frontend
| Tool | Purpose |
|------|---------|
| **Next.js 15+** | React framework with App Router |
| **TypeScript 5+** | Type-safe JavaScript |
| **Tailwind CSS** | Utility-first CSS framework |
| **Better Auth** | JWT authentication library |

### Backend
| Tool | Purpose |
|------|---------|
| **FastAPI** | Modern Python web framework |
| **PostgreSQL** | Relational database |
| **SQLAlchemy 2.0+** | Python ORM |
| **Pydantic** | Data validation |

---

## 🏃 Quick Start - Phase II

### Prerequisites
- Node.js 20+ and npm
- Python 3.9+
- PostgreSQL 13+

### Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your configuration
npm run dev
```

Frontend runs on [http://localhost:3000](http://localhost:3000)

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL
alembic upgrade head
uvicorn app.main:app --reload
```

Backend runs on [http://localhost:8000](http://localhost:8000)

---

## 📌 Phase II Features

### ✔ User Stories (Priority 1)
1. **User Registration and Login** - Secure JWT authentication
2. **View Tasks** - Display all personal tasks
3. **Create Tasks** - Add new tasks with validation

### ✔ User Stories (Priority 2)
4. **Edit Tasks** - Update task title and description
5. **Delete Tasks** - Remove tasks with confirmation

### ✔ User Stories (Priority 3)
6. **Toggle Task Completion** - Mark tasks complete/incomplete

---

## 📁 Phase II Project Structure

```
Todo App Feature Progression/
├── frontend/                # Next.js web application
│   ├── app/                # App Router pages
│   ├── components/         # React components
│   ├── lib/                # Utilities and API client
│   └── README.md
├── backend/                 # FastAPI application (future)
│   └── README.md
├── specs/                   # Feature specifications
│   └── 001-frontend-web-app/
│       ├── spec.md         # Requirements
│       ├── plan.md         # Architecture
│       ├── tasks.md        # Implementation tasks
│       └── contracts/      # API contracts
└── .specify/               # SpecKit Plus configuration
    └── memory/
        └── constitution.md # Project principles
```

---

## 📚 Phase II Documentation

- **Frontend**: See `frontend/README.md` for setup and usage
- **Specification**: See `specs/001-frontend-web-app/spec.md`
- **Implementation Plan**: See `specs/001-frontend-web-app/plan.md`
- **Task Breakdown**: See `specs/001-frontend-web-app/tasks.md`

---

# 🤝 How To Work Using Claude Code & Spec-Kit Plus

## 1️⃣ Write Feature Specs
Each feature must have a spec file such as:

- `spec_add_task.md`
- `spec_update_task.md`
- `spec_mark_complete.md`  
- etc.

Each spec must include:

- Feature purpose  
- Inputs & outputs  
- Validation rules  
- Error handling  
- Expected behavior  

## 2️⃣ Give Specs to Claude Code
Claude Code will:

- Generate Python classes  
- Produce service functions  
- Build CLI menus  
- Ensure feature compliance with your specs  

## 3️⃣ Test & Refine
If behavior does not match the spec:

- Update spec  
- Regenerate code  
- Re-test  

> **This cycle continues until the app meets the specification.**

---

# 🧱 Project Folder Structure
A recommended structure:

todo-app/
│
├── README.md
├── CLAUDE.md
├── CONSTITUTION.md
│
├── src/
│ ├── main.py
│ ├── models/
│ │ └── task.py
│ ├── services/
│ │ └── task_service.py
│ └── cli/
│ └── menu.py
│
└── specs_history/
├── spec_add_task.md
├── spec_delete_task.md
├── spec_update_task.md
├── spec_view_tasks.md
└── spec_mark_complete.md


