import Vue from "vue";
import App from "./App.vue";
import VueRouter from "vue-router";
import router from "./router";
import "./index.css";
import VueCompositionAPI from "@vue/composition-api";
import Vuetify from "vuetify";

Vue.config.productionTip = false;
Vue.use(VueCompositionAPI);
Vue.use(VueRouter);
Vue.use(Vuetify);

new Vue({
  router,
  render: (h) => h(App),
}).$mount("#app");
