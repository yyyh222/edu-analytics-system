<template>
  <div class="admin-basic-settings">
    <div class="dashboard-header">
      <h1>基本设置</h1>
      <p>配置系统的基本信息</p>
    </div>

    <div class="settings-container">
      <!-- 系统信息设置 -->
      <div class="settings-section">
        <h2 class="section-title">系统信息</h2>
        <div class="settings-form">
          <div class="form-row">
            <div class="form-item full-width">
              <label for="systemName">系统名称：</label>
              <input type="text" id="systemName" v-model="settings.systemName" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item full-width">
              <label for="systemDescription">系统描述：</label>
              <textarea id="systemDescription" v-model="settings.systemDescription" rows="3"></textarea>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="systemVersion">系统版本：</label>
              <input type="text" id="systemVersion" v-model="settings.systemVersion" required>
            </div>
            <div class="form-item">
              <label for="systemStatus">系统状态：</label>
              <select id="systemStatus" v-model="settings.systemStatus" required>
                <option value="online">在线</option>
                <option value="maintenance">维护中</option>
                <option value="offline">离线</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      <!-- 学校信息设置 -->
      <div class="settings-section">
        <h2 class="section-title">学校信息</h2>
        <div class="settings-form">
          <div class="form-row">
            <div class="form-item full-width">
              <label for="schoolName">学校名称：</label>
              <input type="text" id="schoolName" v-model="settings.schoolName" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item full-width">
              <label for="schoolAddress">学校地址：</label>
              <input type="text" id="schoolAddress" v-model="settings.schoolAddress">
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="schoolPhone">联系电话：</label>
              <input type="text" id="schoolPhone" v-model="settings.schoolPhone">
            </div>
            <div class="form-item">
              <label for="schoolEmail">联系邮箱：</label>
              <input type="email" id="schoolEmail" v-model="settings.schoolEmail">
            </div>
          </div>
        </div>
      </div>

      <!-- 系统参数设置 -->
      <div class="settings-section">
        <h2 class="section-title">系统参数</h2>
        <div class="settings-form">
          <div class="form-row">
            <div class="form-item">
              <label for="maxLoginAttempts">最大登录尝试次数：</label>
              <input type="number" id="maxLoginAttempts" v-model.number="settings.maxLoginAttempts" min="1" max="10" required>
            </div>
            <div class="form-item">
              <label for="sessionTimeout">会话超时时间（分钟）：</label>
              <input type="number" id="sessionTimeout" v-model.number="settings.sessionTimeout" min="5" max="120" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="pageSize">默认分页大小：</label>
              <input type="number" id="pageSize" v-model.number="settings.pageSize" min="5" max="50" required>
            </div>
            <div class="form-item">
              <label for="dataRetention">数据保留时间（天）：</label>
              <input type="number" id="dataRetention" v-model.number="settings.dataRetention" min="30" max="3650" required>
            </div>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <button class="btn-primary" @click="saveSettings">保存设置</button>
        <button class="btn-secondary" @click="resetSettings">恢复默认</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdminBasicSettings',
  data() {
    return {
      settings: {
        // 系统信息
        systemName: '教育数据分析系统',
        systemDescription: '基于大数据的在线教育数据可视化分析系统',
        systemVersion: '1.0.0',
        systemStatus: 'online',
        // 学校信息
        schoolName: '示例大学',
        schoolAddress: '北京市海淀区',
        schoolPhone: '010-12345678',
        schoolEmail: 'contact@example.edu.cn',
        // 系统参数
        maxLoginAttempts: 5,
        sessionTimeout: 30,
        pageSize: 10,
        dataRetention: 365
      },
      defaultSettings: {
        // 系统信息
        systemName: '教育数据分析系统',
        systemDescription: '基于大数据的在线教育数据可视化分析系统',
        systemVersion: '1.0.0',
        systemStatus: 'online',
        // 学校信息
        schoolName: '示例大学',
        schoolAddress: '北京市海淀区',
        schoolPhone: '010-12345678',
        schoolEmail: 'contact@example.edu.cn',
        // 系统参数
        maxLoginAttempts: 5,
        sessionTimeout: 30,
        pageSize: 10,
        dataRetention: 365
      }
    };
  },
  mounted() {
    this.loadSettings();
  },
  methods: {
    loadSettings() {
      // 模拟从后端加载设置
      setTimeout(() => {
        console.log('设置加载完成');
      }, 500);
    },
    saveSettings() {
      // 模拟保存设置到后端
      setTimeout(() => {
        alert('设置保存成功！');
      }, 500);
    },
    resetSettings() {
      if (confirm('确定要恢复默认设置吗？')) {
        this.settings = { ...this.defaultSettings };
        alert('已恢复默认设置！');
      }
    }
  }
};
</script>

<style scoped>
.admin-basic-settings {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
  background-color: var(--bg-secondary);
  min-height: calc(100vh - 60px);
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: var(--text);
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0;
}

.settings-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

.settings-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 25px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.section-title {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
  border-bottom: 2px solid var(--accent);
  padding-bottom: 10px;
}

.settings-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.form-item {
  flex: 1;
  min-width: 250px;
}

.form-item.full-width {
  flex: 100%;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.form-item input,
.form-item select,
.form-item textarea {
  width: 100%;
  padding: 10px 15px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background-color: var(--bg);
  color: var(--text);
}

.form-item input:focus,
.form-item select:focus,
.form-item textarea:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.form-item textarea {
  resize: vertical;
  min-height: 80px;
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  gap: 15px;
  justify-content: flex-end;
  margin-top: 20px;
  padding: 20px;
  background: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.btn-primary {
  background: var(--accent);
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #2563eb;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.btn-secondary {
  background: var(--text-secondary);
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: #475569;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(100, 116, 139, 0.3);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .admin-basic-settings {
    padding: 10px;
  }
  
  .settings-section {
    padding: 20px;
  }
  
  .form-row {
    flex-direction: column;
    gap: 15px;
  }
  
  .form-item {
    width: 100%;
    min-width: auto;
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons button {
    width: 100%;
  }
}
</style>