import { createRouter, createWebHistory } from 'vue-router'

// 路由配置
const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
    meta: { title: '注册' }
  },
  {
    path: '/',
    redirect: '/login' // 默认跳转到登录页
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫（后面再加，先留空）
router.beforeEach((to, from, next) => {
  document.title = to.meta.title || 'SOC CTF Platform'
  next()
})

export default router