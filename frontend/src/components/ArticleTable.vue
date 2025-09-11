<script setup lang="ts">
import { computed } from 'vue'
import type { Article, PaginationMeta } from '../types'

interface Props {
  articles: Article[]
  pagination: PaginationMeta
  loading: boolean
  selected: number[]
  error: string | null
}

interface Emits {
  (e: 'toggle-all', checked: boolean): void
  (e: 'toggle-one', id: number): void
  (e: 'delete', id: number): void
  (e: 'page-change', page: number): void
}

const props = defineProps<Props>()
const emit = defineEmits<Emits>()

const totalPages = computed(() => Math.max(1, Math.ceil(props.pagination.total / props.pagination.per_page)))

function handleToggleAll(ev: Event) {
  const checked = (ev.target as HTMLInputElement).checked
  emit('toggle-all', checked)
}

function handleToggleOne(id: number) {
  emit('toggle-one', id)
}

function handleDelete(id: number) {
  if (confirm('Delete this article?')) {
    emit('delete', id)
  }
}

function handlePageChange(newPage: number) {
  console.log('Page change requested:', newPage, 'Current page:', props.pagination.current_page, 'Total pages:', totalPages.value)
  emit('page-change', newPage)
}
</script>

<template>
  <section class="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
    <div class="overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gradient-to-r from-gray-50 to-gray-100">
          <tr>
            <th class="px-6 py-4">
              <input 
                type="checkbox" 
                @change="handleToggleAll" 
                :checked="selected.length === (articles?.length || 0) && (articles?.length || 0) > 0"
                class="w-4 h-4 text-blue-600 bg-gray-100 border-gray-300 rounded focus:ring-blue-500 focus:ring-2"
              />
            </th>
            <th class="px-6 py-4 text-left text-xs font-semibold text-gray-600 uppercase tracking-wider">Article Title</th>
            <th class="px-6 py-4 text-left text-xs font-semibold text-gray-600 uppercase tracking-wider">Points</th>
            <th class="px-6 py-4 text-left text-xs font-semibold text-gray-600 uppercase tracking-wider">HN Date</th>
            <th class="px-6 py-4 text-right text-xs font-semibold text-gray-600 uppercase tracking-wider">Actions</th>
          </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-100">
          <tr v-if="loading">
            <td colspan="5" class="px-6 py-12 text-center">
              <div class="flex flex-col items-center">
                <svg class="animate-spin h-8 w-8 text-blue-600 mb-2" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"></path>
                </svg>
                <p class="text-sm text-gray-500">Loading articles...</p>
              </div>
            </td>
          </tr>
          <tr v-else-if="!articles?.length">
            <td colspan="5" class="px-6 py-12 text-center">
              <div class="flex flex-col items-center">
                <svg class="h-12 w-12 text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                </svg>
                <p class="text-sm text-gray-500">No articles found</p>
              </div>
            </td>
          </tr>
          <tr v-for="article in (articles || [])" :key="article.id" class="hover:bg-gray-50/50 transition-colors duration-200">
            <td class="px-6 py-4">
              <input 
                type="checkbox" 
                :checked="selected.includes(article.id)" 
                @change="handleToggleOne(article.id)"
                class="w-4 h-4 text-blue-600 bg-gray-100 border-gray-300 rounded focus:ring-blue-500 focus:ring-2"
              />
            </td>
            <td class="px-6 py-4">
              <a 
                :href="article.link" 
                target="_blank" 
                class="text-blue-600 hover:text-blue-800 hover:underline font-medium transition-colors duration-200 line-clamp-2"
                :title="article.title"
              >
                {{ article.title }}
              </a>
            </td>
            <td class="px-6 py-4">
              <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                {{ article.points }}
              </span>
            </td>
            <td class="px-6 py-4 text-sm text-gray-600">
              {{ new Date(article.hn_created_at).toLocaleDateString() }}
            </td>
            <td class="px-6 py-4 text-right">
              <button 
                @click="handleDelete(article.id)" 
                class="inline-flex items-center px-3 py-1.5 text-sm font-medium text-red-700 bg-red-50 rounded-lg hover:bg-red-100 transition-colors duration-200"
              >
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
                </svg>
                Delete
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    
    <!-- Pagination -->
    <div class="flex items-center justify-between px-6 py-4 border-t border-gray-200 bg-gray-50/50">
      <div class="text-sm text-gray-600">
        Showing page {{ pagination.current_page }} of {{ totalPages }} 
        <span class="text-gray-400">({{ pagination.total }} total articles)</span>
      </div>
      <div class="flex items-center gap-2">
        <button 
          class="inline-flex items-center px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 hover:border-gray-400 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200" 
          :disabled="pagination.current_page <= 1" 
          @click="handlePageChange(pagination.current_page - 1)"
          type="button"
        >
          <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"></path>
          </svg>
          Previous
        </button>
        <button 
          class="inline-flex items-center px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 hover:border-gray-400 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200" 
          :disabled="pagination.current_page >= totalPages" 
          @click="handlePageChange(pagination.current_page + 1)"
          type="button"
        >
          Next
          <svg class="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
          </svg>
        </button>
      </div>
    </div>
    
    <!-- Error message -->
    <div v-if="error" class="px-6 py-4 bg-red-50 border-t border-red-200">
      <div class="flex items-center">
        <svg class="h-5 w-5 text-red-400 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
        </svg>
        <p class="text-sm text-red-600 font-medium">{{ error }}</p>
      </div>
    </div>
  </section>
</template>

<style scoped></style>
