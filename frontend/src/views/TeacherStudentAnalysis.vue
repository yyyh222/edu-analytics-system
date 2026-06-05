<template>
  <div class="teacher-student-analysis">
    <div class="dashboard-header">
      <h1>学生分析</h1>
      <p>分析学生学习情况和成绩表现</p>
    </div>

    <div class="analysis-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
          <div class="filter-item">
            <label>班级</label>
            <select v-model="selectedClass" class="filter-select">
              <option value="">选择班级</option>
              <option value="2023级1班">2023级1班</option>
              <option value="2023级2班">2023级2班</option>
              <option value="2022级1班">2022级1班</option>
              <option value="2022级2班">2022级2班</option>
            </select>
          </div>
          <div class="filter-item">
            <label>课程</label>
            <select v-model="selectedCourse" class="filter-select">
              <option value="">选择课程</option>
              <option v-for="course in courses" :key="course.id" :value="course.id">
                {{ course.course_name }} ({{ course.course_code }})
              </option>
            </select>
          </div>
          <div class="filter-item">
            <label>学期</label>
            <select v-model="selectedSemester" class="filter-select">
              <option value="">选择学期</option>
              <option value="2023-2024第一学期">2023-2024第一学期</option>
              <option value="2023-2024第二学期">2023-2024第二学期</option>
            </select>
          </div>
          <div class="filter-item">
            <button class="filter-button" @click="fetchStudentData">
              🔍 查询
            </button>
          </div>
        </div>
      </div>

      <!-- 学生概览 -->
      <div v-if="studentData" class="overview-section">
        <div class="overview-cards">
          <div class="overview-card">
            <div class="card-icon">👥</div>
            <div class="card-content">
              <div class="card-value">{{ studentData.totalStudents }}</div>
              <div class="card-label">总学生数</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">📊</div>
            <div class="card-content">
              <div class="card-value">{{ studentData.avgScore.toFixed(1) }}</div>
              <div class="card-label">平均成绩</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">✅</div>
            <div class="card-content">
              <div class="card-value">{{ studentData.passRate.toFixed(1) }}%</div>
              <div class="card-label">及格率</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">⭐</div>
            <div class="card-content">
              <div class="card-value">{{ studentData.excellentRate.toFixed(1) }}%</div>
              <div class="card-label">优秀率</div>
            </div>
          </div>
        </div>

        <!-- 学生成绩分布 -->
        <div class="chart-section">
          <h2>学生成绩分布</h2>
          <div class="chart-container">
            <div ref="scoreDistributionChart" class="chart"></div>
          </div>
        </div>

        <!-- 学生成绩趋势 -->
        <div class="chart-section">
          <h2>学生成绩趋势</h2>
          <div class="chart-container">
            <div ref="scoreTrendChart" class="chart"></div>
          </div>
        </div>

        <!-- 学生成绩排名 -->
        <div class="chart-section">
          <h2>学生成绩排名</h2>
          <div class="chart-container">
            <div ref="rankChart" class="chart"></div>
          </div>
        </div>

        <!-- 学生详情 -->
        <div class="table-section">
          <h2>学生详情</h2>
          <div class="table-container">
            <table class="student-table">
              <thead>
                <tr>
                  <th>学生ID</th>
                  <th>学生姓名</th>
                  <th>班级</th>
                  <th>成绩</th>
                  <th>等级</th>
                  <th>排名</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(student, index) in studentData.students" :key="student.id">
                  <td>{{ student.student_id }}</td>
                  <td>{{ student.student_name }}</td>
                  <td>{{ student.class }}</td>
                  <td>{{ student.score }}</td>
                  <td>{{ getGrade(student.score) }}</td>
                  <td>{{ index + 1 }}</td>
                  <td>
                    <button class="action-button detail-button" @click="viewStudentDetail(student)">查看详情</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- 未查询状态 -->
      <div v-else class="empty-state">
        <div class="empty-icon">👥</div>
        <p class="empty-text">请选择筛选条件并查询</p>
        <p class="empty-desc">从上方选择班级、课程和学期，然后点击查询按钮</p>
      </div>
    </div>

    <!-- 学生详情模态框 -->
    <div v-if="showDetailModal" class="modal-overlay" @click="closeDetailModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>{{ selectedStudent?.student_name }} 详情</h3>
          <button class="close-button" @click="closeDetailModal">✕</button>
        </div>
        <div class="modal-body">
          <div class="student-detail-info">
            <div class="info-row">
              <span class="info-label">学生ID：</span>
              <span class="info-value">{{ selectedStudent?.student_id }}</span>
            </div>
            <div class="info-row">
              <span class="info-label">姓名：</span>
              <span class="info-value">{{ selectedStudent?.student_name }}</span>
            </div>
            <div class="info-row">
              <span class="info-label">班级：</span>
              <span class="info-value">{{ selectedStudent?.class }}</span>
            </div>
            <div class="info-row">
              <span class="info-label">成绩：</span>
              <span class="info-value">{{ selectedStudent?.score }}</span>
            </div>
            <div class="info-row">
              <span class="info-label">等级：</span>
              <span class="info-value">{{ selectedStudent ? getGrade(selectedStudent.score) : '' }}</span>
            </div>
            <div class="info-row">
              <span class="info-label">排名：</span>
              <span class="info-value">{{ selectedStudent?.rank }}</span>
            </div>
          </div>
          <div class="student-detail-chart">
            <h4>历史成绩趋势</h4>
            <div ref="studentTrendChart" class="chart"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts';

