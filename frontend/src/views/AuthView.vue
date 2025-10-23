<template>
  <div class="h-screen flex flex-row-reverse justify-between items-center p-4">
    <div class="h-full w-1/2 bg-blue-600 rounded-md hidden md:block"></div>
    <router-view />
  </div>
</template>

<script>
export default {
  name: "AuthView",
};
</script>
