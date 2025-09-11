<script setup lang="ts">
import { ref, watch } from 'vue'

interface Props {
  search: string
  sortBy: 'title' | 'points' | 'hn_created_at' | 'created_at'
  sortDir: 'asc' | 'desc'
  selectedCount: number
}

interface Emits {
  (e: 'update:search', value: string): void
  (e: 'update:sortBy', value: 'title' | 'points' | 'hn_created_at' | 'created_at'): void
  (e: 'update:sortDir', value: 'asc' | 'desc'): void
  (e: 'bulk-delete'): void
}

const props = defineProps<Props>()
const emit = defineEmits<Emits>()

const localSearch = ref(props.search)

watch(localSearch, (value) => {
  emit('update:search', value)
})
</script>

<template>
  <section class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
    <div class="flex flex-col lg:flex-row gap-4 lg:items-center lg:justify-between">
      <!-- Search Input -->
      <div class="relative flex-1 max-w-md">
        <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
          <svg class="h-5 w-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
          </svg>
        </div>
        <input 
          v-model="localSearch"
          type="text" 
          placeholder="Search articles by title..." 
          class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200 bg-gray-50/50" 
        />
      </div>

      <!-- Controls -->
      <div class="flex flex-wrap gap-3 items-center">
        <!-- Sort Controls -->
        <div class="flex items-center gap-2">
          <label class="text-sm font-medium text-gray-700 whitespace-nowrap">Sort by</label>
          <select 
            :value="sortBy"
            @change="emit('update:sortBy', ($event.target as HTMLSelectElement).value as any)"
            class="rounded-lg border border-gray-200 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200 bg-white"
          >
            <option value="title">Title</option>
            <option value="points">Points</option>
            <option value="hn_created_at">HN Date</option>
            <option value="created_at">Added</option>
          </select>
        </div>

        <div class="flex items-center gap-2">
          <label class="text-sm font-medium text-gray-700 whitespace-nowrap">Order</label>
          <select 
            :value="sortDir"
            @change="emit('update:sortDir', ($event.target as HTMLSelectElement).value as any)"
            class="rounded-lg border border-gray-200 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200 bg-white"
          >
            <option value="asc">Ascending</option>
            <option value="desc">Descending</option>
          </select>
        </div>

        <!-- Bulk Delete Button -->
        <button 
          @click="$emit('bulk-delete')" 
          :disabled="selectedCount === 0" 
          class="inline-flex items-center px-4 py-2 text-sm font-medium text-white bg-gradient-to-r from-red-500 to-red-600 rounded-lg hover:from-red-600 hover:to-red-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 transform hover:scale-[1.02] active:scale-[0.98] shadow-sm hover:shadow-md"
        >
          <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
          </svg>
          <span>Delete Selected</span>
          <span v-if="selectedCount > 0" class="ml-2 inline-flex items-center justify-center w-5 h-5 text-xs font-bold text-red-600 bg-white rounded-full">
            {{ selectedCount }}
          </span>
        </button>
      </div>
    </div>
  </section>
</template>

<style scoped></style>
