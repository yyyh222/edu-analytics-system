<template>
  <div class="study-statistics">
    <div class="page-header">
      <h1>📊 学习行为分析</h1>
      <p>分析学生的学习时长、活跃度和学习习惯</p>
    </div>

    <!-- 时间范围选择 -->
    <div class="time-filter">
      <button 
        v-for="period in timePeriods" 
        :key="period.id"
        :class="['period-btn', { active: activePeriod === period.id }]"
        @click="activePeriod = period.id"
      >
        {{ period.name }}
      </button>
    </div>

    <!-- 统计卡片 -->
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-icon bg-blue">⏱️</div>
        <div class="stat-info">
          <span class="stat-label">总学习时长</span>
          <span class="stat-value">{{ totalDuration }}</span>
          <span class="stat-unit">小时</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-green">👥</div>
        <div class="stat-info">
          <span class="stat-label">活跃用户</span>
          <span class="stat-value">{{ activeUsers }}</span>
          <span class="stat-unit">人</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-purple">⏰</div>
        <div class="stat-info">
          <span class="stat-label">平均时长</span>
          <span class="stat-value">{{ avgDuration }}</span>
          <span class="stat-unit">小时/天</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-orange">📈</div>
        <div class="stat-info">
          <span class="stat-label">活跃度</span>
          <span class="stat-value">{{ activityRate }}</span>
          <span class="stat-unit">%</span>
        </div>
      </div>
    </div>

    <!-- 学习时长趋势 -->
    <div class="chart-section">
      <h2>📈 学习时长趋势</h2>
      <div class="line-chart-container">
        <svg viewBox="0 0 600 300" class="line-chart">
          <!-- Y轴 -->
          <line x1="60" y1="20" x2="60" y2="260" stroke="#ddd" stroke-width="2"/>
          <!-- Y轴刻度 -->
          <text x="50" y="30" fill="#666" font-size="11" text-anchor="end">500</text>
          <text x="50" y="95" fill="#666" font-size="11" text-anchor="end">400</text>
          <text x="50" y="160" fill="#666" font-size="11" text-anchor="end">300</text>
          <text x="50" y="225" fill="#666" font-size="11" text-anchor="end">200</text>
          <text x="50" y="260" fill="#666" font-size="11" text-anchor="end">0</text>
          
          <!-- X轴 -->
          <line x1="60" y1="260" x2="580" y2="260" stroke="#ddd" stroke-width="2"/>
          <!-- X轴标签 -->
          <text v-for="(item, index) in studyData" :key="index"
            :x="80 + index * 86" 
            y="275" 
            fill="#666" 
            font-size="11" 
            text-anchor="middle"
          >{{ item.date.slice(5) }}</text>
          
          <!-- 折线 -->
          <polyline
            :points="linePoints"
            fill="none"
            stroke="#667eea"
            stroke-width="3"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
          
          <!-- 数据点 -->
          <circle
            v-for="(point, index) in dataPoints"
            :key="index"
            :cx="point.x"
            :cy="point.y"
            r="6"
            fill="#667eea"
            stroke="#fff"
            stroke-width="2"
            class="data-point"
          />
        </svg>
      </div>
    </div>

    <!-- 学习时段分布 -->
    <div class="chart-section">
      <h2>🕐 学习时段分布</h2>
      <div class="hour-distribution">
        <div class="hour-bars">
          <div 
            v-for="(hour, index) in hourDistribution" 
            :key="index"
            class="hour-item"
          >
            <div 
              class="hour-bar" 
              :style="{ height: hour.percentage + '%' }"
              :class="getHourClass(index)"
            ></div>
            <span class="hour-label">{{ hour.hour }}:00</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 学习习惯分析 -->
    <div class="habits-section">
      <h2>🧩 学习习惯分析</h2>
      <div class="habits-grid">
        <div class="habit-card">
          <div class="habit-icon">🌅</div>
          <div class="habit-info">
            <span class="habit-title">早起学习者</span>
            <span class="habit-value">{{ habits.morning }}%</span>
            <span class="habit-desc">6:00-8:00 活跃</span>
          </div>
        </div>
        <div class="habit-card">
          <div class="habit-icon">☀️</div>
          <div class="habit-info">
            <span class="habit-title">日间学习者</span>
            <span class="habit-value">{{ habits.afternoon }}%</span>
            <span class="habit-desc">9:00-17:00 活跃</span>
          </div>
        </div>
        <div class="habit-card">
          <div class="habit-icon">🌙</div>
          <div class="habit-info">
            <span class="habit-title">晚间学习者</span>
            <span class="habit-value">{{ habits.evening }}%</span>
            <span class="habit-desc">18:00-22:00 活跃</span>
          </div>
        </div>
        <div class="habit-card">
          <div class="habit-icon">🦉</div>
          <div class="habit-info">
            <span class="habit-title">夜猫子学习者</span>
            <span class="habit-value">{{ habits.night }}%</span>
            <span class="habit-desc">22:00-00:00 活跃</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const activePeriod = ref('week');

const timePeriods = [
  { id: 'week', name: '本周' },
  { id: 'month', name: '本月' },
  { id: 'quarter', name: '本季度' }
];

const studyData = [
  { date: '2024-01-01', total_duration: 1560, active_users: 120, avg_duration: 13.0 },
  { date: '2024-01-02', total_duration: 1820, active_users: 135, avg_duration: 13.5 },
  { date: '2024-01-03', total_duration: 2150, active_users: 148, avg_duration: 14.5 },
  { date: '2024-01-04', total_duration: 1980, active_users: 132, avg_duration: 15.0 },
  { date: '2024-01-05', total_duration: 2340, active_users: 156, avg_duration: 15.0 },
  { date: '2024-01-06', total_duration: 2680, active_users: 168, avg_duration: 16.0 },
  { date: '2024-01-07', total_duration: 2120, active_users: 145, avg_duration: 14.6 }
];

