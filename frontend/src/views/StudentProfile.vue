<template>
  <div class="student-profile">
    <div class="page-header">
      <h2>个人信息</h2>
      <p>查看和编辑你的个人资料</p>
    </div>
    
    <div class="profile-content">
      <div class="profile-sidebar">
        <div class="avatar-section">
          <div class="avatar-container">
            <div class="avatar">{{ userInitials }}</div>
            <button class="avatar-upload-btn">
              <span class="upload-icon">📷</span>
              <span class="upload-text">更换头像</span>
            </button>
          </div>
          <h3 class="user-name">{{ userInfo.name }}</h3>
          <p class="user-id">{{ userInfo.studentId }}</p>
          <p class="user-major">{{ userInfo.major }}</p>
        </div>
        
        <div class="profile-nav">
          <el-menu
            default-active="basic"
            class="profile-menu"
          >
            <el-menu-item index="basic">
              <span slot="title">基本信息</span>
            </el-menu-item>
            <el-menu-item index="contact">
              <span slot="title">联系方式</span>
            </el-menu-item>
            <el-menu-item index="education">
              <span slot="title">教育经历</span>
            </el-menu-item>
            <el-menu-item index="settings">
              <span slot="title">账号设置</span>
            </el-menu-item>
          </el-menu>
        </div>
      </div>
      
      <div class="profile-main">
        <div class="profile-card">
          <div class="card-header">
            <h3>基本信息</h3>
            <el-button type="primary" size="small" @click="editMode = !editMode">
              {{ editMode ? '取消' : '编辑' }}
            </el-button>
          </div>
          <div class="card-body">
            <el-form :model="userInfo" label-width="100px">
              <el-form-item label="姓名">
                <el-input v-if="editMode" v-model="userInfo.name" />
                <span v-else class="form-value">{{ userInfo.name }}</span>
              </el-form-item>
              <el-form-item label="学号">
                <span class="form-value">{{ userInfo.studentId }}</span>
              </el-form-item>
              <el-form-item label="性别">
                <el-radio-group v-if="editMode" v-model="userInfo.gender">
                  <el-radio label="男">男</el-radio>
                  <el-radio label="女">女</el-radio>
                </el-radio-group>
                <span v-else class="form-value">{{ userInfo.gender }}</span>
              </el-form-item>
              <el-form-item label="出生日期">
                <el-date-picker
                  v-if="editMode"
                  v-model="userInfo.birthdate"
                  type="date"
                  placeholder="选择日期"
                  style="width: 100%"
                />
                <span v-else class="form-value">{{ userInfo.birthdate }}</span>
              </el-form-item>
              <el-form-item label="专业">
                <el-input v-if="editMode" v-model="userInfo.major" />
                <span v-else class="form-value">{{ userInfo.major }}</span>
              </el-form-item>
              <el-form-item label="班级">
                <el-input v-if="editMode" v-model="userInfo.class" />
                <span v-else class="form-value">{{ userInfo.class }}</span>
              </el-form-item>
              <el-form-item label="入学年份">
                <el-input v-if="editMode" v-model="userInfo.enrollmentYear" />
                <span v-else class="form-value">{{ userInfo.enrollmentYear }}</span>
              </el-form-item>
              <el-form-item label="学制">
                <el-select v-if="editMode" v-model="userInfo.educationSystem">
                  <el-option label="4年" value="4年" />
                  <el-option label="3年" value="3年" />
                  <el-option label="2年" value="2年" />
                </el-select>
                <span v-else class="form-value">{{ userInfo.educationSystem }}</span>
              </el-form-item>
              <el-form-item v-if="editMode">
                <el-button type="primary" @click="saveChanges">保存</el-button>
                <el-button @click="cancelEdit">取消</el-button>
              </el-form-item>
            </el-form>
          </div>
        </div>
        
        <div class="profile-card">
          <div class="card-header">
            <h3>联系方式</h3>
          </div>
          <div class="card-body">
            <el-form :model="userInfo" label-width="100px">
              <el-form-item label="手机号码">
                <span class="form-value">{{ userInfo.phone }}</span>
              </el-form-item>
              <el-form-item label="电子邮箱">
                <span class="form-value">{{ userInfo.email }}</span>
              </el-form-item>
              <el-form-item label="家庭住址">
                <span class="form-value">{{ userInfo.address }}</span>
              </el-form-item>
            </el-form>
          </div>
        </div>
        
        <div class="profile-card">
          <div class="card-header">
            <h3>账号信息</h3>
          </div>
          <div class="card-body">
            <el-form label-width="100px">
              <el-form-item label="用户名">
                <span class="form-value">{{ userInfo.username }}</span>
              </el-form-item>
              <el-form-item label="账号状态">
                <el-tag type="success">正常</el-tag>
              </el-form-item>
              <el-form-item label="最后登录">
                <span class="form-value">{{ userInfo.lastLogin }}</span>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="changePassword">修改密码</el-button>
              </el-form-item>
            </el-form>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 修改密码对话框 -->
    <el-dialog
      v-model="passwordDialogVisible"
      title="修改密码"
      width="400px"
    >
      <el-form :model="passwordForm" label-width="100px">
        <el-form-item label="原密码">
          <el-input type="password" v-model="passwordForm.oldPassword" />
        </el-form-item>
        <el-form-item label="新密码">
          <el-input type="password" v-model="passwordForm.newPassword" />
        </el-form-item>
        <el-form-item label="确认密码">
          <el-input type="password" v-model="passwordForm.confirmPassword" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="passwordDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updatePassword">确认修改</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
