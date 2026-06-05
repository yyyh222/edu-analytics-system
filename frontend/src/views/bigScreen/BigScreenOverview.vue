<template>
  <div class="big-screen">
    <!-- 页面标题 -->
    <div class="screen-header">
      <div class="header-left">
        <h1>📊 教育数据可视化大屏</h1>
        <p>实时展示教育数据分析与决策支持</p>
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

    <!-- 筛选器 -->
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

    <!-- 统计指标卡片 -->
    <div class="stats-cards">
      <div class="stat-card blue">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ overallAvgScore.toFixed(1) }}
            <span v-if="overallAvgChange !== 0" :class="['stat-change', overallAvgChange > 0 ? 'up' : 'down']">
              {{ overallAvgChange > 0 ? '↑' : '↓' }} {{ Math.abs(overallAvgChange).toFixed(1) }}
            </span>
          </div>
          <div class="stat-label">总体平均分</div>
          <div class="stat-desc">所有学生所有科目的平均分</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">👍</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ excellentRate }}%
            <span v-if="excellentRateChange !== 0" :class="['stat-change', excellentRateChange > 0 ? 'up' : 'down']">
              {{ excellentRateChange > 0 ? '↑' : '↓' }} {{ Math.abs(excellentRateChange) }}%
            </span>
          </div>
          <div class="stat-label">优秀率</div>
          <div class="stat-desc">90分以上的学生占比</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ passRate }}%
            <span v-if="passRateChange !== 0" :class="['stat-change', passRateChange > 0 ? 'up' : 'down']">
              {{ passRateChange > 0 ? '↑' : '↓' }} {{ Math.abs(passRateChange) }}%
            </span>
          </div>
          <div class="stat-label">及格率</div>
          <div class="stat-desc">60分以上的学生占比</div>
        </div>
      </div>
      <div class="stat-card red">
        <div class="stat-icon">⚠️</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ failCount }}
            <span v-if="failCountChange !== 0" :class="['stat-change', failCountChange > 0 ? 'down' : 'up']">
              {{ failCountChange > 0 ? '↑' : '↓' }} {{ Math.abs(failCountChange) }}
            </span>
          </div>
          <div class="stat-label">不及格人数</div>
          <div class="stat-desc">60分以下的学生数量</div>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-grid">
      <div class="chart-card large">
        <h3>📈 各科成绩分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="subjectChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>🏆 年级排名TOP10</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="rankChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">🎯</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>🎯 偏科科目分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="biasChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">🎯</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>📊 成绩等级分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="gradeChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents } from '../../data/mockData.js';

Chart.register(...registerables);

