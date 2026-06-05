<template>
  <div class="settings-container">
    <h2>账户设置</h2>
    <div class="settings-card">
      <div class="settings-section">
        <h3>基本设置</h3>
        <div class="form-group">
          <label>语言偏好</label>
          <select v-model="formData.language">
            <option value="zh-CN">简体中文</option>
            <option value="en-US">English</option>
          </select>
        </div>
        <div class="form-group">
          <label>时区</label>
          <select v-model="formData.timezone">
            <option value="Asia/Shanghai">中国标准时间 (UTC+8)</option>
            <option value="America/New_York">美国东部时间 (UTC-5)</option>
            <option value="Europe/London">英国标准时间 (UTC+0)</option>
          </select>
        </div>
        <div class="form-group">
          <label>界面主题</label>
          <div class="theme-options">
            <div class="theme-option" :class="{ active: formData.theme === 'light' }" @click="switchTheme('light')">
              <div class="theme-preview light-theme"></div>
              <span>浅色</span>
            </div>
            <div class="theme-option" :class="{ active: formData.theme === 'dark' }" @click="switchTheme('dark')">
              <div class="theme-preview dark-theme"></div>
              <span>深色</span>
            </div>
          </div>
        </div>
      </div>
      
      <div class="settings-section">
        <h3>通知设置</h3>
        <div class="form-group checkbox-group">
          <input type="checkbox" id="email-notifications" v-model="formData.emailNotifications" />
          <label for="email-notifications">接收邮件通知</label>
        </div>
        <div class="form-group checkbox-group">
          <input type="checkbox" id="system-notifications" v-model="formData.systemNotifications" />
          <label for="system-notifications">接收系统通知</label>
        </div>
        <div class="form-group checkbox-group">
          <input type="checkbox" id="score-notifications" v-model="formData.scoreNotifications" />
          <label for="score-notifications">成绩更新通知</label>
        </div>
      </div>
      
      <div class="settings-section">
        <h3>安全设置</h3>
        <div class="form-group checkbox-group">
          <input type="checkbox" id="two-factor" v-model="formData.twoFactor" />
          <label for="two-factor">启用两步验证</label>
        </div>
        <div class="form-group">
          <label>登录历史</label>
          <div class="login-history">
            <div class="login-item" v-for="(item, index) in loginHistory" :key="index">
              <div class="login-info">
                <span class="login-device">{{ item.device }}</span>
                <span class="login-ip">{{ item.ip }}</span>
              </div>
              <div class="login-time">{{ item.time }}</div>
            </div>
          </div>
        </div>
      </div>
      
      <div class="form-actions">
        <button class="btn btn-primary" @click="saveSettings">保存设置</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AccountSettings',
  data() {
    return {
      formData: {
        language: 'zh-CN',
        timezone: 'Asia/Shanghai',
        theme: 'light',
        emailNotifications: true,
        systemNotifications: true,
        scoreNotifications: true,
        twoFactor: false
      },
      loginHistory: [
        {
          device: 'Windows 10 - Chrome',
          ip: '192.168.1.100',
          time: '2026-04-06 14:30:00'
        },
        {
          device: 'MacOS - Safari',
          ip: '192.168.1.101',
          time: '2026-04-05 10:15:00'
        },
        {
          device: 'Android - Chrome',
          ip: '192.168.1.102',
          time: '2026-04-04 18:45:00'
        }
      ]
    };
  },
  mounted() {
    this.loadSettings();
    // 应用保存的主题
    const savedTheme = localStorage.getItem('theme') || 'light';
    this.formData.theme = savedTheme;
    this.applyTheme(savedTheme);
  },
  methods: {
    async loadSettings() {
      try {
        // 调用API获取用户设置
        const response = await fetch('http://127.0.0.1:5000/api/user/settings');
        const data = await response.json();
        if (data.success) {
          this.formData = data.settings;
        }
      } catch (error) {
        console.error('获取设置失败:', error);
      }
    },
    async saveSettings() {
      try {
        // 调用API保存设置
        const response = await fetch('http://127.0.0.1:5000/api/user/settings', {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            settings: this.formData
          })
        });
        const data = await response.json();
        if (data.success) {
          // 应用主题
          this.applyTheme(this.formData.theme);
          // 保存到localStorage
          localStorage.setItem('theme', this.formData.theme);
          alert('账户设置保存成功！');
        } else {
          alert('保存失败: ' + data.message);
        }
      } catch (error) {
        console.error('保存设置失败:', error);
        alert('保存失败，请检查网络连接');
      }
    },
    applyTheme(theme) {
      // 移除所有主题类
      document.documentElement.classList.remove('light-theme', 'dark-theme');
      // 添加当前主题类
      const themeClass = theme === 'dark' ? 'dark-theme' : 'light-theme';
      document.documentElement.classList.add(themeClass);
      console.log('应用主题:', theme, '主题类:', themeClass);
      console.log('当前主题类:', document.documentElement.classList);
      
      // 直接修改body元素的背景颜色和文本颜色
      if (theme === 'dark') {
        document.body.style.backgroundColor = '#16171d';
        document.body.style.color = '#9ca3af';
      } else {
        document.body.style.backgroundColor = '#fff';
        document.body.style.color = '#6b6375';
      }
      console.log('直接修改body样式:', document.body.style.backgroundColor, document.body.style.color);
    },
    switchTheme(theme) {
      console.log('切换主题到:', theme);
      this.formData.theme = theme;
      // 保存到localStorage
      localStorage.setItem('theme', theme);
      console.log('保存主题到localStorage:', theme);
      // 应用主题
      this.applyTheme(theme);
    }
  }
};
</script>

