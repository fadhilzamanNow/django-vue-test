<template>
  <div>
    <div class="relative overflow-x-auto">
      <table
        class="w-full text-sm text-left rtl:text-right text-gray-500 dark:text-gray-400"
      >
        <thead class="text-xs text-gray-700 bg-gray-50">
          <tr>
            <th
              scope="col"
              class="px-6 py-3"
              v-for="(item, index) in courseDataHead"
              :key="index"
            >
              {{ item }}
            </th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="(item, index) in courseData"
            :key="index"
            class="text-black"
          >
            <td class="px-6 py-4">{{ index + 1 }}</td>
            <td class="px-6 py-4">{{ item.name }}</td>
            <td class="px-6 py-4">{{ item.startTime }}</td>
            <td class="px-6 py-4">{{ item.endTime }}</td>
            <td class="flex gap-3 items-center">
              <button
                class="bg-green-400 py-1.5 px-3 text-white rounded-md flex justify-center items-center gap-2"
              >
                <span class="pt-0.5">Detail</span>
                <Icon icon="lucide:eye" />
              </button>
              <button
                class="bg-yellow-400 py-1.5 px-3 text-white rounded-md flex justify-center items-center gap-2"
              >
                <span class="pt-0.5">Edit</span>
                <Icon icon="lucide:square-pen" />
              </button>
              <button
                class="bg-red-500 py-1.5 px-3 text-white rounded-md flex justify-center items-center gap-2"
              >
                <span class="pt-0.5">Hapus</span> <Icon icon="lucide:trash-2" />
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <nav
      aria-label="Page navigation example"
      class="flex justify-center items-center"
    >
      <ul class="flex items-center -space-x-px h-10 text-base gap-2">
        <li v-for="n in pageInfo.totalPages" :key="n">
          <a
            href="#"
            :class="[
              'flex items-center justify-center px-4 h-10 leading-tight text-gray-500 bg-white border-gray-300 hover:bg-gray-100 hover:text-gray-700 rounded-md',
              pageInfo.currentPage === n && 'border',
            ]"
            >{{ n }}</a
          >
        </li>
      </ul>
    </nav>
  </div>
</template>

<script>
import { Icon } from "@iconify/vue2";
export default {
  components: {
    Icon,
  },
  data() {
    return {
      pageInfo: {
        currentPage: 2,
        totalPages: 9,
        itemsPerPage: 2,
        totalItems: 0,
      },
      courseDataHead: [
        "No",
        "Mata Kuliah",
        "Waktu Mulai",
        "Waktu Selesai",
        "Aksi",
      ],
      courseData: [
        {
          name: "Elektro Dasar I",
          startTime: 7,
          endTime: 9,
        },
        {
          name: "Elektro Dasar II",
          startTime: 9,
          endTime: 15,
        },
        {
          name: "Elektro Dasar III",
          startTime: 15,
          endTime: 17,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
        {
          name: "Fisika Dasar I",
          startTime: 17,
          endTime: 19,
        },
      ],
    };
  },
};
</script>
