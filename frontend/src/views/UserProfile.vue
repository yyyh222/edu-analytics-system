<template>
  <div class="profile-container">
    <h2>个人信息</h2>
    <div class="profile-card">
      <div class="profile-header">
        <div class="avatar">
          <span class="avatar-icon">{{ getAvatarText(username) }}</span>
        </div>
        <div class="user-info">
          <h3>{{ username }}</h3>
          <p class="user-role">{{ getRoleText(role) }}</p>
        </div>
      </div>
      <div class="profile-body">
        <div class="form-group">
          <label>用户名</label>
          <input type="text" v-model="formData.username" disabled />
        </div>
        <div class="form-group">
          <label>姓名</label>
          <input type="text" v-model="formData.name" />
        </div>
        <div class="form-group">
          <label>邮箱</label>
          <input type="email" v-model="formData.email" />
        </div>
        <div class="form-group">
          <label>手机号</label>
          <input type="tel" v-model="formData.phone" />
        </div>
        <div class="form-group" v-if="role === 'student'">
          <label>学号</label>
          <input type="text" v-model="formData.student_id" disabled />
        </div>
        <div class="form-group" v-if="role === 'teacher'">
          <label>工号</label>
          <input type="text" v-model="formData.teacher_id" disabled />
        </div>
        <div class="form-actions">
          <button class="btn btn-primary" @click="saveProfile">保存修改</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'UserProfile',
  data() {
    return {
      username: '',
      role: '',
      formData: {
        username: '',
        name: '',
        email: '',
        phone: '',
        student_id: '',
        teacher_id: ''
      }
    };
  },
  mounted() {
    this.loadUserProfile();
  },
  methods: {
    getAvatarText(username) {
      return username ? username.charAt(0).toUpperCase() : 'U';
    },
    getRoleText(role) {
      switch (role) {
        case 'admin':
          return '管理员';
        case 'teacher':
          return '教师';
        case 'student':
          return '学生';
        default:
          return '';
      }
    },
    async loadUserProfile() {
      // 从localStorage获取用户信息
      const userInfo = localStorage.getItem('userInfo');
      if (userInfo) {
        const info = JSON.parse(userInfo);
        this.username = info.username || '';
        this.role = info.role || 'student';
        
        try {
          // 调用API获取用户信息
          const response = await fetch(`http://127.0.0.1:5000/api/user/profile?user_id=${info.id}`);
          const data = await response.json();
          if (data.success) {
            // 使用API返回的数据
            this.formData = {
              username: data.user.username,
              name: data.user.name,
              email: `${data.user.username}@example.com`,
              phone: `13800138000`,
              student_id: this.role === 'student' ? `S${data.user.username.replace('student', '')}` : '',
              teacher_id: this.role === 'teacher' ? `T${data.user.username.replace('teacher', '')}` : ''
            };
          } else {
            // 使用模拟数据
            this.formData = {
              username: this.username,
              name: info.name || `${this.getRoleText(this.role)}${this.username.replace(/[^0-9]/g, '')}`,
              email: `${this.username}@example.com`,
              phone: `13800138000`,
              student_id: this.role === 'student' ? `S${this.username.replace('student', '')}` : '',
              teacher_id: this.role === 'teacher' ? `T${this.username.replace('teacher', '')}` : ''
            };
          }
        } catch (error) {
          console.error('获取用户信息失败:', error);
          // 使用模拟数据
          this.formData = {
            username: this.username,
            name: info.name || `${this.getRoleText(this.role)}${this.username.replace(/[^0-9]/g, '')}`,
            email: `${this.username}@example.com`,
            phone: `13800138000`,
            student_id: this.role === 'student' ? `S${this.username.replace('student', '')}` : '',
            teacher_id: this.role === 'teacher' ? `T${this.username.replace('teacher', '')}` : ''
          };
        }
      }
    },
    async saveProfile() {
      const userInfo = localStorage.getItem('userInfo');
      if (userInfo) {
        const info = JSON.parse(userInfo);
        
        try {
          // 调用API保存用户信息
          const response = await fetch('http://127.0.0.1:5000/api/user/profile', {
            method: 'PUT',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({
              user_id: info.id,
              name: this.formData.name
            })
          });
          const data = await response.json();
          if (data.success) {
            alert('个人信息保存成功！');
            // 更新localStorage中的用户信息
            info.name = this.formData.name;
            localStorage.setItem('userInfo', JSON.stringify(info));
          } else {
            alert('保存失败: ' + data.message);
          }
        } catch (error) {
          console.error('保存用户信息失败:', error);
          alert('保存失败，请检查网络连接');
        }
      } else {
        alert('未找到用户信息');
      }
    }
  }
};
</script>

<style scoped>
.profile-container {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

h2 {
  color: var(--text-h);
  margin-bottom: 30px;
  text-align: center;
}

.profile-card {
  background: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow);
  overflow: hidden;
  border: 1px solid var(--border);
}

.profile-header {
  display: flex;
  align-items: center;
  padding: 30px;
  background-color: var(--accent-bg);
  border-bottom: 1px solid var(--border);
}

.avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background-color: var(--accent);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  font-weight: 600;
  margin-right: 20px;
}

.user-info h3 {
  margin: 0 0 5px 0;
  color: var(--text-h);
  font-size: 20px;
}

.user-role {
  margin: 0;
  color: var(--text);
  font-size: 14px;
}

.profile-body {
  padding: 30px;
}

.form-group {
  margin-bottom: 20px;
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

.form-group input:disabled {
  background-color: var(--accent-bg);
  cursor: not-allowed;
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

.btn-primary:hover {
  background-color: var(--accent);
  opacity: 0.9;
  transform: translateY(-1px);
}
</style>