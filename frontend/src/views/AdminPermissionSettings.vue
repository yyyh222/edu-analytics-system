<template>
  <div class="admin-permission-settings">
    <div class="dashboard-header">
      <h1>权限管理</h1>
      <p>配置不同角色的访问权限</p>
    </div>

    <div class="permissions-container">
      <!-- 角色选择 -->
      <div class="role-selection">
        <button 
          v-for="role in roles" 
          :key="role.value"
          class="role-btn"
          :class="{ active: selectedRole === role.value }"
          @click="selectRole(role.value)"
        >
          {{ role.label }}
        </button>
      </div>

      <!-- 权限设置 -->
      <div class="permission-settings">
        <h2 class="section-title">{{ getRoleLabel(selectedRole) }} 权限设置</h2>
        
        <!-- 权限矩阵 -->
        <div class="permission-matrix">
          <div class="matrix-header">
            <div class="resource-column">资源</div>
            <div class="action-column" v-for="action in actions" :key="action.value">
              {{ action.label }}
            </div>
          </div>
          
          <div class="matrix-body">
            <div 
              v-for="resource in resources" 
              :key="resource.value"
              class="resource-row"
            >
              <div class="resource-name">
                {{ resource.label }}
                <span class="resource-desc">{{ resource.description }}</span>
              </div>
              <div class="action-cells">
                <div 
                  v-for="action in actions" 
                  :key="action.value"
                  class="action-cell"
                >
                  <input 
                    type="checkbox" 
                    :id="`${selectedRole}-${resource.value}-${action.value}`"
                    :checked="hasPermission(selectedRole, resource.value, action.value)"
                    @change="togglePermission(selectedRole, resource.value, action.value)"
                  >
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 操作按钮 -->
        <div class="action-buttons">
          <button class="btn-primary" @click="savePermissions">保存权限设置</button>
          <button class="btn-secondary" @click="resetPermissions">恢复默认权限</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdminPermissionSettings',
  data() {
    return {
      selectedRole: 'admin',
      roles: [
        { value: 'admin', label: '管理员' },
        { value: 'teacher', label: '教师' },
        { value: 'student', label: '学生' }
      ],
      actions: [
        { value: 'view', label: '查看' },
        { value: 'create', label: '创建' },
        { value: 'edit', label: '编辑' },
        { value: 'delete', label: '删除' },
        { value: 'export', label: '导出' }
      ],
      resources: [
        { value: 'dashboard', label: '仪表盘', description: '系统仪表盘' },
        { value: 'students', label: '学生管理', description: '学生信息管理' },
        { value: 'teachers', label: '教师管理', description: '教师信息管理' },
        { value: 'admins', label: '管理员管理', description: '管理员信息管理' },
        { value: 'courses', label: '课程管理', description: '课程信息管理' },
        { value: 'scores', label: '成绩管理', description: '学生成绩管理' },
        { value: 'attendance', label: '考勤管理', description: '学生考勤管理' },
        { value: 'statistics', label: '统计分析', description: '数据统计分析' },
        { value: 'settings', label: '系统设置', description: '系统配置管理' }
      ],
      permissions: {
        admin: {
          dashboard: ['view', 'create', 'edit', 'delete', 'export'],
          students: ['view', 'create', 'edit', 'delete', 'export'],
          teachers: ['view', 'create', 'edit', 'delete', 'export'],
          admins: ['view', 'create', 'edit', 'delete', 'export'],
          courses: ['view', 'create', 'edit', 'delete', 'export'],
          scores: ['view', 'create', 'edit', 'delete', 'export'],
          attendance: ['view', 'create', 'edit', 'delete', 'export'],
          statistics: ['view', 'create', 'edit', 'delete', 'export'],
          settings: ['view', 'create', 'edit', 'delete', 'export']
        },
        teacher: {
          dashboard: ['view'],
          students: ['view'],
          teachers: ['view'],
          admins: [],
          courses: ['view', 'create', 'edit', 'delete', 'export'],
          scores: ['view', 'create', 'edit', 'delete', 'export'],
          attendance: ['view', 'create', 'edit', 'delete', 'export'],
          statistics: ['view', 'export'],
          settings: []
        },
        student: {
          dashboard: ['view'],
          students: ['view'],
          teachers: ['view'],
          admins: [],
          courses: ['view'],
          scores: ['view'],
          attendance: ['view'],
          statistics: ['view'],
          settings: []
        }
      },
      defaultPermissions: {
        admin: {
          dashboard: ['view', 'create', 'edit', 'delete', 'export'],
          students: ['view', 'create', 'edit', 'delete', 'export'],
          teachers: ['view', 'create', 'edit', 'delete', 'export'],
          admins: ['view', 'create', 'edit', 'delete', 'export'],
          courses: ['view', 'create', 'edit', 'delete', 'export'],
          scores: ['view', 'create', 'edit', 'delete', 'export'],
          attendance: ['view', 'create', 'edit', 'delete', 'export'],
          statistics: ['view', 'create', 'edit', 'delete', 'export'],
          settings: ['view', 'create', 'edit', 'delete', 'export']
        },
        teacher: {
          dashboard: ['view'],
          students: ['view'],
          teachers: ['view'],
          admins: [],
          courses: ['view', 'create', 'edit', 'delete', 'export'],
          scores: ['view', 'create', 'edit', 'delete', 'export'],
          attendance: ['view', 'create', 'edit', 'delete', 'export'],
          statistics: ['view', 'export'],
          settings: []
        },
        student: {
          dashboard: ['view'],
          students: ['view'],
          teachers: ['view'],
          admins: [],
          courses: ['view'],
          scores: ['view'],
          attendance: ['view'],
          statistics: ['view'],
          settings: []
        }
      }
    };
  },
  methods: {
    selectRole(role) {
      this.selectedRole = role;
    },
    getRoleLabel(roleValue) {
      const role = this.roles.find(r => r.value === roleValue);
      return role ? role.label : '';
    },
    hasPermission(role, resource, action) {
      return this.permissions[role][resource].includes(action);
    },
    togglePermission(role, resource, action) {
      const index = this.permissions[role][resource].indexOf(action);
      if (index !== -1) {
        this.permissions[role][resource].splice(index, 1);
      } else {
        this.permissions[role][resource].push(action);
      }
    },
    savePermissions() {
      // 模拟保存权限设置到后端
      setTimeout(() => {
        alert('权限设置保存成功！');
      }, 500);
    },
    resetPermissions() {
      if (confirm('确定要恢复默认权限设置吗？')) {
        this.permissions = JSON.parse(JSON.stringify(this.defaultPermissions));
        alert('已恢复默认权限设置！');
      }
    }
  }
};
</script>

