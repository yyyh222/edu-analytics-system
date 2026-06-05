<template>
  <div class="admin-education-charts">
    <div class="dashboard-header">
      <h1>教育数据图表</h1>
      <p>分析教育数据趋势和教学效果</p>
    </div>

    <div class="charts-container">
      <!-- 数据筛选 -->
      <div class="filter-section">
        <div class="filter-form">
          <div class="form-row">
            <div class="form-item">
              <label for="academicYear">学年：</label>
              <select id="academicYear" v-model="filters.academicYear">
                <option value="2023-2024">2023-2024学年</option>
                <option value="2022-2023">2022-2023学年</option>
                <option value="2021-2022">2021-2022学年</option>
              </select>
            </div>
            <div class="form-item">
              <label for="semester">学期：</label>
              <select id="semester" v-model="filters.semester">
                <option value="1">第一学期</option>
                <option value="2">第二学期</option>
              </select>
            </div>
            <div class="form-item">
              <label for="department">院系：</label>
              <select id="department" v-model="filters.department">
                <option value="all">全部院系</option>
                <option value="computer">计算机学院</option>
                <option value="math">数学学院</option>
                <option value="physics">物理学院</option>
                <option value="chemistry">化学学院</option>
              </select>
            </div>
            <div class="form-item">
              <button class="btn-primary" @click="applyFilters">应用筛选</button>
            </div>
          </div>
        </div>
      </div>

      <!-- 成绩趋势分析 -->
      <div class="chart-section">
        <h2 class="section-title">成绩趋势分析</h2>
        <div class="chart-grid">
          <div class="chart-card">
            <h3 class="chart-title">学生成绩变化趋势</h3>
            <div class="chart-container" ref="scoreTrendChart"></div>
          </div>
          <div class="chart-card">
            <h3 class="chart-title">成绩分布统计</h3>
            <div class="chart-container" ref="scoreDistributionChart"></div>
          </div>
        </div>
      </div>

      <!-- 课程分析 -->
      <div class="chart-section">
        <h2 class="section-title">课程分析</h2>
        <div class="chart-grid">
          <div class="chart-card">
            <h3 class="chart-title">课程平均成绩对比</h3>
            <div class="chart-container" ref="courseScoreChart"></div>
          </div>
          <div class="chart-card">
            <h3 class="chart-title">课程受欢迎程度</h3>
            <div class="chart-container" ref="coursePopularityChart"></div>
          </div>
        </div>
      </div>

      <!-- 教师教学效果 -->
      <div class="chart-section">
        <h2 class="section-title">教师教学效果</h2>
        <div class="chart-grid">
          <div class="chart-card">
            <h3 class="chart-title">教师平均成绩排名</h3>
            <div class="chart-container" ref="teacherScoreChart"></div>
          </div>
          <div class="chart-card">
            <h3 class="chart-title">教师课程数量分布</h3>
            <div class="chart-container" ref="teacherCourseChart"></div>
          </div>
        </div>
      </div>

      <!-- 学生分析 -->
      <div class="chart-section">
        <h2 class="section-title">学生分析</h2>
        <div class="chart-grid">
          <div class="chart-card">
            <h3 class="chart-title">学生成绩等级分布</h3>
            <div class="chart-container" ref="studentGradeChart"></div>
          </div>
          <div class="chart-card">
            <h3 class="chart-title">学生进步率分析</h3>
            <div class="chart-container" ref="studentProgressChart"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts';

