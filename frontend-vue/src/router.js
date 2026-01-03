import { createRouter, createWebHistory } from 'vue-router'
import Home from './views/Home.vue'
import Onboarding from './views/Onboarding.vue'
import Chat from './views/Chat.vue'
import MemoryBook from './views/MemoryBook.vue'
import Soothing from './views/Soothing.vue'

const routes = [
  { path: '/', component: Home },
  { path: '/onboarding', component: Onboarding },
  { path: '/chat', component: Chat },
  { path: '/memory', component: MemoryBook },
  { path: '/soothing', component: Soothing }
]

export default createRouter({
  history: createWebHistory(),
  routes
})