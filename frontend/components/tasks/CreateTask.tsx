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
import type { CreateTaskInput } from '@/lib/types'

interface CreateTaskProps {
  onTaskCreated: () => void
}

export function CreateTask({ onTaskCreated }: CreateTaskProps) {
  const [isOpen, setIsOpen] = useState(false)
  const [formData, setFormData] = useState<CreateTaskInput>({
    title: '',
    description: '',
  })
  const [errors, setErrors] = useState<Record<string, string | null>>({})
  const [apiError, setApiError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(false)

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target
    setFormData((prev) => ({ ...prev, [name]: value }))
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
    setFormData({ title: '', description: '' })
    setIsOpen(false)
    onTaskCreated()
  }

  const handleCancel = () => {
    setIsOpen(false)
    setFormData({ title: '', description: '' })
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
    <div className="bg-white rounded-lg shadow p-6">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Create New Task</h3>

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
