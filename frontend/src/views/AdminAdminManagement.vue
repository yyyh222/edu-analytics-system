<template>
  <div class="admin-admin-management">
    <div class="dashboard-header">
      <h1>管理员管理</h1>
      <p>管理系统管理员账户</p>
    </div>

    <div class="management-container">
      <!-- 搜索和筛选 -->
      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            placeholder="搜索管理员姓名或账号" 
            v-model="searchKeyword"
            @input="filterAdmins"
          >
          <button class="search-btn">🔍</button>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <button class="btn-primary" @click="addAdmin">添加管理员</button>
        <button class="btn-secondary" @click="importAdmins">导入管理员</button>
        <button class="btn-secondary" @click="exportAdmins">导出管理员</button>
        <button class="btn-secondary" @click="refreshData">
          <span class="btn-icon">↻</span>
          刷新数据
        </button>
        <button class="btn-danger" @click="batchDelete" :disabled="selectedAdmins.length === 0">批量删除</button>
      </div>

      <!-- 管理员表格 -->
      <div class="table-section">
        <table class="admin-table">
          <thead>
            <tr>
              <th>
                <input type="checkbox" v-model="selectAll" @change="selectAllAdmins">
              </th>
              <th>账号</th>
              <th>姓名</th>
              <th>联系方式</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(admin, index) in filteredAdmins" :key="index">
              <td>
                <input 
                  type="checkbox" 
                  v-model="selectedAdmins" 
                  :value="admin"
                  @change="updateSelectAll"
                >
              </td>
              <td>{{ admin.username }}</td>
              <td>{{ admin.name }}</td>
              <td>{{ admin.phone }}</td>
              <td>{{ admin.created_at }}</td>
              <td>
                <button class="edit-btn" @click="editAdmin(admin)">编辑</button>
                <button class="delete-btn" @click="deleteAdmin(admin)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredAdmins.length === 0" class="no-data">
          <div class="no-data-icon">👨‍💼</div>
          <p>暂无管理员数据</p>
        </div>
      </div>

      <!-- 分页 -->
      <div class="pagination">
        <button 
          class="page-btn" 
          :disabled="currentPage === 1"
          @click="currentPage--"
        >
          上一页
        </button>
        <span class="page-info">
          第 {{ currentPage }} 页，共 {{ totalPages }} 页
        </span>
        <button 
          class="page-btn" 
          :disabled="currentPage === totalPages"
          @click="currentPage++"
        >
          下一页
        </button>
      </div>
    </div>

    <!-- 管理员编辑模态框 -->
    <div v-if="editingAdmin" class="modal">
      <div class="modal-content">
        <h2>{{ editingAdmin.id ? '编辑管理员' : '添加管理员' }}</h2>
        <form @submit.prevent="saveAdmin">
          <div class="form-row">
            <div class="form-item">
              <label for="username">账号：</label>
              <input type="text" id="username" v-model="editingAdmin.username" :disabled="editingAdmin.id" required>
            </div>
            <div class="form-item">
              <label for="name">姓名：</label>
              <input type="text" id="name" v-model="editingAdmin.name" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="password">密码：</label>
              <input type="password" id="password" v-model="editingAdmin.password" :placeholder="editingAdmin.id ? '不修改请留空' : '请输入密码'">
            </div>
            <div class="form-item">
              <label for="phone">联系方式：</label>
              <input type="text" id="phone" v-model="editingAdmin.phone" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item full-width">
              <label for="email">邮箱：</label>
              <input type="email" id="email" v-model="editingAdmin.email">
            </div>
          </div>
          <div class="modal-actions">
            <button type="button" class="btn-secondary" @click="editingAdmin = null">取消</button>
            <button type="submit" class="btn-primary">保存</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdminAdminManagement',
  data() {
    return {
      admins: [],
      searchKeyword: '',
      selectedAdmins: [],
      selectAll: false,
      currentPage: 1,
      pageSize: 10,
      editingAdmin: null
    };
  },
  computed: {
    filteredAdmins() {
      let result = [...this.admins];
      
      // 搜索筛选
      if (this.searchKeyword) {
        const keyword = this.searchKeyword.toLowerCase();
        result = result.filter(admin => 
          admin.name.toLowerCase().includes(keyword) || 
          admin.username.toLowerCase().includes(keyword)
        );
      }
      
      // 分页
      const start = (this.currentPage - 1) * this.pageSize;
      const end = start + this.pageSize;
      return result.slice(start, end);
    },
    totalPages() {
      return Math.ceil(this.admins.length / this.pageSize);
    }
  },
  mounted() {
    this.fetchAdmins();
  },
  methods: {
    async fetchAdmins() {
      try {
        // 从后端API获取真实数据
        const response = await fetch('http://127.0.0.1:5000/api/admin/users');
        const data = await response.json();
        
        if (data.success) {
          // 过滤出管理员角色的用户
          this.admins = data.users
            .filter(user => user.role === 'admin')
            .map((user, index) => ({
              id: user.id,
              username: user.username,
              name: user.name,
              // 这里使用默认值，实际项目中应该从数据库获取完整信息
              phone: '13800138000',
              email: user.username + '@example.com',
              created_at: user.created_at || new Date().toISOString().split('T')[0]
            }));
        }
      } catch (error) {
        console.error('获取管理员列表失败:', error);
        // 使用模拟数据作为fallback
        this.admins = [
          { id: 1, username: 'admin1', name: '系统管理员', phone: '13800138000', email: 'admin1@example.com', created_at: '2023-01-01' }
        ];
      }
    },
    filterAdmins() {
      this.currentPage = 1;
    },
    selectAllAdmins() {
      if (this.selectAll) {
        this.selectedAdmins = [...this.filteredAdmins];
      } else {
        this.selectedAdmins = [];
      }
    },
    updateSelectAll() {
      this.selectAll = this.selectedAdmins.length === this.filteredAdmins.length;
    },
    addAdmin() {
      this.editingAdmin = {
        id: null,
        username: '',
        name: '',
        password: '',
        phone: '',
        email: ''
      };
    },
    editAdmin(admin) {
      this.editingAdmin = { ...admin };
    },
    async saveAdmin() {
      try {
        if (this.editingAdmin.id) {
          // 编辑现有管理员
          const response = await fetch(`http://127.0.0.1:5000/api/admin/users/${this.editingAdmin.id}`, {
            method: 'PUT',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({
              name: this.editingAdmin.name,
              password: this.editingAdmin.password,
              role: 'admin'
            })
          });
          
          const data = await response.json();
          if (data.success) {
            await this.fetchAdmins();
          } else {
            alert('编辑失败: ' + data.message);
          }
        } else {
          // 添加新管理员
          const response = await fetch('http://127.0.0.1:5000/api/admin/users', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({
              username: this.editingAdmin.username,
              password: this.editingAdmin.password || this.editingAdmin.username, // 使用用户名作为默认密码
              name: this.editingAdmin.name,
              role: 'admin'
            })
          });
          
          const data = await response.json();
          if (data.success) {
            await this.fetchAdmins();
          } else {
            alert('添加失败: ' + data.message);
          }
        }
        
        this.editingAdmin = null;
      } catch (error) {
        console.error('保存管理员失败:', error);
        alert('保存失败，请检查网络连接');
      }
    },
    async deleteAdmin(admin) {
      if (confirm('确定要删除该管理员吗？')) {
        try {
          const response = await fetch(`http://127.0.0.1:5000/api/admin/users/${admin.id}`, {
            method: 'DELETE'
          });
          const data = await response.json();
          if (data.success) {
            this.fetchAdmins();
          } else {
            alert('删除失败: ' + data.message);
          }
        } catch (error) {
          console.error('删除管理员失败:', error);
          alert('删除失败，请检查网络连接');
        }
      }
    },
    async batchDelete() {
      if (confirm(`确定要删除选中的 ${this.selectedAdmins.length} 个管理员吗？`)) {
        try {
          const selectedIds = this.selectedAdmins.map(a => a.id);
          for (const id of selectedIds) {
            await fetch(`http://127.0.0.1:5000/api/admin/users/${id}`, {
              method: 'DELETE'
            });
          }
          this.fetchAdmins();
          this.selectedAdmins = [];
          this.selectAll = false;
        } catch (error) {
          console.error('批量删除管理员失败:', error);
          alert('删除失败，请检查网络连接');
        }
      }
    },
    toast(message, duration = 2000) {
      // 创建toast元素
      const toast = document.createElement('div');
      toast.style.cssText = `
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: rgba(41, 128, 185, 0.9);
        color: white;
        padding: 12px 24px;
        border-radius: 6px;
        z-index: 9999;
        font-size: 14px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.15);
      `;
      toast.textContent = message;
      
      // 添加到页面
      document.body.appendChild(toast);
      
      // 自动移除
      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transition = 'opacity 0.3s';
        setTimeout(() => {
          document.body.removeChild(toast);
        }, 300);
      }, duration);
    },
    async refreshData() {
      try {
        await this.fetchAdmins();
        // 显示刷新成功提示
        this.toast('数据刷新成功！');
      } catch (error) {
        console.error('刷新数据时出错:', error);
        this.toast('数据刷新失败，请重试');
      }
    },
    importAdmins() {
      // 创建文件输入元素
      const input = document.createElement('input');
      input.type = 'file';
      input.accept = '.csv';
      
      input.onchange = async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        
        try {
          const text = await file.text();
          const rows = text.split('\n').filter(row => row.trim());
          
          // 跳过表头
          const adminData = rows.slice(1);
          
          if (adminData.length === 0) {
            this.toast('CSV文件为空或格式错误');
            return;
          }
          
          // 解析并添加管理员
          let successCount = 0;
          let errorCount = 0;
          
          for (const row of adminData) {
            const [username, name, phone, email] = row.split(',').map(item => item.trim());
            
            if (!username || !name) {
              errorCount++;
              continue;
            }
            
            try {
              const response = await fetch('http://127.0.0.1:5000/api/admin/users', {
                method: 'POST',
                headers: {
                  'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                  username: username,
                  password: username, // 使用账号作为默认密码
                  name: name,
                  role: 'admin'
                })
              });
              
              const data = await response.json();
              if (data.success) {
                successCount++;
              } else {
                errorCount++;
              }
            } catch (error) {
              console.error('添加管理员失败:', error);
              errorCount++;
            }
          }
          
          // 刷新数据
          await this.fetchAdmins();
          this.toast(`导入完成：成功 ${successCount} 个，失败 ${errorCount} 个`);
        } catch (error) {
          console.error('导入管理员数据失败:', error);
          this.toast('导入失败，请检查CSV文件格式');
        }
      };
      
      input.click();
    },
    exportAdmins() {
      // 导出管理员数据为CSV文件
      try {
        // 准备CSV内容
        let csvContent = '账号,姓名,联系方式,创建时间\n';
        
        this.admins.forEach(admin => {
          const row = [
            admin.username,
            admin.name,
            admin.phone,
            admin.created_at
          ];
          csvContent += row.join(',') + '\n';
        });
        
        // 创建Blob对象
        const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        
        // 创建下载链接
        const link = document.createElement('a');
        link.setAttribute('href', url);
        link.setAttribute('download', `管理员数据_${new Date().toISOString().slice(0, 10)}.csv`);
        link.style.visibility = 'hidden';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        this.toast('管理员数据导出成功！');
      } catch (error) {
        console.error('导出管理员数据失败:', error);
        this.toast('导出失败，请重试');
      }
    }
  }
};
</script>

