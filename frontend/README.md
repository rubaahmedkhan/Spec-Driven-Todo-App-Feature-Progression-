# Todo App Frontend

A modern, responsive web application for task management built with Next.js 15+, TypeScript, and Tailwind CSS.

## Features

- ✅ User authentication (signup, login, logout)
- ✅ Create, read, update, delete tasks
- ✅ Toggle task completion status
- ✅ Responsive design (mobile-first, 320px-2560px)
- ✅ Type-safe API client with TypeScript
- ✅ Form validation with helpful error messages
- ✅ Clean, modern UI with Tailwind CSS
- ✅ Error boundaries and loading states

## Tech Stack

- **Framework**: Next.js 15+ (App Router)
- **Language**: TypeScript 5+
- **Styling**: Tailwind CSS 3.4+
- **Authentication**: Better Auth with JWT
- **State Management**: React Hooks
- **HTTP Client**: Fetch API

## Getting Started

### Prerequisites

- Node.js 20+ and npm
- Backend API running (see backend README)

### Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Set up environment variables:**
   ```bash
   cp .env.example .env.local
   ```

   Edit `.env.local` and set:
   - `NEXT_PUBLIC_API_BASE_URL`: Backend API URL (default: `http://localhost:8000`)
   - `BETTER_AUTH_SECRET`: Secret key for JWT (must match backend, min 32 chars)

3. **Run development server:**
   ```bash
   npm run dev
   ```

4. **Open in browser:**
   Navigate to [http://localhost:3000](http://localhost:3000)

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## Project Structure

```
frontend/
├── app/                      # Next.js App Router pages
│   ├── dashboard/           # Dashboard page (main app)
│   ├── login/               # Login page
│   ├── signup/              # Signup page
│   ├── tasks/               # Tasks page (alias to dashboard)
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Landing page
│   ├── error.tsx            # Error boundary
│   ├── not-found.tsx        # 404 page
│   ├── loading.tsx          # Loading page
│   └── globals.css          # Global styles
├── components/              # Reusable React components
│   ├── tasks/              # Task-specific components
│   │   ├── TaskList.tsx    # Task list with edit/delete/toggle
│   │   └── CreateTask.tsx  # Create new task form
│   └── ui/                 # Generic UI components
│       ├── Button.tsx      # Button component
│       ├── Input.tsx       # Input component
│       ├── Loading.tsx     # Loading spinner
│       └── ErrorMessage.tsx # Error message display
├── lib/                     # Business logic and utilities
│   ├── api.ts              # API client
│   ├── auth.ts             # Better Auth configuration
│   ├── types.ts            # TypeScript type definitions
│   └── utils.ts            # Validation utilities
├── hooks/                   # Custom React hooks (future use)
├── middleware.ts            # Route protection middleware
└── public/                  # Static assets

```

## Key Features

### Authentication

- JWT-based authentication with httpOnly cookies
- 7-day session expiration
- Automatic token refresh
- Protected routes with middleware

### Task Management

- **Create**: Add new tasks with title and optional description
- **Read**: View all tasks with completion status
- **Update**: Edit task title and description inline
- **Delete**: Remove tasks with confirmation
- **Toggle**: Mark tasks as completed/pending

### Form Validation

All forms include client-side validation:
- Email format validation
- Password minimum length (8 characters)
- Required field validation
- Real-time error display

### Responsive Design

Mobile-first design supporting:
- Mobile: 320px - 767px
- Tablet: 768px - 1023px
- Desktop: 1024px - 2560px

## API Integration

The frontend communicates with the backend via RESTful API:

- `POST /auth/signup` - User registration
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout
- `GET /auth/me` - Get current user
- `GET /tasks` - Get all tasks
- `POST /tasks` - Create task
- `GET /tasks/:id` - Get task by ID
- `PUT /tasks/:id` - Update task
- `DELETE /tasks/:id` - Delete task
- `PATCH /tasks/:id/toggle` - Toggle task completion

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `NEXT_PUBLIC_API_BASE_URL` | Backend API base URL | Yes |
| `BETTER_AUTH_SECRET` | JWT secret key (min 32 chars) | Yes |
| `NODE_ENV` | Environment (development/production) | No |

## Testing

Manual testing checklist:

### Authentication
- [ ] Signup with valid email and password
- [ ] Login with correct credentials
- [ ] Login with incorrect credentials (should show error)
- [ ] Logout successfully
- [ ] Protected routes redirect to login when not authenticated
- [ ] Auth pages redirect to dashboard when authenticated

### Task Management
- [ ] Create task with title only
- [ ] Create task with title and description
- [ ] View all tasks
- [ ] Edit task title
- [ ] Edit task description
- [ ] Delete task (with confirmation)
- [ ] Toggle task completion status
- [ ] Empty state shows when no tasks

### Responsive Design
- [ ] Test on mobile (320px width)
- [ ] Test on tablet (768px width)
- [ ] Test on desktop (1920px width)

### Error Handling
- [ ] Network error shows error message
- [ ] API error shows error message
- [ ] Form validation errors display correctly
- [ ] Error boundary catches unhandled errors

## Troubleshooting

### Common Issues

**"Cannot connect to backend"**
- Ensure backend is running on `http://localhost:8000`
- Check `NEXT_PUBLIC_API_BASE_URL` in `.env.local`
- Verify CORS is enabled on backend

**"Authentication failed"**
- Ensure `BETTER_AUTH_SECRET` matches backend
- Clear browser cookies and localStorage
- Try logging out and logging in again

**"Build fails"**
- Delete `.next` folder and `node_modules`
- Run `npm install` again
- Check for TypeScript errors with `npm run lint`

## Browser Support

- Chrome/Edge: Latest 2 versions
- Firefox: Latest 2 versions
- Safari: Latest 2 versions

## Contributing

This project follows the Spec-Driven Development (SDD) workflow. See the main project README for contribution guidelines.

## License

See the main project LICENSE file.
