import axios, { type AxiosError, type AxiosInstance } from 'axios'
import { useAuthStore } from '../stores/auth'
import type { ApiResponse } from '../types'

const baseURL = import.meta.env.VITE_API_URL || '/api'

export const api: AxiosInstance = axios.create({
	baseURL,
	headers: {
		'Content-Type': 'application/json',
		Accept: 'application/json',
	},
})

api.interceptors.request.use(async (config) => {
	const auth = useAuthStore()
	if (auth.token) {
		config.headers = config.headers || {}
		config.headers.Authorization = `Bearer ${auth.token}`
	}
	return config
})

api.interceptors.response.use(
	(response) => response,
	(error: AxiosError<ApiResponse<unknown>>) => {
		const status = error.response?.status
		if (status === 401 || status === 403) {
			const auth = useAuthStore()
			auth.logout()
		}
		return Promise.reject(normalizeError(error))
	}
)

export type NormalizedError = {
	status?: number
	message: string
	errors?: Record<string, string[] | string>
}

export function normalizeError(error: unknown): NormalizedError {
	if (axios.isAxiosError(error)) {
		const status = error.response?.status
		const data = error.response?.data as ApiResponse<unknown> | undefined
		const message =
			(data && typeof data.message === 'string' && data.message) ||
			error.message ||
			'Unexpected error occurred'
		const errors = (data as any)?.errors
		return { status, message, errors }
	}
	return { message: 'Unexpected error occurred' }
}

export function unwrap<T>(response: ApiResponse<T>): T {
	if (response.success) return response.data as T
	throw { status: undefined, message: response.message } satisfies NormalizedError
}


