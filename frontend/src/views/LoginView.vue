<template>
  <div class="h-full flex items-center w-full md:w-1/2 justify-center">
    <form
      class="flex flex-col gap-7 items-center w-3/4"
      @submit.prevent="handleSubmit"
    >
      <h1 class="text-4xl font-semibold mb-4">Login Page</h1>
      <div class="flex flex-col gap-3 items-center relative w-full h-10 group">
        <input
          type="text"
          id="email"
          @input="checkEmail"
          :class="[
            'border rounded-md h-full w-full px-7 focus:outline-none group-focus-within:border-blue-600 transition-all duration-200',
            email.length > 0 ? 'border-blue-600' : '',
            errors.email ? '!border-red-500' : '',
          ]"
          v-model="email"
        />
        <label
          htmlFor="email"
          @input="checkPassword"
          :class="[
            ' absolute left-4 top-1/2 -translate-y-1/2 group-focus-within:top-0 focus:outline-none bg-white px-3 group-focus-within:outline-blue-600 group-focus-within:text-sm group-focus-within:text-blue-600 transition-all duration-200',
            email.length > 0
              ? 'text-blue-600 !top-0 !text-sm'
              : 'text-gray-400',
            errors.email ? '!text-red-500 !top-0 !text-sm' : '',
          ]"
          >Email</label
        >
        <span
          :class="[
            'text-red-500 text-sm absolute left-7 top-[100%] overflow-hidden transition-all duration-200',
          ]"
        >
          {{ errors.email }}
        </span>
      </div>
      <div class="flex flex-col gap-3 items-center relative w-full h-10 group">
        <input
          :type="isPassOpen ? 'text' : 'password'"
          id="password"
          @input="checkPassword"
          :class="[
            'border rounded-md h-full w-full px-7 focus:outline-none group-focus-within:border-blue-600 transition-all duration-200',
            password.length > 0 ? 'border-blue-600' : '',
            errors.password ? '!border-red-500' : '',
          ]"
          v-model="password"
        />
        <label
          htmlFor="email"
          @input="checkPassword"
          :class="[
            ' absolute left-4 top-1/2 -translate-y-1/2 group-focus-within:top-0 focus:outline-none bg-white px-3 group-focus-within:outline-blue-600 group-focus-within:text-sm group-focus-within:text-blue-600 transition-all duration-200',
            password.length > 0
              ? 'text-blue-600 !top-0 !text-sm'
              : 'text-gray-400',
            errors.password ? '!text-red-500 !top-0 !text-sm' : '',
          ]"
          >Password</label
        >
        <div
          @click="isPassOpen = !isPassOpen"
          class="absolute top-1/2 -translate-y-1/2 right-4"
        >
          <Icon v-if="isPassOpen" icon="lucide:eye-off" />
          <Icon v-else icon="lucide:eye" />
        </div>
        <span
          :class="[
            'text-red-500 text-sm absolute left-7 top-[100%] overflow-hidden transition-all duration-200',
          ]"
        >
          {{ errors.password }}
        </span>
      </div>
      <button
        type="submit"
        :disabled="isDisabled"
        class="bg-blue-600 text-white rounded-md w-full h-10 disabled:bg-gray-400 disabled:cursor-not-allowed cursor-pointer"
      >
        Login
      </button>
      <div class="flex gap-2 items-center justiy-center">
        <span>Belum memiliki akun?</span>
        <router-link
          to="/register"
          class="text-blue-600 cursor-pointer hover:text-blue-800"
          >Daftar Sekarang</router-link
        >
      </div>
    </form>
  </div>
</template>

<script>
import { Icon } from "@iconify/vue2";

export default {
  name: "LoginView",
  components: {
    Icon,
  },
  data() {
    return {
      email: "",
      password: "",
      isPassOpen: false,
      errors: {
        email: null,
        password: null,
      },
    };
  },
  computed: {
    isDisabled() {
      return (
        this.errors.email ||
        this.errors.password ||
        this.email.length === 0 ||
        this.password.length === 0
      );
    },
  },
  methods: {
    checkEmail() {
      console.log("test");
      this.errors.email =
        this.email.length > 5 ? "" : "Masukkan alamat email yang valid";
    },
    checkPassword() {
      this.errors.password =
        this.password.length > 1 ? "" : "Password tidak boleh kosong";
    },
    handleSubmit: function () {
      console.log("test");
    },
  },
};
</script>
