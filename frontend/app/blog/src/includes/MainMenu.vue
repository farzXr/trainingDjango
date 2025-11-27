<script setup>

</script>

<template>
  <div class="main_menu">
    <div class="btn_main_menu"><a href=""><RouterLink to="/">Блог</RouterLink></a></div>
    <div class="btn_main_menu"><RouterLink to="/article/create/">Написать статью</RouterLink></div>
    <div class="btn_main_menu"><a href="#">О нас</a></div>
    <div class="btn_main_menu"><a href="#">Войти</a></div>
  </div>
</template>

<style scoped>
.main_menu{
  display: flex;
  flex-direction: row;
  justify-content: space-around;
  border: solid;
  padding: 10px;
}
</style>