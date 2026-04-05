<template>
  <div class="user-management">
    <h1>用户管理</h1>
    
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

