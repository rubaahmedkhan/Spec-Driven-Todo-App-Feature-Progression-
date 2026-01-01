'use client'

// ============================================================================
// TaskFilters Component
// ============================================================================

import { useState } from 'react'
import { Button } from '@/components/ui/Button'
import { Input } from '@/components/ui/Input'
import type { Priority } from '@/lib/types'

interface TaskFiltersProps {
  onFilterChange: (filters: {
    search?: string
    priority?: string
    category?: string
    completed?: boolean
    due_status?: string
    sort_by?: string
    sort_order?: string
  }) => void
  categories: string[]
}

export function TaskFilters({ onFilterChange, categories }: TaskFiltersProps) {
  const [isExpanded, setIsExpanded] = useState(false)
  const [filters, setFilters] = useState({
    search: '',
    priority: '',
    category: '',
    completed: '',
    due_status: '',
    sort_by: 'created_at',
    sort_order: 'desc',
  })

  const handleFilterChange = (key: string, value: string) => {
    const newFilters = { ...filters, [key]: value }
    setFilters(newFilters)

    // Build filter object for API (exclude empty values)
    const apiFilters: any = {}
    if (newFilters.search) apiFilters.search = newFilters.search
    if (newFilters.priority) apiFilters.priority = newFilters.priority
    if (newFilters.category) apiFilters.category = newFilters.category
    if (newFilters.completed !== '') apiFilters.completed = newFilters.completed === 'true'
    if (newFilters.due_status) apiFilters.due_status = newFilters.due_status
    if (newFilters.sort_by) apiFilters.sort_by = newFilters.sort_by
    if (newFilters.sort_order) apiFilters.sort_order = newFilters.sort_order

    onFilterChange(apiFilters)
  }

  const handleClearFilters = () => {
    const clearedFilters = {
      search: '',
      priority: '',
      category: '',
      completed: '',
      due_status: '',
      sort_by: 'created_at',
      sort_order: 'desc',
    }
    setFilters(clearedFilters)
    onFilterChange({ sort_by: 'created_at', sort_order: 'desc' })
  }

  const activeFilterCount = [
    filters.search,
    filters.priority,
    filters.category,
    filters.completed,
    filters.due_status,
  ].filter(Boolean).length

  return (
    <div className="bg-dark-800 border border-dark-700 rounded-lg shadow-lg shadow-purple-900/10 p-4">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-3">
          <h3 className="text-lg font-semibold text-gray-100">Filters & Search</h3>
          {activeFilterCount > 0 && (
            <span className="px-2 py-0.5 text-xs font-medium bg-purple-600 text-white rounded-full">
              {activeFilterCount}
            </span>
          )}
        </div>
        <div className="flex gap-2">
          {activeFilterCount > 0 && (
            <Button size="sm" variant="ghost" onClick={handleClearFilters}>
              Clear All
            </Button>
          )}
          <Button
            size="sm"
            variant="ghost"
            onClick={() => setIsExpanded(!isExpanded)}
          >
            {isExpanded ? 'Hide' : 'Show'} Filters
          </Button>
        </div>
      </div>

      {/* Search Bar - Always Visible */}
      <div className="mb-4">
        <Input
          placeholder="🔍 Search tasks by title or description..."
          value={filters.search}
          onChange={(e) => handleFilterChange('search', e.target.value)}
        />
      </div>

      {/* Expandable Filters */}
      {isExpanded && (
        <div className="space-y-4 pt-4 border-t border-dark-700">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {/* Priority Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Priority
              </label>
              <select
                value={filters.priority}
                onChange={(e) => handleFilterChange('priority', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="">All Priorities</option>
                <option value="high">High</option>
                <option value="medium">Medium</option>
                <option value="low">Low</option>
              </select>
            </div>

            {/* Category Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Category
              </label>
              <select
                value={filters.category}
                onChange={(e) => handleFilterChange('category', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="">All Categories</option>
                {categories.map((cat) => (
                  <option key={cat} value={cat}>
                    {cat}
                  </option>
                ))}
              </select>
            </div>

            {/* Status Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Status
              </label>
              <select
                value={filters.completed}
                onChange={(e) => handleFilterChange('completed', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="">All Tasks</option>
                <option value="false">Incomplete</option>
                <option value="true">Completed</option>
              </select>
            </div>

            {/* Due Status Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Due Status
              </label>
              <select
                value={filters.due_status}
                onChange={(e) => handleFilterChange('due_status', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="">All Due Dates</option>
                <option value="overdue">⚠️ Overdue</option>
                <option value="today">📅 Due Today</option>
                <option value="upcoming">🔜 Upcoming (3 days)</option>
                <option value="none">📭 No Due Date</option>
              </select>
            </div>
          </div>

          {/* Sort Controls */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-4 border-t border-dark-700">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Sort By
              </label>
              <select
                value={filters.sort_by}
                onChange={(e) => handleFilterChange('sort_by', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="created_at">Created Date</option>
                <option value="priority">Priority</option>
                <option value="due_date">Due Date</option>
                <option value="category">Category</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Sort Order
              </label>
              <select
                value={filters.sort_order}
                onChange={(e) => handleFilterChange('sort_order', e.target.value)}
                className="w-full px-3 py-2 bg-dark-800 border border-dark-600 text-gray-100 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="desc">Descending (↓)</option>
                <option value="asc">Ascending (↑)</option>
              </select>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