export default {
  name: 'TeacherStudentAnalysis',
  data() {
    return {
      courses: [
        { id: 1, course_code: 'MATH101', course_name: '高等数学' },
        { id: 2, course_code: 'COMP101', course_name: '计算机基础' },
        { id: 3, course_code: 'PHYS101', course_name: '大学物理' }
      ],
      selectedClass: '',
      selectedCourse: '',
      selectedSemester: '',
      studentData: null,
      showDetailModal: false,
      selectedStudent: null,
      scoreDistributionChart: null,
      scoreTrendChart: null,
      rankChart: null,
      studentTrendChart: null
    };
  },
  mounted() {
    this.fetchCourses();
    window.addEventListener('resize', this.resizeCharts);
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.resizeCharts);
    this.disposeCharts();
  },
  methods: {
    fetchCourses() {
      // 模拟数据，实际应该从API获取
      this.courses = [
        { id: 1, course_code: 'MATH101', course_name: '高等数学' },
        { id: 2, course_code: 'COMP101', course_name: '计算机基础' },
        { id: 3, course_code: 'PHYS101', course_name: '大学物理' }
      ];
    },
    fetchStudentData() {
      // 模拟数据，实际应该从API获取
      this.studentData = {
        totalStudents: 45,
        avgScore: 82.5,
        passRate: 95.5,
        excellentRate: 25.5,
        students: [
          { id: 1, student_id: '2023001', student_name: '张三', class: '2023级1班', score: 98 },
          { id: 2, student_id: '2023002', student_name: '李四', class: '2023级1班', score: 95 },
          { id: 3, student_id: '2023003', student_name: '王五', class: '2023级2班', score: 92 },
          { id: 4, student_id: '2023004', student_name: '赵六', class: '2023级2班', score: 88 },
          { id: 5, student_id: '2023005', student_name: '钱七', class: '2023级1班', score: 85 },
          { id: 6, student_id: '2023006', student_name: '孙八', class: '2023级2班', score: 82 },
          { id: 7, student_id: '2023007', student_name: '周九', class: '2023级1班', score: 78 },
          { id: 8, student_id: '2023008', student_name: '吴十', class: '2023级2班', score: 75 },
          { id: 9, student_id: '2023009', student_name: '郑十一', class: '2023级1班', score: 72 },
          { id: 10, student_id: '2023010', student_name: '王十二', class: '2023级2班', score: 68 }
        ]
      };
      this.initCharts();
    },
    getGrade(score) {
      if (score >= 90) return '优秀';
      if (score >= 80) return '良好';
      if (score >= 70) return '中等';
      if (score >= 60) return '及格';
      return '不及格';
    },
    viewStudentDetail(student) {
      this.selectedStudent = {
        ...student,
        rank: this.studentData.students.findIndex(s => s.id === student.id) + 1
      };
      this.showDetailModal = true;
      this.$nextTick(() => {
        this.initStudentTrendChart();
      });
    },
    closeDetailModal() {
      this.showDetailModal = false;
      this.selectedStudent = null;
      if (this.studentTrendChart) {
        this.studentTrendChart.dispose();
        this.studentTrendChart = null;
      }
    },
    initCharts() {
      this.initScoreDistributionChart();
      this.initScoreTrendChart();
      this.initRankChart();
    },
    initScoreDistributionChart() {
      if (!this.$refs.scoreDistributionChart) return;
      
      this.scoreDistributionChart = echarts.init(this.$refs.scoreDistributionChart);
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['90-100', '80-89', '70-79', '60-69', '0-59'],
          axisLabel: {
            interval: 0
          }
        },
        yAxis: {
          type: 'value',
          name: '学生人数'
        },
        series: [
          {
            name: '学生人数',
            type: 'bar',
            data: [12, 15, 10, 6, 2],
            itemStyle: {
              color: function(params) {
                const colors = ['#10b981', '#3b82f6', '#f59e0b', '#6366f1', '#ef4444'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      };
      
      this.scoreDistributionChart.setOption(option);
    },
    initScoreTrendChart() {
      if (!this.$refs.scoreTrendChart) return;
      
      this.scoreTrendChart = echarts.init(this.$refs.scoreTrendChart);
      
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['第1周', '第2周', '第3周', '第4周', '第5周', '第6周', '第7周', '第8周']
        },
        yAxis: {
          type: 'value',
          name: '平均成绩',
          min: 60,
          max: 100
        },
        series: [
          {
            name: '平均成绩',
            type: 'line',
            data: [75, 78, 80, 82, 81, 83, 85, 82.5],
            smooth: true,
            itemStyle: {
              color: '#3b82f6'
            },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(59, 130, 246, 0.5)' },
                { offset: 1, color: 'rgba(59, 130, 246, 0.1)' }
              ])
            }
          }
        ]
      };
      
      this.scoreTrendChart.setOption(option);
    },
    initRankChart() {
      if (!this.$refs.rankChart) return;
      
      this.rankChart = echarts.init(this.$refs.rankChart);
      
      const topStudents = this.studentData.students.slice(0, 10);
      const names = topStudents.map(s => s.student_name);
      const scores = topStudents.map(s => s.score);
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'value',
          name: '成绩',
          min: 60,
          max: 100
        },
        yAxis: {
          type: 'category',
          data: names,
          axisLabel: {
            interval: 0
          }
        },
        series: [
          {
            name: '成绩',
            type: 'bar',
            data: scores,
            itemStyle: {
              color: function(params) {
                const score = params.value;
                if (score >= 90) return '#10b981';
                if (score >= 80) return '#3b82f6';
                if (score >= 70) return '#f59e0b';
                if (score >= 60) return '#6366f1';
                return '#ef4444';
              }
            }
          }
        ]
      };
      
      this.rankChart.setOption(option);
    },
    initStudentTrendChart() {
      if (!this.$refs.studentTrendChart) return;
      
      this.studentTrendChart = echarts.init(this.$refs.studentTrendChart);
      
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['高等数学', '大学英语', '计算机基础', '大学物理', '大学化学']
        },
        yAxis: {
          type: 'value',
          name: '成绩',
          min: 60,
          max: 100
        },
        series: [
          {
            name: '成绩',
            type: 'line',
            data: [98, 92, 88, 95, 90],
            smooth: true,
            itemStyle: {
              color: '#3b82f6'
            },
            markLine: {
              data: [
                {
                  type: 'average',
                  name: '平均分'
                }
              ]
            }
          }
        ]
      };
      
      this.studentTrendChart.setOption(option);
    },
    resizeCharts() {
      if (this.scoreDistributionChart) {
        this.scoreDistributionChart.resize();
      }
      if (this.scoreTrendChart) {
        this.scoreTrendChart.resize();
      }
      if (this.rankChart) {
        this.rankChart.resize();
      }
      if (this.studentTrendChart) {
        this.studentTrendChart.resize();
      }
    },
    disposeCharts() {
      if (this.scoreDistributionChart) {
        this.scoreDistributionChart.dispose();
        this.scoreDistributionChart = null;
      }
      if (this.scoreTrendChart) {
        this.scoreTrendChart.dispose();
        this.scoreTrendChart = null;
      }
      if (this.rankChart) {
        this.rankChart.dispose();
        this.rankChart = null;
      }
      if (this.studentTrendChart) {
        this.studentTrendChart.dispose();
        this.studentTrendChart = null;
      }
    }
  }
};
</script>

