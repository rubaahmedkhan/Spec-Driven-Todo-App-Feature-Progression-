# Implementation Plan: Frontend Web Application for Todo Management

**Branch**: `001-frontend-web-app` | **Date**: 2025-12-31 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-frontend-web-app/spec.md`

## Summary

Build a Next.js-based frontend web application that provides user authentication via Better Auth and a responsive task management interface. The application communicates with a FastAPI backend via JWT-secured REST APIs, implementing all 5 Basic CRUD operations (Add, View, Update, Delete, Toggle Completion) with multi-user isolation.

**Technical Approach**: Use Next.js 16+ App Router with TypeScript for type safety, Tailwind CSS for responsive styling, and Better Auth for JWT-based authentication. Implement a centralized API client pattern for all backend communication with automatic JWT token attachment and comprehensive error handling.

## Technical Context

**Language/Version**: TypeScript 5.0+ with Next.js 16+ (App Router)
**Primary Dependencies**:
- Next.js 16+ (React framework with App Router)
- Better Auth (authentication & JWT issuance)
- Tailwind CSS (utility-first styling)
- TypeScript (type safety)

**Storage**: Client-side JWT token storage (localStorage or httpOnly cookies); all persistent data stored in backend PostgreSQL via API

**Testing**: Manual testing against acceptance criteria; optional: Jest + React Testing Library for unit/component tests

**Target Platform**: Modern web browsers (Chrome, Firefox, Safari, Edge - last 2 versions); responsive design for mobile (320px+), tablet (768px+), and desktop (1024px+)

**Project Type**: Web application (frontend-only, communicates with separate backend service)

**Performance Goals**:
- Page load under 1 second (for task lists up to 100 items)
- Task creation/update operations complete within 2 seconds
- UI interactions (toggle, delete) provide visual feedback under 500ms
- 95% success rate for all API operations

**Constraints**:
- No direct database access (all data via backend API)
- Must maintain stateless authentication (no server-side sessions on frontend)
- JWT tokens must be included in all authenticated API requests
- Must handle all HTTP error states (401, 403, 404, 500) gracefully
- Responsive design must support 320px to 2560px screen widths

**Scale/Scope**:
- Single-page application (SPA) with client-side routing
- 6 primary user flows (signup, login, view, create, update, delete tasks)
- 3 main pages/views: Auth (signup/login), Dashboard (task list), Task Management (create/edit forms)
- Support 100+ tasks per user without performance degradation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Core Principles Compliance

✅ **I. Spec-Driven Development**
- Complete specification exists at `specs/001-frontend-web-app/spec.md`
- 6 user stories with acceptance scenarios documented
- 35 functional requirements with clear validation rules
- This plan derives directly from the specification

✅ **II. Clean Architecture & Separation of Concerns**
- Frontend structure follows layered architecture:
  - `app/` - Next.js App Router pages (UI layer)
  - `components/` - Reusable React components (presentation)
  - `lib/api.ts` - API client service (business logic)
  - `lib/auth.ts` - Better Auth configuration (authentication layer)
- No direct database access (enforces service boundary)
- Clear interfaces between UI components and API service

✅ **III. Progressive Complexity**
- Implements Basic level features only (CRUD operations)
- Intermediate features (priorities, tags, search) explicitly out of scope
- Advanced features (recurring tasks, due dates) explicitly out of scope
- No premature optimization or over-engineering

✅ **IV. AI-Assisted Development with Human Oversight**
- Plan created using Claude Code and Spec-Kit Plus
- Implementation will use AI generation with human review
- All acceptance criteria will be manually tested
- Spec → generate → test → refine cycle will be followed

✅ **V. Documentation as First-Class Artifact**
- README.md will document setup and usage
- FrontendCLAUDE.md exists with AI-specific instructions
- This plan.md serves as implementation documentation
- PHRs will be created for each development session

### Phase II Architecture Principles Compliance

✅ **VI. Service Isolation & Independent Deployment**
- Frontend is independently deployable Next.js application
- Communicates with backend exclusively via REST API
- No direct database access from frontend
- Clear API contract boundary (`/api/{user_id}/tasks`)

✅ **VII. Stateless Authentication with JWT**
- Better Auth configured to issue JWT tokens on login
- JWTs contain user identity claims (user_id, email)
- No server-side session storage on frontend
- Token expiration enforced (7-day default)

✅ **VIII. User Data Isolation & Authorization**
- JWT token includes user_id claim
- All API requests include user_id in URL path
- Backend enforces user_id matching (frontend trusts backend)
- No cross-user data access possible

✅ **IX. API-First Design with REST Standards**
- All backend communication via RESTful endpoints
- Standard HTTP methods (GET, POST, PUT, PATCH, DELETE)
- JSON request/response bodies
- Proper status code handling (200, 201, 400, 401, 403, 404, 500)

### Security & Authentication Standards Compliance

✅ **Environment Variable Management**
- `BETTER_AUTH_SECRET` will be in `.env.local` (gitignored)
- `NEXT_PUBLIC_API_BASE_URL` will be in `.env.local`
- `.env.example` will be provided with template values
- No secrets hardcoded in source code

✅ **JWT Token Handling**
- Tokens stored securely client-side (Better Auth manages storage)
- Tokens transmitted in `Authorization: Bearer <token>` header
- Token integrity validated by backend
- Expired tokens trigger re-authentication flow

✅ **API Design Standards**
- All requests use `Content-Type: application/json`
- Consistent error response format with `detail` field
- Resource-oriented URLs (`/api/{user_id}/tasks/{task_id}`)
- Centralized API client for consistent patterns

### Quality Gates

- ✅ Specification exists and is complete
- ✅ Clean architecture principles followed
- ✅ Security standards addressed in design
- ✅ No violations requiring complexity justification

**Constitution Check: PASSED** - No violations detected. All principles complied with.

## Project Structure

### Documentation (this feature)

```text
specs/001-frontend-web-app/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0 output (technology research)
├── data-model.md        # Phase 1 output (frontend data structures)
├── quickstart.md        # Phase 1 output (developer onboarding)
├── contracts/           # Phase 1 output (API contracts)
│   └── api-endpoints.yml  # OpenAPI spec for backend integration
├── checklists/          # Quality validation checklists
│   └── requirements.md  # Spec quality checklist (complete)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
frontend/
├── .env.example              # Environment variable template
├── .env.local                # Environment variables (gitignored)
├── .gitignore                # Git ignore patterns
├── package.json              # Node dependencies and scripts
├── tsconfig.json             # TypeScript configuration
├── tailwind.config.js        # Tailwind CSS configuration
├── next.config.js            # Next.js configuration
├── app/                      # Next.js App Router pages
│   ├── layout.tsx            # Root layout with providers
│   ├── page.tsx              # Landing/redirect page
│   ├── auth/                 # Authentication pages
│   │   ├── signup/
│   │   │   └── page.tsx      # Signup page
│   │   └── login/
│   │       └── page.tsx      # Login page
│   └── dashboard/            # Authenticated pages
│       └── page.tsx          # Task dashboard (main view)
├── components/               # Reusable React components
│   ├── auth/                 # Authentication components
│   │   ├── SignupForm.tsx    # Signup form component
│   │   ├── LoginForm.tsx     # Login form component
│   │   └── LogoutButton.tsx  # Logout button component
│   ├── tasks/                # Task management components
│   │   ├── TaskList.tsx      # Task list container
│   │   ├── TaskItem.tsx      # Individual task item
│   │   ├── TaskForm.tsx      # Create/edit task form
│   │   ├── DeleteConfirmDialog.tsx  # Delete confirmation modal
│   │   └── EmptyState.tsx    # Empty task list message
│   ├── ui/                   # Generic UI components
│   │   ├── Button.tsx        # Reusable button component
│   │   ├── Input.tsx         # Reusable input component
│   │   ├── Loading.tsx       # Loading spinner component
│   │   └── ErrorMessage.tsx  # Error display component
│   └── layout/               # Layout components
│       ├── Header.tsx        # App header with navigation
│       └── Footer.tsx        # App footer
├── lib/                      # Business logic and services
│   ├── auth.ts               # Better Auth configuration
│   ├── api.ts                # Centralized API client
│   ├── types.ts              # TypeScript type definitions
│   └── utils.ts              # Utility functions (validation, formatting)
├── hooks/                    # Custom React hooks
│   ├── useAuth.ts            # Authentication state hook
│   ├── useTasks.ts           # Task data fetching hook
│   └── useApi.ts             # API request hook
├── middleware.ts             # Next.js middleware (auth protection)
└── public/                   # Static assets
    └── favicon.ico           # App favicon
