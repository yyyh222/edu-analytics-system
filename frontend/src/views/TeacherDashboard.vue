<template>
  <div class="dashboard">
    <h2>教师仪表盘</h2>
    
    <!-- 导航菜单 -->
    <nav class="teacher-nav">
      <ul>
        <li><router-link to="/teacher">仪表盘</router-link></li>
        <li><router-link to="/teacher/courses">课程管理</router-link></li>
        <li><router-link to="/teacher/scores">成绩管理</router-link></li>
      </ul>
    </nav>
    
    <div class="stats">
      <div class="stat-card">
        <h3>总课程数</h3>
        <p>10门</p>
      </div>
      <div class="stat-card">
        <h3>总学生数</h3>
        <p>200人</p>
      </div>
      <div class="stat-card">
        <h3>平均成绩</h3>
        <p>85分</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TeacherDashboard'
}
</script>
