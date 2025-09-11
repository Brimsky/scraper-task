export interface ApiResponse<T> {
	success: boolean
	message: string
	data: T | null
}

export interface User {
	id: number
	username: string
	email: string
	created_at?: string
}

export interface Article {
	id: number
	title: string
	link: string
	points: number
	hn_created_at: string
	hn_id: string
	is_deleted: boolean
	created_at: string
	updated_at: string
}

export interface Stats {
	total: number
	today: number
	thisWeek: number
	thisMonth: number
	deleted: number
}

export interface PaginationMeta {
	current_page: number
	per_page: number
	total: number
	last_page: number
}

export interface Paginated<TItem> {
	items: TItem[]
	meta: PaginationMeta
}

export interface PaginationParams {
	page?: number
	per_page?: number
}

export type SortField = 'title' | 'points' | 'hn_created_at' | 'created_at'
export type SortDirection = 'asc' | 'desc'

export interface ArticleQuery {
	search?: string
	sort_by?: SortField
	sort_dir?: SortDirection
}

export interface AuthLoginRequest {
	username: string
	password: string
}

export interface AuthLoginResponse {
	user: User
	token: string
	token_type: string
}


