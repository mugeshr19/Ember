<template>
  <div class="container mx-auto px-4 py-8 max-w-2xl">
    <h1 class="text-3xl font-bold text-center mb-8">Soothing Space</h1>
    
    <div class="bg-white rounded-lg shadow-lg p-6 mb-6">
      <h2 class="text-xl font-bold mb-4">How are you feeling right now?</h2>
      <textarea v-model="currentFeeling" 
                placeholder="Describe your current emotional state..."
                class="w-full p-3 border rounded h-24 mb-4"></textarea>
      <button @click="getSoothingContent" :disabled="!currentFeeling.trim() || isLoading"
              class="bg-teal-600 text-white px-6 py-3 rounded hover:bg-teal-700 disabled:opacity-50">
        {{ isLoading ? 'Analyzing...' : 'Get Personalized Soothing' }}
      </button>
    </div>
    
    <div v-if="soothingContent" class="space-y-6">
      <div class="bg-gradient-to-r from-teal-50 to-blue-50 rounded-lg p-6">
        <h3 class="text-lg font-bold mb-3">🎵 Music Recommendation</h3>
        <p class="mb-2">{{ soothingContent.music.description }}</p>
        <div class="flex flex-wrap gap-2">
          <span v-for="genre in soothingContent.music.genres" :key="genre"
                class="bg-teal-100 text-teal-800 px-3 py-1 rounded-full text-sm">
            {{ genre }}
          </span>
        </div>
      </div>
      
      <div class="bg-gradient-to-r from-green-50 to-teal-50 rounded-lg p-6">
        <h3 class="text-lg font-bold mb-3">🧘 Mindfulness Activity</h3>
        <p class="mb-3">{{ soothingContent.activity.description }}</p>
        <div class="bg-white p-4 rounded border-l-4 border-green-500">
          <p class="text-sm">{{ soothingContent.activity.instructions }}</p>
        </div>
      </div>
      
      <div class="bg-gradient-to-r from-purple-50 to-pink-50 rounded-lg p-6">
        <h3 class="text-lg font-bold mb-3">💭 Reflection Prompt</h3>
        <p class="italic">{{ soothingContent.reflection }}</p>
      </div>
      
      <div class="bg-gradient-to-r from-yellow-50 to-orange-50 rounded-lg p-6">
        <h3 class="text-lg font-bold mb-3">🌱 Gentle Reminder</h3>
        <p class="text-center text-lg font-medium">{{ soothingContent.affirmation }}</p>
      </div>
    </div>
    
    <div v-if="soothingContent" class="mt-6 text-center">
      <button @click="saveSoothingSession" 
              class="bg-gray-600 text-white px-4 py-2 rounded hover:bg-gray-700">
        Save This Session
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useUserStore } from '../stores/user'
import { chatService } from '../services/api'

const userStore = useUserStore()
const currentFeeling = ref('')
const soothingContent = ref(null)
const isLoading = ref(false)

const getSoothingContent = async () => {
  if (!currentFeeling.value.trim()) return
  
  isLoading.value = true
  
  try {
    const sentimentResult = await chatService.analyzeSentiment(currentFeeling.value)
    const content = await chatService.getSoothingContent(
      sentimentResult.sentiment,
      userStore.profile?.interests || []
    )
    soothingContent.value = content
  } catch (error) {
    alert('Failed to get soothing content. Please try again.')
  }
  
  isLoading.value = false
}

const saveSoothingSession = async () => {
  try {
    await userStore.saveMemory(
      currentFeeling.value,
      'Soothing Session',
      `Music: ${soothingContent.value.music.description}. Activity: ${soothingContent.value.activity.description}`,
      'positive'
    )
    alert('Soothing session saved to Memory Book')
  } catch (error) {
    alert('Failed to save session')
  }
}
</script>