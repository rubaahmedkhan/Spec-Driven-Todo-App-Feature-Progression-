'use client'

// ============================================================================
// TaskList Component
// ============================================================================

import { useState } from 'react'
import { Button } from '@/components/ui/Button'
import { Input } from '@/components/ui/Input'
import { ErrorMessage } from '@/components/ui/ErrorMessage'
import { apiClient } from '@/lib/api'
import { getPriorityBgColor, getDueStatus, formatDueDate, getDueStatusColor } from '@/lib/utils'
import type { Task, UpdateTaskInput, Priority } from '@/lib/types'

interface TaskListProps {
  tasks: Task[]
  onTasksChange: () => void
}

export function TaskList({ tasks, onTasksChange }: TaskListProps) {
  const [editingId, setEditingId] = useState<string | null>(null)
  const [editForm, setEditForm] = useState<UpdateTaskInput>({})
  const [error, setError] = useState<string | null>(null)
  const [loadingId, setLoadingId] = useState<string | null>(null)

  const handleToggleComplete = async (task: Task) => {
    setLoadingId(task.id)
    setError(null)

    const response = await apiClient.toggleTaskComplete(task.id)
    setLoadingId(null)

    if (response.error) {
      setError(response.error.detail)
      return
    }

    onTasksChange()
  }

  const handleDelete = async (id: string) => {
    if (!confirm('Are you sure you want to delete this task?')) {
      return
    }

    setLoadingId(id)
    setError(null)

    const response = await apiClient.deleteTask(id)
    setLoadingId(null)

    if (response.error) {
      setError(response.error.detail)
      return
    }

    onTasksChange()
  }

  const handleEdit = (task: Task) => {
    setEditingId(task.id)
    setEditForm({
      title: task.title,
      description: task.description,
      priority: task.priority,
      category: task.category,
      due_date: task.due_date,
    })
  }

  const handleCancelEdit = () => {
    setEditingId(null)
    setEditForm({})
  }

  const handleSaveEdit = async (id: string) => {
    setLoadingId(id)
    setError(null)

    const response = await apiClient.updateTask(id, editForm)
    setLoadingId(null)

    if (response.error) {
      setError(response.error.detail)
      return
    }

    setEditingId(null)
    setEditForm({})
    onTasksChange()
  }

  if (tasks.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-400">No tasks yet. Create your first task to get started!</p>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      {error && <ErrorMessage message={error} />}

      <div className="bg-dark-800 border border-dark-700 rounded-lg shadow-lg shadow-purple-900/10 divide-y divide-dark-700">
        {tasks.map((task) => (
          <div key={task.id} className="px-6 py-4">
            {editingId === task.id ? (
              // Edit Mode
              <div className="space-y-3">
                <Input
                  value={editForm.title || ''}
                  onChange={(e) =>
                    setEditForm((prev) => ({ ...prev, title: e.target.value }))
                  }
                  placeholder="Task title"
                />
                <Input
                  value={editForm.description || ''}
                  onChange={(e) =>
                    setEditForm((prev) => ({ ...prev, description: e.target.value }))
                  }
                  placeholder="Task description (optional)"
                />
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Priority
                    </label>
                    <select
                      value={editForm.priority || 'medium'}
                      onChange={(e) =>
                        setEditForm((prev) => ({ ...prev, priority: e.target.value as Priority }))
                      }
                      className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
                    >
                      <option value="low">Low</option>
                      <option value="medium">Medium</option>
                      <option value="high">High</option>
                    </select>
                  </div>
                  <Input
                    label="Category"
                    value={editForm.category || ''}
                    onChange={(e) =>
                      setEditForm((prev) => ({ ...prev, category: e.target.value }))
                    }
                    placeholder="Category"
                  />
                  <Input
                    label="Due Date"
                    type="date"
                    value={editForm.due_date || ''}
                    onChange={(e) =>
                      setEditForm((prev) => ({ ...prev, due_date: e.target.value || null }))
                    }
                  />
                </div>
                <div className="flex gap-2">
                  <Button
                    size="sm"
                    onClick={() => handleSaveEdit(task.id)}
                    isLoading={loadingId === task.id}
                  >
                    Save
                  </Button>
                  <Button size="sm" variant="ghost" onClick={handleCancelEdit}>
                    Cancel
                  </Button>
                </div>
              </div>
            ) : (
              // View Mode
              <div className="flex items-start gap-4">
                {/* Checkbox */}
                <button
                  onClick={() => handleToggleComplete(task)}
                  disabled={loadingId === task.id}
                  className="flex-shrink-0 mt-1"
                >
                  <div
                    className={`w-5 h-5 rounded border-2 flex items-center justify-center ${
                      task.completed
                        ? 'bg-purple-600 border-purple-600'
                        : 'border-dark-600 hover:border-purple-500'
                    }`}
                  >
                    {task.completed && (
                      <svg
                        className="w-3 h-3 text-white"
                        fill="none"
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth="2"
                        viewBox="0 0 24 24"
                        stroke="currentColor"
                      >
                        <path d="M5 13l4 4L19 7"></path>
                      </svg>
                    )}
                  </div>
                </button>

                {/* Task Content */}
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 flex-wrap mb-1">
                    {/* Priority Badge */}
                    <span
                      className={`px-2 py-0.5 text-xs font-medium rounded ${getPriorityBgColor(
                        task.priority
                      )}`}
                    >
                      {task.priority.toUpperCase()}
                    </span>

                    {/* Category Tag */}
                    {task.category && (
                      <span className="px-2 py-0.5 text-xs font-medium bg-dark-700 text-gray-300 rounded">
                        {task.category}
                      </span>
                    )}

                    {/* Due Date */}
                    {task.due_date && (() => {
                      const dueStatus = getDueStatus(task.due_date, task.completed)
                      return (
                        <span className={`text-xs font-medium ${dueStatus ? getDueStatusColor(dueStatus.status) : 'text-gray-600'}`}>
                          {dueStatus?.status === 'overdue' && '⚠️ '}
                          {dueStatus?.status === 'today' && '📅 '}
                          {formatDueDate(task.due_date)}
                        </span>
                      )
                    })()}
                  </div>

                  <h3
                    className={`text-base font-medium ${
                      task.completed ? 'line-through text-gray-500' : 'text-gray-100'
                    }`}
                  >
                    {task.title}
                  </h3>
                  {task.description && (
                    <p
                      className={`mt-1 text-sm ${
                        task.completed ? 'line-through text-gray-600' : 'text-gray-400'
                      }`}
                    >
                      {task.description}
                    </p>
                  )}
                  <p className="mt-2 text-xs text-gray-600">
                    Created: {new Date(task.created_at).toLocaleDateString()}
                  </p>
                </div>

                {/* Actions */}
                <div className="flex gap-2">
                  <Button
                    size="sm"
                    variant="ghost"
                    onClick={() => handleEdit(task)}
                    disabled={loadingId === task.id}
                  >
                    Edit
                  </Button>
                  <Button
                    size="sm"
                    variant="danger"
                    onClick={() => handleDelete(task.id)}
                    isLoading={loadingId === task.id}
                  >
                    Delete
                  </Button>
                </div>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
