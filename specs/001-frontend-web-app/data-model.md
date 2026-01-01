# Frontend Data Model: Frontend Web Application

**Feature**: 001-frontend-web-app
**Date**: 2025-12-31
**Purpose**: Define TypeScript interfaces and validation rules for frontend data structures

## Overview

This document defines the frontend data model using TypeScript interfaces. These types represent:
- **Domain Entities**: User, Task, AuthSession
- **Input DTOs**: Data structures for API requests (Create, Update)
- **API Types**: Error handling and response wrappers

All types are defined in `frontend/lib/types.ts` and shared across the application.

---

## User Domain

### User

Represents an authenticated user account.

```typescript
export interface User {
  id: string          // Unique user identifier (UUID from backend)
  email: string       // User email address (unique)
}
```

**Attributes**:
- `id`: Unique identifier assigned by backend authentication system
- `email`: User's email address, used for login

**Validation Rules**:
- `email` must match regex: `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`
- Both fields are required (non-nullable)

**Relationships**:
- One User has many Tasks (one-to-many)
- User is embedded in AuthSession

---

### AuthSession

Represents an active authenticated session with JWT token.

```typescript
export interface AuthSession {
  user: User          // Authenticated user details
  token: string       // JWT token for API authentication
  expiresAt: Date     // Token expiration timestamp
}
```

**Attributes**:
- `user`: Embedded User object with id and email
- `token`: JWT token string in format `eyJ...` (issued by Better Auth)
- `expiresAt`: Date when token expires (default: 7 days from issuance)

**Lifecycle**:
- Created on successful signup or login
- Destroyed on logout or token expiration
- Persisted in httpOnly cookies (secure) or localStorage (development)

**State Transitions**:
```
[No Session] --signup/login--> [Active Session] --logout/expiry--> [No Session]
```

---

### SignupInput

Input data for user registration.

```typescript
export interface SignupInput {
  email: string       // User email address
  password: string    // User password (plain text, hashed by backend)
}
```

**Validation Rules**:
- `email`: Required, must match email regex `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`
- `password`: Required, minimum 8 characters

**Usage**: Submitted to Better Auth signup endpoint

---

### LoginInput

Input data for user login.

```typescript
export interface LoginInput {
  email: string       // User email address
  password: string    // User password
}
```

**Validation Rules**:
- `email`: Required, must match email regex
- `password`: Required (no minimum length check on login, only signup)

**Usage**: Submitted to Better Auth login endpoint

---

## Task Domain

### Task

Represents a to-do item belonging to a specific user.

```typescript
export interface Task {
  id: string          // Unique task identifier (UUID)
  user_id: string     // Owner user ID (foreign key to User.id)
  title: string       // Task title (required)
  description: string // Task description (can be empty)
  completed: boolean  // Completion status
  created_at: string  // ISO 8601 timestamp (e.g., "2025-12-31T19:53:00Z")
  updated_at: string  // ISO 8601 timestamp
}
```

**Attributes**:
- `id`: Unique identifier assigned by backend
- `user_id`: References User.id (enforces ownership)
- `title`: Brief task description (required, non-empty)
- `description`: Detailed task information (optional, can be empty string)
- `completed`: Boolean flag indicating task completion status
- `created_at`: ISO 8601 timestamp when task was created
- `updated_at`: ISO 8601 timestamp when task was last modified

**Validation Rules**:
- `title`: Required, non-empty string after trimming whitespace
- `description`: Optional, can be empty string
- `completed`: Boolean (true or false)
- Timestamps are ISO 8601 strings (parsed to Date objects for display)

**Relationships**:
- Many Tasks belong to one User (many-to-one)
- Task ownership is immutable (user_id cannot change)

**State Transitions**:
```
[New Task] --create--> [Incomplete: completed=false]
[Incomplete] --toggle--> [Complete: completed=true]
[Complete] --toggle--> [Incomplete]
[Any State] --update--> [Updated: new title/description]
[Any State] --delete--> [Deleted]
```

---

### CreateTaskInput

Input data for creating a new task.

