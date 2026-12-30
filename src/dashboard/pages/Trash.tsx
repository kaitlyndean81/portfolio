
import { useEffect, useState } from 'react'
import {
  FileText,
  RotateCcw,
  Trash2,
  RefreshCw,
} from 'lucide-react'

import type { Article } from '../types/article'

import {
  getTrashedArticles,
  restoreArticle,
  permanentlyDeleteArticle,
} from '../services/articleService'

import '../styles/trash.css'

function Trash() {
  const [articles, setArticles] = useState<Article[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [busyId, setBusyId] = useState<number | null>(null)

  async function loadTrash() {
    setLoading(true)
    setError('')

    try {
      const data = await getTrashedArticles()
      setArticles(data)
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to load Trash.',
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadTrash()
  }, [])

  async function handleRestore(article: Article) {
    setBusyId(article.id)
    setError('')

    try {
      await restoreArticle(article.id)

      setArticles((current) =>
        current.filter((item) => item.id !== article.id),
      )
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to restore article.',
      )
    } finally {
      setBusyId(null)
    }
  }

  async function handlePermanentDelete(article: Article) {
    const confirmed = window.confirm(
      `Permanently delete "${article.title}"? This cannot be undone.`,
    )

    if (!confirmed) return

    setBusyId(article.id)
    setError('')

    try {
      await permanentlyDeleteArticle(article.id)

      setArticles((current) =>
        current.filter((item) => item.id !== article.id),
      )
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to permanently delete article.',
      )
    } finally {
      setBusyId(null)
    }
  }

  function formatDate(date: string) {
    return new Date(date).toLocaleDateString(undefined, {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
    })
  }

  return (
    <section className="trash-page">
      <div className="dashboard-page-heading">
        <span className="eyebrow">Article management</span>
        <h1>Trash</h1>
        <p>
          Deleted articles stay here until you restore or
          permanently delete them.
        </p>
      </div>

      {error && (
        <div className="trash-error" role="alert">
          <p>{error}</p>
          <button onClick={() => void loadTrash()}>
            Try again
          </button>
        </div>
      )}

      <div className="trash-list-header">
        <div>
          <h2>Deleted articles</h2>
          <p>
            {articles.length}{' '}
            {articles.length === 1 ? 'article' : 'articles'}
          </p>
        </div>

        <button
          className="trash-refresh-button"
          onClick={() => void loadTrash()}
          disabled={loading}
          aria-label="Refresh Trash"
          title="Refresh Trash"
        >
          <RefreshCw size={17} />
        </button>
      </div>

      {loading ? (
        <div className="trash-empty-state">
          <p>Loading Trash...</p>
        </div>
      ) : articles.length === 0 ? (
        <div className="trash-empty-state">
          <Trash2 size={38} strokeWidth={1.4} />
          <h3>Your Trash is empty.</h3>
          <p>
            Articles you delete will appear here.
          </p>
        </div>
      ) : (
        <div className="trash-list">
          {articles.map((article) => (
            <article className="trash-item" key={article.id}>
              <div className="trash-item-icon">
                <FileText size={21} strokeWidth={1.6} />
              </div>

              <div className="trash-item-content">
                <h3>{article.title || 'Untitled'}</h3>
                <p>
                 Moved to Trash: {article.deleted_at
                ? formatDate(article.deleted_at)
                : 'Date unavailable'}
                </p>
              </div>

              <div className="trash-item-actions">
                <button
                  type="button"
                  className="trash-restore-button"
                  onClick={() => void handleRestore(article)}
                  disabled={busyId !== null}
                  title="Restore article"
                >
                  <RotateCcw size={17} />
                  <span>Restore</span>
                </button>

                <button
                  type="button"
                  className="trash-delete-button"
                  onClick={() =>
                    void handlePermanentDelete(article)
                  }
                  disabled={busyId !== null}
                  title="Permanently delete article"
                >
                  <Trash2 size={17} />
                  <span>Delete permanently</span>
                </button>
              </div>
            </article>
          ))}
        </div>
      )}
    </section>
  )
}

export default Trash
