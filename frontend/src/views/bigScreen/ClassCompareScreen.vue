<template>
  <div class="big-screen">
    <!-- 页面标题 -->
    <div class="screen-header">
      <div class="header-left">
        <h1>🏆 班级对比大屏</h1>
        <p>多维度对比分析各班级学习情况</p>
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
        <div class="stat-icon">🏫</div>
        <div class="stat-info">
          <div class="stat-value">{{ classCount }}</div>
          <div class="stat-label">班级总数</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ topClassAvg.toFixed(1) }}
            <span v-if="topClassAvgChange !== 0" :class="['stat-change', topClassAvgChange > 0 ? 'up' : 'down']">
              {{ topClassAvgChange > 0 ? '↑' : '↓' }} {{ Math.abs(topClassAvgChange).toFixed(1) }}
            </span>
          </div>
          <div class="stat-label">最高班级平均分</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">📉</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ bottomClassAvg.toFixed(1) }}
            <span v-if="bottomClassAvgChange !== 0" :class="['stat-change', bottomClassAvgChange > 0 ? 'up' : 'down']">
              {{ bottomClassAvgChange > 0 ? '↑' : '↓' }} {{ Math.abs(bottomClassAvgChange).toFixed(1) }}
            </span>
          </div>
          <div class="stat-label">最低班级平均分</div>
        </div>
      </div>
      <div class="stat-card purple">
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <div class="stat-value">{{ avgDiff.toFixed(1) }}</div>
          <div class="stat-label">班级平均分差距</div>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-grid">
      <div class="chart-card full">
        <h3>📊 各班平均分对比</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="classBarChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>🏆 班级排名TOP10</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="classRankChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">🎯</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>📈 年级对比</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="gradeCompareChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📈</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 班级详情表格 -->
    <div class="table-card">
      <h3>📋 班级详情排名</h3>
      <table class="class-table">
        <thead>
          <tr>
            <th>排名</th>
            <th>班级</th>
            <th>年级</th>
            <th>平均分</th>
            <th>最高分</th>
            <th>最低分</th>
            <th>优秀率</th>
            <th>及格率</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(cls, index) in classDetails.slice(0, 10)" :key="cls.class_name">
            <td>{{ index + 1 }}</td>
            <td>{{ cls.class_name }}</td>
            <td>{{ cls.grade }}</td>
            <td>{{ cls.avg_score }}</td>
            <td>{{ cls.max_score }}</td>
            <td>{{ cls.min_score }}</td>
            <td>{{ cls.excellent_rate }}%</td>
            <td>{{ cls.pass_rate }}%</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores } from '../../data/mockData.js';

Chart.register(...registerables);

