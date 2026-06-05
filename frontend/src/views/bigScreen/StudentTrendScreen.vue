<template>
  <div class="big-screen">
    <!-- 页面标题 -->
    <div class="screen-header">
      <div class="header-left">
        <h1>📈 学生趋势大屏</h1>
        <p>追踪学生成绩变化与发展趋势</p>
      </div>
      <div class="header-right">
        <span class="current-time">{{ currentTime }}</span>
      </div>
    </div>

    <!-- 快捷导航标签 -->
    <div class="quick-tabs">
      <button 
        class="tab-btn" 
        :class="{ active: currentPage === 'overview' }"
        @click="navigateTo('/admin/big-screen', 'overview')"
      >
        📊 总览
      </button>
      <button 
        class="tab-btn" 
        :class="{ active: currentPage === 'class-compare' }"
        @click="navigateTo('/admin/big-screen/class-compare', 'class-compare')"
      >
        🏆 班级对比
      </button>
      <button 
        class="tab-btn" 
        :class="{ active: currentPage === 'student-trend' }"
        @click="navigateTo('/admin/big-screen/student-trend', 'student-trend')"
      >
        📈 学生趋势
      </button>
      <button 
        class="tab-btn" 
        :class="{ active: currentPage === 'bias-distribution' }"
        @click="navigateTo('/admin/big-screen/bias-distribution', 'bias-distribution')"
      >
        🎯 偏科分布
      </button>
    </div>

    <!-- 筛选 -->
    <div class="filter-bar">
      <select v-model="gradeFilter" class="filter-select" @change="loadData">
        <option value="">全年级</option>
        <option value="高一">高一</option>
        <option value="高二">高二</option>
        <option value="高三">高三</option>
      </select>
      <select v-model="semesterFilter" class="filter-select" @change="loadData">
        <option value="高一上">高一上</option>
        <option value="高一下">高一下</option>
        <option value="高二上">高二上</option>
        <option value="高二下">高二下</option>
        <option value="高三上">高三上</option>
        <option value="高三下">高三下</option>
      </select>
    </div>

    <!-- 统计指标 -->
    <div class="stats-cards">
      <div class="stat-card blue">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ improvedCount }}
            <span v-if="improvedCountChange !== 0" :class="['stat-change', improvedCountChange > 0 ? 'up' : 'down']">
              {{ improvedCountChange > 0 ? '↑' : '↓' }} {{ Math.abs(improvedCountChange) }}
            </span>
          </div>
          <div class="stat-label">进步学生数</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">👍</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ improvedRate }}%
            <span v-if="improvedRateChange !== 0" :class="['stat-change', improvedRateChange > 0 ? 'up' : 'down']">
              {{ improvedRateChange > 0 ? '↑' : '↓' }} {{ Math.abs(improvedRateChange) }}%
            </span>
          </div>
          <div class="stat-label">进步率</div>
        </div>
      </div>
      <div class="stat-card red">
        <div class="stat-icon">📉</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ regressedCount }}
            <span v-if="regressedCountChange !== 0" :class="['stat-change', regressedCountChange > 0 ? 'down' : 'up']">
              {{ regressedCountChange > 0 ? '↑' : '↓' }} {{ Math.abs(regressedCountChange) }}
            </span>
          </div>
          <div class="stat-label">退步学生数</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <div class="stat-value">{{ stableCount }}</div>
          <div class="stat-label">稳定学生数</div>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-grid">
      <div class="chart-card full">
        <h3>📊 各科目成绩趋势</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="subjectTrendChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>📈 进步趋势分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="progressChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📈</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>🎯 成绩变化分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="changeChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">🎯</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 进步学生TOP10 -->
    <div class="table-card">
      <h3>🏆 进步学生TOP10</h3>
      <table class="student-table">
        <thead>
          <tr>
            <th>排名</th>
            <th>学号</th>
            <th>姓名</th>
            <th>班级</th>
            <th>当前总分</th>
            <th>进步名次</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(student, index) in topImproved.slice(0, 10)" :key="student.student_id">
            <td>{{ index + 1 }}</td>
            <td>{{ student.student_id }}</td>
            <td>{{ student.student_name }}</td>
            <td>{{ student.class_name }}</td>
            <td>{{ student.total_score }}</td>
            <td class="positive">+{{ student.progress }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents } from '../../data/mockData.js';

Chart.register(...registerables);

