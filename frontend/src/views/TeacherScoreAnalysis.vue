<template>
  <div class="teacher-score-analysis">
    <div class="dashboard-header">
      <h1>成绩分析</h1>
      <p>分析学生成绩数据</p>
    </div>

    <div class="analysis-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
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
              <option value="2024-2025第一学期">2024-2025第一学期</option>
            </select>
          </div>
          <div class="filter-item">
            <label>年级</label>
            <select v-model="selectedGrade" class="filter-select">
              <option value="">选择年级</option>
              <option value="2023">2023级</option>
              <option value="2022">2022级</option>
              <option value="2021">2021级</option>
            </select>
          </div>
          <div class="filter-item">
            <button class="filter-button" @click="fetchScoreData">
              🔍 查询
            </button>
          </div>
        </div>
      </div>

      <!-- 成绩统计 -->
      <div v-if="scoreData" class="stats-section">
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-icon">📊</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.avgScore.toFixed(1) }}</div>
              <div class="stat-label">平均分</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">🏆</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.highScore }}</div>
              <div class="stat-label">最高分</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📉</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.lowScore }}</div>
              <div class="stat-label">最低分</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📚</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.studentCount }}</div>
              <div class="stat-label">参考人数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">✅</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.passRate.toFixed(1) }}%</div>
              <div class="stat-label">及格率</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">⭐</div>
            <div class="stat-content">
              <div class="stat-value">{{ scoreData.excellentRate.toFixed(1) }}%</div>
              <div class="stat-label">优秀率</div>
            </div>
          </div>
        </div>

        <!-- 成绩分布 -->
        <div class="chart-section">
          <h2>成绩分布</h2>
          <div class="chart-container">
            <div ref="scoreDistributionChart" class="chart"></div>
          </div>
        </div>

        <!-- 成绩趋势 -->
        <div class="chart-section">
          <h2>成绩趋势</h2>
          <div class="chart-container">
            <div ref="scoreTrendChart" class="chart"></div>
          </div>
        </div>

        <!-- 成绩与班级关系 -->
        <div class="chart-section">
          <h2>班级成绩对比</h2>
          <div class="chart-container">
            <div ref="classComparisonChart" class="chart"></div>
          </div>
        </div>

        <!-- 成绩详情 -->
        <div class="table-section">
          <h2>成绩详情</h2>
          <div class="table-container">
            <table class="score-table">
              <thead>
                <tr>
                  <th>学生ID</th>
                  <th>学生姓名</th>
                  <th>班级</th>
                  <th>成绩</th>
                  <th>等级</th>
                  <th>排名</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(student, index) in scoreData.students" :key="student.id">
                  <td>{{ student.student_id }}</td>
                  <td>{{ student.student_name }}</td>
                  <td>{{ student.class }}</td>
                  <td>{{ student.score }}</td>
                  <td>{{ getGrade(student.score) }}</td>
                  <td>{{ index + 1 }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- 未查询状态 -->
      <div v-else class="empty-state">
        <div class="empty-icon">📊</div>
        <p class="empty-text">请选择筛选条件并查询</p>
        <p class="empty-desc">从上方选择课程、学期和年级，然后点击查询按钮</p>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts';

export default {
  name: 'TeacherScoreAnalysis',
  data() {
    return {
      courses: [
        { id: 1, course_code: 'MATH101', course_name: '高等数学' },
        { id: 2, course_code: 'COMP101', course_name: '计算机基础' },
        { id: 3, course_code: 'PHYS101', course_name: '大学物理' }
      ],
      selectedCourse: '',
      selectedSemester: '',
      selectedGrade: '',
      scoreData: null,
      scoreDistributionChart: null,
      scoreTrendChart: null,
      classComparisonChart: null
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
    fetchScoreData() {
      // 模拟数据，实际应该从API获取
      this.scoreData = {
        avgScore: 82.5,
        highScore: 98,
        lowScore: 62,
        studentCount: 45,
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
    initCharts() {
      this.initScoreDistributionChart();
      this.initScoreTrendChart();
      this.initClassComparisonChart();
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
          data: ['2021-2022第一学期', '2021-2022第二学期', '2022-2023第一学期', '2022-2023第二学期', '2023-2024第一学期']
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
            data: [78.5, 80.2, 81.7, 82.1, 82.5],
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
    initClassComparisonChart() {
      if (!this.$refs.classComparisonChart) return;
      
      this.classComparisonChart = echarts.init(this.$refs.classComparisonChart);
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        legend: {
          data: ['平均分', '及格率', '优秀率']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['2023级1班', '2023级2班', '2023级3班', '2023级4班']
        },
        yAxis: [
          {
            type: 'value',
            name: '平均分',
            min: 60,
            max: 100
          },
          {
            type: 'value',
            name: '百分比',
            min: 0,
            max: 100,
            axisLabel: {
              formatter: '{value}%'
            }
          }
        ],
        series: [
          {
            name: '平均分',
            type: 'bar',
            data: [85.2, 82.8, 80.5, 78.9]
          },
          {
            name: '及格率',
            type: 'line',
            yAxisIndex: 1,
            data: [98, 96, 94, 92]
          },
          {
            name: '优秀率',
            type: 'line',
            yAxisIndex: 1,
            data: [30, 25, 20, 15]
          }
        ]
      };
      
      this.classComparisonChart.setOption(option);
    },
    resizeCharts() {
      if (this.scoreDistributionChart) {
        this.scoreDistributionChart.resize();
      }
      if (this.scoreTrendChart) {
        this.scoreTrendChart.resize();
      }
      if (this.classComparisonChart) {
        this.classComparisonChart.resize();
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
      if (this.classComparisonChart) {
        this.classComparisonChart.dispose();
        this.classComparisonChart = null;
      }
    }
  }
};
</script>

<style scoped>
.teacher-score-analysis {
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

/* 成绩统计 */
.stats-section {
  display: flex;
  flex-direction: column;
  gap: 20px;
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
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: all 0.3s ease;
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

.score-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.score-table th,
.score-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
  color: var(--text);
}

.score-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
}

.score-table tr:hover {
  background-color: var(--bg-secondary);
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

/* 响应式设计 */
@media (max-width: 768px) {
  .teacher-score-analysis {
    padding: 10px;
  }
  
  .filter-row {
    flex-direction: column;
    align-items: stretch;
  }
  
  .filter-item {
    min-width: unset;
  }
  
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-container {
    height: 250px;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  
  .score-table th,
  .score-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
}
</style>