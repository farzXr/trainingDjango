<script setup>
// Принимаем ID статьи как параметр
const props = defineProps({
  articleId: {
    type: [String, Number],
    required: true
  }
})


function del () {
  const response = fetch(`http://localhost:8000/api/v1/article/${props.articleId}/`, {
    method: 'DELETE'
  })
}

</script>

<template>
  <div class="crud_menu">
    <div class="btn_crud_menu read"><RouterLink :to="`/article/read/${articleId}`">Читать</RouterLink></div>
    <div class="btn_crud_menu update"><a style="color: white" href="">Редактировать</a></div>
    <div class="btn_crud_menu delete"><button @click="del">Удалить</button></div>
  </div>
</template>

<style scoped>
.btn_crud_menu{
  padding: 5px;
  border: solid 3px;
  border-radius: 5px;
}

.read{
  background-color: green;
}

.update{
  background-color: blue;
}

.delete{
  background-color: red;
}
</style>