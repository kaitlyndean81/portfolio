
import type {
  Article,
  ArticleCreate,
  ArticleUpdate,
} from '../types/article'

const API_URL = 'http://127.0.0.1:8000/articles'

async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const error = await response.json().catch(() => null)

    throw new Error(
      error?.detail ?? `Request failed: ${response.status}`,
    )
  }

  if (response.status === 204) {
    return undefined as T
  }

  return response.json() as Promise<T>
}

export async function getArticles(): Promise<Article[]> {
  const response = await fetch(`${API_URL}/`)

  return handleResponse<Article[]>(response)
}

export async function getArticle(id: number): Promise<Article> {
  const response = await fetch(`${API_URL}/${id}`)

  return handleResponse<Article>(response)
}

export async function createArticle(
  article: ArticleCreate,
): Promise<Article> {
  const response = await fetch(`${API_URL}/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(article),
  })

  return handleResponse<Article>(response)
}

export async function updateArticle(
  id: number,
  article: ArticleUpdate,
): Promise<Article> {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(article),
  })

  return handleResponse<Article>(response)
}

export async function deleteArticle(id: number): Promise<void> {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'DELETE',
  })

  await handleResponse<void>(response)
}

export async function getTrashedArticles(): Promise<Article[]> {
  const response = await fetch(`${API_URL}/trash`)

  return handleResponse<Article[]>(response)
}

export async function restoreArticle(id: number): Promise<Article> {
  const response = await fetch(`${API_URL}/${id}/restore`, {
    method: 'POST',
  })

  return handleResponse<Article>(response)
}

export async function permanentlyDeleteArticle(
  id: number,
): Promise<void> {
  const response = await fetch(`${API_URL}/${id}/permanent`, {
    method: 'DELETE',
  })

  await handleResponse<void>(response)
}
