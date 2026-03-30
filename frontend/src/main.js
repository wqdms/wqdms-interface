import './assets/main.css'

import { createApp } from 'vue'

import App from './App.vue'
import router from './router'
import MainMixin from './mixins/MainMixin'
import { createPinia } from 'pinia'
import { createORM } from 'pinia-orm'
import '@knadh/oat/oat.min.css';
import '@knadh/oat/oat.min.js';
const pinia = createPinia().use(createORM())

const app = createApp(App)

app.mixin(MainMixin)
app.use(router)
app.use(pinia)

app.mount('#app')
