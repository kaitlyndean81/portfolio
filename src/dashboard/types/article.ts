
export interface Article {
  id: number
  title: string
  content: string
  excerpt: string | null
  status: string
  category_id: number | null
  tag_ids: number[]
  published_at: string | null
  created_at: string
  updated_at: string
  deleted_at: string | null
}

export interface ArticleCreate {
  title: string
  content: string
  excerpt?: string | null
  status: string
  category_id?: number | null
  tag_ids?: number[]
}

export interface ArticleUpdate {
  title?: string | null
  content?: string | null
  excerpt?: string | null
  status?: string | null
  category_id?: number | null
  tag_ids?: number[] | null
}
