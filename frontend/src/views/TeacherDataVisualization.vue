<template>
  <div class="teacher-data-visualization">
    <div class="dashboard-header">
      <h1>数据可视化</h1>
      <p>综合分析教学数据</p>
    </div>

    <div class="visualization-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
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
            <label>时间范围</label>
            <select v-model="selectedTimeRange" class="filter-select">
              <option value="week">近一周</option>
              <option value="month">近一个月</option>
              <option value="semester">本学期</option>
              <option value="year">近一年</option>
            </select>
          </div>
          <div class="filter-item">
            <button class="filter-button" @click="fetchData">
              🔍 刷新数据
            </button>
          </div>
        </div>
      </div>

      <!-- 数据概览 -->
      <div class="overview-section">
        <div class="overview-cards">
          <div class="overview-card">
            <div class="card-icon">📚</div>
            <div class="card-content">
              <div class="card-value">{{ dashboardData.courseCount }}</div>
              <div class="card-label">课程数量</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">👥</div>
            <div class="card-content">
              <div class="card-value">{{ dashboardData.studentCount }}</div>
              <div class="card-label">学生数量</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">📊</div>
            <div class="card-content">
              <div class="card-value">{{ dashboardData.avgScore.toFixed(1) }}</div>
              <div class="card-label">平均成绩</div>
            </div>
          </div>
          <div class="overview-card">
            <div class="card-icon">✅</div>
            <div class="card-content">
              <div class="card-value">{{ dashboardData.attendanceRate.toFixed(1) }}%</div>
              <div class="card-label">平均出勤率</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 图表区域 -->
      <div class="charts-grid">
        <!-- 课程分布 -->
        <div class="chart-card">
          <h3>课程分布</h3>
          <div ref="courseDistributionChart" class="chart"></div>
        </div>

        <!-- 学生成绩分布 -->
        <div class="chart-card">
          <h3>学生成绩分布</h3>
          <div ref="scoreDistributionChart" class="chart"></div>
        </div>

        <!-- 出勤率趋势 -->
        <div class="chart-card">
          <h3>出勤率趋势</h3>
          <div ref="attendanceTrendChart" class="chart"></div>
        </div>

        <!-- 学生人数变化 -->
        <div class="chart-card">
          <h3>学生人数变化</h3>
          <div ref="studentTrendChart" class="chart"></div>
        </div>

        <!-- 课程评分 -->
        <div class="chart-card">
          <h3>课程评分</h3>
          <div ref="courseRatingChart" class="chart"></div>
        </div>

        <!-- 教学活动统计 -->
        <div class="chart-card">
          <h3>教学活动统计</h3>
          <div ref="teachingActivityChart" class="chart"></div>
        </div>
      </div>

      <!-- 数据详情 -->
      <div class="details-section">
        <h2>数据详情</h2>
        <div class="details-grid">
          <div class="detail-card">
            <h3>课程详情</h3>
            <div class="detail-content">
              <ul class="detail-list">
                <li v-for="course in courseDetails" :key="course.id">
                  <span class="detail-name">{{ course.course_name }}</span>
                  <span class="detail-value">{{ course.student_count }} 人</span>
                </li>
              </ul>
            </div>
          </div>
          <div class="detail-card">
            <h3>学生详情</h3>
            <div class="detail-content">
              <ul class="detail-list">
                <li v-for="classItem in classDetails" :key="classItem.id">
                  <span class="detail-name">{{ classItem.class_name }}</span>
                  <span class="detail-value">{{ classItem.student_count }} 人</span>
                </li>
              </ul>
            </div>
          </div>
          <div class="detail-card">
            <h3>成绩详情</h3>
            <div class="detail-content">
              <ul class="detail-list">
                <li v-for="scoreItem in scoreDetails" :key="scoreItem.id">
                  <span class="detail-name">{{ scoreItem.course_name }}</span>
                  <span class="detail-value">{{ scoreItem.avg_score.toFixed(1) }}</span>
                </li>
              </ul>
            </div>
          </div>
          <div class="detail-card">
            <h3>考勤详情</h3>
            <div class="detail-content">
              <ul class="detail-list">
                <li v-for="attendanceItem in attendanceDetails" :key="attendanceItem.id">
                  <span class="detail-name">{{ attendanceItem.course_name }}</span>
                  <span class="detail-value">{{ attendanceItem.attendance_rate.toFixed(1) }}%</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts';

