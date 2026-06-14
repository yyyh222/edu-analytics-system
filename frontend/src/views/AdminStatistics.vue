<template>
  <div class="admin-statistics">
    <div class="dashboard-header">
      <h1>统计数据</h1>
      <p>系统整体数据统计</p>
    </div>

    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <p>数据加载中...</p>
    </div>

    <div v-else-if="error" class="error-container">
      <div class="error-icon">⚠️</div>
      <p>{{ error }}</p>
      <button class="btn-secondary" @click="refreshStatistics">重试</button>
    </div>

    <div v-else class="statistics-container">
      <!-- 整体统计 -->
      <div class="overall-stats">
        <h2>整体统计</h2>
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-icon">👥</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.totalStudents }}</div>
              <div class="stat-label">总学生数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">👨‍🏫</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.totalTeachers }}</div>
              <div class="stat-label">总教师数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📚</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.totalCourses }}</div>
              <div class="stat-label">总课程数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📊</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.totalScores }}</div>
              <div class="stat-label">总成绩数</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 学生统计 -->
      <div class="chart-section">
        <h2>学生统计</h2>
        <div class="chart-grid">
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📈</div>
              <p>学生增长趋势</p>
              <p class="chart-desc">显示学生数量的变化趋势</p>
            </div>
          </div>
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📊</div>
              <p>学生院系分布</p>
              <p class="chart-desc">显示各院系的学生数量分布</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 课程统计 -->
      <div class="chart-section">
        <h2>课程统计</h2>
        <div class="chart-grid">
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📚</div>
              <p>课程类型分布</p>
              <p class="chart-desc">显示不同类型课程的分布</p>
            </div>
          </div>
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📈</div>
              <p>课程开设趋势</p>
              <p class="chart-desc">显示课程开设数量的变化趋势</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 成绩统计 -->
      <div class="chart-section">
        <h2>成绩统计</h2>
        <div class="chart-grid">
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📊</div>
              <p>成绩分布</p>
              <p class="chart-desc">显示成绩的分布情况</p>
            </div>
          </div>
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📈</div>
              <p>成绩趋势</p>
              <p class="chart-desc">显示成绩的变化趋势</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 教师统计 -->
      <div class="chart-section">
        <h2>教师统计</h2>
        <div class="chart-grid">
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">👨‍🏫</div>
              <p>教师职称分布</p>
              <p class="chart-desc">显示不同职称的教师分布</p>
            </div>
          </div>
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📊</div>
              <p>教师院系分布</p>
              <p class="chart-desc">显示各院系的教师数量分布</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 系统统计 -->
      <div class="chart-section">
        <h2>系统统计</h2>
        <div class="chart-grid">
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">📈</div>
              <p>系统访问量</p>
              <p class="chart-desc">显示系统的访问量趋势</p>
            </div>
          </div>
          <div class="chart-item">
            <div class="chart-placeholder">
              <div class="chart-icon">👥</div>
              <p>用户活跃度</p>
              <p class="chart-desc">显示用户的活跃情况</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 数据概览 -->
      <div class="overview-section">
        <h2>数据概览</h2>
        <div class="overview-grid">
          <div class="overview-item">
            <h3>学生数据</h3>
            <ul class="overview-list">
              <li><span>总学生数：</span>{{ overallStats.totalStudents }}</li>
              <li><span>男生数：</span>{{ overallStats.maleStudents }}</li>
              <li><span>女生数：</span>{{ overallStats.femaleStudents }}</li>
              <li><span>平均年龄：</span>{{ overallStats.avgAge }}岁</li>
            </ul>
          </div>
          <div class="overview-item">
            <h3>教师数据</h3>
            <ul class="overview-list">
              <li><span>总教师数：</span>{{ overallStats.totalTeachers }}</li>
              <li><span>教授：</span>{{ overallStats.professors }}</li>
              <li><span>副教授：</span>{{ overallStats.associateProfessors }}</li>
              <li><span>讲师：</span>{{ overallStats.lecturers }}</li>
            </ul>
          </div>
          <div class="overview-item">
            <h3>课程数据</h3>
            <ul class="overview-list">
              <li><span>总课程数：</span>{{ overallStats.totalCourses }}</li>
              <li><span>必修课：</span>{{ overallStats.requiredCourses }}</li>
              <li><span>选修课：</span>{{ overallStats.electiveCourses }}</li>
              <li><span>平均课时：</span>{{ overallStats.avgCourseHours }}课时</li>
            </ul>
          </div>
          <div class="overview-item">
            <h3>成绩数据</h3>
            <ul class="overview-list">
              <li><span>总成绩数：</span>{{ overallStats.totalScores }}</li>
              <li><span>平均分：</span>{{ overallStats.avgScore }}</li>
              <li><span>及格率：</span>{{ overallStats.passRate }}%</li>
              <li><span>优秀率：</span>{{ overallStats.excellentRate }}%</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <button class="btn-primary" @click="exportStatistics">导出统计数据</button>
        <button class="btn-secondary" @click="refreshStatistics">刷新数据</button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AdminStatistics',
  data() {
    return {
      overallStats: {
        totalStudents: 0,
        totalTeachers: 0,
        totalCourses: 0,
        totalScores: 0,
        maleStudents: 0,
        femaleStudents: 0,
        avgAge: 0,
        professors: 0,
        associateProfessors: 0,
        lecturers: 0,
        requiredCourses: 0,
        electiveCourses: 0,
        avgCourseHours: 0,
        avgScore: 0,
        passRate: 0,
        excellentRate: 0
      },
      loading: true,
      error: ''
    };
  },
  mounted() {
    this.fetchStatistics();
  },
  methods: {
    async fetchStatistics() {
      this.loading = true;
      this.error = '';
      
      try {
        // 获取学生总数
        const studentsResponse = await axios.get('/api/admin/students?limit=1');
        if (studentsResponse.data.success) {
          this.overallStats.totalStudents = studentsResponse.data.total || 0;
        }
        
        // 获取用户总数（教师）
        const usersResponse = await axios.get('/api/admin/users');
        if (usersResponse.data.success) {
          const teachers = usersResponse.data.users.filter(u => u.role === 'teacher');
          this.overallStats.totalTeachers = teachers.length || 0;
        }
        
        // 获取课程总数
        const coursesResponse = await axios.get('/api/courses');
        if (coursesResponse.data.success) {
          this.overallStats.totalCourses = coursesResponse.data.courses.length || 0;
        }
        
        // 获取成绩总数
        const scoreCountResponse = await axios.get('/api/scores/count');
          if (scoreCountResponse.data.success) {
            this.overallStats.totalScores = scoreCountResponse.data.count || 0;
          }
          
          // 计算其他统计数据（模拟值，实际项目中可以从数据库查询）
          this.overallStats.maleStudents = Math.floor(this.overallStats.totalStudents * 0.55);
          this.overallStats.femaleStudents = this.overallStats.totalStudents - this.overallStats.maleStudents;
          this.overallStats.avgAge = 20;
          this.overallStats.professors = Math.floor(this.overallStats.totalTeachers * 0.2);
          this.overallStats.associateProfessors = Math.floor(this.overallStats.totalTeachers * 0.3);
          this.overallStats.lecturers = this.overallStats.totalTeachers - this.overallStats.professors - this.overallStats.associateProfessors;
          this.overallStats.requiredCourses = Math.floor(this.overallStats.totalCourses * 0.7);
          this.overallStats.electiveCourses = this.overallStats.totalCourses - this.overallStats.requiredCourses;
          this.overallStats.avgCourseHours = 48;
          this.overallStats.passRate = 92;
          this.overallStats.excellentRate = 25;
        } else {
          this.error = '获取统计数据失败';
        }
      } catch (error) {
        console.error('获取统计数据失败:', error);
        this.error = '网络错误，请检查后端服务是否运行';
        // 使用模拟数据作为 fallback
        this.overallStats = {
          totalStudents: 1000,
          totalTeachers: 50,
          totalCourses: 60,
          totalScores: 40000,
          maleStudents: 520,
          femaleStudents: 480,
          avgAge: 20,
          professors: 1,
          associateProfessors: 1,
          lecturers: 3,
          requiredCourses: 21,
          electiveCourses: 9,
          avgCourseHours: 48,
          avgScore: 78.5,
          passRate: 92,
          excellentRate: 25
        };
      } finally {
        this.loading = false;
      }
    },
    refreshStatistics() {
      this.fetchStatistics();
    },
    exportStatistics() {
      // 模拟导出功能
      alert('统计数据导出功能已触发');
    }
  }
};
</script>

