# Todo App Feature Progression Constitution
<!--
Sync Impact Report:
Version change: 1.0.0 → 2.0.0
Modified principles:
  - Technology Stack: Expanded to include Phase II technologies (Next.js, FastAPI, Neon PostgreSQL, Better Auth)
  - Project Structure: Updated to support frontend/backend separation
Added sections:
  - Phase II Architecture Principles (4 new principles)
  - Security & Authentication Standards
  - API Design Standards
  - Multi-Phase Evolution Strategy
Removed sections: N/A
Templates requiring updates:
  ✅ .specify/templates/plan-template.md (verified compatible)
  ✅ .specify/templates/spec-template.md (verified compatible)
  ✅ .specify/templates/tasks-template.md (verified compatible)
Follow-up TODOs: None
-->

## Core Principles

### I. Spec-Driven Development
Every feature MUST begin with a comprehensive specification document before any code is written. Specifications MUST include:
- Clear feature purpose and scope
- Explicit inputs and expected outputs
- Validation rules and constraints
- Error handling requirements
- Expected behavior and acceptance criteria

**Rationale**: Spec-driven development ensures clarity before implementation, reduces rework, and provides a contract for AI-assisted code generation. This approach is foundational to the project's pedagogical goals and ensures students think through requirements before diving into code.

### II. Clean Architecture & Separation of Concerns
Code MUST be organized into distinct layers with clear responsibilities:
- `models/` – Data structures and domain entities
- `services/` – Business logic and operations
- `cli/` or `api/` – User interface and command/request handling

Each layer MUST have a single responsibility and communicate through well-defined interfaces. No layer may skip intermediate layers or create circular dependencies.

**Rationale**: Clean architecture enables testing, maintainability, and progressive feature evolution from CLI to distributed systems without fundamental restructuring.

### III. Progressive Complexity
Features MUST be implemented in complexity order: Basic → Intermediate → Advanced. Each phase MUST be fully functional before proceeding to the next. No premature optimization or over-engineering is permitted.

**Feature Progression Levels**:
- **Basic**: Core CRUD operations (Add, Delete, Update, View, Mark Complete)
- **Intermediate**: Organization features (Priorities, Tags, Search, Filter, Sort)
- **Advanced**: Intelligent features (Recurring Tasks, Due Dates, Reminders)

**Rationale**: Progressive complexity mirrors real-world software evolution and ensures students master fundamentals before tackling advanced features. This principle prevents scope creep and maintains project focus.

### IV. AI-Assisted Development with Human Oversight
Claude Code and Spec-Kit Plus are PRIMARY development tools, not optional aids. However:
- Developers MUST review all AI-generated code for correctness and quality
- Specifications MUST be human-authored and represent clear intent
- Test cases MUST be validated against actual behavior
- The cycle of spec → generate → test → refine MUST continue until requirements are met

**Rationale**: This principle teaches students to leverage AI effectively while maintaining critical thinking and quality standards. It reflects modern development practices where AI augments but does not replace human judgment.

### V. Documentation as First-Class Artifact
Documentation is NOT an afterthought. Required artifacts include:
- `README.md` – Setup, usage, and project overview
- `CLAUDE.md` – AI-specific development instructions
- `CONSTITUTION.md` – This governance document
- `specs/` – Complete historical record of all feature specifications
- `history/prompts/` – Prompt History Records (PHRs)
- `history/adr/` – Architecture Decision Records (ADRs)
- Clear inline comments for complex logic

All documentation MUST be kept current with code changes. Outdated documentation is considered a defect.

**Rationale**: Documentation ensures knowledge transfer, facilitates AI-assisted development, and creates a learning record. The spec history becomes a pedagogical artifact demonstrating thought evolution.

## Phase II Architecture Principles

### VI. Service Isolation & Independent Deployment
Frontend and backend MUST be independently deployable services with clear contracts:
- **Frontend**: Next.js application handling UI, client-side auth, and user experience
- **Backend**: FastAPI service providing secure REST APIs and data persistence
- Communication occurs exclusively through documented REST API endpoints
- No direct database access from frontend
- No UI rendering from backend

**Rationale**: Service isolation enables independent scaling, technology choices, and deployment cycles. This mirrors modern microservices architecture and prepares students for distributed systems.

### VII. Stateless Authentication with JWT
Authentication MUST follow stateless JWT token patterns:
- Better Auth issues JWT tokens on frontend upon successful login
- JWTs contain user identity claims (user_id, email, expiration)
- Backend verifies JWT signature using shared secret (BETTER_AUTH_SECRET)
- No session storage or database lookups required for auth verification
- Token expiration enforced (default: 7 days)

**Rationale**: Stateless auth enables horizontal scaling, reduces database load, and allows frontend/backend to operate independently without shared session state.

### VIII. User Data Isolation & Authorization
Every API request MUST enforce user-level data isolation:
- JWT user_id MUST match user_id in API endpoint URL
- All database queries MUST filter by authenticated user
- Requests without valid JWT receive 401 Unauthorized
- Mismatched user_id in URL vs JWT receives 403 Forbidden
- No cross-user data leakage permitted