<style scoped>
.teacher-student-analysis {
  padding: 20px;
  max-width: 1200px;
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

.analysis-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 筛选条件 */
.filter-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.filter-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  align-items: flex-end;
}

.filter-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 200px;
  flex: 1;
}

.filter-item label {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.filter-select {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: border-color 0.3s ease;
}

.filter-select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.filter-button {
  padding: 10px 24px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--accent);
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  height: 40px;
}

.filter-button:hover {
  background-color: #2563eb;
}

/* 学生概览 */
.overview-section {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.overview-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.overview-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: all 0.3s ease;
}

.overview-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.card-icon {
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

.card-content {
  flex: 1;
}

.card-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 4px;
}

.card-label {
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

.chart-container {
  height: 300px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

.chart {
  width: 100%;
  height: 100%;
}

/* 表格区域 */
.table-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.table-section h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
}

.table-container {
  overflow-x: auto;
}

.student-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.student-table th,
.student-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
  color: var(--text);
}

.student-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
}

.student-table tr:hover {
  background-color: var(--bg-secondary);
}

.detail-button {
  padding: 6px 12px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--accent);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.detail-button:hover {
  background-color: var(--accent);
  color: white;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 60px 20px;
  background: var(--bg);
  border-radius: 8px;
  border: 1px solid var(--border);
  margin-top: 20px;
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 20px;
  color: var(--text-secondary);
}