export default {
  name: 'StudentTrendScreen',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const currentTime = ref('');
    const gradeFilter = ref('');
    const semesterFilter = ref('高一上');
    const currentPage = ref('student-trend');
    
    const improvedCount = ref(0);
    const improvedRate = ref(0);
    const regressedCount = ref(0);
    const stableCount = ref(0);
    const improvedCountChange = ref(0);
    const improvedRateChange = ref(0);
    const regressedCountChange = ref(0);
    const topImproved = ref([]);

    const subjectTrendChart = ref(null);
    const progressChart = ref(null);
    const changeChart = ref(null);
    
    let subjectTrendChartInstance = null;
    let progressChartInstance = null;
    let changeChartInstance = null;

    let timer = null;

    const hasData = computed(() => {
      return scores.value.length > 0;
    });

    const updateTime = () => {
      const now = new Date();
      currentTime.value = now.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
      });
    };

    const navigateTo = (path, page) => {
      currentPage.value = page;
      window.location.href = path;
    };

    const getPrevSemester = (semester) => {
      const order = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const idx = order.indexOf(semester);
      return idx > 0 ? order[idx - 1] : semester;
    };

    const loadData = () => {
      scores.value = generateScores();
      students.value = generateStudents();

      const semesterOrder = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const currentSemester = semesterFilter.value;
      const prevSemester = getPrevSemester(currentSemester);

      let currentScores = scores.value.filter(s => s.semester === currentSemester);
      let prevScores = scores.value.filter(s => s.semester === prevSemester);

      if (gradeFilter.value) {
        currentScores = currentScores.filter(s => s.grade === gradeFilter.value);
        prevScores = prevScores.filter(s => s.grade === gradeFilter.value);
      }

      const currentMap = {};
      currentScores.forEach(s => {
        const key = s.student_id;
        if (!currentMap[key]) {
          currentMap[key] = { total: 0, count: 0 };
        }
        currentMap[key].total += Math.round(s.score);
        currentMap[key].count++;
      });

      const prevMap = {};
      prevScores.forEach(s => {
        const key = s.student_id;
        if (!prevMap[key]) {
          prevMap[key] = { total: 0, count: 0 };
        }
        prevMap[key].total += Math.round(s.score);
        prevMap[key].count++;
      });

      const studentChanges = [];
      Object.keys(currentMap).forEach(key => {
        const currentAvg = currentMap[key].total / currentMap[key].count;
        const prevAvg = prevMap[key] ? prevMap[key].total / prevMap[key].count : currentAvg;
        const change = currentAvg - prevAvg;
        
        const student = students.value.find(st => st.student_id === key);
        const firstScore = currentScores.find(s => s.student_id === key);
        
        studentChanges.push({
          student_id: key,
          student_name: student?.name || '未知',
          class_name: firstScore ? `${firstScore.grade}${firstScore.class}` : '',
          total_score: currentMap[key].total,
          change: Math.round(change),
          progress: change > 0 ? Math.floor(change / 5) + 1 : 0,
          regress: change < 0 ? Math.floor(Math.abs(change) / 5) + 1 : 0
        });
      });

      topImproved.value = studentChanges.sort((a, b) => b.change - a.change);
      
      improvedCount.value = studentChanges.filter(s => s.change > 5).length;
      regressedCount.value = studentChanges.filter(s => s.change < -5).length;
      stableCount.value = studentChanges.filter(s => Math.abs(s.change) <= 5).length;
      improvedRate.value = studentChanges.length > 0 
        ? Math.round((improvedCount.value / studentChanges.length) * 100) 
        : 0;

      // 计算对比变化（模拟上学期数据）
      const mockPrevImproved = Math.floor(improvedCount.value * 0.9);
      const mockPrevRate = studentChanges.length > 0 
        ? Math.round((mockPrevImproved / studentChanges.length) * 100) 
        : improvedRate.value;
      const mockPrevRegressed = Math.floor(regressedCount.value * 0.8);

      improvedCountChange.value = improvedCount.value - mockPrevImproved;
      improvedRateChange.value = improvedRate.value - mockPrevRate;
      regressedCountChange.value = regressedCount.value - mockPrevRegressed;

      setTimeout(() => {
        createSubjectTrendChart(currentScores);
        createProgressChart(studentChanges);
        createChangeChart(studentChanges);
      }, 50);
    };

    const createSubjectTrendChart = (currentScores) => {
      if (!subjectTrendChart.value) return;
      if (subjectTrendChartInstance) subjectTrendChartInstance.destroy();

      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const averages = subjects.map(sub => {
        const subScores = currentScores.filter(s => s.subject === sub);
        return subScores.length > 0 
          ? Math.round(subScores.reduce((sum, s) => sum + s.score, 0) / subScores.length)
          : 0;
      });

      const ctx = subjectTrendChart.value.getContext('2d');
      subjectTrendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
          labels: subjects,
          datasets: [{
            label: '当前平均分',
            data: averages,
            borderColor: 'rgba(64, 158, 255, 1)',
            backgroundColor: 'rgba(64, 158, 255, 0.1)',
            fill: true,
            tension: 0.4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            y: { beginAtZero: true, max: 100 }
          }
        }
      });
    };

    const createProgressChart = (studentChanges) => {
      if (!progressChart.value) return;
      if (progressChartInstance) progressChartInstance.destroy();

      const progressBins = { '0-5': 0, '6-10': 0, '11-15': 0, '16-20': 0, '20+': 0 };
      studentChanges.forEach(s => {
        const absChange = Math.abs(s.change);
        if (absChange <= 5) progressBins['0-5']++;
        else if (absChange <= 10) progressBins['6-10']++;
        else if (absChange <= 15) progressBins['11-15']++;
        else if (absChange <= 20) progressBins['16-20']++;
        else progressBins['20+']++;
      });

      const ctx = progressChart.value.getContext('2d');
      progressChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: Object.keys(progressBins),
          datasets: [{
            label: '学生数',
            data: Object.values(progressBins),
            backgroundColor: 'rgba(34, 197, 94, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false
        }
      });
    };

    const createChangeChart = (studentChanges) => {
      if (!changeChart.value) return;
      if (changeChartInstance) changeChartInstance.destroy();

      const improved = studentChanges.filter(s => s.change > 5).length;
      const regressed = studentChanges.filter(s => s.change < -5).length;
      const stable = studentChanges.filter(s => Math.abs(s.change) <= 5).length;

      const ctx = changeChart.value.getContext('2d');
      changeChartInstance = new Chart(ctx, {
        type: 'pie',
        data: {
          labels: ['进步', '退步', '稳定'],
          datasets: [{
            data: [improved, regressed, stable],
            backgroundColor: [
              'rgba(34, 197, 94, 0.8)',
              'rgba(239, 68, 68, 0.8)',
              'rgba(148, 163, 184, 0.8)'
            ]
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false
        }
      });
    };

    onMounted(() => {
      updateTime();
      timer = setInterval(updateTime, 1000);
      loadData();
    });

    onUnmounted(() => {
      if (timer) clearInterval(timer);
      if (subjectTrendChartInstance) subjectTrendChartInstance.destroy();
      if (progressChartInstance) progressChartInstance.destroy();
      if (changeChartInstance) changeChartInstance.destroy();
    });

    return {
      currentTime,
      gradeFilter,
      semesterFilter,
      currentPage,
      improvedCount,
      improvedRate,
      regressedCount,
      stableCount,
      improvedCountChange,
      improvedRateChange,
      regressedCountChange,
      topImproved,
      hasData,
      subjectTrendChart,
      progressChart,
      changeChart,
      navigateTo,
      loadData
    };
  }
};
</script>

