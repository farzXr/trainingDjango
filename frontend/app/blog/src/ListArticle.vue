<script setup>

import {ref, onMounted} from "vue";
import MainMenu from "@/includes/MainMenu.vue";
import CrudMenu from "@/includes/CrudMenu.vue";

const data = ref([])

async function fetchData() {
  const response = await fetch("http://localhost:8000/api/v1/article");
  data.value = await response.json();
}

onMounted(() => {
  fetchData();
})
</script>

<template>
  <MainMenu/>
  <h1 style="text-align: center">Блог</h1>
  <div class="box" v-for="item in data" :key="item.id" >
    <hr>
    <div class="article">
      <div class="content">
        <p>{{item.title}}</p>
        <p>{{item.content}}</p>
      </div>
      <CrudMenu :article-id="item.id" />
    </div>
    <hr>
  </div>


</template>

<style scoped>

  .article{
    display: flex;
    flex-direction: row;
    justify-content: space-between;
  }

</style>