<style scoped>
.admin-permission-settings {
  padding: 20px;
  max-width: 1400px;
  margin: 0 auto;
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: var(--text-h);
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: var(--text);
  font-size: 14px;
  margin: 0;
}

.permissions-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 角色选择 */
.role-selection {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  background: var(--bg);
  padding: 20px;
  border-radius: 8px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.role-btn {
  background: #f1f5f9;
  color: #1e40af;
  border: 1px solid #e2e8f0;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.role-btn:hover {
  background: #e2e8f0;
  transform: translateY(-2px);
}

.role-btn.active {
  background: #3b82f6;
  color: white;
  border-color: #3b82f6;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

/* 权限设置 */
.permission-settings {
  background: var(--bg);
  border-radius: 8px;
  padding: 25px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.section-title {
  color: var(--text-h);
  margin-bottom: 25px;
  font-size: 18px;
  border-bottom: 2px solid #3b82f6;
  padding-bottom: 10px;
}

/* 权限矩阵 */
.permission-matrix {
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
  margin-bottom: 25px;
}

.matrix-header {
  display: flex;
  background: #f8fafc;
  border-bottom: 1px solid var(--border);
  font-weight: 600;
}

.resource-column {
  flex: 2;
  padding: 15px;
  border-right: 1px solid var(--border);
  color: var(--text-h);
  font-weight: 600;
}

.action-column {
  flex: 1;
  padding: 15px;
  text-align: center;
  border-right: 1px solid var(--border);
  color: var(--text-h);
  font-weight: 600;
}

.action-column:last-child {
  border-right: none;
}

.matrix-body {
  max-height: 500px;
  overflow-y: auto;
  background: var(--bg);
}

.resource-row {
  display: flex;
  border-bottom: 1px solid var(--border);
  transition: background-color 0.3s ease;
}

.resource-row:hover {
  background-color: #f8fafc;
}

.resource-name {
  flex: 2;
  padding: 15px;
  border-right: 1px solid var(--border);
}

.resource-name .resource-desc {
  display: block;
  font-size: 12px;
  color: var(--text);
  margin-top: 4px;
  font-weight: normal;
}

.action-cells {
  flex: 3;
  display: flex;
}

.action-cell {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border-right: 1px solid var(--border);
  padding: 15px;
}

.action-cell:last-child {
  border-right: none;
}

.action-cell input[type="checkbox"] {
  width: 18px;
  height: 18px;
  cursor: pointer;
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  gap: 15px;
  justify-content: flex-end;
}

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

.btn-primary:hover {
  background: #2563eb;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.btn-secondary {
  background: #64748b;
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

/* 深色主题适配 */
html.dark-theme .matrix-header {
  background: #27272a;
  color: #fafafa;
}

html.dark-theme .resource-row:hover {
  background: #27272a;
}

html.dark-theme .resource-column {
  color: #fafafa;
}

html.dark-theme .action-column {
  color: #fafafa;
}

html.dark-theme .resource-name {
  color: #fafafa;
}

html.dark-theme .resource-name .resource-desc {
  color: #9ca3af;
}

html.dark-theme .btn-secondary {
  background: #3f3f46;
  color: #fafafa;
}

html.dark-theme .btn-secondary:hover {
  background: #52525b;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .resource-column {
    flex: 3;
  }
  
  .action-column {
    flex: 1.5;
  }
  
  .action-cells {
    flex: 4.5;
  }
}

@media (max-width: 768px) {
  .admin-permission-settings {
    padding: 10px;
  }
  
  .role-selection {
    flex-direction: column;
  }
  
  .role-btn {
    width: 100%;
  }
  
  .permission-settings {
    padding: 20px;
  }
  
  .permission-matrix {
    overflow-x: auto;
  }
  
  .matrix-header,
  .resource-row {
    min-width: 800px;
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons button {
    width: 100%;
  }
}
</style>