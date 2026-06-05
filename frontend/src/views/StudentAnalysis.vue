<template>
  <div class="student-analysis">
    <div class="dashboard-header">
      <h1>成绩分析</h1>
      <p>分析您的学习成绩数据</p>
    </div>

    <div class="analysis-container">
      <!-- 统计卡片 -->
      <div class="stats-cards">
        <div class="stat-card">
          <div class="stat-icon">📊</div>
          <div class="stat-content">
            <div class="stat-value">{{ avgScore }}</div>
            <div class="stat-label">平均分</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏆</div>
          <div class="stat-content">
            <div class="stat-value">{{ highScore }}</div>
            <div class="stat-label">最高分</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📉</div>
          <div class="stat-content">
            <div class="stat-value">{{ lowScore }}</div>
            <div class="stat-label">最低分</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📚</div>
          <div class="stat-content">
            <div class="stat-value">{{ courseCount }}</div>
            <div class="stat-label">课程数量</div>
          </div>
        </div>
      </div>

      <!-- 成绩趋势图 -->
      <div class="chart-section">
        <h2>成绩趋势</h2>
        <div class="chart-container">
          <div ref="trendChart" class="chart"></div>
        </div>
      </div>

      <!-- 课程成绩分布 -->
      <div class="chart-section">
        <h2>课程成绩分布</h2>
        <div class="chart-container">
          <div ref="distributionChart" class="chart"></div>
        </div>
      </div>

      <!-- 成绩详情表格 -->
      <div class="table-section">
        <h2>成绩详情</h2>
        <table class="score-table">
          <thead>
            <tr>
              <th>课程名称</th>
              <th>成绩</th>
              <th>学期</th>
              <th>等级</th>
              <th>状态</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(score, index) in scores" :key="index">
              <td>{{ score.course_name }}</td>
              <td>{{ score.score }}</td>
              <td>{{ score.semester }}</td>
              <td>{{ getGrade(score.score) }}</td>
              <td :class="['status', score.score >= 60 ? 'pass' : 'fail']">
                {{ score.score >= 60 ? '及格' : '不及格' }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import * as echarts from 'echarts';

export default {
  name: 'StudentAnalysis',
  data() {
    return {
      scores: [],
      avgScore: 0,
      highScore: 0,
      lowScore: 100,
      courseCount: 0,
      trendChart: null,
      distributionChart: null
    };
  },
  mounted() {
    this.fetchStudentData();
    window.addEventListener('resize', this.resizeCharts);
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.resizeCharts);
    if (this.trendChart) {
      this.trendChart.dispose();
    }
    if (this.distributionChart) {
      this.distributionChart.dispose();
    }
  },
  methods: {
    async fetchStudentData() {
      try {
        const studentId = 1; // 应该从登录信息中获取
        const response = await axios.get(`/api/student/scores?student_id=${studentId}`);
        if (response.data.success) {
          this.scores = response.data.scores;
          this.calculateStats();
          this.initCharts();
        }
      } catch (error) {
        console.error('获取学生数据失败:', error);
        // 模拟数据
        this.scores = [
          { course_name: '高等数学', score: 85, semester: '2023-2024第一学期' },
          { course_name: '大学英语', score: 78, semester: '2023-2024第一学期' },
          { course_name: '计算机基础', score: 92, semester: '2023-2024第一学期' },
          { course_name: '物理', score: 75, semester: '2023-2024第二学期' },
          { course_name: '化学', score: 88, semester: '2023-2024第二学期' }
        ];
        this.calculateStats();
        this.initCharts();
      }
    },
    calculateStats() {
      if (this.scores.length > 0) {
        this.courseCount = this.scores.length;
        const totalScore = this.scores.reduce((sum, score) => sum + score.score, 0);
        this.avgScore = (totalScore / this.scores.length).toFixed(1);
        this.highScore = Math.max(...this.scores.map(score => score.score));
        this.lowScore = Math.min(...this.scores.map(score => score.score));
      }
    },
    getGrade(score) {
      if (score >= 90) return '优秀';
      if (score >= 80) return '良好';
      if (score >= 70) return '中等';
      if (score >= 60) return '及格';
      return '不及格';
    },
    initCharts() {
      this.initTrendChart();
      this.initDistributionChart();
    },
    initTrendChart() {
      if (!this.$refs.trendChart) return;
      
      this.trendChart = echarts.init(this.$refs.trendChart);
      
      const courses = this.scores.map(score => score.course_name);
      const scores = this.scores.map(score => score.score);
      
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
          data: courses,
          axisLabel: {
            interval: 0,
            rotate: 45
          }
        },
        yAxis: {
          type: 'value',
          min: 0,
          max: 100,
          interval: 20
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
      
      this.trendChart.setOption(option);
    },
    initDistributionChart() {
      if (!this.$refs.distributionChart) return;
      
      this.distributionChart = echarts.init(this.$refs.distributionChart);
      
      // 计算各分数段的课程数量
      const ranges = [
        { min: 90, max: 100, label: '90-100' },
        { min: 80, max: 89, label: '80-89' },
        { min: 70, max: 79, label: '70-79' },
        { min: 60, max: 69, label: '60-69' },
        { min: 0, max: 59, label: '0-59' }
      ];
      
      const distribution = ranges.map(range => {
        return {
          label: range.label,
          count: this.scores.filter(score => score.score >= range.min && score.score <= range.max).length
        };
      });
      
      const option = {
        tooltip: {
          trigger: 'item'
        },
        legend: {
          orient: 'vertical',
          left: 'left'
        },
        series: [
          {
            name: '成绩分布',
            type: 'pie',
            radius: '50%',
            data: distribution.map(item => ({
              value: item.count,
              name: item.label
            })),
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            itemStyle: {
              color: function(params) {
                const label = params.name;
                if (label === '90-100') return '#10b981';
                if (label === '80-89') return '#3b82f6';
                if (label === '70-79') return '#f59e0b';
                if (label === '60-69') return '#6366f1';
                return '#ef4444';
              }
            }
          }
        ]
      };
      
      this.distributionChart.setOption(option);
    },
    resizeCharts() {
      if (this.trendChart) {
        this.trendChart.resize();
      }
      if (this.distributionChart) {
        this.distributionChart.resize();
      }
    }
  }
};
</script>

<style scoped>
.student-analysis {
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
  gap: 30px;
}

/* 统计卡片 */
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

.status {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.status.pass {
  background: var(--success-bg);
  color: var(--success);
}

.status.fail {
  background: var(--error-bg);
  color: var(--error);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .student-analysis {
    padding: 10px;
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