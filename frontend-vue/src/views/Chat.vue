<template>
  <div class="container mx-auto px-4 py-8 max-w-4xl">
    <div class="bg-white rounded-lg shadow-lg h-96 mb-4 p-4 overflow-y-auto" ref="chatContainer">
      <div v-for="msg in messages" :key="msg.id" class="mb-4">
        <div :class="msg.sender === 'user' ? 'text-right' : 'text-left'">
          <div :class="msg.sender === 'user' ? 'bg-teal-600 text-white' : 'bg-gray-200'" 
               class="inline-block p-3 rounded-lg max-w-xs">
            {{ msg.text }}
          </div>
          <div class="text-xs text-gray-500 mt-1">{{ formatTime(msg.timestamp) }}</div>
        </div>
      </div>
      <div v-if="isTyping" class="text-left">
        <div class="bg-gray-200 inline-block p-3 rounded-lg">
          <span class="animate-pulse">EMBER is thinking...</span>
        </div>
      </div>
    </div>
    
    <div class="flex gap-2">
      <input v-model="currentMessage" @keyup.enter="sendMessage" 
             placeholder="Share what's on your mind..." 
             class="flex-1 p-3 border rounded-lg" :disabled="isTyping">
      <button @click="sendMessage" :disabled="isTyping || !currentMessage.trim()" 
              class="bg-teal-600 text-white px-6 py-3 rounded-lg hover:bg-teal-700 disabled:opacity-50">
        Send
      </button>
    </div>
    
    <div class="mt-4 text-center">
      <button @click="saveToMemory" v-if="messages.length > 2" 
              class="bg-gray-600 text-white px-4 py-2 rounded hover:bg-gray-700">
        Save to Memory Book
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { useUserStore } from '../stores/user'
import { chatService } from '../services/api'

const userStore = useUserStore()
const messages = ref([])
const currentMessage = ref('')
const isTyping = ref(false)
const chatContainer = ref(null)

onMounted(() => {
  messages.value.push({
    id: Date.now(),
    sender: 'ember',
    text: 'Hello. I am EMBER. In chaos, I share burdens for clarity and strength. What brings you here today?',
    timestamp: new Date()
  })
})

const sendMessage = async () => {
  if (!currentMessage.value.trim() || isTyping.value) return
  
  const userMsg = {
    id: Date.now(),
    sender: 'user',
    text: currentMessage.value,
    timestamp: new Date()
  }
  
  messages.value.push(userMsg)
  const messageText = currentMessage.value
  currentMessage.value = ''
  isTyping.value = true
  
  await scrollToBottom()
  
  try {
    const response = await chatService.sendMessage(
      messageText, 
      userStore.user.uid,
      messages.value.slice(-5)
    )
    
    messages.value.push({
      id: Date.now() + 1,
      sender: 'ember',
      text: response.message,
      timestamp: new Date()
    })
  } catch (error) {
    messages.value.push({
      id: Date.now() + 1,
      sender: 'ember',
      text: 'I apologize, but I am having trouble connecting right now. Please try again.',
      timestamp: new Date()
    })
  }
  
  isTyping.value = false
  await scrollToBottom()
}

const scrollToBottom = async () => {
  await nextTick()
  if (chatContainer.value) {
    chatContainer.value.scrollTop = chatContainer.value.scrollHeight
  }
}

const formatTime = (date) => {
  return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
}

const saveToMemory = async () => {
  const recentMessages = messages.value.slice(-6)
  const incident = recentMessages.filter(m => m.sender === 'user').map(m => m.text).join(' ')
  const theme = 'Chat Session'
  const coping = recentMessages.filter(m => m.sender === 'ember').slice(-1)[0]?.text || ''
  
  try {
    await userStore.saveMemory(incident, theme, coping)
    alert('Conversation saved to Memory Book')
  } catch (error) {
    alert('Failed to save memory')
  }
}
</script>