<style scoped>
.settings-container {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

h2 {
  color: var(--text-h);
  margin-bottom: 30px;
  text-align: center;
  font-size: 24px;
  font-weight: 700;
  position: relative;
  padding-bottom: 15px;
}

h2::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 4px;
  background-color: var(--accent);
  border-radius: 2px;
}

.settings-card {
  background: var(--bg);
  border-radius: 12px;
  box-shadow: var(--shadow);
  padding: 30px;
  border: 1px solid var(--border);
  animation: fadeIn 0.5s ease-in-out;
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

.settings-section {
  margin-bottom: 40px;
  padding-bottom: 20px;
  border-bottom: 1px solid var(--border);
  animation: slideIn 0.5s ease-in-out;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.settings-section:last-child {
  border-bottom: none;
  margin-bottom: 30px;
  padding-bottom: 0;
}

.settings-section h3 {
  color: var(--text-h);
  margin-bottom: 20px;
  font-size: 18px;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 10px;
}

.settings-section h3::before {
  content: '';
  width: 4px;
  height: 20px;
  background-color: var(--accent);
  border-radius: 2px;
}

.form-group {
  margin-bottom: 20px;
  animation: fadeIn 0.5s ease-in-out;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
  transition: all 0.3s ease;
}

.form-group input[type="text"],
.form-group input[type="email"],
.form-group select {
  width: 100%;
  padding: 12px 16px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
  background-color: var(--bg);
  color: var(--text);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-bg);
  transform: translateY(-1px);
}

.checkbox-group {
  display: flex;
  align-items: center;
  padding: 10px;
  border-radius: 8px;
  transition: all 0.3s ease;
  cursor: pointer;
}

.checkbox-group:hover {
  background-color: var(--accent-bg);
}

.checkbox-group input[type="checkbox"] {
  margin-right: 10px;
  width: auto;
  transform: scale(1.2);
  cursor: pointer;
}

.checkbox-group label {
  margin: 0;
  cursor: pointer;
  font-weight: 500;
}

.theme-options {
  display: flex;
  gap: 20px;
  margin-top: 10px;
}

.theme-option {
  display: flex;
  flex-direction: column;
  align-items: center;
  cursor: pointer;
  padding: 10px;
  border-radius: 8px;
  transition: all 0.3s ease;
  width: 100px;
  border: 2px solid transparent;
}

.theme-option:hover {
  background-color: var(--accent-bg);
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.theme-option.active {
  background-color: var(--accent-bg);
  border: 2px solid var(--accent);
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.theme-preview {
  width: 80px;
  height: 50px;
  border-radius: 4px;
  margin-bottom: 8px;
  transition: all 0.3s ease;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.theme-option:hover .theme-preview {
  transform: scale(1.05);
}

.light-theme {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
}

.dark-theme {
  background-color: #1e293b;
  border: 1px solid #334155;
}

.login-history {
  background-color: var(--accent-bg);
  border-radius: 8px;
  padding: 20px;
  max-height: 200px;
  overflow-y: auto;
  border: 1px solid var(--border);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.login-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
  transition: all 0.3s ease;
}

.login-item:hover {
  padding-left: 10px;
  background-color: rgba(0, 0, 0, 0.05);
  border-radius: 4px;
}

.login-item:last-child {
  border-bottom: none;
}

.login-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.login-device {
  font-weight: 500;
  color: var(--text-h);
  font-size: 14px;
}

.login-ip {
  color: var(--text);
  font-size: 12px;
}

.login-time {
  color: var(--text);
  font-size: 12px;
  background-color: var(--border);
  padding: 4px 8px;
  border-radius: 4px;
}

.form-actions {
  margin-top: 30px;
  text-align: right;
  animation: fadeIn 0.5s ease-in-out;
}

.btn {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.btn-primary {
  background-color: var(--accent);
  color: white;
}

.btn-primary:hover {
  background-color: var(--accent);
  opacity: 0.9;
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}

/* 滚动条样式 */
.login-history::-webkit-scrollbar {
  width: 6px;
}

.login-history::-webkit-scrollbar-track {
  background: var(--border);
  border-radius: 3px;
}

.login-history::-webkit-scrollbar-thumb {
  background: var(--accent);
  border-radius: 3px;
}

.login-history::-webkit-scrollbar-thumb:hover {
  background: var(--accent);
  opacity: 0.8;
}
</style>