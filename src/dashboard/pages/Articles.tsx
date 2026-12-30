
import { useEffect, useMemo, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { FileText, Plus, RefreshCw, Search } from 'lucide-react'

import type { Article } from '../types/article'
import {
  getArticles,
  createArticle,
} from '../services/articleService'

import {
  getCategories,
  getTags,
} from '../services/organizationService'

import type {
  Category,
  Tag,
} from '../services/organizationService'

import '../styles/articles.css'

function Articles() {
  const navigate = useNavigate()

  const [articles, setArticles] = useState<Article[]>([])
  const [categories, setCategories] = useState<Category[]>([])
  const [tags, setTags] = useState<Tag[]>([])

  const [search, setSearch] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [categoryFilter, setCategoryFilter] = useState('all')
  const [tagFilter, setTagFilter] = useState('all')

  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)
  const [error, setError] = useState('')

  async function loadArticles() {
    setLoading(true)
    setError('')

    try {
      const [articleData, categoryData, tagData] =
        await Promise.all([
          getArticles(),
          getCategories(),
          getTags(),
        ])

      setArticles(articleData)
      setCategories(categoryData)
      setTags(tagData)
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to load your articles.',
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadArticles()
  }, [])

  async function handleCreateArticle() {
    setCreating(true)
    setError('')

    try {
      const newArticle = await createArticle({
        title: 'Untitled',
        content: '',
        status: 'draft',
      })

      setArticles((current) => [newArticle, ...current])
      navigate(`/dashboard/articles/${newArticle.id}`)
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to create your article.',
      )
    } finally {
      setCreating(false)
    }
  }

  const filteredArticles = useMemo(() => {
    return articles.filter((article) => {
      const matchesSearch = article.title
        .toLowerCase()
        .includes(search.toLowerCase())

      const matchesStatus =
        statusFilter === 'all' ||
        article.status === statusFilter

      const matchesCategory =
        categoryFilter === 'all' ||
        article.category_id === Number(categoryFilter)

      const matchesTag =
        tagFilter === 'all' ||
        article.tag_ids?.includes(Number(tagFilter))

      return (
        matchesSearch &&
        matchesStatus &&
        matchesCategory &&
        matchesTag
      )
    })
  }, [
    articles,
    search,
    statusFilter,
    categoryFilter,
    tagFilter,
  ])

  function formatDate(date: string) {
    return new Date(date).toLocaleDateString(undefined, {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
    })
  }

  return (
    <section className="articles-page">
      <div className="articles-heading">
        <div className="dashboard-page-heading">
          <span className="eyebrow">Your writing</span>
          <h1>Articles</h1>
          <p>
            Create, organize, and manage your writing in one place.
          </p>
        </div>

        <button
          className="articles-create-button"
          onClick={() => void handleCreateArticle()}
          disabled={creating}
        >
          <Plus size={18} />
          {creating ? 'Creating...' : 'New article'}
        </button>
      </div>

      {error && (
        <div className="articles-error" role="alert">
          <p>{error}</p>
          <button onClick={() => void loadArticles()}>
            Try again
          </button>
        </div>
      )}

      <div className="articles-list-header">
        <div>
          <h2>All articles</h2>
          <p>
            {filteredArticles.length}{' '}
            {filteredArticles.length === 1 ? 'article' : 'articles'}
          </p>
        </div>

        <button
          className="articles-refresh-button"
          onClick={() => void loadArticles()}
          disabled={loading}
          aria-label="Refresh articles"
          title="Refresh articles"
        >
          <RefreshCw size={17} />
        </button>
      </div>

      <div className="article-filters">
        <div className="article-search">
          <Search size={18} />
          <input
            type="search"
            placeholder="Search articles..."
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            aria-label="Search articles by title"
          />
        </div>

        <select
          value={statusFilter}
          onChange={(event) => setStatusFilter(event.target.value)}
          aria-label="Filter by status"
        >
          <option value="all">All statuses</option>
          <option value="draft">Drafts</option>
          <option value="published">Published</option>
          <option value="archived">Archived</option>
        </select>

        <select
          value={categoryFilter}
          onChange={(event) => setCategoryFilter(event.target.value)}
          aria-label="Filter by category"
        >
          <option value="all">All categories</option>
          {categories.map((category) => (
            <option key={category.id} value={category.id}>
              {category.name}
            </option>
          ))}
        </select>

        <select
          value={tagFilter}
          onChange={(event) => setTagFilter(event.target.value)}
          aria-label="Filter by tag"
        >
          <option value="all">All tags</option>
          {tags.map((tag) => (
            <option key={tag.id} value={tag.id}>
              {tag.name}
            </option>
          ))}
        </select>
      </div>

      {loading ? (
        <div className="articles-empty-state">
          <p>Loading your articles...</p>
        </div>
      ) : filteredArticles.length === 0 ? (
        <div className="articles-empty-state">
          <FileText size={36} strokeWidth={1.4} />
          <h3>
            {articles.length === 0
              ? 'Your writing starts here.'
              : 'No matching articles.'}
          </h3>
          <p>
            {articles.length === 0
              ? 'You have not created any articles yet. Start a new article whenever you are ready.'
              : 'Try changing your search or filters.'}
          </p>

          {articles.length === 0 && (
            <button
              className="articles-empty-button"
              onClick={() => void handleCreateArticle()}
              disabled={creating}
            >
              <Plus size={17} />
              Create your first article
            </button>
          )}
        </div>
      ) : (
        <div className="articles-list">
          {filteredArticles.map((article) => (
            <button
              type="button"
              className="article-card"
              key={article.id}
              onClick={() =>
                navigate(`/dashboard/articles/${article.id}`)
              }
            >
              <div className="article-card-icon">
                <FileText size={21} strokeWidth={1.6} />
              </div>

              <div className="article-card-content">
                <h3>{article.title || 'Untitled'}</h3>
                <p>Updated {formatDate(article.updated_at)}</p>
              </div>

              <span
                className={`article-status article-status-${article.status}`}
              >
                {article.status}
              </span>
            </button>
          ))}
        </div>
      )}
    </section>
  )
}

export default Articles
