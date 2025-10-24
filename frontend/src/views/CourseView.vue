<template>
  <div class="flex flex-col w-full">
    <NavBar title="Course Management" />
    <div class="flex-1 p-10 bg-slate-50 flex justify-center">
      <div
        class="rounded-md w-full h-max bg-white shadow-sm p-2 px-6 flex flex-col gap-2"
      >
        <div class="flex justify-between items-center py-2">
          <form @submit.prevent="() => console.log('ok')">
            <input
              type="text"
              placeholder="Cari Pelajaran"
              class="py-1 px-2 border border-gray-300 rounded-md outline-none focus:border-blue-600 h-10"
            />
          </form>
          <button
            type="submit"
            class="text-white bg-blue-600 px-4 py-2 rounded-md flex justify-center items-center gap-2 h-10"
          >
            <span class="leading-none border">Tambah Pelajaran</span>
            <Icon icon="lucide:circle-plus" class="text-lg" />
          </button>
        </div>
        <TablePagination />
      </div>
    </div>
  </div>
</template>

<script>
import NavBar from "@/components/NavBar.vue";
import TablePagination from "@/components/TablePagination.vue";
import { Icon } from "@iconify/vue2";

export default {
  name: "CourseView",
  components: {
    NavBar,
    Icon,
    TablePagination,
  },
};
</script>
