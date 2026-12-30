
import { useEffect, useState } from 'react'
import { Plus, Pencil, Trash2 } from 'lucide-react'

import {
  getCategories,
  createCategory,
  updateCategory,
  deleteCategory,
} from '../services/organizationService'

import type { Category } from '../services/organizationService'
import '../styles/organization.css'

function Categories() {
  const [categories, setCategories] = useState<Category[]>([])
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  async function loadCategories() {
    try {
      setCategories(await getCategories())
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to load categories.',
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadCategories()
  }, [])

  async function handleCreate(event: React.FormEvent) {
    event.preventDefault()
    if (!name.trim()) return

    try {
      await createCategory({
        name: name.trim(),
        description: description.trim() || null,
      })

      setName('')
      setDescription('')
      setError('')
      await loadCategories()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to create category.',
      )
    }
  }

  async function handleEdit(category: Category) {
    const newName = window.prompt('Category name:', category.name)
    if (newName === null || !newName.trim()) return

    const newDescription = window.prompt(
      'Category description:',
      category.description ?? '',
    )

    if (newDescription === null) return

    try {
      await updateCategory(category.id, {
        name: newName.trim(),
        description: newDescription.trim() || null,
      })
      await loadCategories()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to update category.',
      )
    }
  }

  async function handleDelete(category: Category) {
    if (!window.confirm(`Delete "${category.name}"?`)) return

    try {
      await deleteCategory(category.id)
      await loadCategories()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to delete category.',
      )
    }
  }

  return (
    <section className="organization-page">
      <div className="dashboard-page-heading">
        <span className="eyebrow">Organize your writing</span>
        <h1>Categories</h1>
        <p>Group your articles by subject or research area.</p>
      </div>

      <form className="organization-form" onSubmit={handleCreate}>
        <input
          value={name}
          onChange={(event) => setName(event.target.value)}
          placeholder="Category name"
          required
        />

        <input
          value={description}
          onChange={(event) => setDescription(event.target.value)}
          placeholder="Description (optional)"
        />

        <button type="submit">
          <Plus size={17} />
          Add category
        </button>
      </form>

      {error && <p className="organization-error">{error}</p>}

      <div className="organization-list">
        {loading ? (
          <p>Loading categories...</p>
        ) : categories.length === 0 ? (
          <p>No categories yet. Create your first one above.</p>
        ) : (
          categories.map((category) => (
            <article className="organization-item" key={category.id}>
              <div>
                <h3>{category.name}</h3>
                <p>{category.description || 'No description'}</p>
              </div>

              <div className="organization-actions">
                <button
                  type="button"
                  title="Edit category"
                  onClick={() => void handleEdit(category)}
                >
                  <Pencil size={17} />
                </button>

                <button
                  type="button"
                  title="Delete category"
                  onClick={() => void handleDelete(category)}
                >
                  <Trash2 size={17} />
                </button>
              </div>
            </article>
          ))
        )}
      </div>
    </section>
  )
}

export default Categories
