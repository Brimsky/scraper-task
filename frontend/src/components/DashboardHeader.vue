<script setup lang="ts">
import type { User } from '../types'

interface Props {
  user: User | null
}

interface Emits {
  (e: 'logout'): void
}

defineProps<Props>()
defineEmits<Emits>()
</script>

<template>
  <header class="bg-white/95 backdrop-blur-sm border-b border-gray-200/50 shadow-sm">
    <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        <!-- Logo and Brand -->
        <div class="flex items-center space-x-4">
          <div class="flex items-center space-x-3">
            <div class="flex items-center justify-center w-10 h-10 bg-gradient-to-br from-blue-600 to-purple-600 rounded-xl">
              <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
              </svg>
            </div>
            <div>
              <h1 class="text-xl font-bold bg-gradient-to-r from-gray-900 to-gray-600 bg-clip-text text-transparent">Article Scraper</h1>
              <p class="text-xs text-gray-500 -mt-1">Dashboard</p>
            </div>
          </div>
        </div>

        <!-- User Section -->
        <div class="flex items-center space-x-4">
          <!-- User Profile -->
          <div v-if="user" class="flex items-center space-x-3">
            <div class="flex items-center space-x-2 px-3 py-2 bg-gray-50 rounded-lg">
              <div class="flex items-center justify-center w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full">
                <span class="text-sm font-semibold text-white">{{ user.username.charAt(0).toUpperCase() }}</span>
              </div>
              <div class="hidden sm:block">
                <p class="text-sm font-medium text-gray-900">{{ user.username }}</p>
                <p class="text-xs text-gray-500">Administrator</p>
              </div>
            </div>
          </div>

          <!-- Logout Button -->
          <button 
            @click="$emit('logout')" 
            class="inline-flex items-center px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 hover:border-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200"
          >
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
            </svg>
            <span class="hidden sm:inline">Logout</span>
          </button>
        </div>
      </div>
    </div>
  </header>
</template>

<style scoped></style>
