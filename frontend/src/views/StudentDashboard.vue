<template>
  <div class="dashboard">
    <div class="dashboard-header">
      <h2>学生仪表盘</h2>
      <p>欢迎回来，查看您的学习数据</p>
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
      <button class="retry-btn" @click="fetchStudentData">重试</button>
    </div>
    
    <div v-else>
      <div class="stats">
        <div class="stat-card">
          <h3>我的成绩</h3>
          <p>平均分: {{ avgScore }}</p>
        </div>
        <div class="stat-card">
          <h3>课程数量</h3>
          <p>{{ courseCount }}门</p>
        </div>
        <div class="stat-card">
          <h3>未完成作业</h3>
          <p>{{ pendingAssignments }}个</p>
        </div>
      </div>
      
      <!-- 成绩列表 -->
      <div class="score-list">
        <h3>我的课程成绩</h3>
        <table class="score-table">
          <thead>
            <tr>
              <th>课程名称</th>
              <th>成绩</th>
              <th>学期</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="score in scores" :key="score.course_name + score.semester">
              <td>{{ score.course_name }}</td>
              <td>{{ score.score }}</td>
              <td>{{ score.semester }}</td>
            </tr>
            <tr v-if="scores.length === 0">
              <td colspan="3" class="empty-message">暂无成绩数据</td>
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
  name: 'StudentDashboard',
  data() {
    return {
      scores: [],
      avgScore: 0,
      courseCount: 0,
      pendingAssignments: 0,
      loading: false,
      error: ''
    };
  },
  mounted() {
    this.fetchStudentData();
  },
  methods: {
    async fetchStudentData() {
      this.loading = true;
      this.error = '';
      
      try {
        // 这里假设学生ID是1，实际应该从登录信息中获取
        const studentId = 1;
        const response = await axios.get(`http://127.0.0.1:5000/student/scores?student_id=${studentId}`);
        if (response.data.success) {
          this.scores = response.data.scores;
          this.courseCount = this.scores.length;
          
          // 计算平均分
          if (this.scores.length > 0) {
            const totalScore = this.scores.reduce((sum, score) => sum + score.score, 0);
            this.avgScore = (totalScore / this.scores.length).toFixed(1);
          }
          
          // 模拟未完成作业数量
          this.pendingAssignments = Math.floor(Math.random() * 5);
        } else {
          this.error = response.data.message || '获取数据失败';
        }
      } catch (error) {
        console.error('获取学生数据失败:', error);
        this.error = '网络错误，请检查后端服务是否运行';
        
        // 模拟数据，用于开发测试
        this.scores = [
          { course_name: '高等数学', score: 85, semester: '2023-2024第一学期' },
          { course_name: '大学英语', score: 78, semester: '2023-2024第一学期' },
          { course_name: '计算机基础', score: 92, semester: '2023-2024第一学期' },
          { course_name: '物理', score: 75, semester: '2023-2024第二学期' },
          { course_name: '化学', score: 88, semester: '2023-2024第二学期' }
        ];
        this.courseCount = this.scores.length;
        if (this.scores.length > 0) {
          const totalScore = this.scores.reduce((sum, score) => sum + score.score, 0);
          this.avgScore = (totalScore / this.scores.length).toFixed(1);
        }
        this.pendingAssignments = Math.floor(Math.random() * 5);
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

.score-list {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.score-list h3 {
  color: #1e40af;
  margin-bottom: 15px;
}

.score-table {
  width: 100%;
  border-collapse: collapse;
}

.score-table th,
.score-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.score-table th {
  background-color: #f8fafc;
  font-weight: 600;
  color: #1e40af;
}

.score-table tr:hover {
  background-color: #f8fafc;
}
</style>