**Rationale**: Multi-tenant data isolation is a fundamental security requirement. This principle ensures users only access their own tasks and prevents unauthorized data access.

### IX. API-First Design with REST Standards
All backend APIs MUST follow RESTful conventions:
- Resource-oriented URLs (`/api/{user_id}/tasks`, `/api/{user_id}/tasks/{id}`)
- Standard HTTP methods (GET, POST, PUT, PATCH, DELETE)
- JSON request/response bodies
- Proper HTTP status codes (200, 201, 400, 401, 403, 404, 500)
- Consistent error response format
- No HTML rendering from backend

**Rationale**: RESTful APIs are industry standard, self-documenting, and enable multiple client types (web, mobile, CLI). Consistent patterns reduce cognitive load and integration friction.

## Technology Stack

### Phase I Technologies (In-Memory CLI)
- **Python 3.13+** – Primary implementation language
- **UV** – Dependency and environment management
- **Claude Code** – AI-powered code generation and assistance
- **Spec-Kit Plus** – Specification-driven development framework
- **In-Memory Storage** – No external databases in Phase I

### Phase II Technologies (Full-Stack Web Application)
- **Frontend**:
  - Next.js 16+ (App Router)
  - TypeScript
  - Tailwind CSS
  - Better Auth (authentication & JWT issuance)
- **Backend**:
  - Python FastAPI
  - SQLModel (ORM)
  - Neon Serverless PostgreSQL
  - JWT verification middleware
- **Shared**:
  - Spec-Kit Plus + Claude Code
  - BETTER_AUTH_SECRET (environment variable)

**Technology Principles**:
- Use standard library functions when possible
- Minimize external dependencies
- Choose readable code over clever code
- No premature optimization
- Type safety preferred (TypeScript frontend, type hints backend)

**Rationale**: This stack balances modern tooling with simplicity, focusing learning on architecture and design patterns rather than infrastructure complexity. The progression from Phase I to Phase II demonstrates evolution from monolith to distributed architecture.

## Security & Authentication Standards

### Environment Variable Management
- Secrets MUST NEVER be hardcoded in source files
- Required environment variables:
  - Frontend: `BETTER_AUTH_SECRET`, `NEXT_PUBLIC_API_BASE_URL`
  - Backend: `BETTER_AUTH_SECRET`, `DATABASE_URL`
- `.env` files MUST be in `.gitignore`
- Example `.env.example` files MUST be provided
- Shared secrets (BETTER_AUTH_SECRET) MUST match between services

### JWT Token Handling
- Tokens stored securely client-side (httpOnly cookies when possible)
- Tokens transmitted in `Authorization: Bearer <token>` header
- Backend MUST verify signature before trusting claims
- Expired tokens MUST be rejected with 401 status
- Token refresh mechanism SHOULD be implemented for production

### Database Security
- All queries MUST use parameterized statements (SQLModel ORM)
- No raw SQL concatenation permitted
- Database credentials MUST be in environment variables
- Connection strings MUST NOT be logged or exposed in errors

**Rationale**: Security is non-negotiable in multi-user applications. These standards prevent common vulnerabilities (SQL injection, credential leakage, unauthorized access) and establish professional security hygiene.

## API Design Standards

### Request/Response Format
- All requests with body MUST use `Content-Type: application/json`
- All responses MUST be JSON (no HTML from backend)
- Error responses MUST include:
  ```json
  {
    "detail": "Human-readable error message",
    "status_code": 400,
    "error_type": "validation_error"
  }
  ```

### Status Code Usage
- **200 OK**: Successful GET, PUT, PATCH
- **201 Created**: Successful POST with resource creation
- **204 No Content**: Successful DELETE
- **400 Bad Request**: Invalid request body or parameters
- **401 Unauthorized**: Missing or invalid JWT token
- **403 Forbidden**: Valid token but insufficient permissions
- **404 Not Found**: Resource does not exist
- **500 Internal Server Error**: Unexpected server error

### Endpoint Patterns
- User-scoped resources: `/api/{user_id}/tasks`
- Specific resource: `/api/{user_id}/tasks/{task_id}`
- Actions on resource: `/api/{user_id}/tasks/{task_id}/complete`
- No verbs in URLs (use HTTP methods instead)

**Rationale**: Consistent API patterns reduce integration errors, improve developer experience, and create self-documenting interfaces.

## Development Workflow

### Feature Implementation Cycle
1. **Specify**: Write complete specification in `specs/<feature>/spec.md`
2. **Review**: Human review of specification for completeness and clarity
3. **Generate**: Use Claude Code to generate implementation from specification
4. **Test**: Manual testing against specification acceptance criteria
5. **Refine**: If behavior doesn't match spec, update spec OR regenerate code
6. **Document**: Update README and inline documentation as needed
7. **Commit**: Atomic commits with clear messages referencing the specification

