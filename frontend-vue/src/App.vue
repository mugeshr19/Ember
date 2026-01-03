<template>
  <div id="app" class="min-h-screen bg-gradient-to-br from-teal-50 to-white">
    <nav class="bg-teal-600 text-white p-4 shadow-lg">
      <div class="container mx-auto flex justify-between items-center">
        <h1 class="text-2xl font-bold">🔥 EMBER</h1>
        <div class="space-x-4">
          <router-link to="/" class="hover:text-teal-200">Home</router-link>
          <router-link to="/chat" class="hover:text-teal-200">Chat</router-link>
          <router-link to="/memory" class="hover:text-teal-200">Memory Book</router-link>
          <router-link to="/soothing" class="hover:text-teal-200">Soothing</router-link>
        </div>
      </div>
    </nav>
    <router-view />
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>