// 小时分布数据 (0-23点)
const hourDistributionData = [
  { hour: 0, percentage: 15 },
  { hour: 1, percentage: 8 },
  { hour: 2, percentage: 3 },
  { hour: 3, percentage: 2 },
  { hour: 4, percentage: 1 },
  { hour: 5, percentage: 5 },
  { hour: 6, percentage: 25 },
  { hour: 7, percentage: 45 },
  { hour: 8, percentage: 60 },
  { hour: 9, percentage: 75 },
  { hour: 10, percentage: 85 },
  { hour: 11, percentage: 80 },
  { hour: 12, percentage: 65 },
  { hour: 13, percentage: 55 },
  { hour: 14, percentage: 70 },
  { hour: 15, percentage: 75 },
  { hour: 16, percentage: 70 },
  { hour: 17, percentage: 60 },
  { hour: 18, percentage: 50 },
  { hour: 19, percentage: 80 },
  { hour: 20, percentage: 95 },
  { hour: 21, percentage: 90 },
  { hour: 22, percentage: 60 },
  { hour: 23, percentage: 30 }
];

const hourDistribution = computed(() => hourDistributionData);

const totalDuration = computed(() => {
  const total = studyData.reduce((sum, d) => sum + d.total_duration, 0);
  return (total / 60).toFixed(1);
});

const activeUsers = computed(() => {
  return Math.max(...studyData.map(d => d.active_users));
});

const avgDuration = computed(() => {
  const total = studyData.reduce((sum, d) => sum + d.avg_duration, 0);
  return (total / studyData.length).toFixed(1);
});

const activityRate = computed(() => {
  const total = studyData.reduce((sum, d) => sum + d.active_users, 0);
  return ((total / (studyData.length * 200)) * 100).toFixed(1);
});

const dataPoints = computed(() => {
  const maxDuration = Math.max(...studyData.map(d => d.total_duration));
  return studyData.map((item, index) => ({
    x: 80 + index * 86,
    y: 260 - (item.total_duration / maxDuration) * 240
  }));
});

const linePoints = computed(() => {
  return dataPoints.value.map(p => `${p.x},${p.y}`).join(' ');
});

const habits = computed(() => ({
  morning: 23,
  afternoon: 38,
  evening: 32,
  night: 7
}));

const getHourClass = (index) => {
  if (index >= 6 && index <= 8) return 'morning';
  if (index >= 9 && index <= 17) return 'afternoon';
  if (index >= 18 && index <= 21) return 'evening';
  return 'night';
};
</script>

<style scoped>
.study-statistics {
  padding: 24px;
  min-height: 100vh;
  background: #f5f7fa;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  font-weight: 600;
  color: #333;
  margin: 0 0 8px 0;
}

.page-header p {
  font-size: 14px;
  color: #666;
  margin: 0;
}

.time-filter {
  display: flex;
  gap: 8px;
  margin-bottom: 24px;
}

.period-btn {
  padding: 8px 20px;
  border: none;
  border-radius: 20px;
  background: #fff;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.period-btn:hover {
  background: #f0f2f5;
}

.period-btn.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.stat-icon {
  width: 52px;
  height: 52px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
}

.stat-icon.bg-blue {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.stat-icon.bg-green {
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
}

.stat-icon.bg-purple {
  background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
}

.stat-icon.bg-orange {
  background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-label {
  font-size: 12px;
  color: #888;
  margin-bottom: 4px;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #333;
}

.stat-unit {
  font-size: 12px;
  color: #888;
}

.chart-section {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.chart-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.line-chart-container {
  display: flex;
  justify-content: center;
}

.line-chart {
  width: 100%;
  max-width: 600px;
}

.data-point {
  cursor: pointer;
  transition: all 0.2s ease;
}

.data-point:hover {
  transform: scale(1.5);
}

.hour-distribution {
  display: flex;
  justify-content: center;
}

.hour-bars {
  display: flex;
  gap: 8px;
  align-items: flex-end;
  height: 200px;
  width: 100%;
  max-width: 800px;
}

.hour-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.hour-bar {
  width: 100%;
  max-width: 30px;
  border-radius: 4px 4px 0 0;
  transition: height 0.5s ease;
}

.hour-bar.morning {
  background: linear-gradient(180deg, #fbbf24, #f59e0b);
}

.hour-bar.afternoon {
  background: linear-gradient(180deg, #3b82f6, #60a5fa);
}

.hour-bar.evening {
  background: linear-gradient(180deg, #8b5cf6, #a78bfa);
}

.hour-bar.night {
  background: linear-gradient(180deg, #6366f1, #8b5cf6);
}

.hour-label {
  font-size: 10px;
  color: #666;
}

.habits-section {
  margin-top: 24px;
}

.habits-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.habits-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.habit-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.habit-icon {
  font-size: 32px;
}

.habit-info {
  display: flex;
  flex-direction: column;
}

.habit-title {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  margin-bottom: 4px;
}

.habit-value {
  font-size: 24px;
  font-weight: 700;
  color: #667eea;
  margin-bottom: 2px;
}

.habit-desc {
  font-size: 12px;
  color: #888;
}

@media (max-width: 768px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .habits-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .hour-bars {
    gap: 4px;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  
  .habits-grid {
    grid-template-columns: 1fr;
  }
}
</style>