export default {
  name: 'TeacherDataVisualization',
  data() {
    return {
      selectedSemester: '2023-2024第一学期',
      selectedTimeRange: 'semester',
      dashboardData: {
        courseCount: 12,
        studentCount: 150,
        avgScore: 82.5,
        attendanceRate: 88.5
      },
      courseDetails: [
        { id: 1, course_name: '高等数学', student_count: 45 },
        { id: 2, course_name: '计算机基础', student_count: 30 },
        { id: 3, course_name: '大学物理', student_count: 25 },
        { id: 4, course_name: '大学英语', student_count: 50 }
      ],
      classDetails: [
        { id: 1, class_name: '2023级1班', student_count: 45 },
        { id: 2, class_name: '2023级2班', student_count: 45 },
        { id: 3, class_name: '2022级1班', student_count: 30 },
        { id: 4, class_name: '2022级2班', student_count: 30 }
      ],
      scoreDetails: [
        { id: 1, course_name: '高等数学', avg_score: 85.2 },
        { id: 2, course_name: '计算机基础', avg_score: 88.5 },
        { id: 3, course_name: '大学物理', avg_score: 78.9 },
        { id: 4, course_name: '大学英语', avg_score: 80.1 }
      ],
      attendanceDetails: [
        { id: 1, course_name: '高等数学', attendance_rate: 90.5 },
        { id: 2, course_name: '计算机基础', attendance_rate: 95.0 },
        { id: 3, course_name: '大学物理', attendance_rate: 82.0 },
        { id: 4, course_name: '大学英语', attendance_rate: 87.5 }
      ],
      courseDistributionChart: null,
      scoreDistributionChart: null,
      attendanceTrendChart: null,
      studentTrendChart: null,
      courseRatingChart: null,
      teachingActivityChart: null
    };
  },
  mounted() {
    this.fetchData();
    window.addEventListener('resize', this.resizeCharts);
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.resizeCharts);
    this.disposeCharts();
  },
  methods: {
    fetchData() {
      // 模拟数据，实际应该从API获取
      this.dashboardData = {
        courseCount: 12,
        studentCount: 150,
        avgScore: 82.5,
        attendanceRate: 88.5
      };
      this.initCharts();
    },
    initCharts() {
      this.initCourseDistributionChart();
      this.initScoreDistributionChart();
      this.initAttendanceTrendChart();
      this.initStudentTrendChart();
      this.initCourseRatingChart();
      this.initTeachingActivityChart();
    },
    initCourseDistributionChart() {
      if (!this.$refs.courseDistributionChart) return;
      
      this.courseDistributionChart = echarts.init(this.$refs.courseDistributionChart);
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{a} <br/>{b}: {c} ({d}%)'
        },
        legend: {
          orient: 'vertical',
          left: 'left',
          data: ['数学类', '计算机类', '物理类', '英语类', '其他']
        },
        series: [
          {
            name: '课程类型',
            type: 'pie',
            radius: '50%',
            data: [
              { value: 3, name: '数学类' },
              { value: 4, name: '计算机类' },
              { value: 2, name: '物理类' },
              { value: 2, name: '英语类' },
              { value: 1, name: '其他' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            itemStyle: {
              color: function(params) {
                const colors = ['#3b82f6', '#10b981', '#f59e0b', '#6366f1', '#ef4444'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      };
      
      this.courseDistributionChart.setOption(option);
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
            data: [30, 50, 40, 25, 5],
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
    initAttendanceTrendChart() {
      if (!this.$refs.attendanceTrendChart) return;
      
      this.attendanceTrendChart = echarts.init(this.$refs.attendanceTrendChart);
      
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
          name: '出勤率(%)',
          min: 70,
          max: 100
        },
        series: [
          {
            name: '出勤率',
            type: 'line',
            data: [90, 88, 92, 85, 87, 91, 89, 88.5],
            smooth: true,
            itemStyle: {
              color: '#10b981'
            },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(16, 185, 129, 0.5)' },
                { offset: 1, color: 'rgba(16, 185, 129, 0.1)' }
              ])
            }
          }
        ]
      };
      
      this.attendanceTrendChart.setOption(option);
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
          data: ['2021年', '2022年', '2023年', '2024年']
        },
        yAxis: {
          type: 'value',
          name: '学生人数'
        },
        series: [
          {
            name: '学生人数',
            type: 'bar',
            data: [120, 135, 150, 160],
            itemStyle: {
              color: '#3b82f6'
            }
          }
        ]
      };
      
      this.studentTrendChart.setOption(option);
    },
    initCourseRatingChart() {
      if (!this.$refs.courseRatingChart) return;
      
      this.courseRatingChart = echarts.init(this.$refs.courseRatingChart);
      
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
          name: '评分',
          min: 0,
          max: 5
        },
        yAxis: {
          type: 'category',
          data: ['高等数学', '计算机基础', '大学物理', '大学英语']
        },
        series: [
          {
            name: '评分',
            type: 'bar',
            data: [4.5, 4.8, 4.2, 4.6],
            itemStyle: {
              color: '#f59e0b'
            }
          }
        ]
      };
      
      this.courseRatingChart.setOption(option);
    },
    initTeachingActivityChart() {
      if (!this.$refs.teachingActivityChart) return;
      
      this.teachingActivityChart = echarts.init(this.$refs.teachingActivityChart);
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{a} <br/>{b}: {c} ({d}%)'
        },
        legend: {
          orient: 'vertical',
          left: 'left',
          data: ['课堂教学', '实验教学', '作业批改', '考试评估', '其他']
        },
        series: [
          {
            name: '教学活动',
            type: 'pie',
            radius: '50%',
            data: [
              { value: 40, name: '课堂教学' },
              { value: 20, name: '实验教学' },
              { value: 25, name: '作业批改' },
              { value: 10, name: '考试评估' },
              { value: 5, name: '其他' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            itemStyle: {
              color: function(params) {
                const colors = ['#3b82f6', '#10b981', '#f59e0b', '#6366f1', '#ef4444'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      };
      
      this.teachingActivityChart.setOption(option);
    },
    resizeCharts() {
      if (this.courseDistributionChart) {
        this.courseDistributionChart.resize();
      }
      if (this.scoreDistributionChart) {
        this.scoreDistributionChart.resize();
      }
      if (this.attendanceTrendChart) {
        this.attendanceTrendChart.resize();
      }
      if (this.studentTrendChart) {
        this.studentTrendChart.resize();
      }
      if (this.courseRatingChart) {
        this.courseRatingChart.resize();
      }
      if (this.teachingActivityChart) {
        this.teachingActivityChart.resize();
      }
    },
    disposeCharts() {
      if (this.courseDistributionChart) {
        this.courseDistributionChart.dispose();
        this.courseDistributionChart = null;
      }
      if (this.scoreDistributionChart) {
        this.scoreDistributionChart.dispose();
        this.scoreDistributionChart = null;
      }
      if (this.attendanceTrendChart) {
        this.attendanceTrendChart.dispose();
        this.attendanceTrendChart = null;
      }
      if (this.studentTrendChart) {
        this.studentTrendChart.dispose();
        this.studentTrendChart = null;
      }
      if (this.courseRatingChart) {
        this.courseRatingChart.dispose();
        this.courseRatingChart = null;
      }
      if (this.teachingActivityChart) {
        this.teachingActivityChart.dispose();
        this.teachingActivityChart = null;
      }
    }
  }
};
</script>

<style scoped>
.teacher-data-visualization {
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

.visualization-container {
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

/* 数据概览 */
.overview-section {
  margin-top: 10px;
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

/* 图表网格 */
.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
  gap: 20px;
  margin-top: 10px;
}

.chart-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.chart-card h3 {
  color: var(--text);
  font-size: 16px;
  margin: 0;
  font-weight: 600;
}

.chart {
  flex: 1;
  min-height: 300px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

/* 数据详情 */
.details-section {
  margin-top: 20px;
}

.details-section h2 {
  color: var(--text);
  font-size: 18px;
  margin-bottom: 20px;
}

.details-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.detail-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.detail-card h3 {
  color: var(--text);
  font-size: 16px;
  margin: 0;
  font-weight: 600;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}

.detail-content {
  flex: 1;
}

.detail-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.detail-list li {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

.detail-name {
  color: var(--text);
  font-size: 14px;
}

.detail-value {
  color: var(--accent);
  font-size: 14px;
  font-weight: 500;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .teacher-data-visualization {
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
  
  .chart {
    min-height: 250px;
  }
  
  .details-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .overview-cards {
    grid-template-columns: 1fr;
  }
  
  .chart {
    min-height: 200px;
  }
  
  .detail-list li {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .detail-value {
    align-self: flex-end;
  }
}
</style>