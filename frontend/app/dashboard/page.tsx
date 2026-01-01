'use client'

// ============================================================================
// Dashboard Page
// ============================================================================

import { useState, useEffect, useMemo } from 'react'
import { useRouter } from 'next/navigation'
import { Button } from '@/components/ui/Button'
import { Loading } from '@/components/ui/Loading'
import { ErrorMessage } from '@/components/ui/ErrorMessage'
import { TaskList } from '@/components/tasks/TaskList'
import { CreateTask } from '@/components/tasks/CreateTask'
import { TaskFilters } from '@/components/tasks/TaskFilters'
import { apiClient } from '@/lib/api'
import { getSession, clearSession } from '@/lib/auth'
import type { Task, User } from '@/lib/types'

export default function DashboardPage() {
  const router = useRouter()
  const [user, setUser] = useState<User | null>(null)
  const [tasks, setTasks] = useState<Task[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [filters, setFilters] = useState<any>({})

  // Check authentication and load user data
  useEffect(() => {
    loadUserData()
  }, [])

  const loadUserData = async () => {
    const session = await getSession()
    if (!session) {
      router.push('/login')
      return
    }

    setUser(session.user)
    await loadTasks()
  }

  const loadTasks = async (customFilters?: any) => {
    setIsLoading(true)
    const filtersToUse = customFilters !== undefined ? customFilters : filters
    const response = await apiClient.getTasks(filtersToUse)
    setIsLoading(false)

    if (response.error) {
      setError(response.error.detail)
      return
    }

    setTasks(response.data || [])
  }

  const handleLogout = async () => {
    await apiClient.logout()
    clearSession()
    router.push('/')
  }

  const handleFilterChange = (newFilters: any) => {
    setFilters(newFilters)
    loadTasks(newFilters)
  }

  // Extract unique categories from tasks
  const categories = useMemo(() => {
    const cats = new Set(tasks.map(task => task.category).filter(Boolean))
    return Array.from(cats).sort()
  }, [tasks])

  if (isLoading) {
    return <Loading fullScreen text="Loading your tasks..." />
  }

  return (
    <div className="min-h-screen bg-dark-900">
      {/* Header */}
      <header className="bg-gradient-to-r from-purple-900 to-dark-900 border-b border-dark-700 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <div>
              <h1 className="text-2xl font-bold text-gray-100">Dashboard</h1>
              {user && (
                <p className="text-sm text-gray-400 mt-1">Welcome, {user.email}</p>
              )}
            </div>
            <Button variant="ghost" onClick={handleLogout}>
              Log Out
            </Button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
        {error && (
          <ErrorMessage
            message={error}
            onRetry={() => window.location.reload()}
          />
        )}

        {!error && (
          <>
            <CreateTask onTaskCreated={loadTasks} />
            <TaskFilters onFilterChange={handleFilterChange} categories={categories} />
            <TaskList tasks={tasks} onTasksChange={loadTasks} />
          </>
        )}
      </main>
    </div>
  )
}
