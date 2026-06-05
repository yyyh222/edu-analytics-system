<template>
  <div class="change-password-container">
    <h2>修改密码</h2>
    <div class="change-password-card">
      <div class="form-group">
        <label>当前密码</label>
        <input type="password" v-model="formData.currentPassword" placeholder="请输入当前密码" />
      </div>
      <div class="form-group">
        <label>新密码</label>
        <input type="password" v-model="formData.newPassword" placeholder="请输入新密码" />
        <div class="password-strength" v-if="formData.newPassword">
          <div class="strength-bar" :class="passwordStrengthClass"></div>
          <span class="strength-text">{{ passwordStrengthText }}</span>
        </div>
      </div>
      <div class="form-group">
        <label>确认新密码</label>
        <input type="password" v-model="formData.confirmPassword" placeholder="请再次输入新密码" />
        <div class="error-message" v-if="formData.confirmPassword && formData.newPassword !== formData.confirmPassword">
          两次输入的密码不一致
        </div>
      </div>
      <div class="form-actions">
        <button class="btn btn-primary" @click="changePassword" :disabled="!isFormValid">修改密码</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ChangePassword',
  data() {
    return {
      formData: {
        currentPassword: '',
        newPassword: '',
        confirmPassword: ''
      }
    };
  },
  computed: {
    passwordStrengthClass() {
      const password = this.formData.newPassword;
      if (!password) return '';
      
      let strength = 0;
      if (password.length >= 8) strength++;
      if (/[A-Z]/.test(password)) strength++;
      if (/[a-z]/.test(password)) strength++;
      if (/[0-9]/.test(password)) strength++;
      if (/[^A-Za-z0-9]/.test(password)) strength++;
      
      switch (strength) {
        case 1:
        case 2:
          return 'weak';
        case 3:
        case 4:
          return 'medium';
        case 5:
          return 'strong';
        default:
          return '';
      }
    },
    passwordStrengthText() {
      const password = this.formData.newPassword;
      if (!password) return '';
      
      let strength = 0;
      if (password.length >= 8) strength++;
      if (/[A-Z]/.test(password)) strength++;
      if (/[a-z]/.test(password)) strength++;
      if (/[0-9]/.test(password)) strength++;
      if (/[^A-Za-z0-9]/.test(password)) strength++;
      
      switch (strength) {
        case 1:
        case 2:
          return '弱';
        case 3:
        case 4:
          return '中';
        case 5:
          return '强';
        default:
          return '';
      }
    },
    isFormValid() {
      return this.formData.currentPassword && 
             this.formData.newPassword && 
             this.formData.confirmPassword && 
             this.formData.newPassword === this.formData.confirmPassword &&
             this.formData.newPassword.length >= 8;
    }
  },
  methods: {
    async changePassword() {
      if (!this.isFormValid) return;
      
      const userInfo = localStorage.getItem('userInfo');
      if (userInfo) {
        const info = JSON.parse(userInfo);
        
        try {
          // 调用API修改密码
          const response = await fetch('http://127.0.0.1:5000/api/user/change-password', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({
              user_id: info.id,
              current_password: this.formData.currentPassword,
              new_password: this.formData.newPassword
            })
          });
          const data = await response.json();
          if (data.success) {
            alert('密码修改成功！');
            // 清空表单
            this.formData = {
              currentPassword: '',
              newPassword: '',
              confirmPassword: ''
            };
          } else {
            alert('修改失败: ' + data.message);
          }
        } catch (error) {
          console.error('修改密码失败:', error);
          alert('修改失败，请检查网络连接');
        }
      } else {
        alert('未找到用户信息');
      }
    }
  }
};
</script>

<style scoped>
.change-password-container {
  padding: 20px;
  max-width: 600px;
  margin: 0 auto;
}

h2 {
  color: var(--text-h);
  margin-bottom: 30px;
  text-align: center;
}

.change-password-card {
  background: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow);
  padding: 30px;
  border: 1px solid var(--border);
}

.form-group {
  margin-bottom: 20px;
  position: relative;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
}

.form-group input {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s ease;
  background-color: var(--bg);
  color: var(--text);
}

.form-group input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-bg);
}

.password-strength {
  margin-top: 8px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.strength-bar {
  flex: 1;
  height: 4px;
  border-radius: 2px;
  background-color: var(--border);
}

.strength-bar.weak {
  background-color: #ef4444;
  width: 20%;
}

.strength-bar.medium {
  background-color: #f59e0b;
  width: 60%;
}

.strength-bar.strong {
  background-color: #10b981;
  width: 100%;
}

.strength-text {
  font-size: 12px;
  color: var(--text);
  width: 40px;
}

.error-message {
  color: #ef4444;
  font-size: 12px;
  margin-top: 5px;
}

.form-actions {
  margin-top: 30px;
  text-align: right;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary {
  background-color: var(--accent);
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background-color: var(--accent);
  opacity: 0.9;
  transform: translateY(-1px);
}

.btn-primary:disabled {
  background-color: var(--text);
  cursor: not-allowed;
}
</style>