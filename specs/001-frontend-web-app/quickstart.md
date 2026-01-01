# Quickstart Guide: Frontend Web Application

**Feature**: 001-frontend-web-app
**Last Updated**: 2025-12-31
**Purpose**: Get developers up and running with the Next.js frontend in under 10 minutes

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js 18+** (check with `node --version`)
- **npm 9+** or **yarn 1.22+** (check with `npm --version` or `yarn --version`)
- **Git** (for cloning and version control)
- **Text Editor/IDE**: VS Code recommended for TypeScript support

**Optional but Recommended**:
- **VS Code Extensions**:
  - ES Lint
  - Tailwind CSS IntelliSense
  - Pretty TypeScript Errors
  - Better Comments

---

## Quick Start (5 Minutes)

### 1. Initial Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
# or
yarn install

# Expected install time: 30-60 seconds
```

### 2. Environment Configuration

Create `.env.local` file in the `frontend/` directory:

```bash
# Copy the example environment file
cp .env.example .env.local
```

Edit `.env.local` with your configuration:

```env
# Backend API URL
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000

# Better Auth secret (must match backend)
BETTER_AUTH_SECRET=your-secret-key-min-32-chars

# Environment
NODE_ENV=development
```

**Important**:
- `BETTER_AUTH_SECRET` must be at least 32 characters
- This secret MUST match the backend's `BETTER_AUTH_SECRET`
- Never commit `.env.local` to version control (already in `.gitignore`)

### 3. Start Development Server

```bash
npm run dev
# or
yarn dev
```

You should see:
```
✓ Ready in 2.3s
○ Local:        http://localhost:3000
○ Network:      http://192.168.1.x:3000
```

### 4. Verify Setup

Open http://localhost:3000 in your browser. You should see:
- Landing page with "Sign Up" and "Login" buttons
- No error messages in browser console
- No errors in terminal

**If you see errors**, check:
1. Backend is running at `http://localhost:8000`
2. `.env.local` file exists with correct values
3. No port conflicts (3000 already in use)

---

## Project Structure Overview

```
frontend/
├── app/                    # Next.js App Router pages
│   ├── layout.tsx          # Root layout (auth provider)
│   ├── page.tsx            # Landing page
│   ├── auth/               # Auth pages (signup, login)
│   └── dashboard/          # Protected dashboard pages
│
├── components/             # Reusable React components
│   ├── auth/               # SignupForm, LoginForm, LogoutButton
│   ├── tasks/              # TaskList, TaskItem, TaskForm
│   └── ui/                 # Button, Input, Loading, ErrorMessage
│
├── lib/                    # Business logic and services
│   ├── auth.ts             # Better Auth configuration
│   ├── api.ts              # API client (fetch wrapper)
│   ├── types.ts            # TypeScript interfaces
│   └── utils.ts            # Validation helpers
│
├── hooks/                  # Custom React hooks
│   ├── useAuth.ts          # Authentication state
│   ├── useTasks.ts         # Task data fetching
│   └── useApi.ts           # API request hook
│
├── middleware.ts           # Route protection
├── .env.local              # Environment variables (gitignored)
├── .env.example            # Environment template
├── package.json            # Dependencies and scripts
├── tsconfig.json           # TypeScript config
├── tailwind.config.js      # Tailwind CSS config
└── next.config.js          # Next.js config
```

**Key Directories**:
- **`app/`**: Page routes (file-based routing)
- **`components/`**: UI components (reusable, testable)
- **`lib/`**: Business logic (API client, auth, types)
- **`hooks/`**: Custom React hooks (state management)

---

## Key Architecture Patterns

### 1. API Client Pattern

**Centralized API client** (`lib/api.ts`) handles all backend communication:

```typescript
import { api } from '@/lib/api'

// All task operations return { data, error }
const { data: tasks, error } = await api.getTasks(userId)

if (error) {
  // Handle error
  console.error(error.detail)
} else {
  // Use data
  console.log(tasks)
}
```

**Benefits**:
- Automatic JWT token attachment
- Consistent error handling
- Type-safe requests/responses
- Single source of truth for API logic

### 2. Authentication Flow

**Better Auth** manages authentication state:

```typescript
import { useAuth } from 'better-auth/react'

function MyComponent() {
  const { session, signIn, signOut } = useAuth()

  // Access user info
  const userId = session?.user.id
  const userEmail = session?.user.email

  // Check authentication
  if (!session) {
    return <div>Please log in</div>
  }

  return <div>Welcome {userEmail}</div>
}
```

**Protected Routes** use `middleware.ts`:
- `/dashboard/*` requires authentication
- `/auth/*` redirects to dashboard if already logged in
- All other routes are public

### 3. TypeScript Types

**Shared types** (`lib/types.ts`) ensure type safety:

```typescript
import { Task, CreateTaskInput } from '@/lib/types'

// Type-safe task creation
const newTask: CreateTaskInput = {
  title: "Complete documentation",
  description: "Write quickstart guide"
}

// Type-safe API response
const { data, error }: ApiResponse<Task> = await api.createTask(userId, newTask)
```

### 4. Form Validation

**Validation utilities** (`lib/utils.ts`) for client-side validation:

```typescript
import { validators, validateForm } from '@/lib/utils'

const errors = validateForm(formData, {
  email: [validators.required, validators.email],
  password: [validators.required, validators.password],
})

// errors = { email: "Invalid email format", password: null }
```