<style scoped>
.big-screen {
  padding: 20px;
  min-height: 100vh;
  background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
}

.screen-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.header-left h1 {
  color: white;
  font-size: 28px;
  margin: 0;
}

.header-left p {
  color: #94a3b8;
  margin: 4px 0 0 0;
}

.current-time {
  color: #fbbf24;
  font-size: 16px;
  font-family: 'Courier New', monospace;
}

.quick-tabs {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}

.tab-btn {
  padding: 10px 24px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  background: rgba(255, 255, 255, 0.1);
  color: white;
}

.tab-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.tab-btn.active {
  background: #3b82f6;
  color: white;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
}

.filter-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
}

.filter-select {
  padding: 10px 20px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 14px;
}

.filter-select option {
  background: #1e293b;
  color: white;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 20px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  border-left: 4px solid;
}

.stat-card.blue {
  border-left-color: #3b82f6;
}

.stat-card.green {
  border-left-color: #22c55e;
}

.stat-card.red {
  border-left-color: #ef4444;
}

.stat-card.orange {
  border-left-color: #f97316;
}

.stat-icon {
  font-size: 32px;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 32px;
  font-weight: 700;
  color: white;
  display: flex;
  align-items: center;
  gap: 8px;
}

.stat-change {
  font-size: 14px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 4px;
}

.stat-change.up {
  color: #22c55e;
  background: rgba(34, 197, 94, 0.2);
}

.stat-change.down {
  color: #ef4444;
  background: rgba(239, 68, 68, 0.2);
}

.stat-label {
  font-size: 14px;
  color: #94a3b8;
}

.charts-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
  margin-bottom: 20px;
}

.chart-card {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 20px;
}

.chart-card.full {
  grid-column: span 2;
}

.chart-card h3 {
  color: white;
  font-size: 16px;
  margin: 0 0 12px 0;
}

.chart-wrapper {
  height: 250px;
  position: relative;
}

.empty-chart {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}

.empty-icon {
  font-size: 48px;
  opacity: 0.3;
}

.empty-text {
  color: #64748b;
  font-size: 14px;
}

.table-card {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 20px;
}

.table-card h3 {
  color: white;
  font-size: 16px;
  margin: 0 0 16px 0;
}

.student-table {
  width: 100%;
  border-collapse: collapse;
  color: white;
}

.student-table th,
.student-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.student-table th {
  background: rgba(255, 255, 255, 0.05);
  font-weight: 600;
  color: #94a3b8;
}

.student-table tr:hover {
  background: rgba(255, 255, 255, 0.05);
}

.student-table .positive {
  color: #22c55e;
  font-weight: 600;
}

@media (max-width: 1024px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  .charts-grid {
    grid-template-columns: 1fr;
  }
  .chart-card.full {
    grid-column: span 1;
  }
}

@media (max-width: 640px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
}
</style>