export default {
  name: 'ClassCompareScreen',
  setup() {
    const scores = ref([]);
    const currentTime = ref('');
    const semesterFilter = ref('高一上');
    const currentPage = ref('class-compare');
    
    const classCount = ref(0);
    const topClassAvg = ref(0);
    const bottomClassAvg = ref(0);
    const avgDiff = ref(0);
    const topClassAvgChange = ref(0);
    const bottomClassAvgChange = ref(0);
    const classDetails = ref([]);

    const classBarChart = ref(null);
    const classRankChart = ref(null);
    const gradeCompareChart = ref(null);
    
    let classBarChartInstance = null;
    let classRankChartInstance = null;
    let gradeCompareChartInstance = null;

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
      const semesterScores = scores.value.filter(s => s.semester === semesterFilter.value);
      const prevSemester = getPrevSemester(semesterFilter.value);
      const prevSemesterScores = scores.value.filter(s => s.semester === prevSemester);

      const classMap = {};
      semesterScores.forEach(s => {
        const key = `${s.grade}${s.class}`;
        if (!classMap[key]) {
          classMap[key] = {
            class_name: key,
            grade: s.grade,
            scores: []
          };
        }
        classMap[key].scores.push(s.score);
      });

      const prevClassMap = {};
      prevSemesterScores.forEach(s => {
        const key = `${s.grade}${s.class}`;
        if (!prevClassMap[key]) {
          prevClassMap[key] = { scores: [] };
        }
        prevClassMap[key].scores.push(s.score);
      });

      classDetails.value = Object.values(classMap).map(cls => {
        const avg = Math.round(cls.scores.reduce((sum, s) => sum + s, 0) / cls.scores.length);
        const max = Math.round(Math.max(...cls.scores));
        const min = Math.round(Math.min(...cls.scores));
        const excellent_rate = Math.round((cls.scores.filter(s => s >= 85).length / cls.scores.length) * 100);
        const pass_rate = Math.round((cls.scores.filter(s => s >= 60).length / cls.scores.length) * 100);
        
        return {
          ...cls,
          avg_score: avg,
          max_score: max,
          min_score: min,
          excellent_rate,
          pass_rate
        };
      }).sort((a, b) => b.avg_score - a.avg_score);

      classCount.value = classDetails.value.length;
      topClassAvg.value = classDetails.value[0]?.avg_score || 0;
      bottomClassAvg.value = classDetails.value[classDetails.value.length - 1]?.avg_score || 0;
      avgDiff.value = topClassAvg.value - bottomClassAvg.value;

      // 计算对比变化
      const prevTopAvg = Object.values(prevClassMap).length > 0 
        ? Math.max(...Object.values(prevClassMap).map(c => c.scores.reduce((sum, s) => sum + s, 0) / c.scores.length))
        : topClassAvg.value;
      const prevBottomAvg = Object.values(prevClassMap).length > 0 
        ? Math.min(...Object.values(prevClassMap).map(c => c.scores.reduce((sum, s) => sum + s, 0) / c.scores.length))
        : bottomClassAvg.value;

      topClassAvgChange.value = Math.round((topClassAvg.value - prevTopAvg) * 10) / 10;
      bottomClassAvgChange.value = Math.round((bottomClassAvg.value - prevBottomAvg) * 10) / 10;

      setTimeout(() => {
        createClassBarChart();
        createClassRankChart();
        createGradeCompareChart(semesterScores);
      }, 50);
    };

    const createClassBarChart = () => {
      if (!classBarChart.value) return;
      if (classBarChartInstance) classBarChartInstance.destroy();

      const displayData = classDetails.value.slice(0, 15);
      const ctx = classBarChart.value.getContext('2d');
      classBarChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: displayData.map(c => c.class_name),
          datasets: [{
            label: '平均分',
            data: displayData.map(c => c.avg_score),
            backgroundColor: 'rgba(64, 158, 255, 0.8)',
            borderRadius: 6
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

    const createClassRankChart = () => {
      if (!classRankChart.value) return;
      if (classRankChartInstance) classRankChartInstance.destroy();

      const displayData = classDetails.value.slice(0, 10);
      const ctx = classRankChart.value.getContext('2d');
      classRankChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: displayData.map(c => c.class_name),
          datasets: [{
            label: '平均分',
            data: displayData.map(c => c.avg_score),
            backgroundColor: 'rgba(34, 197, 94, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            x: { beginAtZero: true, max: 100 }
          }
        }
      });
    };

    const createGradeCompareChart = (semesterScores) => {
      if (!gradeCompareChart.value) return;
      if (gradeCompareChartInstance) gradeCompareChartInstance.destroy();

      const grades = ['高一', '高二', '高三'];
      const gradeAverages = grades.map(grade => {
        const gradeScores = semesterScores.filter(s => s.grade === grade);
        return gradeScores.length > 0 
          ? Math.round(gradeScores.reduce((sum, s) => sum + s.score, 0) / gradeScores.length)
          : 0;
      });

      const ctx = gradeCompareChart.value.getContext('2d');
      gradeCompareChartInstance = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: grades,
          datasets: [{
            label: '年级平均分',
            data: gradeAverages,
            backgroundColor: 'rgba(168, 85, 247, 0.2)',
            borderColor: 'rgba(168, 85, 247, 1)',
            borderWidth: 2
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            r: { max: 100, beginAtZero: true }
          }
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
      if (classBarChartInstance) classBarChartInstance.destroy();
      if (classRankChartInstance) classRankChartInstance.destroy();
      if (gradeCompareChartInstance) gradeCompareChartInstance.destroy();
    });

    return {
      currentTime,
      semesterFilter,
      currentPage,
      classCount,
      topClassAvg,
      bottomClassAvg,
      avgDiff,
      topClassAvgChange,
      bottomClassAvgChange,
      classDetails,
      hasData,
      classBarChart,
      classRankChart,
      gradeCompareChart,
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

.stat-card.orange {
  border-left-color: #f97316;
}

.stat-card.purple {
  border-left-color: #a855f7;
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

.class-table {
  width: 100%;
  border-collapse: collapse;
  color: white;
}

.class-table th,
.class-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.class-table th {
  background: rgba(255, 255, 255, 0.05);
  font-weight: 600;
  color: #94a3b8;
}

.class-table tr:hover {
  background: rgba(255, 255, 255, 0.05);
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