.empty-text {
  color: var(--text);
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 8px;
}

.empty-desc {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0;
}

/* 模态框 */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  width: 90%;
  max-width: 600px;
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--border);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}

.modal-header h3 {
  color: var(--text);
  font-size: 18px;
  margin: 0;
}

.close-button {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 0;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  transition: background-color 0.3s ease;
}

.close-button:hover {
  background-color: var(--bg-secondary);
}

.modal-body {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.student-detail-info {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.info-row {
  display: flex;
  gap: 10px;
}

.info-label {
  color: var(--text-secondary);
  font-size: 14px;
  min-width: 80px;
}

.info-value {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.student-detail-chart {
  margin-top: 10px;
}

.student-detail-chart h4 {
  color: var(--text);
  margin-bottom: 15px;
  font-size: 16px;
}

.student-detail-chart .chart {
  height: 300px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .teacher-student-analysis {
    padding: 10px;
  }
  
  .filter-row {
    flex-direction: column;
    align-items: stretch;
  }
  
  .filter-item {
    min-width: unset;
  }
  
  .overview-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-container {
    height: 250px;
  }
  
  .modal-content {
    width: 95%;
    padding: 15px;
  }
}

@media (max-width: 480px) {
  .overview-cards {
    grid-template-columns: 1fr;
  }
  
  .student-table th,
  .student-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
  
  .student-detail-chart .chart {
    height: 250px;
  }
}
</style>