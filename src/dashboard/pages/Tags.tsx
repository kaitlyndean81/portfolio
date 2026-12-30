
import { useEffect, useState } from 'react'
import { Plus, Pencil, Trash2 } from 'lucide-react'

import {
  getTags,
  createTag,
  updateTag,
  deleteTag,
} from '../services/organizationService'

import type { Tag } from '../services/organizationService'
import '../styles/organization.css'

function Tags() {
  const [tags, setTags] = useState<Tag[]>([])
  const [name, setName] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  async function loadTags() {
    try {
      setTags(await getTags())
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to load tags.',
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadTags()
  }, [])

  async function handleCreate(event: React.FormEvent) {
    event.preventDefault()
    if (!name.trim()) return

    try {
      await createTag({ name: name.trim() })
      setName('')
      setError('')
      await loadTags()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to create tag.',
      )
    }
  }

  async function handleEdit(tag: Tag) {
    const newName = window.prompt('Tag name:', tag.name)
    if (newName === null || !newName.trim()) return

    try {
      await updateTag(tag.id, { name: newName.trim() })
      await loadTags()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to update tag.',
      )
    }
  }

  async function handleDelete(tag: Tag) {
    if (!window.confirm(`Delete "${tag.name}"?`)) return

    try {
      await deleteTag(tag.id)
      await loadTags()
    } catch (error) {
      setError(
        error instanceof Error ? error.message : 'Unable to delete tag.',
      )
    }
  }

  return (
    <section className="organization-page">
      <div className="dashboard-page-heading">
        <span className="eyebrow">Organize your writing</span>
        <h1>Tags</h1>
        <p>Use tags to identify specific topics across your articles.</p>
      </div>

      <form className="organization-form" onSubmit={handleCreate}>
        <input
          value={name}
          onChange={(event) => setName(event.target.value)}
          placeholder="Tag name"
          required
        />

        <button type="submit">
          <Plus size={17} />
          Add tag
        </button>
      </form>

      {error && <p className="organization-error">{error}</p>}

      <div className="organization-list">
        {loading ? (
          <p>Loading tags...</p>
        ) : tags.length === 0 ? (
          <p>No tags yet. Create your first one above.</p>
        ) : (
          tags.map((tag) => (
            <article className="organization-item" key={tag.id}>
              <div>
                <h3>{tag.name}</h3>
              </div>

              <div className="organization-actions">
                <button
                  type="button"
                  title="Edit tag"
                  onClick={() => void handleEdit(tag)}
                >
                  <Pencil size={17} />
                </button>

                <button
                  type="button"
                  title="Delete tag"
                  onClick={() => void handleDelete(tag)}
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

export default Tags
