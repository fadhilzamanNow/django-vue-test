<template>
  <div class="h-screen flex flex-row-reverse justify-between items-center p-4">
    <div class="h-full w-1/2 rounded-md hidden md:block relative">
      <img
        src="https://images.unsplash.com/photo-1543386846-624efaa036c0?ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&q=80&w=1470"
        alt=""
        class="w-full h-full object-cover rounded-md"
      />
      <div class="absolute inset-0 bg-blue-700/90 rounded-md"></div>
      >
    </div>
    <router-view />
  </div>
</template>

<script>
export default {
  name: "AuthView",
};
</script>