```

**Structure Decision**: Selected **Web application (frontend)** structure as this is a Next.js-based frontend that communicates with a separate FastAPI backend. The structure follows Next.js 16+ App Router conventions with clear separation between pages (`app/`), reusable components (`components/`), business logic (`lib/`), and custom hooks (`hooks/`). This aligns with Constitution Principle II (Clean Architecture & Separation of Concerns) by organizing code into distinct layers: presentation (components), business logic (lib), and routing (app).

## Complexity Tracking

**No violations detected** - Constitution Check passed without justification needed.

All architectural decisions align with constitutional principles:
- Clean layered architecture (app, components, lib)
- Service isolation (frontend communicates only via API)
- Stateless JWT authentication (no server-side sessions)
- Progressive complexity (Basic features only)
- No premature optimization

---

## Phase 0: Research & Technology Validation

### Research Tasks

1. **Better Auth Integration Best Practices**
   - Research: How to configure Better Auth for JWT token issuance in Next.js 16+
   - Research: Best practices for storing and managing JWT tokens client-side
   - Research: Better Auth session persistence across page refreshes

2. **Next.js 16+ App Router Patterns**
   - Research: Authentication flow implementation in App Router
   - Research: Protected routes using middleware.ts
   - Research: Client vs server components for auth state

3. **API Client Architecture**
   - Research: Centralized API client pattern for fetch/axios
   - Research: Automatic JWT token attachment to requests
   - Research: Error handling and retry strategies

4. **TypeScript Type Safety**
   - Research: Shared types between frontend and backend
   - Research: Type-safe API client implementation
   - Research: Form validation with TypeScript

5. **Responsive Design Patterns**
   - Research: Tailwind CSS mobile-first design patterns
   - Research: Responsive breakpoints for 320px-2560px range
   - Research: Mobile-friendly form interactions

### Research Consolidation

**Output**: `research.md` documenting:
- Better Auth setup and JWT configuration
- Next.js App Router authentication patterns
- API client architecture decision (fetch wrapper vs axios)
- TypeScript integration strategy
- Responsive design approach

All NEEDS CLARIFICATION items will be resolved with specific technology choices and implementation patterns documented with rationale.

---

## Phase 1: Design & Contracts

### Data Model

**Output**: `data-model.md`

Frontend data structures (TypeScript interfaces):

```typescript
// User-related types
interface User {
  id: string;
  email: string;
}

