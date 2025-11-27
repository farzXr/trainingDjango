<script setup>
import MainMenu from "@/includes/MainMenu.vue";
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const form = ref({
  title: '',
  content: ''
})

async function submitForm() {
  try {
    const response = await fetch('http://localhost:8000/api/v1/article/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(form.value)
    })

    if (response.ok) {
      // После успешного создания возвращаемся к списку
      router.push('/')
    } else {
      alert('Ошибка при создании статьи')
    }
  } catch (error) {
    console.error('Error:', error)
    alert('Ошибка сети')
  }
}

function cancel() {
  router.push('/')
}
</script>

<template>
  <MainMenu/>
  <div class="form-container">
    <h1>Создать статью</h1>
    <form @submit.prevent="submitForm">
      <div class="form-group">
        <label for="title">Заголовок:</label>
        <input
            type="text"
            id="title"
            v-model="form.title"
            required
            placeholder="Введите заголовок"
        >
      </div>

      <div class="form-group">
        <label for="content">Содержание:</label>
        <textarea
            id="content"
            v-model="form.content"
            required
            rows="10"
            placeholder="Введите содержание статьи"
        ></textarea>
      </div>

      <div class="form-actions">
        <button type="submit" class="btn btn-primary">Создать</button>
        <button type="button" class="btn btn-secondary" @click="cancel">Отмена</button>
      </div>
    </form>
  </div>
</template>

<style scoped>
.form-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.form-group {
  margin-bottom: 20px;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

input, textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 16px;
}

textarea {
  resize: vertical;
}

.form-actions {
  display: flex;
  gap: 10px;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

.btn-primary {
  background-color: #007bff;
  color: white;
}

.btn-secondary {
  background-color: #6c757d;
  color: white;
}

.btn:hover {
  opacity: 0.9;
}
</style>