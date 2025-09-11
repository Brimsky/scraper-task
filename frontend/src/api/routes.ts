import { api, unwrap, type NormalizedError } from './api'
import type {
	ApiResponse,
	User,
	AuthLoginRequest,
	AuthLoginResponse,
	Article,
	PaginationParams,
	Paginated,
	PaginationMeta,
	ArticleQuery,
	Stats,
} from '../types'

export async function login(payload: AuthLoginRequest): Promise<AuthLoginResponse> {
	try {
		const { data } = await api.post<ApiResponse<AuthLoginResponse>>(
			'/auth/login',
			payload
		)
		return unwrap<AuthLoginResponse>(data)
	} catch (error) {
		throw error as NormalizedError
	}
}

export async function logout(): Promise<void> {
	await api.post('/auth/logout')
}

export async function fetchUser(): Promise<User> {
	const { data } = await api.get<ApiResponse<{ user: User }>>('/auth/user')
	const unwrapped = unwrap(data)
	return unwrapped.user
}

export async function fetchArticles(
	params: PaginationParams & ArticleQuery
): Promise<Paginated<Article>> {
	const backendParams = {
		page: params.page,
		per_page: params.per_page,
		search: params.search,
		sort_by: params.sort_by,
		sort_order: params.sort_dir,
	}
	
	const { data } = await api.get<ApiResponse<{
		articles: Article[]
		pagination: PaginationMeta
	}>>('/articles', { params: backendParams })
	
	const unwrapped = unwrap(data)
	return {
		items: unwrapped.articles,
		meta: unwrapped.pagination
	}
}

export async function fetchArticle(id: number): Promise<Article> {
	const { data } = await api.get<ApiResponse<Article>>(`/articles/${id}`)
	return unwrap<Article>(data)
}

export async function deleteArticle(id: number): Promise<void> {
	await api.delete(`/articles/${id}`)
}

export async function bulkDeleteArticles(articleIds: number[]): Promise<void> {
	await api.post('/articles/bulk-delete', { article_ids: articleIds })
}

export async function fetchStats(): Promise<Stats> {
	const { data } = await api.get<ApiResponse<{
		stats: {
			total_articles: number
			total_deleted: number
			average_points: number
			max_points: number
			latest_scrape: string | null
		}
	}>>('/articles/stats')
	
	const unwrapped = unwrap(data)
	return {
		total: unwrapped.stats.total_articles,
		today: 0,
		thisWeek: 0,
		thisMonth: 0,
		deleted: unwrapped.stats.total_deleted
	}
}