### Code Review Standards
- All generated code MUST be human-reviewed before acceptance
- Code MUST follow clean architecture principles
- No dead code, commented-out blocks, or TODO comments in final commits
- Variable and function names MUST be descriptive and follow language conventions (PEP 8 for Python, ESLint for TypeScript)
- Type annotations MUST be used (Python type hints, TypeScript types)

### Quality Gates
Before marking a feature complete:
- ✅ Specification exists and is complete
- ✅ Implementation matches specification behavior
- ✅ Code follows clean architecture separation
- ✅ Security checks pass (auth, data isolation, input validation)
- ✅ Documentation is updated
- ✅ No known bugs or incomplete functionality
- ✅ Code is readable and maintainable
- ✅ Prompt History Record (PHR) created

## Project Structure

### Phase I Structure (In-Memory CLI)
```
todo-app/
├── README.md                    # Project overview and setup
├── CLAUDE.md                    # AI development instructions
├── CONSTITUTION.md              # This governance document (symlink or copy)
├── .specify/
│   └── memory/
│       └── constitution.md      # Canonical constitution location
├── src/
│   ├── main.py                  # Application entry point
│   ├── models/                  # Domain entities
│   ├── services/                # Business logic
│   └── cli/                     # User interface
└── specs/                       # Feature specifications
    ├── <feature>/
    │   ├── spec.md
    │   ├── plan.md
    │   └── tasks.md
```

### Phase II Structure (Full-Stack Web)
```
todo-app-phase2/
├── README.md
├── CONSTITUTION.md
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   ├── templates/
│   └── scripts/
├── frontend/
│   ├── FrontendCLAUDE.md        # Frontend-specific instructions
│   ├── package.json
│   ├── next.config.js
│   ├── .env.local               # Frontend environment (gitignored)
│   ├── app/                     # Next.js App Router
│   ├── components/              # React components
│   └── lib/
│       ├── api.ts               # Centralized API client
│       └── auth.ts              # Better Auth config
├── backend/
│   ├── BackendCLAUDE.md         # Backend-specific instructions
│   ├── pyproject.toml
│   ├── .env                     # Backend environment (gitignored)
│   ├── main.py                  # FastAPI entry point
│   ├── models/                  # SQLModel entities
│   ├── services/                # Business logic
│   └── api/
│       ├── routes/              # API route handlers
│       └── middleware/          # JWT verification
├── specs/                       # Shared specifications
└── history/
    ├── prompts/                 # PHRs
    └── adr/                     # ADRs
```

**Rationale**: Consistent structure enables AI tools to navigate the codebase predictably and helps students understand professional project organization. Separation of frontend/backend mirrors modern development practices.

## Multi-Phase Evolution Strategy

### Phase Progression Principles
- Each phase MUST complete all Basic features before advancing
- Architectural changes MUST preserve prior phase functionality
- Migration paths MUST be documented (e.g., in-memory → database)
- New phases extend rather than replace prior work

### Expected Phase Evolution
- **Phase I**: In-Memory CLI (single-user, local persistence)
- **Phase II**: Full-Stack Web (multi-user, REST API, PostgreSQL)
- **Phase III**: Microservices (service decomposition, event-driven)
- **Phase IV**: Cloud-Native (containerization, orchestration, observability)
- **Phase V**: AI-Driven (intelligent task recommendations, NLP)

**Rationale**: Progressive phase evolution teaches students how software systems grow in complexity and scale. Each phase introduces new architectural concepts while maintaining foundational principles.

## Governance

**Constitutional Authority**: This constitution supersedes all other development practices and preferences. When in doubt, constitution principles take precedence.

**Amendment Process**:
1. Proposed changes MUST be documented with rationale
2. Impact on existing code and specifications MUST be assessed
3. Version number MUST be updated according to semantic versioning:
   - MAJOR: Backward-incompatible principle changes
   - MINOR: New principles or significant expansions
   - PATCH: Clarifications, typo fixes, non-semantic changes
4. All dependent templates MUST be reviewed for consistency
5. Sync Impact Report MUST be added to constitution header

**Compliance**:
- Every specification, plan, and task MUST reference constitutional principles where relevant
- Code reviews MUST verify adherence to architectural and coding principles
- Deviations from the constitution MUST be explicitly justified and documented in ADRs
- PHRs MUST be created for all significant user interactions
- ADRs MUST be created for architecturally significant decisions

**Version History**:
- **1.0.0** (2025-12-05): Initial constitution for Phase I
- **2.0.0** (2025-12-31): Major expansion for Phase II with full-stack architecture, security standards, and API design principles

**Related Artifacts**:
- Runtime guidance: See `CLAUDE.md`, `FrontendCLAUDE.md`, `BackendCLAUDE.md`
- Specification templates: See `.specify/templates/spec-template.md`
- Planning templates: See `.specify/templates/plan-template.md`
- Task templates: See `.specify/templates/tasks-template.md`
- PHR template: See `.specify/templates/phr-template.prompt.md`
- ADR template: See `history/adr/template.md`

---

**Version**: 2.0.0 | **Ratified**: 2025-12-05 | **Last Amended**: 2025-12-31
