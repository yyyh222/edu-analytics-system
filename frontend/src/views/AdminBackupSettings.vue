<template>
  <div class="admin-backup-settings">
    <div class="dashboard-header">
      <h1>数据备份</h1>
      <p>管理系统数据的备份和恢复</p>
    </div>

    <div class="backup-container">
      <!-- 手动备份 -->
      <div class="backup-section">
        <h2 class="section-title">手动备份</h2>
        <div class="backup-card">
          <div class="backup-info">
            <p>创建系统数据的手动备份，包括所有用户、课程、成绩等数据。</p>
            <div class="backup-stats">
              <div class="stat-item">
                <span class="stat-label">上次备份：</span>
                <span class="stat-value">{{ lastBackupTime || '从未备份' }}</span>
              </div>
              <div class="stat-item">
                <span class="stat-label">备份文件大小：</span>
                <span class="stat-value">{{ lastBackupSize || 'N/A' }}</span>
              </div>
            </div>
          </div>
          <div class="backup-actions">
            <button class="btn-primary" @click="createBackup" :disabled="isCreatingBackup">
              {{ isCreatingBackup ? '备份中...' : '立即备份' }}
            </button>
          </div>
        </div>
      </div>

      <!-- 自动备份设置 -->
      <div class="backup-section">
        <h2 class="section-title">自动备份设置</h2>
        <div class="backup-card">
          <div class="settings-form">
            <div class="form-row">
              <div class="form-item">
                <label class="checkbox-label">
                  <input type="checkbox" v-model="autoBackup.enabled">
                  启用自动备份
                </label>
              </div>
            </div>
            <div class="form-row" v-if="autoBackup.enabled">
              <div class="form-item">
                <label for="backupFrequency">备份频率：</label>
                <select id="backupFrequency" v-model="autoBackup.frequency">
                  <option value="daily">每天</option>
                  <option value="weekly">每周</option>
                  <option value="monthly">每月</option>
                </select>
              </div>
              <div class="form-item">
                <label for="backupTime">备份时间：</label>
                <input type="time" id="backupTime" v-model="autoBackup.time">
              </div>
            </div>
            <div class="form-row" v-if="autoBackup.enabled">
              <div class="form-item">
                <label for="backupRetention">备份保留天数：</label>
                <input type="number" id="backupRetention" v-model.number="autoBackup.retention" min="1" max="365">
              </div>
              <div class="form-item">
                <label for="backupLocation">备份存储位置：</label>
                <select id="backupLocation" v-model="autoBackup.location">
                  <option value="local">本地存储</option>
                  <option value="cloud">云存储</option>
                </select>
              </div>
            </div>
          </div>
          <div class="backup-actions">
            <button class="btn-primary" @click="saveAutoBackupSettings" v-if="autoBackup.enabled">保存设置</button>
          </div>
        </div>
      </div>

      <!-- 备份历史 -->
      <div class="backup-section">
        <h2 class="section-title">备份历史</h2>
        <div class="backup-card">
          <div class="backup-history">
            <table class="backup-table">
              <thead>
                <tr>
                  <th>备份时间</th>
                  <th>备份类型</th>
                  <th>文件大小</th>
                  <th>状态</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(backup, index) in backupHistory" :key="index">
                  <td>{{ backup.time }}</td>
                  <td>{{ backup.type }}</td>
                  <td>{{ backup.size }}</td>
                  <td>
                    <span class="status-badge" :class="backup.status">{{ backup.status === 'success' ? '成功' : '失败' }}</span>
                  </td>
                  <td>
                    <button class="restore-btn" @click="restoreBackup(backup)">恢复</button>
                    <button class="download-btn" @click="downloadBackup(backup)">下载</button>
                    <button class="delete-btn" @click="deleteBackup(backup)">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
            <div v-if="backupHistory.length === 0" class="no-data">
              <div class="no-data-icon">📁</div>
              <p>暂无备份记录</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 数据恢复 -->
      <div class="backup-section">
        <h2 class="section-title">数据恢复</h2>
        <div class="backup-card">
          <div class="restore-info">
            <p class="warning">⚠️ 恢复数据将覆盖当前系统数据，请谨慎操作！</p>
            <div class="restore-options">
              <h3>恢复方式：</h3>
              <div class="restore-option">
                <label class="radio-label">
                  <input type="radio" v-model="restoreMethod" value="from-history">
                  从备份历史恢复
                </label>
              </div>
              <div class="restore-option">
                <label class="radio-label">
                  <input type="radio" v-model="restoreMethod" value="from-file">
                  从本地文件恢复
                </label>
                <input type="file" v-if="restoreMethod === 'from-file'" @change="handleFileUpload">
              </div>
            </div>
          </div>
          <div class="backup-actions">
            <button class="btn-danger" @click="confirmRestore" :disabled="!canRestore">
              确认恢复
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdminBackupSettings',
  data() {
    return {
      isCreatingBackup: false,
      lastBackupTime: '2024-01-15 14:30:00',
      lastBackupSize: '15.2 MB',
      autoBackup: {
        enabled: true,
        frequency: 'daily',
        time: '02:00',
        retention: 30,
        location: 'local'
      },
      backupHistory: [
        {
          time: '2024-01-15 14:30:00',
          type: '手动备份',
          size: '15.2 MB',
          status: 'success'
        },
        {
          time: '2024-01-14 02:00:00',
          type: '自动备份',
          size: '14.8 MB',
          status: 'success'
        },
        {
          time: '2024-01-13 02:00:00',
          type: '自动备份',
          size: '14.5 MB',
          status: 'success'
        }
      ],
      restoreMethod: 'from-history',
      selectedBackup: null,
      restoreFile: null
    };
  },
  computed: {
    canRestore() {
      return this.restoreMethod === 'from-history' || this.restoreFile !== null;
    }
  },
  methods: {
    createBackup() {
      this.isCreatingBackup = true;
      // 模拟备份过程
      setTimeout(() => {
        const newBackup = {
          time: new Date().toLocaleString('zh-CN'),
          type: '手动备份',
          size: (Math.random() * 5 + 10).toFixed(1) + ' MB',
          status: 'success'
        };
        this.backupHistory.unshift(newBackup);
        this.lastBackupTime = newBackup.time;
        this.lastBackupSize = newBackup.size;
        this.isCreatingBackup = false;
        alert('备份成功！');
      }, 2000);
    },
    saveAutoBackupSettings() {
      // 模拟保存设置
      setTimeout(() => {
        alert('自动备份设置保存成功！');
      }, 500);
    },
    restoreBackup(backup) {
      this.selectedBackup = backup;
      this.restoreMethod = 'from-history';
    },
    downloadBackup(backup) {
      // 模拟下载
      alert(`正在下载备份文件: ${backup.time}`);
    },
    deleteBackup(backup) {
      if (confirm('确定要删除这个备份吗？')) {
        this.backupHistory = this.backupHistory.filter(b => b.time !== backup.time);
        alert('备份已删除！');
      }
    },
    handleFileUpload(event) {
      this.restoreFile = event.target.files[0];
    },
    confirmRestore() {
      if (confirm('确定要恢复数据吗？这将覆盖当前系统数据！')) {
        // 模拟恢复过程
        setTimeout(() => {
          alert('数据恢复成功！系统将重新加载。');
        }, 2000);
      }
    }
  }
};
</script>