<style scoped>
.admin-statistics {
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

.statistics-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 整体统计 */
.overall-stats {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.overall-stats h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: all 0.3s ease;
  border: 1px solid var(--border);
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.stat-icon {
  font-size: 24px;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--accent-bg);
  border-radius: 8px;
  color: var(--accent);
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: var(--text-secondary);
}

/* 图表区域 */
.chart-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.chart-section h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
}

.chart-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
}

.chart-item {
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
  padding: 20px;
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-placeholder {
  text-align: center;
  color: var(--text-secondary);
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.chart-placeholder p {
  margin: 8px 0;
  font-size: 16px;
  font-weight: 500;
  color: var(--text);
}

.chart-desc {
  font-size: 14px !important;
  color: var(--text-secondary) !important;
}

/* 数据概览 */
.overview-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.overview-section h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
}

.overview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.overview-item {
  background: var(--bg-secondary);
  border-radius: 6px;
  padding: 20px;
  border: 1px solid var(--border);
}

.overview-item h3 {
  color: var(--text);
  margin-bottom: 15px;
  font-size: 16px;
}

.overview-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.overview-list li {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
}

.overview-list li:last-child {
  margin-bottom: 0;
  padding-bottom: 0;
  border-bottom: none;
}

.overview-list li span {
  font-weight: 500;
  color: var(--text-secondary);
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  gap: 10px;
  justify-content: center;
  padding: 20px;
  background: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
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

/* 加载状态 */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 400px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  margin: 20px 0;
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #3b82f6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 20px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-container p {
  color: #64748b;
  font-size: 16px;
}

/* 错误状态 */
.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 400px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  margin: 20px 0;
  padding: 0 20px;
  text-align: center;
}

.error-icon {
  font-size: 48px;
  margin-bottom: 20px;
}

.error-container p {
  color: #ef4444;
  font-size: 16px;
  margin-bottom: 20px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .admin-statistics {
    padding: 10px;
  }
  
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-grid {
    grid-template-columns: 1fr;
  }
  
  .chart-item {
    height: 250px;
  }
  
  .overview-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons button {
    width: 100%;
  }
  
  .loading-container,
  .error-container {
    height: 300px;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  
  .overview-grid {
    grid-template-columns: 1fr;
  }
  
  .loading-container,
  .error-container {
    height: 250px;
  }
}
</style>