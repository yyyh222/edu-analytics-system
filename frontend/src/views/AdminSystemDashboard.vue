<template>
  <div class="admin-system-dashboard">
    <div class="dashboard-header">
      <h1>系统数据大屏</h1>
      <p>实时监控系统运行状态和关键指标</p>
    </div>

    <div class="dashboard-container">
      <!-- 系统概览 -->
      <div class="overview-section">
        <div class="overview-card">
          <div class="overview-icon users-icon">👥</div>
          <div class="overview-content">
            <h3>总用户数</h3>
            <p class="overview-value">{{ stats.totalUsers }}</p>
            <p class="overview-change" :class="stats.usersChange >= 0 ? 'positive' : 'negative'">
              {{ stats.usersChange >= 0 ? '+' : '' }}{{ stats.usersChange }}% 较上月
            </p>
          </div>
        </div>
        <div class="overview-card">
          <div class="overview-icon courses-icon">📚</div>
          <div class="overview-content">
            <h3>课程总数</h3>
            <p class="overview-value">{{ stats.totalCourses }}</p>
            <p class="overview-change" :class="stats.coursesChange >= 0 ? 'positive' : 'negative'">
              {{ stats.coursesChange >= 0 ? '+' : '' }}{{ stats.coursesChange }}% 较上月
            </p>
          </div>
        </div>
        <div class="overview-card">
          <div class="overview-icon scores-icon">📊</div>
          <div class="overview-content">
            <h3>成绩记录</h3>
            <p class="overview-value">{{ stats.totalScores }}</p>
            <p class="overview-change" :class="stats.scoresChange >= 0 ? 'positive' : 'negative'">
              {{ stats.scoresChange >= 0 ? '+' : '' }}{{ stats.scoresChange }}% 较上月
            </p>
          </div>
        </div>
        <div class="overview-card">
          <div class="overview-icon active-icon">⚡</div>
          <div class="overview-content">
            <h3>活跃用户</h3>
            <p class="overview-value">{{ stats.activeUsers }}</p>
            <p class="overview-change" :class="stats.activeChange >= 0 ? 'positive' : 'negative'">
              {{ stats.activeChange >= 0 ? '+' : '' }}{{ stats.activeChange }}% 较上月
            </p>
          </div>
        </div>
      </div>

      <!-- 数据图表 -->
      <div class="charts-section">
        <!-- 用户增长趋势 -->
        <div class="chart-card">
          <h2 class="chart-title">用户增长趋势</h2>
          <div class="chart-container" ref="userGrowthChart"></div>
        </div>

        <!-- 成绩分布 -->
        <div class="chart-card">
          <h2 class="chart-title">成绩分布</h2>
          <div class="chart-container" ref="scoreDistributionChart"></div>
        </div>

        <!-- 课程类型分布 -->
        <div class="chart-card">
          <h2 class="chart-title">课程类型分布</h2>
          <div class="chart-container" ref="courseTypeChart"></div>
        </div>

        <!-- 系统访问统计 -->
        <div class="chart-card">
          <h2 class="chart-title">系统访问统计</h2>
          <div class="chart-container" ref="systemAccessChart"></div>
        </div>
      </div>

      <!-- 系统状态 -->
      <div class="system-status-section">
        <h2 class="section-title">系统状态</h2>
        <div class="status-grid">
          <div class="status-item">
            <span class="status-label">系统状态：</span>
            <span class="status-value online">在线</span>
          </div>
          <div class="status-item">
            <span class="status-label">服务器负载：</span>
            <span class="status-value">{{ systemStatus.load }}%</span>
          </div>
          <div class="status-item">
            <span class="status-label">内存使用：</span>
            <span class="status-value">{{ systemStatus.memory }}%</span>
          </div>
          <div class="status-item">
            <span class="status-label">磁盘空间：</span>
            <span class="status-value">{{ systemStatus.disk }}%</span>
          </div>
          <div class="status-item">
            <span class="status-label">API响应时间：</span>
            <span class="status-value">{{ systemStatus.responseTime }}ms</span>
          </div>
          <div class="status-item">
            <span class="status-label">数据库状态：</span>
            <span class="status-value online">正常</span>
          </div>
        </div>
      </div>

      <!-- 最近活动 -->
      <div class="activity-section">
        <h2 class="section-title">最近活动</h2>
        <div class="activity-list">
          <div v-for="(activity, index) in recentActivities" :key="index" class="activity-item">
            <div class="activity-icon" :class="getActivityIcon(activity.type)">
              {{ getActivityEmoji(activity.type) }}
            </div>
            <div class="activity-content">
              <p class="activity-text">{{ activity.description }}</p>
              <p class="activity-time">{{ activity.time }}</p>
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
  name: 'AdminSystemDashboard',
  data() {
    return {
      stats: {
        totalUsers: 1258,
        totalCourses: 89,
        totalScores: 15420,
        activeUsers: 876,
        usersChange: 12.5,
        coursesChange: 8.3,
        scoresChange: 15.7,
        activeChange: 9.2
      },
      systemStatus: {
        load: 32,
        memory: 68,
        disk: 45,
        responseTime: 120,
        database: '正常'
      },
      recentActivities: [],
      loading: false,
      charts: {}
    };
  },
  mounted() {
    this.initCharts();
    this.fetchActivities();
    // 模拟数据更新
    setInterval(() => {
      this.updateCharts();
    }, 5000);
    // 每30秒刷新一次活动数据
    setInterval(() => {
      this.fetchActivities();
    }, 30000);
  },
  methods: {
    fetchActivities() {
      this.loading = true;
      fetch('/api/activities?limit=10')
        .then(response => response.json())
        .then(data => {
          if (data.success) {
            this.recentActivities = data.activities.map(activity => {
              return {
                id: activity.id,
                type: this.getActivityType(activity.action),
                description: activity.description,
                time: this.formatTime(activity.created_at)
              };
            });
          }
        })
        .catch(error => {
          console.error('获取活动数据失败:', error);
        })
        .finally(() => {
          this.loading = false;
        });
    },
    getActivityType(action) {
      switch (action) {
        case 'login':
          return 'login';
        case 'add_course':
          return 'create';
        case 'add_score':
          return 'import';
        case 'update_profile':
          return 'update';
        case 'delete':
          return 'delete';
        default:
          return 'default';
      }
    },
    formatTime(timestamp) {
      const now = new Date();
      const activityTime = new Date(timestamp);
      const diffMs = now - activityTime;
      const diffMins = Math.floor(diffMs / 60000);
      const diffHours = Math.floor(diffMs / 3600000);
      const diffDays = Math.floor(diffMs / 86400000);

      if (diffMins < 1) {
        return '刚刚';
      } else if (diffMins < 60) {
        return `${diffMins}分钟前`;
      } else if (diffHours < 24) {
        return `${diffHours}小时前`;
      } else if (diffDays < 7) {
        return `${diffDays}天前`;
      } else {
        return activityTime.toLocaleDateString('zh-CN');
      }
    }
  },
  beforeUnmount() {
    // 销毁图表实例
    Object.values(this.charts).forEach(chart => {
      if (chart) {
        chart.dispose();
      }
    });
  },
  methods: {
    fetchActivities() {
      this.loading = true;
      fetch('/api/activities?limit=10')
        .then(response => response.json())
        .then(data => {
          if (data.success) {
            this.recentActivities = data.activities.map(activity => {
              return {
                id: activity.id,
                type: this.getActivityType(activity.action),
                description: activity.description,
                time: this.formatTime(activity.created_at)
              };
            });
          }
        })
        .catch(error => {
          console.error('获取活动数据失败:', error);
        })
        .finally(() => {
          this.loading = false;
        });
    },
    getActivityType(action) {
      switch (action) {
        case 'login':
          return 'login';
        case 'add_course':
          return 'create';
        case 'add_score':
          return 'import';
        case 'update_profile':
          return 'update';
        case 'delete':
          return 'delete';
        default:
          return 'default';
      }
    },
    formatTime(timestamp) {
      const now = new Date();
      const activityTime = new Date(timestamp);
      const diffMs = now - activityTime;
      const diffMins = Math.floor(diffMs / 60000);
      const diffHours = Math.floor(diffMs / 3600000);
      const diffDays = Math.floor(diffMs / 86400000);

      if (diffMins < 1) {
        return '刚刚';
      } else if (diffMins < 60) {
        return `${diffMins}分钟前`;
      } else if (diffHours < 24) {
        return `${diffHours}小时前`;
      } else if (diffDays < 7) {
        return `${diffDays}天前`;
      } else {
        return activityTime.toLocaleDateString('zh-CN');
      }
    },
    initCharts() {
      // 用户增长趋势图
      this.charts.userGrowth = echarts.init(this.$refs.userGrowthChart);
      this.charts.userGrowth.setOption({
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
          boundaryGap: false,
          data: ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
        },
        yAxis: {
          type: 'value'
        },
        series: [
          {
            name: '用户数',
            type: 'line',
            stack: 'Total',
            data: [650, 720, 810, 890, 950, 1020, 1080, 1150, 1200, 1230, 1250, 1258],
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(59, 130, 246, 0.6)' },
                { offset: 1, color: 'rgba(59, 130, 246, 0.1)' }
              ])
            },
            lineStyle: {
              color: '#3b82f6'
            },
            itemStyle: {
              color: '#3b82f6'
            }
          }
        ]
      });

      // 成绩分布图
      this.charts.scoreDistribution = echarts.init(this.$refs.scoreDistributionChart);
      this.charts.scoreDistribution.setOption({
        tooltip: {
          trigger: 'item'
        },
        legend: {
          top: '5%',
          left: 'center'
        },
        series: [
          {
            name: '成绩分布',
            type: 'pie',
            radius: ['40%', '70%'],
            avoidLabelOverlap: false,
            itemStyle: {
              borderRadius: 10,
              borderColor: '#fff',
              borderWidth: 2
            },
            label: {
              show: false,
              position: 'center'
            },
            emphasis: {
              label: {
                show: true,
                fontSize: 20,
                fontWeight: 'bold'
              }
            },
            labelLine: {
              show: false
            },
            data: [
              { value: 25, name: '优秀 (90-100)' },
              { value: 35, name: '良好 (80-89)' },
              { value: 20, name: '中等 (70-79)' },
              { value: 15, name: '及格 (60-69)' },
              { value: 5, name: '不及格 (<60)' }
            ]
          }
        ]
      });

      // 课程类型分布图
      this.charts.courseType = echarts.init(this.$refs.courseTypeChart);
      this.charts.courseType.setOption({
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
          type: 'value'
        },
        yAxis: {
          type: 'category',
          data: ['专业课程', '公共课程', '选修课程', '实践课程', '通识课程']
        },
        series: [
          {
            name: '课程数量',
            type: 'bar',
            data: [35, 25, 15, 10, 4],
            itemStyle: {
              color: function(params) {
                const colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      });

      // 系统访问统计图
      this.charts.systemAccess = echarts.init(this.$refs.systemAccessChart);
      this.charts.systemAccess.setOption({
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'cross',
            crossStyle: {
              color: '#999'
            }
          }
        },
        legend: {
          data: ['访问次数', '平均停留时间 (分钟)']
        },
        xAxis: [
          {
            type: 'category',
            data: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
            axisPointer: {
              type: 'shadow'
            }
          }
        ],
        yAxis: [
          {
            type: 'value',
            name: '访问次数',
            min: 0,
            max: 500,
            interval: 100,
            axisLabel: {
              formatter: '{value}'
            }
          },
          {
            type: 'value',
            name: '停留时间',
            min: 0,
            max: 30,
            interval: 5,
            axisLabel: {
              formatter: '{value} 分钟'
            }
          }
        ],
        series: [
          {
            name: '访问次数',
            type: 'bar',
            data: [350, 420, 380, 450, 500, 200, 150],
            itemStyle: {
              color: '#3b82f6'
            }
          },
          {
            name: '平均停留时间 (分钟)',
            type: 'line',
            yAxisIndex: 1,
            data: [15, 18, 16, 20, 22, 10, 8],
            itemStyle: {
              color: '#f59e0b'
            },
            lineStyle: {
              color: '#f59e0b'
            }
          }
        ]
      });

      // 监听窗口大小变化
      window.addEventListener('resize', this.resizeCharts);
    },
    updateCharts() {
      // 模拟数据更新
      if (this.charts.userGrowth) {
        const option = this.charts.userGrowth.getOption();
        option.series[0].data[11] = this.stats.totalUsers;
        this.charts.userGrowth.setOption(option);
      }
    },
    resizeCharts() {
      Object.values(this.charts).forEach(chart => {
        if (chart) {
          chart.resize();
        }
      });
    },
    getActivityIcon(type) {
      switch (type) {
        case 'login':
          return 'login-icon';
        case 'create':
          return 'create-icon';
        case 'update':
          return 'update-icon';
        case 'delete':
          return 'delete-icon';
        case 'import':
          return 'import-icon';
        default:
          return 'default-icon';
      }
    },
    getActivityEmoji(type) {
      switch (type) {
        case 'login':
          return '🔑';
        case 'create':
          return '➕';
        case 'update':
          return '✏️';
        case 'delete':
          return '🗑️';
        case 'import':
          return '📥';
        default:
          return '📋';
      }
    }
  }
};
</script>

