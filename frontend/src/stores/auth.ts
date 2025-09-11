import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { User } from '../types'
import { fetchUser, login as apiLogin, logout as apiLogout } from '../api/routes'

const TOKEN_KEY = 'auth_token'

export const useAuthStore = defineStore('auth', () => {
	const token = ref<string | null>(localStorage.getItem(TOKEN_KEY))
	const user = ref<User | null>(null)
	const isAuthenticated = computed(() => Boolean(token.value))

	function setToken(value: string | null) {
		token.value = value
		if (value) localStorage.setItem(TOKEN_KEY, value)
		else localStorage.removeItem(TOKEN_KEY)
	}

	async function fetchCurrentUser() {
		if (!token.value) return
		try {
			user.value = await fetchUser()
		} catch {
			user.value = null
			setToken(null)
		}
	}

	async function login(username: string, password: string) {
		const response = await apiLogin({ username, password })
		setToken(response.token)
		user.value = response.user
		return response.user
	}

	async function logout() {
		try { await apiLogout() } finally {
			setToken(null)
			user.value = null
		}
	}

	return { token, user, isAuthenticated, setToken, fetchCurrentUser, login, logout }
})


