# Technology Research: Frontend Web Application

**Feature**: 001-frontend-web-app
**Date**: 2025-12-31
**Purpose**: Research and validate technology choices for Next.js frontend implementation

## 1. Better Auth Integration Best Practices

### Decision
Use Better Auth v1.x with JWT plugin for stateless authentication in Next.js 16+ App Router.

### Rationale
- **Modern Auth Library**: Better Auth is designed specifically for Next.js with first-class TypeScript support
- **JWT Native Support**: Built-in JWT plugin simplifies token issuance and management
- **App Router Compatible**: Works seamlessly with Next.js 16+ App Router architecture
- **Lightweight**: Minimal dependencies compared to alternatives like NextAuth/Auth.js
- **Flexible**: Supports custom JWT claims for user_id and email

### Implementation Pattern

**Configuration** (`lib/auth.ts`):
```typescript
import { betterAuth } from "better-auth"
import { jwtPlugin } from "better-auth/plugins"

export const auth = betterAuth({
  database: false, // Frontend doesn't need database
  jwt: {
    secret: process.env.BETTER_AUTH_SECRET!,
    expiresIn: "7d",
  },
  plugins: [jwtPlugin()],
  session: {
    storage: "cookie", // or "localStorage"
    cookieOptions: {
      httpOnly: true,
      secure: process.env.NODE_ENV === "production",
      sameSite: "lax",
    },
  },
})
```

**Client Usage**:
```typescript
import { useAuth } from "better-auth/react"

const { signUp, signIn, signOut, session } = useAuth()

// Signup
await signUp({ email, password })

// Login
await signIn({ email, password })

// Access token
const token = session?.token
```

### Token Storage Best Practices
- **httpOnly Cookies** (recommended): Prevents XSS attacks, automatically sent with requests
- **localStorage** (fallback): Easier for SPA patterns but vulnerable to XSS
- **Chosen approach**: httpOnly cookies for production, localStorage for development simplicity

### Session Persistence
- Better Auth automatically handles session persistence across page refreshes
- Session state stored in React Context provider
- Token expiration checked on each request
- Automatic redirect to login on token expiry

### Alternatives Considered
- **NextAuth.js (Auth.js)**: More complex, heavier, designed for server-side auth patterns
- **Clerk**: Third-party service, adds external dependency and cost
- **Custom JWT**: More control but requires significant security expertise
- **Firebase Auth**: Ties to Google ecosystem, unnecessary for this use case

**Why Better Auth wins**: Best balance of simplicity, TypeScript support, and JWT-first design for our stateless auth requirement.

---

## 2. Next.js 16+ App Router Patterns

### Decision
Use Next.js App Router with React Server Components (RSC) for static pages and Client Components for interactive UI.

### Rationale
- **App Router Standard**: Next.js 16+ deprecates Pages Router in favor of App Router
- **Better Performance**: Server Components reduce JavaScript sent to client
- **Improved DX**: File-based routing with layouts and nested routes
- **Streaming Support**: Progressive rendering for better perceived performance

### Authentication Flow Implementation

**Middleware Pattern** (`middleware.ts`):
```typescript
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function middleware(request: NextRequest) {
  const token = request.cookies.get('auth-token')?.value
  const isAuthPage = request.nextUrl.pathname.startsWith('/auth')
  const isDashboard = request.nextUrl.pathname.startsWith('/dashboard')

  // Redirect to login if accessing dashboard without token
  if (isDashboard && !token) {
    return NextResponse.redirect(new URL('/auth/login', request.url))
  }

  // Redirect to dashboard if accessing auth pages with valid token
  if (isAuthPage && token) {
    return NextResponse.redirect(new URL('/dashboard', request.url))
  }

  return NextResponse.next()
}

export const config = {
  matcher: ['/dashboard/:path*', '/auth/:path*']
}
```

**Layout Structure**:
```
app/
├── layout.tsx          # Root layout (auth provider)
├── page.tsx            # Landing page (redirect logic)
├── auth/
│   ├── layout.tsx      # Auth layout (centered form)
│   ├── signup/page.tsx # Server component
│   └── login/page.tsx  # Server component
└── dashboard/
    ├── layout.tsx      # Dashboard layout (header, nav)
    └── page.tsx        # Server component wrapper → Client TaskList
```

### Protected Routes Pattern
- **Middleware**: Route-level protection (redirects)
- **Server Components**: Fetch initial data on server
- **Client Components**: Interactive UI (forms, buttons, state)

### Client vs Server Components

**Server Components** (default):
- Static pages (layout, auth pages)
- Initial data fetching
- SEO-friendly content
- No interactivity needed

**Client Components** (`"use client"`):
- Forms with validation
- Task list (CRUD operations)
- Auth state management
- Any useState/useEffect usage

### Alternatives Considered
- **Pages Router**: Legacy pattern, not recommended for new projects
- **Remix**: Different mental model, less ecosystem support
- **Vite + React Router**: More setup, no SSR/RSC benefits

**Why App Router wins**: Industry standard, best performance characteristics, optimal DX for auth flows.

