<template>
  <div class="user-management">
    <div class="dashboard-header">
      <h1>用户管理</h1>
      <p>管理系统用户信息</p>
    </div>
    
    <!-- 添加用户按钮 -->
    <button class="add-btn" @click="showAddModal = true">添加用户</button>
    
    <!-- 用户列表 -->
    <table class="user-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>用户名</th>
          <th>角色</th>
          <th>姓名</th>
          <th>创建时间</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in users" :key="user.id">
          <td>{{ user.id }}</td>
          <td>{{ user.username }}</td>
          <td>{{ user.role }}</td>
          <td>{{ user.name }}</td>
          <td>{{ user.created_at }}</td>
          <td>
            <button class="edit-btn" @click="editUser(user)">编辑</button>
            <button class="delete-btn" @click="deleteUser(user.id)">删除</button>
          </td>
        </tr>
      </tbody>
    </table>
    
    <!-- 添加用户模态框 -->
    <div v-if="showAddModal" class="modal">
      <div class="modal-content">
        <h2>添加用户</h2>
        <form @submit.prevent="addUser">
          <div class="form-group">
            <label>用户名</label>
            <input type="text" v-model="newUser.username" required>
          </div>
          <div class="form-group">
            <label>密码</label>
            <input type="password" v-model="newUser.password" required>
          </div>
          <div class="form-group">
            <label>角色</label>
            <select v-model="newUser.role" required>
              <option value="student">学生</option>
              <option value="teacher">教师</option>
              <option value="admin">管理员</option>
            </select>
          </div>
          <div class="form-group">
            <label>姓名</label>
            <input type="text" v-model="newUser.name" required>
          </div>
          <div class="form-actions">
            <button type="submit" class="submit-btn">保存</button>
            <button type="button" class="cancel-btn" @click="showAddModal = false">取消</button>
          </div>
        </form>
      </div>
    </div>
    
    <!-- 编辑用户模态框 -->
    <div v-if="showEditModal" class="modal">
      <div class="modal-content">
        <h2>编辑用户</h2>
        <form @submit.prevent="updateUser">
          <div class="form-group">
            <label>用户名</label>
            <input type="text" v-model="editUserForm.username" disabled>
          </div>
          <div class="form-group">
            <label>密码</label>
            <input type="password" v-model="editUserForm.password" placeholder="留空则不修改">
          </div>
          <div class="form-group">
            <label>角色</label>
            <select v-model="editUserForm.role" required>
              <option value="student">学生</option>
              <option value="teacher">教师</option>
              <option value="admin">管理员</option>
            </select>
          </div>
          <div class="form-group">
            <label>姓名</label>
            <input type="text" v-model="editUserForm.name" required>
          </div>
          <div class="form-actions">
            <button type="submit" class="submit-btn">保存</button>
            <button type="button" class="cancel-btn" @click="showEditModal = false">取消</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      users: [],
      showAddModal: false,
      showEditModal: false,
      newUser: {
        username: '',
        password: '',
        role: 'student',
        name: ''
      },
      editUserForm: {
        id: '',
        username: '',
        password: '',
        role: 'student',
        name: ''
      }
    };
  },
  mounted() {
    this.fetchUsers();
  },
  methods: {
    async fetchUsers() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/admin/users');
        if (response.data.success) {
          this.users = response.data.users;
        }
      } catch (error) {
        console.error('获取用户列表失败:', error);
      }
    },
    async addUser() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/admin/users', this.newUser);
        if (response.data.success) {
          this.showAddModal = false;
          this.newUser = {
            username: '',
            password: '',
            role: 'student',
            name: ''
          };
          this.fetchUsers();
          alert('用户添加成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('添加用户失败:', error);
        alert('添加用户失败');
      }
    },
    editUser(user) {
      this.editUserForm = {
        id: user.id,
        username: user.username,
        password: '',
        role: user.role,
        name: user.name
      };
      this.showEditModal = true;
    },
    async updateUser() {
      try {
        const response = await axios.put(`http://127.0.0.1:5000/api/admin/users/${this.editUserForm.id}`, {
          password: this.editUserForm.password,
          role: this.editUserForm.role,
          name: this.editUserForm.name
        });
        if (response.data.success) {
          this.showEditModal = false;
          this.fetchUsers();
          alert('用户更新成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('更新用户失败:', error);
        alert('更新用户失败');
      }
    },
    async deleteUser(userId) {
      if (confirm('确定要删除这个用户吗？')) {
        try {
          const response = await axios.delete(`http://127.0.0.1:5000/api/admin/users/${userId}`);
          if (response.data.success) {
            this.fetchUsers();
            alert('用户删除成功');
          } else {
            alert(response.data.message);
          }
        } catch (error) {
          console.error('删除用户失败:', error);
          alert('删除用户失败');
        }
      }
    }
  }
};
</script>

<style scoped>
.user-management {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: #1e40af;
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.add-btn {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 20px;
  transition: all 0.3s ease;
}

.add-btn:hover {
  background: #2563eb;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.user-table {
  width: 100%;
  border-collapse: collapse;
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.user-table th,
.user-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.user-table th {
  background-color: #f8fafc;
  font-weight: 600;
  color: #1e40af;
}

.user-table tr:hover {
  background-color: #f8fafc;
}

.edit-btn,
.delete-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 500;
  transition: all 0.3s ease;
  margin-right: 8px;
}

.edit-btn {
  background: #3b82f6;
  color: white;
}

.edit-btn:hover {
  background: #2563eb;
}

.delete-btn {
  background: #ef4444;
  color: white;
}

.delete-btn:hover {
  background: #dc2626;
}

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
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  width: 100%;
  max-width: 500px;
  animation: fadeIn 0.3s ease;
}

.modal-content h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 20px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  box-sizing: border-box;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 25px;
  justify-content: flex-end;
}

.submit-btn,
.cancel-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.submit-btn {
  background: #3b82f6;
  color: white;
}

.submit-btn:hover {
  background: #2563eb;
}

.cancel-btn {
  background: #64748b;
  color: white;
}

.cancel-btn:hover {
  background: #475569;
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

