<template>
  <aside
    class="hidden md:flex flex-col border-r-slate-200 border-r h-screen px-4 gap-4 relative w-max transition-all duration-300"
  >
    <div
      class="h-[60px] justify-center flex items-center gap-2 p-4 border-b border-b-slate-200"
    >
      <h1 class="text-2xl font-bold text-blue-600 leading-none">MIS</h1>
      <h1
        :class="[
          'text-lg font-semibold leading-none whitespace-nowrap overflow-hidden transition-all duration-1000',
          isExpand ? 'w-max' : 'w-0',
        ]"
      >
        Sistem Informasi Kuliah
      </h1>
    </div>

    <ul class="flex-1 flex flex-col gap-3">
      <li v-for="item in sidebarItem" :key="item.id">
        <router-link
          :to="item.route"
          :class="[
            'flex  items-center gap-4 h-15 group hover:bg-blue-600 rounded-md p-4 group relative',
            isExpand ? 'justify-start' : 'justify-center',
            isActiveRoute(item.route) ? 'bg-blue-600' : '',
          ]"
        >
          <Icon
            :icon="item.icon"
            :class="[
              'text-2xl group-hover:text-white',
              isActiveRoute(item.route) ? 'text-white' : '',
            ]"
          />
          <span
            :class="[
              'font-semibold leading-none group-hover:text-white whitespace-nowrap overflow-hidden  ',
              isExpand ? 'w-max' : 'w-0 hidden',
              isActiveRoute(item.route) ? 'text-white' : '',
            ]"
            >{{ item.title }}</span
          >
          <span
            v-if="!isExpand"
            class="absolute left-[150%] w-max bg-blue-600 py-2 z-50 px-4 rounded-md text-white font-semibold opacity-0 group-hover:opacity-100 transition-all duration-300"
            >{{ item.title }}</span
          >
        </router-link>
      </li>
    </ul>
    <div
      @click="isExpand = !isExpand"
      class="absolute top-[4%] right-0 translate-x-1/2 cursor-pointer"
    >
      <Icon
        :icon="
          isExpand ? 'lucide:circle-arrow-left' : 'lucide:circle-arrow-right'
        "
        class="text-2xl text-slate-400"
      />
    </div>
  </aside>
</template>
<script>
import { Icon } from "@iconify/vue2";
const sidebarItem = [
  {
    title: "Teacher Management",
    route: "/dashboard/teacher",
    icon: "lucide:hard-hat",
  },
  {
    title: "Student Management",
    route: "/dashboard/student",
    icon: "lucide:user",
  },
  {
    title: "Course Management",
    route: "/dashboard/course",
    icon: "lucide:book-text",
  },
].map((v, i) => ({ id: i + 1, ...v }));

export default {
  components: {
    Icon,
  },
  data() {
    return {
      sidebarItem,
      isExpand: false,
    };
  },
  methods: {
    isActiveRoute(route) {
      return this.$route.path === route;
    },
  },
};
</script>