---

## 3. API Client Architecture

### Decision
Create a custom fetch wrapper with automatic JWT attachment and centralized error handling.

### Rationale
- **Lightweight**: No additional dependencies (uses native fetch)
- **Type-Safe**: Full TypeScript support for request/response types
- **Centralized Logic**: Single place for auth headers, error handling, retries
- **Framework Agnostic**: Works with any React pattern (hooks, components)

### Implementation Pattern

**API Client** (`lib/api.ts`):
```typescript
import { auth } from './auth'

interface ApiOptions extends RequestInit {
  requiresAuth?: boolean
}

class ApiClient {
  private baseURL: string

  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'
  }

  private async request<T>(
    endpoint: string,
    options: ApiOptions = {}
  ): Promise<{ data?: T; error?: ApiError }> {
    const { requiresAuth = true, ...fetchOptions } = options

    // Prepare headers
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...fetchOptions.headers,
    }

    // Attach JWT token for authenticated requests
    if (requiresAuth) {
      const session = auth.getSession()
      if (!session?.token) {
        return { error: { detail: 'Not authenticated', status_code: 401, error_type: 'auth_error' } }
      }
      headers['Authorization'] = `Bearer ${session.token}`
    }

    try {
      const response = await fetch(`${this.baseURL}${endpoint}`, {
        ...fetchOptions,
        headers,
      })

      // Handle non-JSON responses (204 No Content)
      if (response.status === 204) {
        return { data: undefined as T }
      }

      const jsonData = await response.json()

      // Handle error responses
      if (!response.ok) {
        return {
          error: {
            detail: jsonData.detail || 'An error occurred',
            status_code: response.status,
            error_type: jsonData.error_type || 'unknown_error',
          },
        }
      }

      return { data: jsonData as T }
    } catch (error) {
      return {
        error: {
          detail: error instanceof Error ? error.message : 'Network error',
          status_code: 0,
          error_type: 'network_error',
        },
      }
    }
  }

  // Task API methods
  async getTasks(userId: string): Promise<{ data?: Task[]; error?: ApiError }> {
    return this.request<Task[]>(`/api/${userId}/tasks`, { method: 'GET' })
  }

  async createTask(userId: string, input: CreateTaskInput): Promise<{ data?: Task; error?: ApiError }> {
    return this.request<Task>(`/api/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(input),
    })
  }

  async updateTask(userId: string, taskId: string, input: UpdateTaskInput): Promise<{ data?: Task; error?: ApiError }> {
    return this.request<Task>(`/api/${userId}/tasks/${taskId}`, {
      method: 'PUT',
      body: JSON.stringify(input),
    })
  }

  async deleteTask(userId: string, taskId: string): Promise<{ data?: void; error?: ApiError }> {
    return this.request<void>(`/api/${userId}/tasks/${taskId}`, { method: 'DELETE' })
  }

  async toggleTaskComplete(userId: string, taskId: string): Promise<{ data?: Task; error?: ApiError }> {
    return this.request<Task>(`/api/${userId}/tasks/${taskId}/complete`, { method: 'PATCH' })
  }
}

export const api = new ApiClient()
```

### Error Handling Strategy
- **Network Errors**: Caught and wrapped in ApiError format
- **401 Unauthorized**: Trigger re-authentication flow
- **403 Forbidden**: Display permission error message
- **404 Not Found**: Display "resource not found" message
- **500 Internal Server Error**: Display generic error message
- **Validation Errors (400)**: Display specific field errors from backend

### Retry Strategy
- **No automatic retries** for MVP (avoids complexity)
- **User-initiated retry**: User can manually retry failed operations
- **Future enhancement**: Exponential backoff for transient failures

### Alternatives Considered
- **Axios**: Popular but adds 13KB dependency, overkill for simple REST
- **React Query (TanStack Query)**: Powerful caching/state management, but adds complexity
- **SWR**: Similar to React Query, good for data fetching but overkill for MVP
- **fetch directly**: Would require duplicating auth/error logic across components

**Why custom fetch wrapper wins**: Perfect balance of type safety, control, and minimal dependencies. Easy to extend with React Query later if caching is needed.

---

## 4. TypeScript Type Safety

### Decision
Define shared TypeScript types in `lib/types.ts` and generate backend types from OpenAPI spec in future iterations.

### Rationale
- **Type Safety**: Catch errors at compile time
- **Autocomplete**: Better DX with IDE suggestions
- **Documentation**: Types serve as inline documentation
- **Refactoring Safety**: TypeScript detects breaking changes

### Type Organization Strategy

**Domain Types** (`lib/types.ts`):
```typescript
// User domain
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

// Task domain
export interface Task {
  id: string
  user_id: string
  title: string
  description: string
  completed: boolean
  created_at: string
  updated_at: string
}

export interface CreateTaskInput {
  title: string
  description?: string
}

export interface UpdateTaskInput {
  title?: string
  description?: string
}

// API types
export interface ApiError {
  detail: string
  status_code: number
  error_type: string
}