export default {
  name: 'AdminEducationCharts',
  data() {
    return {
      filters: {
        academicYear: '2023-2024',
        semester: '1',
        department: 'all'
      },
      charts: {}
    };
  },
  mounted() {
    this.initCharts();
    // 监听窗口大小变化
    window.addEventListener('resize', this.resizeCharts);
  },
  beforeUnmount() {
    // 销毁图表实例
    Object.values(this.charts).forEach(chart => {
      if (chart) {
        chart.dispose();
      }
    });
    window.removeEventListener('resize', this.resizeCharts);
  },
  methods: {
    initCharts() {
      // 学生成绩变化趋势
      this.charts.scoreTrend = echarts.init(this.$refs.scoreTrendChart);
      this.charts.scoreTrend.setOption({
        tooltip: {
          trigger: 'axis'
        },
        legend: {
          data: ['平均成绩', '优秀率', '及格率']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: ['第1周', '第2周', '第3周', '第4周', '第5周', '第6周', '第7周', '第8周', '第9周', '第10周']
        },
        yAxis: [
          {
            type: 'value',
            name: '分数',
            min: 0,
            max: 100,
            interval: 20
          },
          {
            type: 'value',
            name: '百分比',
            min: 0,
            max: 100,
            interval: 20,
            axisLabel: {
              formatter: '{value}%'
            }
          }
        ],
        series: [
          {
            name: '平均成绩',
            type: 'line',
            data: [75, 78, 80, 82, 81, 83, 85, 86, 88, 90],
            itemStyle: {
              color: '#3b82f6'
            },
            lineStyle: {
              width: 3
            }
          },
          {
            name: '优秀率',
            type: 'line',
            yAxisIndex: 1,
            data: [20, 25, 30, 35, 32, 38, 40, 45, 48, 50],
            itemStyle: {
              color: '#10b981'
            }
          },
          {
            name: '及格率',
            type: 'line',
            yAxisIndex: 1,
            data: [85, 88, 90, 92, 91, 93, 94, 95, 96, 97],
            itemStyle: {
              color: '#f59e0b'
            }
          }
        ]
      });

      // 成绩分布统计
      this.charts.scoreDistribution = echarts.init(this.$refs.scoreDistributionChart);
      this.charts.scoreDistribution.setOption({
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
            radius: '70%',
            data: [
              { value: 20, name: '优秀 (90-100)' },
              { value: 35, name: '良好 (80-89)' },
              { value: 25, name: '中等 (70-79)' },
              { value: 15, name: '及格 (60-69)' },
              { value: 5, name: '不及格 (<60)' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            }
          }
        ]
      });

      // 课程平均成绩对比
      this.charts.courseScore = echarts.init(this.$refs.courseScoreChart);
      this.charts.courseScore.setOption({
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
          max: 100
        },
        yAxis: {
          type: 'category',
          data: ['高等数学', '大学物理', '计算机基础', '英语', '线性代数']
        },
        series: [
          {
            name: '平均成绩',
            type: 'bar',
            data: [78, 82, 85, 80, 75],
            itemStyle: {
              color: function(params) {
                const colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      });

      // 课程受欢迎程度
      this.charts.coursePopularity = echarts.init(this.$refs.coursePopularityChart);
      this.charts.coursePopularity.setOption({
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
          data: ['高等数学', '大学物理', '计算机基础', '英语', '线性代数']
        },
        yAxis: {
          type: 'value',
          name: '选课人数'
        },
        series: [
          {
            name: '选课人数',
            type: 'line',
            data: [350, 280, 420, 450, 220],
            itemStyle: {
              color: '#3b82f6'
            },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(59, 130, 246, 0.6)' },
                { offset: 1, color: 'rgba(59, 130, 246, 0.1)' }
              ])
            }
          }
        ]
      });

      // 教师平均成绩排名
      this.charts.teacherScore = echarts.init(this.$refs.teacherScoreChart);
      this.charts.teacherScore.setOption({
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
          data: ['张老师', '李老师', '王老师', '赵老师', '钱老师']
        },
        yAxis: {
          type: 'value',
          name: '平均成绩',
          max: 100
        },
        series: [
          {
            name: '平均成绩',
            type: 'bar',
            data: [88, 85, 90, 82, 86],
            itemStyle: {
              color: function(params) {
                const colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      });

      // 教师课程数量分布
      this.charts.teacherCourse = echarts.init(this.$refs.teacherCourseChart);
      this.charts.teacherCourse.setOption({
        tooltip: {
          trigger: 'item'
        },
        legend: {
          orient: 'vertical',
          left: 'left'
        },
        series: [
          {
            name: '课程数量',
            type: 'pie',
            radius: '70%',
            data: [
              { value: 5, name: '张老师' },
              { value: 4, name: '李老师' },
              { value: 6, name: '王老师' },
              { value: 3, name: '赵老师' },
              { value: 4, name: '钱老师' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            }
          }
        ]
      });

      // 学生成绩等级分布
      this.charts.studentGrade = echarts.init(this.$refs.studentGradeChart);
      this.charts.studentGrade.setOption({
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        legend: {
          data: ['男生', '女生']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['优秀', '良好', '中等', '及格', '不及格']
        },
        yAxis: {
          type: 'value',
          name: '人数'
        },
        series: [
          {
            name: '男生',
            type: 'bar',
            data: [45, 65, 50, 30, 10],
            itemStyle: {
              color: '#3b82f6'
            }
          },
          {
            name: '女生',
            type: 'bar',
            data: [55, 75, 45, 25, 5],
            itemStyle: {
              color: '#f472b6'
            }
          }
        ]
      });

      // 学生进步率分析
      this.charts.studentProgress = echarts.init(this.$refs.studentProgressChart);
      this.charts.studentProgress.setOption({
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
          data: ['第1月', '第2月', '第3月', '第4月', '第5月', '第6月']
        },
        yAxis: {
          type: 'value',
          name: '进步率 (%)',
          axisLabel: {
            formatter: '{value}%'
          }
        },
        series: [
          {
            name: '平均进步率',
            type: 'line',
            data: [5, 8, 12, 10, 15, 18],
            itemStyle: {
              color: '#10b981'
            },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(16, 185, 129, 0.6)' },
                { offset: 1, color: 'rgba(16, 185, 129, 0.1)' }
              ])
            }
          }
        ]
      });
    },
    resizeCharts() {
      Object.values(this.charts).forEach(chart => {
        if (chart) {
          chart.resize();
        }
      });
    },
    applyFilters() {
      // 模拟筛选数据
      setTimeout(() => {
        alert('筛选条件已应用');
        // 这里可以根据筛选条件更新图表数据
      }, 500);
    }
  }
};
</script>

<style scoped>
.admin-education-charts {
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

.charts-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 筛选区域 */
.filter-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.filter-form {
  display: flex;
  flex-direction: column;
}

.form-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  align-items: flex-end;
}

.form-item {
  flex: 1;
  min-width: 150px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.form-item select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  background-color: var(--bg);
  color: var(--text);
}

.form-item select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

/* 图表区域 */
.chart-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 25px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.section-title {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
  border-bottom: 2px solid var(--accent);
  padding-bottom: 10px;
}

.chart-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
  gap: 20px;
}

.chart-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.chart-title {
  color: var(--text);
  margin-bottom: 15px;
  font-size: 16px;
  font-weight: 600;
}

.chart-container {
  height: 300px;
  width: 100%;
}

/* 按钮样式 */
.btn-primary {
  background: var(--accent);
  color: white;
  border: none;
  padding: 8px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #2563eb;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .chart-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .admin-education-charts {
    padding: 10px;
  }
  
  .filter-section {
    padding: 15px;
  }
  
  .form-row {
    flex-direction: column;
    align-items: stretch;
  }
  
  .form-item {
    width: 100%;
    min-width: auto;
  }
  
  .chart-section {
    padding: 20px;
  }
  
  .chart-card {
    padding: 15px;
  }
  
  .chart-container {
    height: 250px;
  }
}
</style>