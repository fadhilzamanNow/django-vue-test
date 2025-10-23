<template>
  <div class="flex">
    <SideBar />
    <router-view />
  </div>
</template>

<script>
import SideBar from "@/components/SideBar.vue";
export default {
  name: "DashboardView",
  components: {
    SideBar,
  },
};
</script>
