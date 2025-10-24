<template>
  <div>
    <div
      class="border-b border-b-slate-200 h-[60px] px-4 flex items-center justify-between"
    >
      <div class="flex items-center gap-2">
        <div class="p-2">
          <Icon icon="lucide:list" class="text-2xl block md:hidden" />
        </div>
        <div
          class="text-2xl font-semibold flex justify-center items-center leading-10"
        >
          {{ title }}
        </div>
      </div>
      <div class="relative">
        <div
          @click="isDropdownOpen = !isDropdownOpen"
          class="flex p-2 rounded-md justify-center items-center hover:bg-slate-200 hover:text-white"
        >
          <Icon icon="lucide:user-round" class="text-2xl" />
        </div>
        <div
          class="absolute top-[110%] right-0 bg-white shadow-md rounded-md w-40 flex flex-col gap-2"
        >
          <div
            class="p-2 flex justify-between items-center shadow-sm hover:bg-slate-200"
            v-if="isDropdownOpen"
          >
            <span>Logout</span>
            <Icon icon="lucide:log-out" class="text-xl text-red-500" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { Icon } from "@iconify/vue2";
export default {
  name: "NavBar",
  props: {
    title: String,
  },
  components: {
    Icon,
  },
  data() {
    return {
      isDropdownOpen: false,
    };
  },
};
</script>
