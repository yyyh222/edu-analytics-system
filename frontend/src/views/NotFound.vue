<template>
  <div class="not-found">
    <div class="not-found-container">
      <h1 class="not-found-code">404</h1>
      <h2 class="not-found-title">页面未找到</h2>
      <p class="not-found-description">抱歉，您访问的页面不存在或已被移除</p>
      <el-button type="primary" @click="goHome">返回首页</el-button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const goHome = () => {
  router.push('/')
}
</script>

<style scoped>
.not-found {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f5f5;
}

.not-found-container {
  text-align: center;
  background-color: white;
  padding: 60px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  max-width: 500px;
  width: 100%;
}

.not-found-code {
  font-size: 120px;
  font-weight: bold;
  color: #409eff;
  margin: 0 0 20px;
  line-height: 1;
}

.not-found-title {
  font-size: 32px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 16px;
}

.not-found-description {
  font-size: 16px;
  color: #606266;
  margin: 0 0 32px;
  line-height: 1.5;
}

.el-button {
  font-size: 16px;
  padding: 10px 24px;
}
</style>