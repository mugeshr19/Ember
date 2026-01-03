<template>
  <div class="container mx-auto px-4 py-8">
    <div class="text-center mb-12">
      <h1 class="text-4xl font-bold text-teal-800 mb-4">🔥 EMBER</h1>
      <p class="text-xl text-gray-600 mb-2">In chaos, EMBER shares burdens for clarity and strength</p>
      <p class="text-lg text-teal-600">Emerge resilient survivor—not reliant</p>
    </div>
    
    <div v-if="!userStore.user" class="max-w-md mx-auto bg-white rounded-lg shadow-lg p-6">
      <div v-if="!showRegister">
        <h2 class="text-2xl font-bold mb-4">Login</h2>
        <form @submit.prevent="login">
          <input v-model="email" type="email" placeholder="Email" class="w-full p-3 border rounded mb-3" required>
          <input v-model="password" type="password" placeholder="Password" class="w-full p-3 border rounded mb-4" required>
          <button type="submit" class="w-full bg-teal-600 text-white p-3 rounded hover:bg-teal-700">Login</button>
        </form>
        <p class="text-center mt-4">
          <button @click="showRegister = true" class="text-teal-600 hover:underline">New user? Register</button>
        </p>
      </div>
      
      <div v-else>
        <h2 class="text-2xl font-bold mb-4">Register</h2>
        <form @submit.prevent="register">
          <input v-model="email" type="email" placeholder="Email" class="w-full p-3 border rounded mb-3" required>
          <input v-model="password" type="password" placeholder="Password" class="w-full p-3 border rounded mb-3" required>
          <button type="submit" class="w-full bg-teal-600 text-white p-3 rounded hover:bg-teal-700">Register</button>
        </form>
        <p class="text-center mt-4">
          <button @click="showRegister = false" class="text-teal-600 hover:underline">Have account? Login</button>
        </p>
      </div>
    </div>

    <div v-else class="text-center">
      <h2 class="text-2xl font-bold mb-4">Welcome back!</h2>
      <div class="space-x-4">
        <router-link to="/chat" class="bg-teal-600 text-white px-6 py-3 rounded hover:bg-teal-700">Start Chat</router-link>
        <router-link to="/memory" class="bg-gray-600 text-white px-6 py-3 rounded hover:bg-gray-700">Memory Book</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

const email = ref('')
const password = ref('')
const showRegister = ref(false)

const login = async () => {
  try {
    await userStore.login(email.value, password.value)
    if (!userStore.profile) {
      router.push('/onboarding')
    }
  } catch (error) {
    alert('Login failed: ' + error.message)
  }
}

const register = async () => {
  try {
    await userStore.register(email.value, password.value, {})
    router.push('/onboarding')
  } catch (error) {
    alert('Registration failed: ' + error.message)
  }
}
</script>