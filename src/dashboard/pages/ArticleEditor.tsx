
import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import {
  Bold,
  Italic,
  Underline,
  Strikethrough,
  Heading1,
  Heading2,
  Heading3,
  Pilcrow,
  List,
  ListOrdered,
  Link as LinkIcon,
  Undo2,
  Redo2,
  Save,
  Eye,
  X,
} from 'lucide-react'

import { EditorContent, useEditor } from '@tiptap/react'
import StarterKit from '@tiptap/starter-kit'

import type { Article } from '../types/article'
import {
  getArticle,
  updateArticle,
} from '../services/articleService'

import {
  getCategories,
  getTags,
} from '../services/organizationService'

import type {
  Category,
  Tag,
} from '../services/organizationService'

import '../styles/article-editor.css'

function ArticleEditor() {
  const { id } = useParams()
  const navigate = useNavigate()

  const [article, setArticle] = useState<Article | null>(null)
  const [previewOpen, setPreviewOpen] = useState(false)
  const [categories, setCategories] = useState<Category[]>([])
  const [tags, setTags] = useState<Tag[]>([])

  const [title, setTitle] = useState('')
  const [content, setContent] = useState('')
  const [status, setStatus] = useState('draft')
  const [categoryId, setCategoryId] = useState<number | null>(null)
  const [selectedTagIds, setSelectedTagIds] = useState<number[]>([])

  const [loading, setLoading] = useState(true)
  const [ready, setReady] = useState(false)
  const [saving, setSaving] = useState(false)
  const [isDirty, setIsDirty] = useState(false)
  const [saveStatus, setSaveStatus] = useState('Saved')
  const [error, setError] = useState('')
  const [wordCount, setWordCount] = useState(0)
  const [characterCount, setCharacterCount] = useState(0)

  const loadingContent = useRef(false)
  const savingRef = useRef(false)
  const editVersion = useRef(0)

  const editor = useEditor({
    extensions: [
      StarterKit.configure({
        heading: { levels: [1, 2, 3] },
      }),
    ],
    content: '',
    immediatelyRender: false,
    onUpdate: ({ editor }) => {
      if (loadingContent.current) return

      const html = editor.getHTML()
      const text = editor.getText()

      setContent(html)
      setWordCount(text.trim() ? text.trim().split(/\s+/).length : 0)
      setCharacterCount(text.length)
      setIsDirty(true)
      setSaveStatus('Unsaved changes')
      editVersion.current += 1
    },
  })

  useEffect(() => {
    async function loadData() {
      if (!id) {
        setError('Article ID is missing.')
        setLoading(false)
        return
      }

      try {
        const [articleData, categoryData, tagData] =
          await Promise.all([
            getArticle(Number(id)),
            getCategories(),
            getTags(),
          ])

        setArticle(articleData)
        setCategories(categoryData)
        setTags(tagData)

        setTitle(articleData.title)
        setStatus(articleData.status)
        setCategoryId(articleData.category_id)
        setSelectedTagIds(articleData.tag_ids ?? [])
      } catch (error) {
        setError(
          error instanceof Error
            ? error.message
            : 'Unable to load this article.',
        )
      } finally {
        setLoading(false)
      }
    }

    void loadData()
  }, [id])

  useEffect(() => {
    if (!article || !editor) return

    loadingContent.current = true

    const savedContent = article.content || '<p></p>'

    editor.commands.setContent(savedContent)
    setContent(savedContent)

    const text = editor.getText()

    setWordCount(
      text.trim() ? text.trim().split(/\s+/).length : 0,
    )
    setCharacterCount(text.length)

    loadingContent.current = false
    setReady(true)
  }, [article, editor])

  const handleSave = useCallback(async () => {
    if (!article || !editor || savingRef.current) return

    savingRef.current = true
    setSaving(true)
    setSaveStatus('Saving...')
    setError('')

    const versionBeingSaved = editVersion.current

    try {
      await updateArticle(article.id, {
  title,
  content,
  status,
  category_id: categoryId,
  tag_ids: selectedTagIds,
})
      if (editVersion.current === versionBeingSaved) {
        setIsDirty(false)
        setSaveStatus('Saved')
      } else {
        setSaveStatus('Unsaved changes')
      }
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : 'Unable to save your article.',
      )
      setSaveStatus('Save failed')
    } finally {
      savingRef.current = false
      setSaving(false)
    }
  }, [
    article,
    editor,
    title,
    content,
    status,
    categoryId,
    selectedTagIds,
  ])

  useEffect(() => {
    if (!ready || !isDirty || saving) return

    const timeout = window.setTimeout(() => {
      void handleSave()
    }, 1500)

    return () => window.clearTimeout(timeout)
  }, [ready, isDirty, saving, title, content, categoryId, selectedTagIds, handleSave])

  function handleLink() {
    if (!editor) return

    const previousUrl = editor.getAttributes('link').href
    const url = window.prompt('Enter the link URL:', previousUrl)

    if (url === null) return

    if (url.trim() === '') {
      editor.chain().focus().unsetLink().run()
      return
    }

    editor.chain().focus().setLink({ href: url }).run()
  }

  function handleTagChange(tagId: number, checked: boolean) {
    setSelectedTagIds((current) => {
      if (checked) {
        return [...current, tagId]
      }

      return current.filter((id) => id !== tagId)
    })

    setIsDirty(true)
    setSaveStatus('Unsaved changes')
    editVersion.current += 1
  }

  if (loading || !editor) {
    return <p>Loading your article...</p>
  }

  if (error && !article) {
    return (
      <section className="article-editor-page">
        <p className="article-editor-error">{error}</p>
        <Link to="/dashboard/articles">Return to articles</Link>
      </section>
    )
  }

  return (
  <section className="article-editor-page">
    <div className="article-editor-header">
      <button
        className="article-editor-back"
        onClick={() => navigate('/dashboard/articles')}
      >
        Back to articles
      </button>

      <div className="article-editor-actions">
        <select
          className="article-editor-status-select"
          value={status}
          onChange={(event) => {
            setStatus(event.target.value)
            setIsDirty(true)
            setSaveStatus('Unsaved changes')
            editVersion.current += 1
          }}
          aria-label="Article status"
        >
          <option value="draft">Draft</option>
          <option value="published">Published</option>
          <option value="archived">Archived</option>
        </select>

        <span className="editor-save-status" role="status">
          {saveStatus}
        </span>

        <button
          className="article-editor-preview"
          onClick={() => setPreviewOpen(true)}
          type="button"
        >
          <Eye size={16} />
          Preview
        </button>

        <button
          className="article-editor-save"
          onClick={() => void handleSave()}
          disabled={saving || !isDirty}
        >
          <Save size={17} />
          {saving ? 'Saving...' : 'Save'}
        </button>
      </div>
    </div>

      {error && (
        <p className="article-editor-error" role="alert">
          {error}
        </p>
      )}

      <div className="article-editor-document">
        <input
          className="article-editor-title"
          type="text"
          value={title}
          onChange={(event) => {
            setTitle(event.target.value)
            setIsDirty(true)
            setSaveStatus('Unsaved changes')
            editVersion.current += 1
          }}
          placeholder="Article title"
          maxLength={200}
        />

        <div className="article-organization-fields">
          <div className="article-category-field">
            <label htmlFor="article-category">Category</label>

            <select
              id="article-category"
              value={categoryId ?? ''}
              onChange={(event) => {
                setCategoryId(
                  event.target.value
                    ? Number(event.target.value)
                    : null,
                )
                setIsDirty(true)
                setSaveStatus('Unsaved changes')
                editVersion.current += 1
              }}
            >
              <option value="">No category</option>

              {categories.map((category) => (
                <option key={category.id} value={category.id}>
                  {category.name}
                </option>
              ))}
            </select>
          </div>

          <div className="article-tags-field">
            <label>Tags</label>

            {tags.length === 0 ? (
              <p className="article-no-tags">
                No tags available. Create tags in the Tags section.
              </p>
            ) : (
              <div className="article-tag-options">
                {tags.map((tag) => (
                  <label
                    className="article-tag-option"
                    key={tag.id}
                  >
                    <input
                      type="checkbox"
                      checked={selectedTagIds.includes(tag.id)}
                      onChange={(event) =>
                        handleTagChange(
                          tag.id,
                          event.target.checked,
                        )
                      }
                    />

                    <span>{tag.name}</span>
                  </label>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="editor-toolbar">
          <div className="editor-toolbar-group">
            <button
              type="button"
              title="Paragraph"
              onClick={() =>
                editor.chain().focus().setParagraph().run()
              }
            >
              <Pilcrow size={18} />
            </button>

            <button
              type="button"
              title="Heading 1"
              onClick={() =>
                editor.chain().focus().toggleHeading({ level: 1 }).run()
              }
            >
              <Heading1 size={18} />
            </button>

            <button
              type="button"
              title="Heading 2"
              onClick={() =>
                editor.chain().focus().toggleHeading({ level: 2 }).run()
              }
            >
              <Heading2 size={18} />
            </button>

            <button
              type="button"
              title="Heading 3"
              onClick={() =>
                editor.chain().focus().toggleHeading({ level: 3 }).run()
              }
            >
              <Heading3 size={18} />
            </button>
          </div>

          <div className="editor-toolbar-group">
            <button
              type="button"
              title="Bold"
              onClick={() => editor.chain().focus().toggleBold().run()}
            >
              <Bold size={18} />
            </button>

            <button
              type="button"
              title="Italic"
              onClick={() => editor.chain().focus().toggleItalic().run()}
            >
              <Italic size={18} />
            </button>

            <button
              type="button"
              title="Underline"
              onClick={() => editor.chain().focus().toggleUnderline().run()}
            >
              <Underline size={18} />
            </button>

            <button
              type="button"
              title="Strikethrough"
              onClick={() => editor.chain().focus().toggleStrike().run()}
            >
              <Strikethrough size={18} />
            </button>
          </div>

          <div className="editor-toolbar-group">
            <button
              type="button"
              title="Bullet list"
              onClick={() =>
                editor.chain().focus().toggleBulletList().run()
              }
            >
              <List size={18} />
            </button>

            <button
              type="button"
              title="Numbered list"
              onClick={() =>
                editor.chain().focus().toggleOrderedList().run()
              }
            >
              <ListOrdered size={18} />
            </button>

            <button
              type="button"
              title="Insert link"
              onClick={handleLink}
            >
              <LinkIcon size={18} />
            </button>
          </div>

          <div className="editor-toolbar-group">
            <button
              type="button"
              title="Undo"
              disabled={!editor.can().undo()}
              onClick={() => editor.chain().focus().undo().run()}
            >
              <Undo2 size={18} />
            </button>

            <button
              type="button"
              title="Redo"
              disabled={!editor.can().redo()}
              onClick={() => editor.chain().focus().redo().run()}
            >
              <Redo2 size={18} />
            </button>
          </div>
        </div>

        <EditorContent
          editor={editor}
          className="article-editor-content"
        />

        <div className="editor-word-count">
          <span>{wordCount} words</span>
          <span>{characterCount} characters</span>
        </div>
      </div>
          {previewOpen && (
        <div
          className="article-preview-overlay"
          onClick={() => setPreviewOpen(false)}
        >
          <div
            className="article-preview-modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="article-preview-title"
            onClick={(event) => event.stopPropagation()}
          >
            <div className="article-preview-header">
              <span className="article-preview-label">
                Article Preview
              </span>

              <button
                className="article-preview-close"
                onClick={() => setPreviewOpen(false)}
                aria-label="Close preview"
                type="button"
              >
                <X size={20} />
              </button>
            </div>

            <h1
              className="article-preview-title"
              id="article-preview-title"
            >
              {title.trim() || 'Untitled Article'}
            </h1>

            <div
              className="article-preview-content"
              dangerouslySetInnerHTML={{
                __html: content || '<p>Start writing your article...</p>',
              }}
            />
          </div>
        </div>
      )}

    </section>
  )
}

export default ArticleEditor
