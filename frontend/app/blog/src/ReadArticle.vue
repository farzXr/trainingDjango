<script setup>
import MainMenu from "@/includes/MainMenu.vue";
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const articleId = ref(route.params.id)
const article = ref(null)

// Загружаем данные статьи по ID
async function fetchArticle() {
  const response = await fetch(`http://localhost:8000/api/v1/article/${articleId.value}`)
  article.value = await response.json()
}

onMounted(() => {
  fetchArticle()
})
</script>

<template>
  <MainMenu/>
  <div>
    <h1 style="text-align: center">Чтение статьи ID: {{ articleId }}</h1>
    <div v-if="article">
      <p>Последняя редакция - {{article.update_time}}</p>
      <hr>
      <h2>{{ article.title }}</h2>
      <p>{{ article.content }}</p>
      <hr>
      <p>Категория - {{article.cat}} <br> Дата создания - {{article.create_time}}</p>


    </div>
    <div v-else>
      Загрузка...
    </div>
  </div>
</template>