<style scoped>
.admin-system-dashboard {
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

.dashboard-container {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

/* 系统概览 */
.overview-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.overview-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 25px;
  box-shadow: var(--shadow);
  display: flex;
  align-items: center;
  gap: 20px;
  transition: all 0.3s ease;
  border: 1px solid var(--border);
}

.overview-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
}

.overview-icon {
  font-size: 48px;
  width: 80px;
  height: 80px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 12px;
  background: var(--bg-secondary);
}

.users-icon {
  background: var(--accent-bg);
}

.courses-icon {
  background: var(--success-bg);
}

.scores-icon {
  background: var(--warning-bg);
}

.active-icon {
  background: var(--error-bg);
}

.overview-content h3 {
  color: var(--text-secondary);
  font-size: 14px;
  font-weight: 500;
  margin: 0 0 8px 0;
}

.overview-value {
  color: var(--text);
  font-size: 28px;
  font-weight: 700;
  margin: 0 0 4px 0;
}

.overview-change {
  font-size: 12px;
  margin: 0;
}

.overview-change.positive {
  color: var(--success);
}

.overview-change.negative {
  color: var(--error);
}

/* 数据图表 */
.charts-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
  gap: 20px;
}

.chart-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.chart-title {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 16px;
  font-weight: 600;
}

