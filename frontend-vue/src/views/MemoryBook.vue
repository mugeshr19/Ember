<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold text-center mb-8">Memory Book</h1>
    
    <div class="grid md:grid-cols-2 gap-6 mb-8">
      <div class="bg-white rounded-lg shadow-lg p-6">
        <h2 class="text-xl font-bold mb-4">Emotional Trends</h2>
        <canvas ref="emotionChart"></canvas>
      </div>
      
      <div class="bg-white rounded-lg shadow-lg p-6">
        <h2 class="text-xl font-bold mb-4">Common Themes</h2>
        <div v-for="theme in themes" :key="theme.name" class="mb-2">
          <div class="flex justify-between">
            <span>{{ theme.name }}</span>
            <span class="text-teal-600">{{ theme.count }}</span>
          </div>
          <div class="w-full bg-gray-200 rounded-full h-2">
            <div class="bg-teal-600 h-2 rounded-full" :style="{width: theme.percentage + '%'}"></div>
          </div>
        </div>
      </div>
    </div>
    
    <div class="bg-white rounded-lg shadow-lg p-6">
      <h2 class="text-xl font-bold mb-4">Recent Memories</h2>
      <div v-if="userStore.memories.length === 0" class="text-center text-gray-500 py-8">
        No memories saved yet. Start chatting to create your first memory.
      </div>
      
      <div v-for="memory in userStore.memories" :key="memory.id" 
           class="border-l-4 border-teal-500 pl-4 mb-6">
        <div class="flex justify-between items-start mb-2">
          <h3 class="font-bold text-lg">{{ memory.theme }}</h3>
          <span class="text-sm text-gray-500">{{ formatDate(memory.timestamp) }}</span>
        </div>
        <p class="text-gray-700 mb-2">{{ memory.incident }}</p>
        <div class="bg-teal-50 p-3 rounded">
          <p class="text-sm"><strong>Coping Strategy:</strong> {{ memory.coping }}</p>
        </div>
        <div class="mt-2">
          <span :class="getSentimentColor(memory.sentiment)" 
                class="px-2 py-1 rounded text-xs">
            {{ memory.sentiment }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useUserStore } from '../stores/user'
import { Chart, registerables } from 'chart.js'

Chart.register(...registerables)

const userStore = useUserStore()
const emotionChart = ref(null)

onMounted(async () => {
  await userStore.loadMemories()
  createEmotionChart()
})

const themes = computed(() => {
  const themeCount = {}
  userStore.memories.forEach(memory => {
    themeCount[memory.theme] = (themeCount[memory.theme] || 0) + 1
  })
  
  const total = userStore.memories.length
  return Object.entries(themeCount).map(([name, count]) => ({
    name,
    count,
    percentage: total > 0 ? (count / total) * 100 : 0
  })).sort((a, b) => b.count - a.count)
})

const createEmotionChart = () => {
  if (!emotionChart.value) return
  
  const ctx = emotionChart.value.getContext('2d')
  const sentimentData = userStore.memories.map(m => {
    const sentimentMap = { positive: 8, neutral: 5, negative: 2 }
    return sentimentMap[m.sentiment] || 5
  })
  
  const labels = userStore.memories.map((_, i) => `Entry ${userStore.memories.length - i}`)
  
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels.reverse(),
      datasets: [{
        label: 'Emotional State',
        data: sentimentData.reverse(),
        borderColor: '#0d9488',
        backgroundColor: 'rgba(13, 148, 136, 0.1)',
        tension: 0.4
      }]
    },
    options: {
      responsive: true,
      scales: {
        y: {
          beginAtZero: true,
          max: 10
        }
      }
    }
  })
}

const formatDate = (timestamp) => {
  return new Date(timestamp.seconds * 1000).toLocaleDateString()
}

const getSentimentColor = (sentiment) => {
  const colors = {
    positive: 'bg-green-100 text-green-800',
    neutral: 'bg-yellow-100 text-yellow-800',
    negative: 'bg-red-100 text-red-800'
  }
  return colors[sentiment] || colors.neutral
}
</script>