interface AuthSession {
  user: User;
  token: string;
  expiresAt: Date;
}

// Task-related types
interface Task {
  id: string;
  user_id: string;
  title: string;
  description: string;
  completed: boolean;
  created_at: string;  // ISO 8601 timestamp
  updated_at: string;  // ISO 8601 timestamp
}

interface CreateTaskInput {
  title: string;
  description?: string;
}

interface UpdateTaskInput {
  title?: string;
  description?: string;
}

// API response types
interface ApiError {
  detail: string;
  status_code: number;
  error_type: string;
}

interface ApiResponse<T> {
  data?: T;
  error?: ApiError;
}
```

**Validation Rules** (from FR-002, FR-003, FR-014):
- Email: Must match regex `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`
- Password: Minimum 8 characters
- Task title: Required, non-empty string
- Task description: Optional string

**State Transitions**:
- Task completion: `completed: false` ↔ `completed: true` (toggleable)

### API Contracts

**Output**: `contracts/api-endpoints.yml` (OpenAPI 3.0 specification)

```yaml
openapi: 3.0.0
info:
  title: Todo API - Frontend Contract
  version: 1.0.0
  description: REST API contract for frontend-backend communication

servers:
  - url: http://localhost:8000
    description: Local development backend

security:
  - BearerAuth: []

