
const API_URL = 'http://127.0.0.1:8000'

export interface Category {
  id: number
  name: string
  description: string | null
}

export interface Tag {
  id: number
  name: string
}

async function request<T>(
  url: string,
  options?: RequestInit,
): Promise<T> {
  const response = await fetch(url, options)

  if (!response.ok) {
    const error = await response.json().catch(() => null)
    throw new Error(error?.detail ?? 'Request failed.')
  }

  if (response.status === 204) {
    return undefined as T
  }

  return response.json() as Promise<T>
}

export function getCategories() {
  return request<Category[]>(`${API_URL}/categories/`)
}

export function createCategory(data: {
  name: string
  description?: string | null
}) {
  return request<Category>(`${API_URL}/categories/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
}

export function updateCategory(
  id: number,
  data: { name?: string; description?: string | null },
) {
  return request<Category>(`${API_URL}/categories/${id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
}

export function deleteCategory(id: number) {
  return request<void>(`${API_URL}/categories/${id}`, {
    method: 'DELETE',
  })
}

export function getTags() {
  return request<Tag[]>(`${API_URL}/tags/`)
}

export function createTag(data: { name: string }) {
  return request<Tag>(`${API_URL}/tags/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
}

export function updateTag(id: number, data: { name: string }) {
  return request<Tag>(`${API_URL}/tags/${id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
}

export function deleteTag(id: number) {
  return request<void>(`${API_URL}/tags/${id}`, {
    method: 'DELETE',
  })
}
