<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { fetchArticles, fetchStats, deleteArticle, bulkDeleteArticles } from '../api/routes'
import type { Article, Stats, PaginationMeta } from '../types'
import StatsCards from '../components/StatsCards.vue'
import DashboardHeader from '../components/DashboardHeader.vue'
import SearchControls from '../components/SearchControls.vue'
import ArticleTable from '../components/ArticleTable.vue'

const auth = useAuthStore()
const router = useRouter()

const stats = ref<Stats | null>(null)
const articles = ref<Article[]>([])
const pagination = ref<PaginationMeta>({
  current_page: 1,
  per_page: 10,
  total: 0,
  last_page: 1
})
const search = ref('')
const sortBy = ref<'title' | 'points' | 'hn_created_at' | 'created_at'>('hn_created_at')
const sortDir = ref<'asc' | 'desc'>('desc')
const loading = ref(false)
const tableLoading = ref(false)
const selected = ref<number[]>([])
const error = ref<string | null>(null)

async function loadStats() {
  try {
    const data = await fetchStats()
    stats.value = data
  } catch (e: any) {
  }
}

async function loadArticles() {
  tableLoading.value = true
  error.value = null
  try {
    const params = {
      page: pagination.value.current_page,
      per_page: pagination.value.per_page,
      search: search.value || undefined,
      sort_by: sortBy.value,
      sort_dir: sortDir.value,
    }
    
    const res = await fetchArticles(params)
    
    articles.value = res.items || []
    pagination.value = res.meta
    selected.value = []
  } catch (e: any) {
    error.value = e?.message || 'Failed to load articles'
    articles.value = []
    pagination.value.total = 0
  } finally {
    tableLoading.value = false
  }
}

function handleToggleAll(checked: boolean) {
  selected.value = checked ? (articles.value || []).map(a => a.id) : []
}

function handleToggleOne(id: number) {
  if (selected.value.includes(id)) selected.value = selected.value.filter(x => x !== id)
  else selected.value = [...selected.value, id]
}

async function handleDelete(id: number) {
  await deleteArticle(id)
  await loadArticles()
}

async function handleBulkDelete() {
  if (!selected.value.length) return
  await bulkDeleteArticles(selected.value)
  await loadArticles()
}

async function handleLogout() {
  await auth.logout()
  router.replace('/login')
}

function handlePageChange(newPage: number) {
  console.log('Dashboard received page change:', newPage, 'Current page:', pagination.value.current_page)
  pagination.value.current_page = newPage
  loadArticles()
}

function handleSearchChange(value: string) {
  search.value = value
  pagination.value.current_page = 1
  loadArticles()
}

function handleSortByChange(value: 'title' | 'points' | 'hn_created_at' | 'created_at') {
  sortBy.value = value
  loadArticles()
}

function handleSortDirChange(value: 'asc' | 'desc') {
  sortDir.value = value
  loadArticles()
}

onMounted(async () => {
  loading.value = true
  await Promise.all([loadStats(), loadArticles()])
  loading.value = false
})
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-50 via-blue-50/30 to-indigo-50/30">
    <DashboardHeader 
      :user="auth.user" 
      @logout="handleLogout" 
    />

    <main class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <!-- Stats -->
      <StatsCards :stats="stats" :loading="loading" />

      <!-- Search Controls -->
      <SearchControls
        v-model:search="search"
        v-model:sort-by="sortBy"
        v-model:sort-dir="sortDir"
        :selected-count="selected.length"
        @bulk-delete="handleBulkDelete"
        @update:search="handleSearchChange"
        @update:sort-by="handleSortByChange"
        @update:sort-dir="handleSortDirChange"
      />

      <!-- Articles Table -->
      <ArticleTable
        :articles="articles"
        :pagination="pagination"
        :loading="tableLoading"
        :selected="selected"
        :error="error"
        @toggle-all="handleToggleAll"
        @toggle-one="handleToggleOne"
        @delete="handleDelete"
        @page-change="handlePageChange"
      />
    </main>
  </div>
</template>

<style scoped></style>


