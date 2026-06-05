<template>
  <div class="teacher-score-statistics">
    <div class="dashboard-header">
      <h1>成绩统计</h1>
      <p>统计学生成绩数据</p>
    </div>

    <div class="statistics-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
          <div class="filter-item">
            <label for="semester">学期：</label>
            <select id="semester" v-model="filters.semester" @change="fetchStatisticsData">
              <option value="">请选择学期</option>
              <option value="2023-2024第一学期">2023-2024第一学期</option>
              <option value="2023-2024第二学期">2023-2024第二学期</option>
              <option value="2024-2025第一学期">2024-2025第一学期</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="courseType">课程类型：</label>
            <select id="courseType" v-model="filters.courseType" @change="fetchStatisticsData">
              <option value="">全部</option>
              <option value="必修课">必修课</option>
              <option value="选修课">选修课</option>
              <option value="通识课">通识课</option>
              <option value="实验课">实验课</option>
            </select>
          </div>
        </div>
      </div>

      <!-- 整体统计 -->
      <div class="overall-stats">
        <h2>整体统计</h2>
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-icon">📚</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.courseCount }}</div>
              <div class="stat-label">课程数量</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">👥</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.studentCount }}</div>
              <div class="stat-label">学生总数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📊</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.avgScore }}</div>
              <div class="stat-label">平均成绩</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">✅</div>
            <div class="stat-content">
              <div class="stat-value">{{ overallStats.passRate }}%</div>
              <div class="stat-label">整体及格率</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 成绩分布 -->
      <div class="chart-section">
        <h2>成绩分布</h2>
        <div class="chart-container">
          <div class="chart-placeholder">
            <div class="chart-icon">📊</div>
            <p>成绩分布图表</p>
            <p class="chart-desc">显示各分数段的学生人数分布</p>
          </div>
        </div>
      </div>

      <!-- 课程成绩对比 -->
      <div class="chart-section">
        <h2>课程成绩对比</h2>
        <div class="chart-container">
          <div class="chart-placeholder">
            <div class="chart-icon">📈</div>
            <p>课程成绩对比图表</p>
            <p class="chart-desc">显示不同课程的平均成绩对比</p>
          </div>
        </div>
      </div>

      <!-- 成绩统计表格 -->
      <div class="table-section">
        <div class="table-header">
          <h2>课程成绩统计</h2>
          <div class="table-actions">
            <button class="btn-primary" @click="exportStatistics">导出统计数据</button>
          </div>
        </div>
        <table class="statistics-table">
          <thead>
            <tr>
              <th>课程名称</th>
              <th>课程代码</th>
              <th>学生人数</th>
              <th>平均分</th>
              <th>最高分</th>
              <th>最低分</th>
              <th>及格率</th>
              <th>优秀率</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(course, index) in courseStatistics" :key="index">
              <td>{{ course.name }}</td>
              <td>{{ course.code }}</td>
              <td>{{ course.studentCount }}</td>
              <td>{{ course.avgScore }}</td>
              <td>{{ course.highScore }}</td>
              <td>{{ course.lowScore }}</td>
              <td>{{ course.passRate }}%</td>
              <td>{{ course.excellentRate }}%</td>
              <td>
                <button class="detail-btn" @click="viewCourseDetails(course)">详情</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="courseStatistics.length === 0" class="no-data">
          <div class="no-data-icon">📊</div>
          <p>暂无统计数据</p>
        </div>
      </div>

      <!-- 成绩等级分布 -->
      <div class="chart-section">
        <h2>成绩等级分布</h2>
        <div class="chart-container">
          <div class="chart-placeholder">
            <div class="chart-icon">📋</div>
            <p>成绩等级分布图表</p>
            <p class="chart-desc">显示各等级的学生人数分布</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 课程详情模态框 -->
    <div v-if="selectedCourse" class="modal">
      <div class="modal-content">
        <h2>{{ selectedCourse.name }} - 成绩详情</h2>
        <div class="course-stats">
          <div class="stat-row">
            <div class="stat-item">
              <label>课程代码：</label>
              <span>{{ selectedCourse.code }}</span>
            </div>
            <div class="stat-item">
              <label>学生人数：</label>
              <span>{{ selectedCourse.studentCount }}</span>
            </div>
          </div>
          <div class="stat-row">
            <div class="stat-item">
              <label>平均分：</label>
              <span>{{ selectedCourse.avgScore }}</span>
            </div>
            <div class="stat-item">
              <label>最高分：</label>
              <span>{{ selectedCourse.highScore }}</span>
            </div>
            <div class="stat-item">
              <label>最低分：</label>
              <span>{{ selectedCourse.lowScore }}</span>
            </div>
          </div>
          <div class="stat-row">
            <div class="stat-item">
              <label>及格率：</label>
              <span>{{ selectedCourse.passRate }}%</span>
            </div>
            <div class="stat-item">
              <label>优秀率：</label>
              <span>{{ selectedCourse.excellentRate }}%</span>
            </div>
          </div>
        </div>
        <div class="grade-distribution">
          <h3>成绩等级分布</h3>
          <div class="grade-bar">
            <div class="grade-item">
              <span class="grade-label">优秀 (90-100)</span>
              <div class="grade-progress">
                <div class="grade-fill" :style="{ width: selectedCourse.gradeDistribution.excellent + '%' }"></div>
              </div>
              <span class="grade-count">{{ selectedCourse.gradeDistribution.excellentCount }}人</span>
            </div>
            <div class="grade-item">
              <span class="grade-label">良好 (80-89)</span>
              <div class="grade-progress">
                <div class="grade-fill good" :style="{ width: selectedCourse.gradeDistribution.good + '%' }"></div>
              </div>
              <span class="grade-count">{{ selectedCourse.gradeDistribution.goodCount }}人</span>
            </div>
            <div class="grade-item">
              <span class="grade-label">中等 (70-79)</span>
              <div class="grade-progress">
                <div class="grade-fill medium" :style="{ width: selectedCourse.gradeDistribution.medium + '%' }"></div>
              </div>
              <span class="grade-count">{{ selectedCourse.gradeDistribution.mediumCount }}人</span>
            </div>
            <div class="grade-item">
              <span class="grade-label">及格 (60-69)</span>
              <div class="grade-progress">
                <div class="grade-fill pass" :style="{ width: selectedCourse.gradeDistribution.pass + '%' }"></div>
              </div>
              <span class="grade-count">{{ selectedCourse.gradeDistribution.passCount }}人</span>
            </div>
            <div class="grade-item">
              <span class="grade-label">不及格 (<60)</span>
              <div class="grade-progress">
                <div class="grade-fill fail" :style="{ width: selectedCourse.gradeDistribution.fail + '%' }"></div>
              </div>
              <span class="grade-count">{{ selectedCourse.gradeDistribution.failCount }}人</span>
            </div>
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-primary" @click="selectedCourse = null">关闭</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'TeacherScoreStatistics',
  data() {
    return {
      filters: {
        semester: '',
        courseType: ''
      },
      overallStats: {
        courseCount: 0,
        studentCount: 0,
        avgScore: 0,
        passRate: 0
      },
      courseStatistics: [],
      selectedCourse: null
    };
  },
  mounted() {
    this.fetchStatisticsData();
  },
  methods: {
    async fetchStatisticsData() {
      try {
        // 模拟API调用
        setTimeout(() => {
          this.overallStats = {
            courseCount: 5,
            studentCount: 200,
            avgScore: 78.5,
            passRate: 92
          };
          
          this.courseStatistics = [
            {
              id: 1,
              name: '高等数学',
              code: 'MATH101',
              studentCount: 45,
              avgScore: 75.8,
              highScore: 98,
              lowScore: 52,
              passRate: 88,
              excellentRate: 22
            },
            {
              id: 2,
              name: '大学英语',
              code: 'ENGL101',
              studentCount: 40,
              avgScore: 82.3,
              highScore: 95,
              lowScore: 60,
              passRate: 100,
              excellentRate: 35
            },
            {
              id: 3,
              name: '计算机基础',
              code: 'COMP101',
              studentCount: 35,
              avgScore: 85.6,
              highScore: 100,
              lowScore: 65,
              passRate: 100,
              excellentRate: 40
            },
            {
              id: 4,
              name: '物理',
              code: 'PHYS101',
              studentCount: 42,
              avgScore: 72.1,
              highScore: 92,
              lowScore: 45,
              passRate: 85,
              excellentRate: 18
            },
            {
              id: 5,
              name: '化学',
              code: 'CHEM101',
              studentCount: 38,
              avgScore: 79.4,
              highScore: 96,
              lowScore: 58,
              passRate: 92,
              excellentRate: 25
            }
          ];
        }, 500);
      } catch (error) {
        console.error('获取统计数据失败:', error);
      }
    },
    viewCourseDetails(course) {
      // 模拟课程详情数据
      this.selectedCourse = {
        ...course,
        gradeDistribution: {
          excellent: 22,
          excellentCount: 10,
          good: 35,
          goodCount: 16,
          medium: 25,
          mediumCount: 11,
          pass: 8,
          passCount: 4,
          fail: 10,
          failCount: 4
        }
      };
    },
    exportStatistics() {
      // 模拟导出功能
      alert('统计数据导出功能已触发');
    }
  }
};
</script>

