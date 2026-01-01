'use client'

// ============================================================================
// CreateTask Component
// ============================================================================

import { useState } from 'react'
import { Button } from '@/components/ui/Button'
import { Input } from '@/components/ui/Input'
import { ErrorMessage } from '@/components/ui/ErrorMessage'
import { apiClient } from '@/lib/api'
import { validators, validateForm } from '@/lib/utils'
import type { CreateTaskInput, Priority } from '@/lib/types'

interface CreateTaskProps {
  onTaskCreated: () => void
}

export function CreateTask({ onTaskCreated }: CreateTaskProps) {
  const [isOpen, setIsOpen] = useState(false)
  const [formData, setFormData] = useState<CreateTaskInput>({
    title: '',
    description: '',
    priority: 'medium',
    category: 'General',
    due_date: null,
  })
  const [errors, setErrors] = useState<Record<string, string | null>>({})
  const [apiError, setApiError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(false)

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target
    setFormData((prev) => ({ ...prev, [name]: value || null }))
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: null }))
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setApiError(null)

    // Validate form
    const validationErrors = validateForm(
      { title: formData.title },
      {
        title: [validators.required],
      }
    )

    if (Object.values(validationErrors).some((error) => error !== null)) {
      setErrors(validationErrors)
      return
    }

    // Submit to API
    setIsLoading(true)
    const response = await apiClient.createTask(formData)
    setIsLoading(false)

    if (response.error) {
      setApiError(response.error.detail)
      return
    }

    // Success - reset form and notify parent
    setFormData({
      title: '',
      description: '',
      priority: 'medium',
      category: 'General',
      due_date: null,
    })
    setIsOpen(false)
    onTaskCreated()
  }

  const handleCancel = () => {
    setIsOpen(false)
    setFormData({
      title: '',
      description: '',
      priority: 'medium',
      category: 'General',
      due_date: null,
    })
    setErrors({})
    setApiError(null)
  }

  if (!isOpen) {
    return (
      <Button onClick={() => setIsOpen(true)} className="w-full sm:w-auto">
        + Create New Task
      </Button>
    )
  }

  return (
    <div className="bg-dark-800 border border-dark-700 rounded-lg shadow-lg shadow-purple-900/10 p-6">
      <h3 className="text-lg font-semibold text-gray-100 mb-4">Create New Task</h3>

      <form onSubmit={handleSubmit} className="space-y-4">
        <Input
          label="Title"
          name="title"
          value={formData.title}
          onChange={handleChange}
          error={errors.title}
          placeholder="Enter task title"
          required
        />

        <Input
          label="Description (optional)"
          name="description"
          value={formData.description || ''}
          onChange={handleChange}
          placeholder="Enter task description"
        />

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label htmlFor="priority" className="block text-sm font-medium text-gray-300 mb-1">
              Priority
            </label>
            <select
              id="priority"
              name="priority"
              value={formData.priority || 'medium'}
              onChange={handleChange}
              className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-purple-500"
            >
              <option value="low">Low</option>
              <option value="medium">Medium</option>
              <option value="high">High</option>
            </select>
          </div>

          <Input
            label="Category"
            name="category"
            value={formData.category || 'General'}
            onChange={handleChange}
            placeholder="e.g., Work, Personal"
          />
        </div>

        <Input
          label="Due Date (optional)"
          name="due_date"
          type="date"
          value={formData.due_date || ''}
          onChange={handleChange}
        />

        {apiError && <ErrorMessage message={apiError} />}

        <div className="flex gap-3">
          <Button type="submit" isLoading={isLoading}>
            Create Task
          </Button>
          <Button type="button" variant="ghost" onClick={handleCancel}>
            Cancel
          </Button>
        </div>
      </form>
    </div>
  )
}
