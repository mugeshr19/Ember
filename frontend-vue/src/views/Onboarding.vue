<template>
  <div class="container mx-auto px-4 py-8 max-w-2xl">
    <h1 class="text-3xl font-bold text-center mb-8">Complete Your Profile</h1>
    
    <form @submit.prevent="saveProfile" class="bg-white rounded-lg shadow-lg p-6">
      <div class="mb-4">
        <label class="block text-gray-700 text-sm font-bold mb-2">Age</label>
        <input v-model="profile.age" type="number" min="13" max="100" class="w-full p-3 border rounded" required>
      </div>
      
      <div class="mb-4">
        <label class="block text-gray-700 text-sm font-bold mb-2">Location (City, State)</label>
        <input v-model="profile.location" type="text" class="w-full p-3 border rounded" required>
      </div>
      
      <div class="mb-4">
        <label class="block text-gray-700 text-sm font-bold mb-2">Interests (comma separated)</label>
        <input v-model="profile.interests" type="text" placeholder="music, reading, sports" class="w-full p-3 border rounded" required>
      </div>
      
      <div class="mb-4">
        <label class="block text-gray-700 text-sm font-bold mb-2">Current Emotional State (1-10)</label>
        <input v-model="profile.emotionalBaseline" type="range" min="1" max="10" class="w-full">
        <div class="text-center text-sm text-gray-600">{{ profile.emotionalBaseline }}/10</div>
      </div>
      
      <div class="mb-4">
        <label class="block text-gray-700 text-sm font-bold mb-2">Preferred Language</label>
        <select v-model="profile.language" class="w-full p-3 border rounded">
          <option value="en">English</option>
          <option value="hi">हिंदी (Hindi)</option>
        </select>
      </div>
      
      <div class="mb-6">
        <label class="flex items-center">
          <input v-model="profile.agreedToTerms" type="checkbox" class="mr-2" required>
          <span class="text-sm">I understand EMBER provides guidance, not therapy or diagnosis</span>
        </label>
      </div>
      
      <button type="submit" class="w-full bg-teal-600 text-white p-3 rounded hover:bg-teal-700">
        Complete Setup
      </button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

const profile = ref({
  age: '',
  location: '',
  interests: '',
  emotionalBaseline: 5,
  language: 'en',
  agreedToTerms: false
})

const saveProfile = async () => {
  try {
    await userStore.createProfile({
      ...profile.value,
      interests: profile.value.interests.split(',').map(i => i.trim())
    })
    router.push('/chat')
  } catch (error) {
    alert('Failed to save profile: ' + error.message)
  }
}
</script>