<template>
  <div class="dashboard">
    <div class="dashboard-header">
      <h2>教师仪表盘</h2>
      <p>欢迎回来，查看您的课程和学生数据</p>
    </div>
    
    <!-- 加载状态 -->
    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <p>加载中...</p>
    </div>
    
    <!-- 错误提示 -->
    <div v-else-if="error" class="error-container">
      <div class="error-icon">⚠️</div>
      <p>{{ error }}</p>
      <button class="retry-btn" @click="fetchTeacherData">重试</button>
    </div>
    
    <div v-else>
      <div class="stats">
        <div class="stat-card">
          <h3>总课程数</h3>
          <p>{{ courseCount }}门</p>
        </div>
        <div class="stat-card">
          <h3>总学生数</h3>
          <p>{{ totalStudents }}人</p>
        </div>
        <div class="stat-card">
          <h3>平均成绩</h3>
          <p>{{ avgScore }}分</p>
        </div>
      </div>
      
      <!-- 课程列表 -->
      <div class="course-list">
        <h3>我的课程</h3>
        <table class="course-table">
          <thead>
            <tr>
              <th>课程名称</th>
              <th>课程代码</th>
              <th>学分</th>
              <th>学生人数</th>
              <th>平均成绩</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="course in courses" :key="course.course_code">
              <td>{{ course.course_name }}</td>
              <td>{{ course.course_code }}</td>
              <td>{{ course.credits }}</td>
              <td>{{ course.student_count }}</td>
              <td>{{ course.avg_score || 0 }}</td>
            </tr>
            <tr v-if="courses.length === 0">
              <td colspan="5" class="empty-message">暂无课程数据</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'TeacherDashboard',
  data() {
    return {
      courses: [],
      courseCount: 0,
      totalStudents: 0,
      avgScore: 0,
      loading: false,
      error: ''
    };
  },
  mounted() {
    this.fetchTeacherData();
  },
  methods: {
    async fetchTeacherData() {
      this.loading = true;
      this.error = '';
      
      try {
        // 这里假设教师ID是1，实际应该从登录信息中获取
        const teacherId = 1;
        const response = await axios.get(`http://127.0.0.1:5000/teacher/courses?teacher_id=${teacherId}`);
        if (response.data.success) {
          this.courses = response.data.courses;
          this.courseCount = this.courses.length;
          
          // 计算总学生数和平均成绩
          this.totalStudents = this.courses.reduce((sum, course) => sum + (course.student_count || 0), 0);
          
          const scores = this.courses.map(course => course.avg_score || 0).filter(score => score > 0);
          if (scores.length > 0) {
            const totalScore = scores.reduce((sum, score) => sum + score, 0);
            this.avgScore = (totalScore / scores.length).toFixed(1);
          }
        } else {
          this.error = response.data.message || '获取数据失败';
        }
      } catch (error) {
        console.error('获取教师数据失败:', error);
        this.error = '网络错误，请检查后端服务是否运行';
        
        // 模拟数据，用于开发测试
        this.courses = [
          { course_name: '高等数学', course_code: 'MATH101', credits: 4, student_count: 45, avg_score: 78.5 },
          { course_name: '大学英语', course_code: 'ENGL101', credits: 3, student_count: 50, avg_score: 82.3 },
          { course_name: '计算机基础', course_code: 'COMP101', credits: 3, student_count: 48, avg_score: 85.7 }
        ];
        this.courseCount = this.courses.length;
        this.totalStudents = this.courses.reduce((sum, course) => sum + (course.student_count || 0), 0);
        const scores = this.courses.map(course => course.avg_score || 0).filter(score => score > 0);
        if (scores.length > 0) {
          const totalScore = scores.reduce((sum, score) => sum + score, 0);
          this.avgScore = (totalScore / scores.length).toFixed(1);
        }
      } finally {
        this.loading = false;
      }
    }
  }
}
</script>

<style scoped>
/* 加载状态 */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #64748b;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #e2e8f0;
  border-top: 4px solid #3b82f6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* 错误提示 */
.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #ef4444;
  text-align: center;
}

.error-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.error-container p {
  margin-bottom: 20px;
  font-size: 16px;
}

.retry-btn {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.retry-btn:hover {
  background: #2563eb;
}

/* 空数据提示 */
.empty-message {
  text-align: center;
  padding: 40px 0;
  color: #64748b;
  font-style: italic;
}
</style>

<style scoped>
.dashboard {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

h2 {
  color: #1e40af;
  margin-bottom: 30px;
  text-align: center;
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h2 {
  color: #1e40af;
  margin-bottom: 8px;
}

.dashboard-header p {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}

.stat-card {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  text-align: center;
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.stat-card h3 {
  color: #64748b;
  font-size: 14px;
  margin-bottom: 10px;
}

.stat-card p {
  color: #1e40af;
  font-size: 24px;
  font-weight: 600;
  margin: 0;
}

.course-list {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.course-list h3 {
  color: #1e40af;
  margin-bottom: 15px;
}

.course-table {
  width: 100%;
  border-collapse: collapse;
}

.course-table th,
.course-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.course-table th {
  background-color: #f8fafc;
  font-weight: 600;
  color: #1e40af;
}

.course-table tr:hover {
  background-color: #f8fafc;
}
</style>