<style scoped>
.teacher-score-statistics {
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

.statistics-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 筛选区域 */
.filter-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.filter-row {
  display: flex;
  gap: 20px;
  align-items: center;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.filter-item label {
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
  min-width: 80px;
}

.filter-item select {
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  min-width: 180px;
}

.filter-item select:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

/* 整体统计 */
.overall-stats {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.overall-stats h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 18px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  font-size: 24px;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #eff6ff;
  border-radius: 8px;
  color: #3b82f6;
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: #1e40af;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: #64748b;
}

/* 图表区域 */
.chart-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.chart-section h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 18px;
}

.chart-container {
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f8fafc;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
}

.chart-placeholder {
  text-align: center;
  color: #64748b;
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.chart-placeholder p {
  margin: 8px 0;
  font-size: 16px;
  font-weight: 500;
}

.chart-desc {
  font-size: 14px !important;
  color: #94a3b8 !important;
}

/* 表格区域 */
.table-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.table-header h2 {
  color: #1e40af;
  font-size: 18px;
  margin: 0;
}

.btn-primary {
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

.btn-primary:hover {
  background: #2563eb;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.statistics-table {
  width: 100%;
  border-collapse: collapse;
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.statistics-table th,
.statistics-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.statistics-table th {
  background-color: #f8fafc;
  font-weight: 600;
  color: #1e40af;
}

.statistics-table tr:hover {
  background-color: #f8fafc;
}

.detail-btn {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.detail-btn:hover {
  background: #2563eb;
}

.no-data {
  text-align: center;
  padding: 60px;
  color: #64748b;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.no-data p {
  margin: 0;
  font-size: 16px;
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
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  width: 100%;
  max-width: 600px;
  max-height: 80vh;
  overflow-y: auto;
  animation: fadeIn 0.3s ease;
}

.modal-content h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 20px;
}

.course-stats {
  margin-bottom: 30px;
}

.stat-row {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
}

.stat-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.stat-item label {
  font-weight: 500;
  color: #1e40af;
  font-size: 14px;
}

.stat-item span {
  color: #64748b;
  font-size: 16px;
}

.grade-distribution {
  margin-bottom: 30px;
}

.grade-distribution h3 {
  color: #1e40af;
  margin-bottom: 15px;
  font-size: 16px;
}

.grade-bar {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.grade-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.grade-label {
  width: 120px;
  font-size: 14px;
  color: #64748b;
}

.grade-progress {
  flex: 1;
  height: 12px;
  background: #e2e8f0;
  border-radius: 6px;
  overflow: hidden;
}

.grade-fill {
  height: 100%;
  background: #3b82f6;
  border-radius: 6px;
  transition: width 0.3s ease;
}

.grade-fill.good {
  background: #22c55e;
}

.grade-fill.medium {
  background: #f59e0b;
}

.grade-fill.pass {
  background: #f97316;
}

.grade-fill.fail {
  background: #ef4444;
}

.grade-count {
  width: 60px;
  font-size: 14px;
  color: #64748b;
  text-align: right;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 25px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .teacher-score-statistics {
    padding: 10px;
  }
  
  .filter-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .filter-item {
    width: 100%;
  }
  
  .filter-item select {
    flex: 1;
    min-width: auto;
  }
  
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-container {
    height: 250px;
  }
  
  .table-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .statistics-table th,
  .statistics-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
  
  .stat-row {
    flex-direction: column;
    gap: 10px;
  }
  
  .grade-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .grade-label {
    width: auto;
  }
  
  .grade-progress {
    width: 100%;
  }
  
  .grade-count {
    width: auto;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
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