<template>
  <div class="login-container">
    <div class="login-form">
      <h2>教育数据分析系统</h2>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="username">用户名</label>
          <input type="text" id="username" v-model="username" required>
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input type="password" id="password" v-model="password" required>
        </div>
        <div class="form-group">
          <label for="role">角色</label>
          <select id="role" v-model="role" required>
            <option value="student">学生</option>
            <option value="teacher">教师</option>
            <option value="admin">管理员</option>
          </select>
        </div>
        <button type="submit" class="submit-btn" style="width: 100%; margin-left: 0;">登录</button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      username: '',
      password: '',
      role: 'student'
    }
  },
  methods: {
    async handleLogin() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/login', {
          username: this.username,
          password: this.password,
          role: this.role
        });
        if (response.data.success) {
          // 根据角色跳转到不同页面
          if (this.role === 'student') {
            this.$router.push('/student');
          } else if (this.role === 'teacher') {
            this.$router.push('/teacher');
          } else if (this.role === 'admin') {
            this.$router.push('/admin');
          }
        } else {
          alert('登录失败: ' + response.data.message);
        }
      } catch (error) {
        console.error('登录请求失败:', error);
        alert('登录失败，请检查网络连接');
      }
    }
  }
}
</script>