```typescript
export interface CreateTaskInput {
  title: string       // Task title (required)
  description?: string // Task description (optional)
}
```

**Validation Rules**:
- `title`: Required, non-empty string (trimmed)
- `description`: Optional, can be omitted or empty string

**Usage**: Submitted to `POST /api/{user_id}/tasks`

**Derived Fields** (added by backend):
- `id`: Generated UUID
- `user_id`: Extracted from JWT token
- `completed`: Defaults to false
- `created_at`: Current timestamp
- `updated_at`: Current timestamp (same as created_at initially)

---

### UpdateTaskInput

Input data for updating an existing task.

```typescript
export interface UpdateTaskInput {
  title?: string      // New task title (optional)
  description?: string // New task description (optional)
}
```

**Validation Rules**:
- At least one field must be provided (frontend enforces this)
- `title`: If provided, must be non-empty string
- `description`: If provided, can be empty string (allows clearing description)

**Usage**: Submitted to `PUT /api/{user_id}/tasks/{task_id}`

**Partial Update Semantics**:
- Only provided fields are updated
- Omitted fields retain current values
- `updated_at` timestamp is always refreshed by backend

---

## API Response Types

### ApiError

Standardized error response format from backend API.

```typescript
export interface ApiError {
  detail: string      // Human-readable error message
  status_code: number // HTTP status code (400, 401, 403, 404, 500)
  error_type: string  // Machine-readable error category
}
```

**Attributes**:
- `detail`: User-friendly error message for display
- `status_code`: HTTP status code matching response status
- `error_type`: Error category (e.g., "validation_error", "auth_error", "not_found")

**Error Types**:
- `validation_error` (400): Invalid request data
- `auth_error` (401): Missing or invalid JWT token
- `permission_error` (403): Valid token but insufficient permissions
- `not_found` (404): Requested resource doesn't exist
- `server_error` (500): Unexpected backend error
- `network_error` (0): Network connectivity failure (frontend-generated)

**Usage**: Displayed to user via ErrorMessage component

---

### ApiResponse<T>

Generic wrapper for API responses with data or error.

```typescript
export interface ApiResponse<T> {
  data?: T            // Successful response data
  error?: ApiError    // Error details if request failed
}
```

**Type Parameter**:
- `T`: Expected data type on success (e.g., `Task`, `Task[]`, `void`)

**Semantics**:
- Exactly one field is populated: either `data` or `error`
- Success: `data` is populated, `error` is undefined
- Failure: `error` is populated, `data` is undefined

**Usage Pattern**:
```typescript
const { data, error } = await api.getTasks(userId)

if (error) {
  // Handle error case
  showErrorMessage(error.detail)
} else {
  // Handle success case
  displayTasks(data!)
}
```

---

## Validation Utilities

### Email Validation

```typescript
export const validators = {
  email: (value: string): string | null => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return emailRegex.test(value) ? null : 'Invalid email format'
  },
  // ... other validators
}
```

**Regex Explanation**:
- `^[^\s@]+` - One or more characters that aren't whitespace or @
- `@` - Literal @ symbol
- `[^\s@]+` - One or more characters that aren't whitespace or @
- `\.` - Literal dot
- `[^\s@]+$` - One or more characters that aren't whitespace or @, end of string

**Validation**: Returns `null` if valid, error message string if invalid

---

### Password Validation

```typescript
export const validators = {
  password: (value: string): string | null => {
    return value.length >= 8 ? null : 'Password must be at least 8 characters'
  },
}
```

**Rule**: Minimum 8 characters (per FR-003)

**Future Enhancements** (out of scope for MVP):
- Uppercase/lowercase requirement
- Number requirement
- Special character requirement
- Password strength meter

---

### Required Field Validation

```typescript
export const validators = {
  required: (value: string): string | null => {
    return value.trim().length > 0 ? null : 'This field is required'
  },
}
```

**Rule**: Field must have non-whitespace content after trimming

**Usage**: Applied to all required inputs (email, password, task title)

---

## Complete Type Definitions File

**Location**: `frontend/lib/types.ts`