export default {
  name: 'BigScreenOverview',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const currentTime = ref('');
    const semesterFilter = ref('高一上');
    const currentPage = ref('overview');
    
    const overallAvgScore = ref(0);
    const excellentRate = ref(0);
    const passRate = ref(0);
    const failCount = ref(0);
    
    const overallAvgChange = ref(0);
    const excellentRateChange = ref(0);
    const passRateChange = ref(0);
    const failCountChange = ref(0);

    const subjectChart = ref(null);
    const rankChart = ref(null);
    const biasChart = ref(null);
    const gradeChart = ref(null);
    
    let subjectChartInstance = null;
    let rankChartInstance = null;
    let biasChartInstance = null;
    let gradeChartInstance = null;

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

    const loadData = () => {
      scores.value = generateScores();
      students.value = generateStudents();
      
      const semesterScores = scores.value.filter(s => s.semester === semesterFilter.value);
      const prevSemester = getPrevSemester(semesterFilter.value);
      const prevSemesterScores = scores.value.filter(s => s.semester === prevSemester);
      
      const allScores = semesterScores.map(s => s.score);
      const prevAllScores = prevSemesterScores.map(s => s.score);
      
      // 当前学期数据
      overallAvgScore.value = allScores.length > 0 
        ? allScores.reduce((sum, s) => sum + s, 0) / allScores.length 
        : 0;
      excellentRate.value = allScores.length > 0 
        ? Math.round((allScores.filter(s => s >= 90).length / allScores.length) * 100) 
        : 0;
      passRate.value = allScores.length > 0 
        ? Math.round((allScores.filter(s => s >= 60).length / allScores.length) * 100) 
        : 0;
      failCount.value = allScores.filter(s => s < 60).length;

      // 对比上学期数据
      const prevAvg = prevAllScores.length > 0 
        ? prevAllScores.reduce((sum, s) => sum + s, 0) / prevAllScores.length 
        : overallAvgScore.value;
      const prevExcellent = prevAllScores.length > 0 
        ? Math.round((prevAllScores.filter(s => s >= 90).length / prevAllScores.length) * 100) 
        : excellentRate.value;
      const prevPass = prevAllScores.length > 0 
        ? Math.round((prevAllScores.filter(s => s >= 60).length / prevAllScores.length) * 100) 
        : passRate.value;
      const prevFail = prevAllScores.filter(s => s < 60).length;

      overallAvgChange.value = Math.round((overallAvgScore.value - prevAvg) * 10) / 10;
      excellentRateChange.value = excellentRate.value - prevExcellent;
      passRateChange.value = passRate.value - prevPass;
      failCountChange.value = failCount.value - prevFail;

      setTimeout(() => {
        createSubjectChart(semesterScores);
        createRankChart(semesterScores);
        createBiasChart(semesterScores);
        createGradeChart(allScores);
      }, 50);
    };

    const getPrevSemester = (semester) => {
      const order = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const idx = order.indexOf(semester);
      return idx > 0 ? order[idx - 1] : semester;
    };

    const createSubjectChart = (semesterScores) => {
      if (!subjectChart.value) return;
      if (subjectChartInstance) subjectChartInstance.destroy();

      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const averages = subjects.map(sub => {
        const subScores = semesterScores.filter(s => s.subject === sub);
        return subScores.length > 0 
          ? Math.round(subScores.reduce((sum, s) => sum + s.score, 0) / subScores.length)
          : 0;
      });

      const ctx = subjectChart.value.getContext('2d');
      subjectChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: subjects,
          datasets: [{
            label: '平均分',
            data: averages,
            backgroundColor: [
              'rgba(64, 158, 255, 0.8)',
              'rgba(34, 197, 94, 0.8)',
              'rgba(251, 146, 60, 0.8)',
              'rgba(168, 85, 247, 0.8)',
              'rgba(236, 72, 153, 0.8)',
              'rgba(6, 182, 212, 0.8)',
              'rgba(234, 179, 8, 0.8)',
              'rgba(139, 92, 246, 0.8)',
              'rgba(249, 115, 22, 0.8)'
            ],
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

    const createRankChart = (semesterScores) => {
      if (!rankChart.value) return;
      if (rankChartInstance) rankChartInstance.destroy();

      const studentMap = {};
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          studentMap[key] = { name: '', score: 0 };
        }
        studentMap[key].name = students.value.find(st => st.student_id === s.student_id)?.name || '未知';
        studentMap[key].score += Math.round(s.score);
      });

      const top10 = Object.values(studentMap).sort((a, b) => b.score - a.score).slice(0, 10);

      const ctx = rankChart.value.getContext('2d');
      rankChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: top10.map(s => s.name),
          datasets: [{
            label: '总分',
            data: top10.map(s => s.score),
            backgroundColor: 'rgba(34, 197, 94, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            x: { beginAtZero: true }
          }
        }
      });
    };

    const createBiasChart = (semesterScores) => {
      if (!biasChart.value) return;
      if (biasChartInstance) biasChartInstance.destroy();

      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const biasCount = {};
      subjects.forEach(sub => biasCount[sub] = 0);

      const studentMap = {};
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          studentMap[key] = { scores: {}, total: 0, count: 0 };
        }
        studentMap[key].scores[s.subject] = s.score;
        studentMap[key].total += s.score;
        studentMap[key].count++;
      });

      Object.values(studentMap).forEach(student => {
        const avg = student.total / student.count;
        subjects.forEach(sub => {
          const score = student.scores[sub] || 0;
          if (score < avg - 15) biasCount[sub]++;
        });
      });

      const ctx = biasChart.value.getContext('2d');
      biasChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: subjects,
          datasets: [{
            data: subjects.map(sub => biasCount[sub]),
            backgroundColor: [
              'rgba(239, 68, 68, 0.8)',
              'rgba(245, 158, 11, 0.8)',
              'rgba(234, 179, 8, 0.8)',
              'rgba(34, 197, 94, 0.8)',
              'rgba(16, 185, 129, 0.8)',
              'rgba(6, 182, 212, 0.8)',
              'rgba(59, 130, 246, 0.8)',
              'rgba(139, 92, 246, 0.8)',
              'rgba(168, 85, 247, 0.8)'
            ]
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false
        }
      });
    };

    const createGradeChart = (allScores) => {
      if (!gradeChart.value) return;
      if (gradeChartInstance) gradeChartInstance.destroy();

      const grades = {
        '优秀(90-100)': allScores.filter(s => s >= 90).length,
        '良好(80-89)': allScores.filter(s => s >= 80 && s < 90).length,
        '中等(70-79)': allScores.filter(s => s >= 70 && s < 80).length,
        '及格(60-69)': allScores.filter(s => s >= 60 && s < 70).length,
        '不及格(<60)': allScores.filter(s => s < 60).length
      };

      const ctx = gradeChart.value.getContext('2d');
      gradeChartInstance = new Chart(ctx, {
        type: 'pie',
        data: {
          labels: Object.keys(grades),
          datasets: [{
            data: Object.values(grades),
            backgroundColor: [
              'rgba(34, 197, 94, 0.8)',
              'rgba(64, 158, 255, 0.8)',
              'rgba(234, 179, 8, 0.8)',
              'rgba(245, 158, 11, 0.8)',
              'rgba(239, 68, 68, 0.8)'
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
      if (subjectChartInstance) subjectChartInstance.destroy();
      if (rankChartInstance) rankChartInstance.destroy();
      if (biasChartInstance) biasChartInstance.destroy();
      if (gradeChartInstance) gradeChartInstance.destroy();
    });

    return {
      currentTime,
      semesterFilter,
      currentPage,
      overallAvgScore,
      excellentRate,
      passRate,
      failCount,
      overallAvgChange,
      excellentRateChange,
      passRateChange,
      failCountChange,
      hasData,
      subjectChart,
      rankChart,
      biasChart,
      gradeChart,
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

.stat-card.red {
  border-left-color: #ef4444;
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

.stat-desc {
  font-size: 12px;
  color: #64748b;
}

.charts-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
}

.chart-card {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 20px;
}

.chart-card.large {
  grid-column: span 1;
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

@media (max-width: 1024px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  .charts-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
}
</style>