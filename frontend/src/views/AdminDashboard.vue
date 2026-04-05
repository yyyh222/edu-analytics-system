<template>
  <div class="dashboard">
    <h2>管理员仪表盘</h2>
    
    <!-- 导航菜单 -->
    <nav class="admin-nav">
      <ul>
        <li><router-link to="/admin">仪表盘</router-link></li>
        <li><router-link to="/admin/users">用户管理</router-link></li>
      </ul>
    </nav>
    
    <div class="stats">
      <div class="stat-card">
        <h3>总学生数</h3>
        <p>500人</p>
      </div>
      <div class="stat-card">
        <h3>总教师数</h3>
        <p>30人</p>
      </div>
      <div class="stat-card">
        <h3>总课程数</h3>
        <p>50门</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdminDashboard'
}
</script>