```typescript
// ============================================================================
// User Domain
// ============================================================================

export interface User {
  id: string
  email: string
}

export interface AuthSession {
  user: User
  token: string
  expiresAt: Date
}

export interface SignupInput {
  email: string
  password: string
}

export interface LoginInput {
  email: string
  password: string
}

// ============================================================================
// Task Domain
// ============================================================================

export interface Task {
  id: string
  user_id: string
  title: string
  description: string
  completed: boolean
  created_at: string  // ISO 8601
  updated_at: string  // ISO 8601
}

export interface CreateTaskInput {
  title: string
  description?: string
}

export interface UpdateTaskInput {
  title?: string
  description?: string
}

// ============================================================================
// API Response Types
// ============================================================================

export interface ApiError {
  detail: string
  status_code: number
  error_type: string
}

export interface ApiResponse<T> {
  data?: T
  error?: ApiError
}

// ============================================================================
// Validation Functions
// ============================================================================

export const validators = {
  email: (value: string): string | null => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return emailRegex.test(value) ? null : 'Invalid email format'
  },

  password: (value: string): string | null => {
    return value.length >= 8 ? null : 'Password must be at least 8 characters'
  },

  required: (value: string): string | null => {
    return value.trim().length > 0 ? null : 'This field is required'
  },
}

export function validateForm<T extends Record<string, string>>(
  data: T,
  rules: Partial<Record<keyof T, ((value: string) => string | null)[]>>
): Record<keyof T, string | null> {
  const errors = {} as Record<keyof T, string | null>

  for (const field in rules) {
    const fieldRules = rules[field] || []
    for (const rule of fieldRules) {
      const error = rule(data[field])
      if (error) {
        errors[field] = error
        break // Stop at first error for this field
      }
    }
  }

  return errors
}
```

---

## Usage Examples

### Form Validation Example

```typescript
import { SignupInput, validators, validateForm } from '@/lib/types'

const signupData: SignupInput = {
  email: formValues.email,
  password: formValues.password,
}

const errors = validateForm(signupData, {
  email: [validators.required, validators.email],
  password: [validators.required, validators.password],
})

if (Object.values(errors).some(err => err !== null)) {
  // Display validation errors
  setFormErrors(errors)
} else {
  // Submit to Better Auth
  await signUp(signupData)
}
```

### API Response Handling Example

```typescript
import { Task, ApiResponse } from '@/lib/types'
import { api } from '@/lib/api'

const response: ApiResponse<Task[]> = await api.getTasks(userId)

if (response.error) {
  // Handle error
  toast.error(response.error.detail)
  if (response.error.status_code === 401) {
    router.push('/auth/login')
  }
} else {
  // Handle success
  setTasks(response.data!)
}
```

### Task State Management Example

```typescript
import { Task, CreateTaskInput } from '@/lib/types'

const [tasks, setTasks] = useState<Task[]>([])

const handleCreateTask = async (input: CreateTaskInput) => {
  const { data, error } = await api.createTask(userId, input)

  if (!error && data) {
    setTasks([...tasks, data])
    toast.success('Task created successfully')
  }
}

const handleToggleComplete = async (taskId: string) => {
  const { data, error } = await api.toggleTaskComplete(userId, taskId)

  if (!error && data) {
    setTasks(tasks.map(task =>
      task.id === taskId ? data : task
    ))
  }
}
```

---

## Summary

The frontend data model defines:
- **5 domain interfaces**: User, AuthSession, SignupInput, LoginInput, Task
- **2 input DTOs**: CreateTaskInput, UpdateTaskInput
- **2 API types**: ApiError, ApiResponse<T>
- **3 validation functions**: email, password, required
- **1 validation utility**: validateForm for multi-field validation

All types are TypeScript-native with no runtime dependencies. Validation is performed client-side before API submission, with backend providing authoritative validation.

**Next Steps**:
1. Implement these types in `frontend/lib/types.ts`
2. Use types throughout components and API client
3. Consider code generation from OpenAPI spec in Phase 2 for type safety guarantee
