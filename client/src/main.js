import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import './styles/tokens.css'
import './styles/base.css'
import App from './App.vue'
import { initTheme } from './composables/useTheme'
import { navMetaFor } from './navigation'
import Dashboard from './views/Dashboard.vue'
import Inventory from './views/Inventory.vue'
import Orders from './views/Orders.vue'
import Demand from './views/Demand.vue'
import Restocking from './views/Restocking.vue'
import Spending from './views/Spending.vue'
import Reports from './views/Reports.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Dashboard, meta: navMetaFor('/') },
    { path: '/inventory', component: Inventory, meta: navMetaFor('/inventory') },
    { path: '/orders', component: Orders, meta: navMetaFor('/orders') },
    { path: '/demand', component: Demand, meta: navMetaFor('/demand') },
    { path: '/restocking', component: Restocking, meta: navMetaFor('/restocking') },
    { path: '/spending', component: Spending, meta: navMetaFor('/spending') },
    { path: '/reports', component: Reports, meta: navMetaFor('/reports') }
  ]
})

// Apply the saved / OS theme before mounting so there is no flash of the wrong theme
initTheme()

const app = createApp(App)
app.use(router)
app.mount('#app')