<style scoped>
.admin-backup-settings {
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

.backup-container {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.backup-section {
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

.backup-card {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.backup-info {
  flex: 1;
}

.backup-info p {
  color: var(--text-secondary);
  line-height: 1.6;
  margin-bottom: 15px;
}

.backup-stats {
  display: flex;
  gap: 30px;
  flex-wrap: wrap;
  margin-top: 15px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.stat-label {
  color: var(--text-secondary);
  font-size: 14px;
}

.stat-value {
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.backup-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
}

/* 表单样式 */
.settings-form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.form-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.form-item {
  flex: 1;
  min-width: 200px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.checkbox-label,
.radio-label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  color: var(--text);
}

.checkbox-label input[type="checkbox"],
.radio-label input[type="radio"] {
  width: 16px;
  height: 16px;
  cursor: pointer;
}

.form-item input[type="text"],
.form-item input[type="number"],
.form-item input[type="time"],
.form-item select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  background-color: var(--bg);
  color: var(--text);
}

.form-item input[type="file"] {
  margin-top: 10px;
  width: 100%;
}

.form-item input:focus,
.form-item select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

/* 表格样式 */
.backup-history {
  width: 100%;
  overflow-x: auto;
}

.backup-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.backup-table th,
.backup-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
}

.backup-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
  white-space: nowrap;
}

.backup-table tr:hover {
  background-color: var(--bg-secondary);
}

.status-badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-badge.success {
  background: var(--success-bg);
  color: var(--success);
}

.status-badge.failed {
  background: var(--error-bg);
  color: var(--error);
}

.restore-btn {
  background: var(--accent);
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  margin-right: 5px;
  transition: all 0.3s ease;
}

.restore-btn:hover {
  background: #2563eb;
}

.download-btn {
  background: var(--success);
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  margin-right: 5px;
  transition: all 0.3s ease;
}

.download-btn:hover {
  background: #059669;
}

.delete-btn {
  background: var(--error);
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.3s ease;
}

.delete-btn:hover {
  background: #dc2626;
}

.no-data {
  text-align: center;
  padding: 60px;
  color: #64748b;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.no-data p {
  margin: 0;
  font-size: 16px;
}

/* 恢复选项 */
.restore-info {
  flex: 1;
}

.warning {
  background: #fef3c7;
  color: #92400e;
  padding: 12px;
  border-radius: 6px;
  margin-bottom: 20px;
  font-weight: 500;
}

.restore-options h3 {
  color: #1e40af;
  margin-bottom: 15px;
  font-size: 16px;
}

.restore-option {
  margin-bottom: 15px;
}

/* 按钮样式 */
.btn-primary {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover:not(:disabled) {
  background: #2563eb;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.btn-primary:disabled {
  background: #94a3b8;
  cursor: not-allowed;
}

.btn-danger {
  background: #ef4444;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-danger:hover:not(:disabled) {
  background: #dc2626;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.btn-danger:disabled {
  background: #94a3b8;
  cursor: not-allowed;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .admin-backup-settings {
    padding: 10px;
  }
  
  .backup-section {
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
  
  .backup-stats {
    flex-direction: column;
    gap: 10px;
  }
  
  .backup-actions {
    flex-direction: column;
  }
  
  .backup-actions button {
    width: 100%;
  }
  
  .backup-table th,
  .backup-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
}
</style>