.chart-container {
  height: 300px;
  width: 100%;
  background-color: var(--bg-secondary);
  border-radius: 6px;
  padding: 10px;
  border: 1px solid var(--border);
}

/* 系统状态 */
.system-status-section {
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

.status-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
}

.status-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #e2e8f0;
}

.status-item:last-child {
  border-bottom: none;
}

.status-label {
  color: #64748b;
  font-size: 14px;
}

.status-value {
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.status-value.online {
  color: #10b981;
  font-weight: 600;
}

/* 最近活动 */
.activity-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 25px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.activity-item {
  display: flex;
  gap: 15px;
  padding: 15px;
  border-radius: 6px;
  background: var(--bg-secondary);
  transition: all 0.3s ease;
  border: 1px solid var(--border);
}

.activity-item:hover {
  background: var(--accent-bg);
  transform: translateY(-1px);
  box-shadow: var(--shadow-sm);
}

.activity-icon {
  font-size: 24px;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  background: var(--bg-secondary);
  border: 1px solid var(--border);
}

.login-icon {
  background: var(--accent-bg);
}

.create-icon {
  background: var(--success-bg);
}

.update-icon {
  background: var(--warning-bg);
}

.delete-icon {
  background: var(--error-bg);
}

.import-icon {
  background: var(--info-bg);
}

.activity-content {
  flex: 1;
}

.activity-text {
  color: var(--text);
  font-size: 14px;
  margin: 0 0 4px 0;
  font-weight: 500;
}

.activity-time {
  color: var(--text-secondary);
  font-size: 12px;
  margin: 0;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .charts-section {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .admin-system-dashboard {
    padding: 10px;
  }
  
  .overview-section {
    grid-template-columns: 1fr;
  }
  
  .overview-card {
    flex-direction: column;
    text-align: center;
    gap: 15px;
  }
  
  .chart-container {
    height: 250px;
  }
  
  .status-grid {
    grid-template-columns: 1fr;
  }
  
  .activity-item {
    flex-direction: column;
    text-align: center;
    gap: 10px;
  }
}
</style>