<style scoped>
.admin-admin-management {
  padding: 20px;
  max-width: 1400px;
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

.management-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 搜索和筛选 */
.search-filter-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.search-bar {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.search-bar input {
  flex: 1;
  padding: 10px 15px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  background-color: var(--bg);
  color: var(--text);
}

.search-bar input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.search-btn {
  background: var(--accent);
  color: white;
  border: none;
  padding: 0 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 16px;
  transition: all 0.3s ease;
}

.search-btn:hover {
  background: #2563eb;
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.btn-primary {
  background: var(--accent);
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #2563eb;
}

.btn-secondary {
  background: var(--text-secondary);
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: #475569;
}

.btn-danger {
  background: var(--error);
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-danger:hover:not(:disabled) {
  background: #dc2626;
}

.btn-danger:disabled {
  background: var(--text-muted);
  cursor: not-allowed;
}

/* 表格区域 */
.table-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  overflow-x: auto;
  border: 1px solid var(--border);
}

.admin-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.admin-table th,
.admin-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
}

.admin-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
  white-space: nowrap;
}

.admin-table tr:hover {
  background-color: var(--bg-secondary);
}

.edit-btn {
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

.edit-btn:hover {
  background: #2563eb;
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
  color: var(--text-secondary);
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.no-data p {
  margin: 0;
  font-size: 16px;
}

/* 分页 */
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  padding: 20px;
  background: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.page-btn {
  background: var(--bg-secondary);
  color: var(--text);
  border: 1px solid var(--border);
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.page-btn:hover:not(:disabled) {
  background: var(--accent-bg);
}

.page-btn:disabled {
  color: var(--text-muted);
  cursor: not-allowed;
}

.page-info {
  color: var(--text-secondary);
  font-size: 14px;
}

/* 模态框 */
.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: var(--bg);
  padding: 30px;
  border-radius: 8px;
  box-shadow: var(--shadow-lg);
  width: 100%;
  max-width: 600px;
  animation: fadeIn 0.3s ease;
  border: 1px solid var(--border);
}

.modal-content h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 20px;
}

.form-row {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
  flex-wrap: wrap;
}

.form-item {
  flex: 1;
  min-width: 200px;
}

.form-item.full-width {
  flex: 100%;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.form-item input {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.form-item input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.form-item input:disabled {
  background: #f8fafc;
  color: #94a3b8;
  cursor: not-allowed;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 25px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .admin-admin-management {
    padding: 10px;
  }
  
  .search-bar {
    flex-direction: column;
  }
  
  .search-bar input {
    width: 100%;
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons button {
    width: 100%;
  }
  
  .admin-table th,
  .admin-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
  
  .form-row {
    flex-direction: column;
    gap: 15px;
  }
  
  .form-item {
    width: 100%;
    min-width: auto;
  }
}

@media (max-width: 480px) {
  .pagination {
    flex-direction: column;
    gap: 10px;
  }
  
  .page-btn {
    width: 100%;
    max-width: 200px;
  }
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>