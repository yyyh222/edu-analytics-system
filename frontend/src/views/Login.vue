<template>
  <div class="login-container">
    
    <div class="login-form">
      <div class="login-header">
        <h2><span class="header-icon">📚</span>教育数据分析系统</h2>
        <p>基于大数据的在线教育数据可视化分析系统</p>
      </div>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="username">用户名</label>
          <input 
            type="text" 
            id="username" 
            v-model="username" 
            required
            class="form-input"
            placeholder="请输入用户名"
          >
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input 
            type="password" 
            id="password" 
            v-model="password" 
            required
            class="form-input"
            placeholder="请输入密码"
          >
          <div class="forgot-password">
            <a href="#" class="forgot-link">忘记密码？</a>
          </div>
        </div>
        <div class="form-group">
          <label>身份</label>
          <div class="radio-group">
            <label class="custom-radio-item">
              <input type="radio" name="role" value="student" v-model="role" required>
              <span class="radio-button"></span>
              <span class="radio-label">学生</span>
            </label>
            <label class="custom-radio-item">
              <input type="radio" name="role" value="teacher" v-model="role" required>
              <span class="radio-button"></span>
              <span class="radio-label">教师</span>
            </label>
            <label class="custom-radio-item">
              <input type="radio" name="role" value="admin" v-model="role" required>
              <span class="radio-button"></span>
              <span class="radio-label">管理员</span>
            </label>
          </div>
        </div>
        <button type="submit" class="submit-btn">登录</button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useUserStore } from '../stores/user';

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
      console.log('开始登录流程');
      console.log('用户名:', this.username);
      console.log('密码:', this.password);
      console.log('角色:', this.role);
      
      try {
        console.log('发送登录请求');
        const response = await axios.post('/api/auth/login', {
          username: this.username,
          password: this.password,
          role: this.role
        });
        console.log('登录请求响应:', response);
        
        if (response.data.success) {
          console.log('登录成功');
          // 存储用户信息到localStorage
          const userInfo = {
            username: this.username,
            role: this.role
          };
          localStorage.setItem('userInfo', JSON.stringify(userInfo));
          
          // 更新Pinia store状态
          const userStore = useUserStore();
          userStore.setUserInfo(userInfo);
          userStore.setLoggedIn(true);
          
          // 根据角色跳转到不同页面
          console.log('准备跳转到:', this.role === 'student' ? '/student' : this.role === 'teacher' ? '/teacher' : '/admin');
          if (this.role === 'student') {
            this.$router.push('/student');
          } else if (this.role === 'teacher') {
            this.$router.push('/teacher');
          } else if (this.role === 'admin') {
            this.$router.push('/admin');
          }
        } else {
          console.log('登录失败:', response.data.message);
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

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: url('../assets/background.jpg') no-repeat center center fixed;
  background-size: cover;
  padding: 20px;
  position: relative;
  overflow: hidden;
}

/* 背景质感层 */
.login-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.08);
  z-index: 1;
  pointer-events: none;
}

/* 网格纹理 */
.login-container::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: linear-gradient(rgba(255, 255, 255, 0.05) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255, 255, 255, 0.05) 1px, transparent 1px);
  background-size: 40px 40px;
  z-index: 1;
  pointer-events: none;
}





.login-form {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  padding: 40px;
  width: 100%;
  max-width: 400px;
  animation: fadeIn 0.5s ease-in-out;
  position: relative;
  z-index: 2;
  backdrop-filter: blur(10px);
}

.login-header {
  text-align: center;
  margin-bottom: 30px;
}

.login-header h2 {
  color: #1e40af;
  font-size: 28px;
  margin-bottom: 8px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

.header-icon {
  font-size: 28px;
  color: #3b82f6;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.1);
  }
}

.login-header p {
  color: #64748b;
  font-size: 14px;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.form-input {
  width: 100%;
  padding: 12px 16px;
  border: 1px solid #E0E0E0;
  border-radius: 8px;
  font-size: 16px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background: rgba(255, 255, 255, 0.8);
}

.form-input::placeholder {
  color: #9E9E9E;
  font-size: 14px;
  opacity: 0.8;
}

.form-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: inset 0 0 0 2px rgba(59, 130, 246, 0.2);
  transform: translateY(-1px);
  background: white;
}

.radio-group {
  display: flex;
  gap: 30px;
  margin-top: 8px;
}

.custom-radio-item {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: 14px;
  color: #1e40af;
  position: relative;
}

.custom-radio-item input[type="radio"] {
  position: absolute;
  opacity: 0;
  cursor: pointer;
}

.radio-button {
  width: 18px;
  height: 18px;
  border: 2px solid #E0E0E0;
  border-radius: 50%;
  position: relative;
  transition: all 0.3s ease;
  display: inline-block;
  background-color: white;
}

.custom-radio-item input[type="radio"]:checked + .radio-button {
  border-color: #3b82f6;
  background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%);
}

.custom-radio-item input[type="radio"]:checked + .radio-button::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: white;
}

.radio-label {
  cursor: pointer;
  transition: color 0.3s ease;
}

.custom-radio-item input[type="radio"]:checked + .radio-button + .radio-label {
  color: #3b82f6;
  font-weight: 500;
}

.forgot-password {
  margin-top: 8px;
  text-align: right;
}

.forgot-link {
  color: #3b82f6;
  font-size: 12px;
  text-decoration: none;
  transition: all 0.3s ease;
}

.forgot-link:hover {
  text-decoration: underline;
  opacity: 0.8;
}

.submit-btn {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 10px;
  position: relative;
  overflow: hidden;
}

.submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(59, 130, 246, 0.4);
}

.submit-btn:active {
  transform: translateY(0);
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 480px) {
  .login-form {
    padding: 30px 20px;
  }
  
  .login-header h2 {
    font-size: 20px;
  }
  
  .form-input {
    padding: 10px 14px;
    font-size: 14px;
  }
  
  .submit-btn {
    padding: 12px;
    font-size: 14px;
  }
  
  .element {
    font-size: 24px;
  }
}
</style>
