import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const chatService = {
  async sendMessage(message, userId, context = []) {
    const response = await api.post('/chat', {
      message,
      user_id: userId,
      context
    })
    return response.data
  },

  async analyzeSentiment(text) {
    const response = await api.post('/sentiment', { text })
    return response.data
  },

  async getSoothingContent(sentiment, interests) {
    const response = await api.post('/soothing', {
      sentiment,
      interests
    })
    return response.data
  }
}

export default api