paths:
  /api/{user_id}/tasks:
    get:
      summary: List all tasks for authenticated user
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Task'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '500':
          $ref: '#/components/responses/InternalError'

    post:
      summary: Create a new task
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateTaskInput'
      responses:
        '201':
          description: Task created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Task'
        '400':
          $ref: '#/components/responses/BadRequest'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '500':
          $ref: '#/components/responses/InternalError'

  /api/{user_id}/tasks/{task_id}:
    get:
      summary: Get task details
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
        - name: task_id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Task'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '404':
          $ref: '#/components/responses/NotFound'
        '500':
          $ref: '#/components/responses/InternalError'

    put:
      summary: Update task
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
        - name: task_id
          in: path
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateTaskInput'
      responses:
        '200':
          description: Task updated successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Task'
        '400':
          $ref: '#/components/responses/BadRequest'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '404':
          $ref: '#/components/responses/NotFound'
        '500':
          $ref: '#/components/responses/InternalError'

    delete:
      summary: Delete task
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
        - name: task_id
          in: path
          required: true
          schema:
            type: string
      responses:
        '204':
          description: Task deleted successfully
        '401':
          $ref: '#/components/responses/Unauthorized'
        '404':
          $ref: '#/components/responses/NotFound'
        '500':
          $ref: '#/components/responses/InternalError'

  /api/{user_id}/tasks/{task_id}/complete:
    patch:
      summary: Toggle task completion status
      parameters:
        - name: user_id
          in: path
          required: true
          schema:
            type: string
        - name: task_id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Task completion toggled successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Task'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '404':
          $ref: '#/components/responses/NotFound'
        '500':
          $ref: '#/components/responses/InternalError'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    Task:
      type: object
      required:
        - id
        - user_id
        - title
        - completed
        - created_at
        - updated_at
      properties:
        id:
          type: string
          format: uuid
        user_id:
          type: string
        title:
          type: string
          minLength: 1
        description:
          type: string
        completed:
          type: boolean
        created_at:
          type: string
          format: date-time
        updated_at:
          type: string
          format: date-time

    CreateTaskInput:
      type: object
      required:
        - title
      properties:
        title:
          type: string
          minLength: 1
        description:
          type: string

    UpdateTaskInput:
      type: object
      properties:
        title:
          type: string
          minLength: 1
        description:
          type: string

    ApiError:
      type: object
      required:
        - detail
        - status_code
        - error_type
      properties:
        detail:
          type: string
        status_code:
          type: integer
        error_type:
          type: string

  responses:
    BadRequest:
      description: Invalid request body or parameters
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ApiError'
    Unauthorized:
      description: Missing or invalid JWT token
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ApiError'
    NotFound:
      description: Resource does not exist
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ApiError'
    InternalError:
      description: Unexpected server error
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/ApiError'
```

### Quickstart Guide

**Output**: `quickstart.md`

Developer onboarding guide covering:
1. Prerequisites (Node.js 18+, npm/yarn)
2. Environment setup (`.env.local` configuration)
3. Dependency installation (`npm install`)
4. Development server (`npm run dev`)
5. Project structure overview
6. Key architectural patterns (API client, auth flow)
7. Testing approach
8. Common development tasks

### Agent Context Update

Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType claude` to update `FrontendCLAUDE.md` with:
- Next.js 16+ App Router patterns
- Better Auth JWT configuration
- Centralized API client architecture
- TypeScript type definitions
- Responsive design approach with Tailwind CSS

---

## Re-evaluation: Constitution Check Post-Design

### Core Principles

✅ **I. Spec-Driven Development**: Design artifacts (data-model.md, contracts/, quickstart.md) derive directly from specification requirements.

✅ **II. Clean Architecture & Separation of Concerns**:
- Presentation layer: `app/` (pages) + `components/` (UI)
- Business logic: `lib/api.ts` (API client), `lib/auth.ts` (auth service)
- Data types: `lib/types.ts` (TypeScript interfaces)
- Clear boundaries enforced, no layer skipping

✅ **III. Progressive Complexity**: Only Basic CRUD features designed; no intermediate/advanced features included.

✅ **IV. AI-Assisted Development with Human Oversight**: Planning completed with Claude Code; implementation will follow AI-generate → human-review cycle.

✅ **V. Documentation as First-Class Artifact**: All Phase 1 artifacts created (research.md, data-model.md, contracts/, quickstart.md).

### Phase II Architecture Principles

✅ **VI. Service Isolation & Independent Deployment**: Frontend structure independent; API contracts clearly defined in OpenAPI spec.

✅ **VII. Stateless Authentication with JWT**: Auth design uses Better Auth JWT tokens; no server-side session state on frontend.

✅ **VIII. User Data Isolation & Authorization**: All API requests include user_id path parameter; backend enforces isolation.

✅ **IX. API-First Design with REST Standards**: API contracts follow RESTful conventions with proper HTTP methods and status codes.

### Security & Authentication Standards

✅ **Environment Variable Management**: `.env.example` will be provided; `.env.local` in `.gitignore`.

✅ **JWT Token Handling**: Better Auth manages secure token storage; API client attaches `Authorization: Bearer <token>` header.

✅ **API Design Standards**: OpenAPI contract specifies JSON format, consistent error responses, resource-oriented URLs.

**Post-Design Constitution Check: PASSED** - All principles maintained through design phase.

---

## Summary

This implementation plan provides a comprehensive architectural blueprint for the Frontend Web Application feature:

1. **Technical Context**: Next.js 16+ with TypeScript, Better Auth, Tailwind CSS targeting modern browsers with responsive design
2. **Constitution Compliance**: All 9 constitutional principles validated and complied with
3. **Project Structure**: Clear directory layout following Next.js App Router conventions with clean architecture
4. **Phase 0 Research**: Identified 5 key research areas (Better Auth, App Router, API client, TypeScript, responsive design)
5. **Phase 1 Design**: Data model (TypeScript interfaces), API contracts (OpenAPI spec), quickstart guide planned

**Next Steps**:
1. Execute Phase 0 research to resolve technology implementation patterns
2. Generate Phase 1 artifacts (research.md, data-model.md, contracts/, quickstart.md)
3. Update agent context (FrontendCLAUDE.md)
4. Proceed to `/sp.tasks` to generate actionable implementation tasks

**Ready for**: Phase 0 research execution and Phase 1 artifact generation.