export default {
  name: 'StudentProfile',
  data() {
    return {
      editMode: false,
      passwordDialogVisible: false,
      userInfo: {
        name: '张三',
        studentId: '20240001',
        gender: '男',
        birthdate: '2000-01-01',
        major: '计算机科学与技术',
        class: '计科2024-1班',
        enrollmentYear: '2024',
        educationSystem: '4年',
        phone: '13800138000',
        email: 'zhangsan@example.com',
        address: '北京市海淀区',
        username: 'zhangsan',
        lastLogin: '2024-01-01 10:00:00'
      },
      passwordForm: {
        oldPassword: '',
        newPassword: '',
        confirmPassword: ''
      }
    };
  },
  computed: {
    userInitials() {
      return this.userInfo.name.charAt(0);
    }
  },
  methods: {
    saveChanges() {
      // 实际应用中，这里应该调用API保存数据
      this.editMode = false;
      this.$message.success('信息保存成功');
    },
    cancelEdit() {
      // 实际应用中，这里应该重置为原始数据
      this.editMode = false;
    },
    changePassword() {
      this.passwordDialogVisible = true;
    },
    updatePassword() {
      // 实际应用中，这里应该调用API修改密码
      if (this.passwordForm.newPassword !== this.passwordForm.confirmPassword) {
        this.$message.error('两次输入的密码不一致');
        return;
      }
      this.passwordDialogVisible = false;
      this.$message.success('密码修改成功');
      // 重置表单
      this.passwordForm = {
        oldPassword: '',
        newPassword: '',
        confirmPassword: ''
      };
    }
  }
};
</script>

<style scoped>
.student-profile {
  padding: 20px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.page-header {
  margin-bottom: 30px;
}

.page-header h2 {
  margin: 0 0 10px 0;
  color: #1e40af;
  font-size: 24px;
  font-weight: 600;
}

.page-header p {
  margin: 0;
  color: #64748b;
  font-size: 14px;
}

.profile-content {
  display: grid;
  grid-template-columns: 300px 1fr;
  gap: 30px;
}

.profile-sidebar {
  background-color: #f8fafc;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.avatar-section {
  text-align: center;
  margin-bottom: 30px;
}

.avatar-container {
  position: relative;
  width: 120px;
  height: 120px;
  margin: 0 auto 20px;
}

.avatar {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  background-color: #1e40af;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 48px;
  font-weight: 600;
}

.avatar-upload-btn {
  position: absolute;
  bottom: 0;
  right: 0;
  background-color: #3b82f6;
  color: white;
  border: none;
  border-radius: 50%;
  width: 36px;
  height: 36px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  transition: background-color 0.3s ease;
}

.avatar-upload-btn:hover {
  background-color: #1d4ed8;
}

.upload-icon {
  font-size: 16px;
}

.upload-text {
  display: none;
}

.user-name {
  margin: 0 0 5px 0;
  color: #1e40af;
  font-size: 18px;
  font-weight: 600;
}

.user-id {
  margin: 0 0 5px 0;
  color: #64748b;
  font-size: 14px;
}

.user-major {
  margin: 0;
  color: #64748b;
  font-size: 14px;
}

.profile-nav {
  margin-top: 30px;
}

.profile-menu {
  border: none;
  background: none;
}

.profile-menu .el-menu-item {
  height: 48px;
  line-height: 48px;
  margin-bottom: 5px;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.profile-menu .el-menu-item:hover {
  background-color: #eff6ff;
  color: #1e40af;
}

.profile-menu .el-menu-item.is-active {
  background-color: #1e40af;
  color: white;
}

.profile-main {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.profile-card {
  background-color: #f8fafc;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid #e2e8f0;
}

.card-header h3 {
  margin: 0;
  color: #1e40af;
  font-size: 16px;
  font-weight: 600;
}

.card-body {
  padding-top: 10px;
}

.form-value {
  font-size: 14px;
  color: #1e293b;
  font-weight: 500;
}

@media (max-width: 768px) {
  .profile-content {
    grid-template-columns: 1fr;
  }
  
  .profile-sidebar {
    order: 1;
  }
  
  .profile-main {
    order: 2;
  }
}
</style>