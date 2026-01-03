import { defineStore } from 'pinia'
import api from '../services/api'

export const useUserStore = defineStore('user', {
  state: () => ({
    user: null,
    profile: null,
    memories: []
  }),

  actions: {
    async login(email, password) {
      // Simple mock auth - in production use proper auth
      this.user = { uid: email.replace('@', '_').replace('.', '_'), email }
      await this.loadProfile()
    },

    async register(email, password) {
      this.user = { uid: email.replace('@', '_').replace('.', '_'), email }
      return true
    },

    async createProfile(data) {
      await api.post('/profile', {
        user_id: this.user.uid,
        age: parseInt(data.age),
        location: data.location,
        interests: Array.isArray(data.interests) ? data.interests : data.interests.split(',').map(i => i.trim()),
        emotional_baseline: parseInt(data.emotionalBaseline),
        language: data.language
      })
      this.profile = data
    },

    async loadProfile() {
      if (!this.user) return
      try {
        const response = await api.get(`/profile/${this.user.uid}`)
        this.profile = response.data
      } catch (error) {
        console.log('No profile found')
      }
    },

    async saveMemory(incident, theme, coping) {
      try {
        const sentimentResult = await api.post('/sentiment', { text: incident })
        const response = await api.post('/memory', {
          user_id: this.user.uid,
          incident,
          theme,
          coping,
          sentiment: sentimentResult.data.sentiment
        })
        this.memories.unshift(response.data)
      } catch (error) {
        console.error('Error saving memory:', error)
      }
    },

    async loadMemories() {
      if (!this.user) return
      const response = await api.get(`/memories/${this.user.uid}`)
      this.memories = response.data.memories
    }
  }
})