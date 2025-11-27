// router/index.js
import { createRouter, createWebHistory } from 'vue-router'
import CreateArticle from "@/CreateArticle.vue";
import ListArticle from "@/ListArticle.vue";
import ReadArticle from "@/ReadArticle.vue";

const routes = [
  { path: '/', component: ListArticle },
  { path: '/article/create', component: CreateArticle },
    {
        path: '/article/read/:id',
        name: 'ReadArticle',
        component: ReadArticle,
        props: true
    },


]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router