export interface ApiResponse<T> {
  data?: T
  error?: ApiError
}
```

### Form Validation with TypeScript

**Validation Utilities** (`lib/utils.ts`):
```typescript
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
        break // Stop at first error
      }
    }
  }

  return errors
}
```

**Usage in Components**:
```typescript
const errors = validateForm(formData, {
  email: [validators.required, validators.email],
  password: [validators.required, validators.password],
})
```

### Shared Types with Backend (Future)
- **Phase 1 (MVP)**: Manually maintain types in `lib/types.ts`
- **Phase 2 (Enhancement)**: Generate TypeScript types from OpenAPI spec using `openapi-typescript`
- **Phase 3 (Production)**: Integrate type generation into build pipeline

### Alternatives Considered
- **Zod**: Runtime validation library, adds 14KB, overkill for simple forms
- **Yup**: Similar to Zod, adds dependency weight
- **React Hook Form**: Powerful but adds complexity for simple forms
- **No TypeScript**: Would lose compile-time safety and IDE support

**Why manual validation wins**: Simple validation needs don't justify heavy libraries. Can add Zod/RHF later if form complexity grows.

---

## 5. Responsive Design Patterns

### Decision
Use Tailwind CSS with mobile-first utility classes and standard breakpoints.

### Rationale
- **Utility-First**: Rapid prototyping without writing custom CSS
- **Mobile-First**: Default to mobile, enhance for larger screens
- **Design Tokens**: Consistent spacing, colors, typography
- **Zero Runtime**: Purged CSS means minimal bundle size
- **DX**: VSCode extension provides autocomplete

### Breakpoint Strategy

**Tailwind Breakpoints** (mobile-first):
```
sm: 640px   # Mobile landscape / Small tablets
md: 768px   # Tablets
lg: 1024px  # Laptops / Small desktops
xl: 1280px  # Desktops
2xl: 1536px # Large desktops
```

**Our Usage**:
- **Base (0-639px)**: Mobile portrait (320px+)
- **sm (640px+)**: Mobile landscape, phablets
- **md (768px+)**: Tablets, adjust layouts
- **lg (1024px+)**: Desktop, multi-column layouts
- **xl/2xl**: Optional enhancements, not critical

### Mobile-First Component Patterns

**Responsive Task Card Example**:
```tsx
<div className="
  p-4 bg-white rounded-lg shadow
  sm:p-6
  md:flex md:items-center md:justify-between
  lg:p-8
">
  <div className="flex-1 min-w-0">
    <h3 className="text-base font-medium truncate sm:text-lg">
      {task.title}
    </h3>
    <p className="mt-1 text-sm text-gray-500 sm:text-base line-clamp-2">
      {task.description}
    </p>
  </div>
  <div className="mt-4 flex items-center gap-2 sm:gap-3 md:mt-0 md:ml-4">
    {/* Action buttons */}
  </div>
</div>
```

### Form Interaction Patterns

**Touch-Friendly Targets**:
- Minimum button height: 44px (iOS guideline)
- Minimum tap target: 48x48px (Material Design)
- Adequate spacing between interactive elements

**Input Patterns**:
```tsx
<input
  type="email"
  className="
    w-full px-4 py-3
    text-base
    border border-gray-300 rounded-lg
    focus:ring-2 focus:ring-blue-500 focus:border-transparent
    sm:text-sm
  "
  placeholder="you@example.com"
/>
```

### Layout Patterns

**Container Widths**:
```tsx
<div className="
  w-full
  px-4 sm:px-6 lg:px-8
  max-w-7xl
  mx-auto
">
  {/* Content */}
</div>
```

**Grid Patterns**:
```tsx
<div className="
  grid
  grid-cols-1
  sm:grid-cols-2
  lg:grid-cols-3
  gap-4 sm:gap-6 lg:gap-8
">
  {/* Task cards */}
</div>
```

### Alternatives Considered
- **Custom CSS**: More control but slower development
- **CSS Modules**: Better scoping but verbose for utility patterns
- **Styled Components**: Runtime CSS-in-JS, adds bundle weight
- **Bootstrap**: Component library, less flexible, larger bundle
- **Chakra UI**: Component library, opinionated styling

**Why Tailwind CSS wins**: Perfect for responsive utility-first development. No runtime cost. Excellent IDE support. Easy to customize with design tokens.

---

## Summary

All technology choices have been researched and validated:

1. ✅ **Better Auth**: JWT-based auth with httpOnly cookies, 7-day token expiration
2. ✅ **Next.js App Router**: Middleware for route protection, Server/Client component split
3. ✅ **Custom Fetch Wrapper**: Type-safe API client with automatic JWT attachment
4. ✅ **TypeScript**: Manual type definitions with future OpenAPI generation
5. ✅ **Tailwind CSS**: Mobile-first responsive design with standard breakpoints

**No NEEDS CLARIFICATION items remain** - all technical decisions documented with clear rationale.

**Next Phase**: Generate data-model.md, contracts/, and quickstart.md based on these research findings.