---

## Common Development Tasks

### Running the Development Server

```bash
# Start dev server with hot reload
npm run dev

# Start on different port
PORT=3001 npm run dev
```

### Building for Production

```bash
# Create optimized production build
npm run build

# Start production server
npm run start
```

### Linting and Formatting

```bash
# Run ESLint
npm run lint

# Auto-fix linting issues
npm run lint -- --fix

# Format code with Prettier (if configured)
npm run format
```

### Type Checking

```bash
# Run TypeScript type checker
npm run type-check
# or
npx tsc --noEmit
```

### Testing (if configured)

```bash
# Run all tests
npm run test

# Run tests in watch mode
npm run test:watch

# Run tests with coverage
npm run test:coverage
```

---

## Testing the Application

### Manual Testing Checklist

**Authentication Flow**:
1. ✅ Navigate to http://localhost:3000
2. ✅ Click "Sign Up" → Fill email/password → Submit
3. ✅ Verify redirect to dashboard
4. ✅ Refresh page → Verify still logged in
5. ✅ Click "Logout" → Verify redirect to login

**Task CRUD Operations**:
1. ✅ Click "Add Task" → Enter title/description → Submit
2. ✅ Verify task appears in list
3. ✅ Click task checkbox → Verify strikethrough styling
4. ✅ Click "Edit" → Modify title → Save → Verify update
5. ✅ Click "Delete" → Confirm → Verify task removed

**Validation**:
1. ✅ Try signup with invalid email → See error message
2. ✅ Try signup with short password (<8 chars) → See error
3. ✅ Try creating task with empty title → See validation error
4. ✅ Try accessing /dashboard without login → Redirected to login

**Error Handling**:
1. ✅ Stop backend server → Try creating task → See error message
2. ✅ Use invalid JWT token → See 401 error → Redirected to login

---

## Troubleshooting

### Port 3000 Already in Use

```bash
# Option 1: Kill process on port 3000
# On Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# On Mac/Linux:
lsof -ti:3000 | xargs kill -9

# Option 2: Use different port
PORT=3001 npm run dev
```

### Environment Variables Not Loading

```bash
# Verify .env.local exists
ls -la .env.local

# Verify format (no quotes around values)
cat .env.local

# Restart dev server (env changes require restart)
# Press Ctrl+C, then npm run dev
```

### Backend API Connection Failed

```bash
# Verify backend is running
curl http://localhost:8000/health

# Check NEXT_PUBLIC_API_BASE_URL in .env.local
echo $NEXT_PUBLIC_API_BASE_URL

# Check browser network tab for request details
# Open DevTools → Network → Check failed requests
```

### Better Auth Configuration Issues

```bash
# Verify BETTER_AUTH_SECRET is at least 32 chars
echo $BETTER_AUTH_SECRET | wc -c

# Verify secret matches backend
# Frontend: .env.local
# Backend: .env (in backend directory)

# Clear browser cookies and localStorage
# DevTools → Application → Storage → Clear Site Data
```

### TypeScript Errors

```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# Rebuild TypeScript
npm run build

# Check for type errors
npx tsc --noEmit
```

---

## Next Steps

After completing this quickstart:

1. **Read Planning Documents**:
   - [spec.md](./spec.md) - Feature specification
   - [plan.md](./plan.md) - Implementation plan
   - [research.md](./research.md) - Technology research
   - [data-model.md](./data-model.md) - TypeScript types

2. **Review API Contract**:
   - [contracts/api-endpoints.yml](./contracts/api-endpoints.yml) - OpenAPI specification

3. **Understand Constitution**:
   - `.specify/memory/constitution.md` - Project governance

4. **Start Implementation**:
   - Run `/sp.tasks` to generate implementation tasks
   - Follow task checklist for systematic development

5. **Join Development**:
   - Review PR checklist in `specs/001-frontend-web-app/checklists/`
   - Follow code review standards from constitution

---

## Useful Commands Reference

```bash
# Development
npm run dev              # Start dev server
npm run build            # Build for production
npm run start            # Start production server
npm run lint             # Run linter
npm run type-check       # Run TypeScript checker

# Environment
cp .env.example .env.local    # Copy environment template
cat .env.local                # View environment variables

# Dependencies
npm install                   # Install dependencies
npm install <package>         # Install specific package
npm update                    # Update dependencies
npm outdated                  # Check outdated packages

# Debugging
npm run dev -- --inspect      # Start with Node debugger
```

---

## Getting Help

**Documentation**:
- Next.js: https://nextjs.org/docs
- Better Auth: https://better-auth.com/docs
- Tailwind CSS: https://tailwindcss.com/docs
- TypeScript: https://www.typescriptlang.org/docs

**Project Resources**:
- Constitution: `.specify/memory/constitution.md`
- Spec: `specs/001-frontend-web-app/spec.md`
- Plan: `specs/001-frontend-web-app/plan.md`
- API Contract: `specs/001-frontend-web-app/contracts/api-endpoints.yml`

**Community**:
- Report issues in project repository
- Review PR guidelines in constitution
- Follow spec-driven development workflow

---

**Ready to Code?** Proceed to `/sp.tasks` to generate implementation tasks! 🚀
