<template>
  <div class="big-screen">
    <!-- 页面标题 -->
    <div class="screen-header">
      <div class="header-left">
        <h1>🎯 偏科分布大屏</h1>
        <p>分析学生偏科情况与科目分布</p>
      </div>
      <div class="header-right">
        <span class="current-time">{{ currentTime }}</span>
      </div>
    </div>

    <!-- 快捷导航标签 -->
    <div class="quick-tabs">
      <button 
        class="tab-btn" 
        @click="$router.push('/admin/big-screen')"
      >
        📊 总览
      </button>
      <button 
        class="tab-btn" 
        @click="$router.push('/admin/big-screen/class-compare')"
      >
        🏆 班级对比
      </button>
      <button 
        class="tab-btn" 
        @click="$router.push('/admin/big-screen/student-trend')"
      >
        📈 学生趋势
      </button>
      <button 
        class="tab-btn active" 
        @click="$router.push('/admin/big-screen/bias-distribution')"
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
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ totalStudents }}
            <span v-if="totalStudentsChange !== 0" :class="['stat-change', totalStudentsChange > 0 ? 'up' : 'down']">
              {{ totalStudentsChange > 0 ? '↑' : '↓' }} {{ Math.abs(totalStudentsChange) }}
            </span>
          </div>
          <div class="stat-label">学生总数</div>
          <div class="stat-desc">当前学期在校学生</div>
        </div>
      </div>
      <div class="stat-card red">
        <div class="stat-icon">🎯</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ biasedCount }}
            <span v-if="biasedCountChange !== 0" :class="['stat-change', biasedCountChange > 0 ? 'up' : 'down']">
              {{ biasedCountChange > 0 ? '↑' : '↓' }} {{ Math.abs(biasedCountChange) }}
            </span>
          </div>
          <div class="stat-label">偏科学生数</div>
          <div class="stat-desc">存在偏科现象的学生</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ biasedRate }}%
            <span v-if="biasedRateChange !== 0" :class="['stat-change', biasedRateChange > 0 ? 'up' : 'down']">
              {{ biasedRateChange > 0 ? '↑' : '↓' }} {{ Math.abs(biasedRateChange) }}%
            </span>
          </div>
          <div class="stat-label">偏科率</div>
          <div class="stat-desc">偏科学生占比</div>
        </div>
      </div>
      <div class="stat-card purple">
        <div class="stat-icon">⚠️</div>
        <div class="stat-info">
          <div class="stat-value">
            {{ severeCount }}
            <span v-if="severeCountChange !== 0" :class="['stat-change', severeCountChange > 0 ? 'up' : 'down']">
              {{ severeCountChange > 0 ? '↑' : '↓' }} {{ Math.abs(severeCountChange) }}
            </span>
          </div>
          <div class="stat-label">严重偏科数</div>
          <div class="stat-desc">重度偏科学生数量</div>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-grid">
      <div class="chart-card">
        <h3>📊 各科目偏科人数</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="subjectBiasChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card">
        <h3>🎯 偏科程度分布</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="levelChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
      <div class="chart-card full">
        <h3>📈 各班偏科率对比</h3>
        <div class="chart-wrapper">
          <canvas v-if="hasData" ref="classBiasChart"></canvas>
          <div v-else class="empty-chart">
            <span class="empty-icon">📊</span>
            <span class="empty-text">暂无数据</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 偏科详情表格 -->
    <div class="table-card">
      <h3>📋 偏科学生TOP10</h3>
      <table class="bias-table">
        <thead>
          <tr>
            <th>排名</th>
            <th>学号</th>
            <th>姓名</th>
            <th>班级</th>
            <th>偏科科目</th>
            <th>偏科程度</th>
            <th>预警等级</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(student, index) in biasedStudents.slice(0, 10)" :key="student.student_id">
            <td>{{ index + 1 }}</td>
            <td>{{ student.student_id }}</td>
            <td>{{ student.student_name }}</td>
            <td>{{ student.class_name }}</td>
            <td>
              <span v-for="sub in student.bias_subjects" :key="sub" class="bias-tag">{{ sub }}</span>
            </td>
            <td><span :class="['level-tag', student.bias_level.toLowerCase()]">{{ student.bias_level }}</span></td>
            <td><span :class="['warning-tag', student.warning_level.toLowerCase()]">{{ student.warning_level }}</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents } from '../../data/mockData.js';

Chart.register(...registerables);

export default {
  name: 'BiasDistributionScreen',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const currentTime = ref('');
    const semesterFilter = ref('高一上');
    
    const totalStudents = ref(0);
    const biasedCount = ref(0);
    const biasedRate = ref(0);
    const severeCount = ref(0);
    const biasedStudents = ref([]);
    
    const totalStudentsChange = ref(0);
    const biasedCountChange = ref(0);
    const biasedRateChange = ref(0);
    const severeCountChange = ref(0);
    const hasData = ref(true);

    const subjectBiasChart = ref(null);
    const levelChart = ref(null);
    const classBiasChart = ref(null);
    
    let subjectBiasChartInstance = null;
    let levelChartInstance = null;
    let classBiasChartInstance = null;

    let timer = null;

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

    const getPrevSemester = (semester) => {
      const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const index = semesters.indexOf(semester);
      return index > 0 ? semesters[index - 1] : null;
    };

    const calculateBiasStats = (semesterData) => {
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const studentMap = {};
      
      semesterData.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          studentMap[key] = { scores: {}, total: 0, count: 0 };
        }
        studentMap[key].scores[s.subject] = s.score;
        studentMap[key].total += s.score;
        studentMap[key].count++;
      });

      const biasStudents = [];
      const biasBySubject = {};
      subjects.forEach(sub => biasBySubject[sub] = 0);

      Object.keys(studentMap).forEach(key => {
        const student = studentMap[key];
        const avg = student.total / student.count;
        const biasSubjects = subjects.filter(sub => {
          const score = student.scores[sub] || 0;
          return score < avg - 15;
        });

        let biasLevel = '无';
        let warningLevel = '正常';
        if (biasSubjects.length === 1) {
          biasLevel = '轻度';
          warningLevel = '注意';
        } else if (biasSubjects.length === 2) {
          biasLevel = '中度';
          warningLevel = '警告';
        } else if (biasSubjects.length >= 3) {
          biasLevel = '重度';
          warningLevel = '严重';
        }

        const firstScore = semesterData.find(s => s.student_id === key);

        biasStudents.push({
          student_id: key,
          student_name: students.value.find(st => st.student_id === key)?.name || '未知',
          class_name: firstScore ? `${firstScore.grade}${firstScore.class}` : '',
          bias_subjects: biasSubjects,
          bias_level: biasLevel,
          warning_level: warningLevel,
          bias_count: biasSubjects.length
        });

        biasSubjects.forEach(sub => {
          biasBySubject[sub]++;
        });
      });

      return {
        studentCount: Object.keys(studentMap).length,
        biasedCount: biasStudents.filter(s => s.bias_count > 0).length,
        biasedRate: Math.round((biasStudents.filter(s => s.bias_count > 0).length / Math.max(Object.keys(studentMap).length, 1)) * 100),
        severeCount: biasStudents.filter(s => s.bias_level === '重度').length,
        biasStudents,
        biasBySubject
      };
    };

    const loadData = () => {
      scores.value = generateScores();
      students.value = generateStudents();

      const semesterScores = scores.value.filter(s => s.semester === semesterFilter.value);
      const prevSemester = getPrevSemester(semesterFilter.value);
      const prevSemesterScores = prevSemester ? scores.value.filter(s => s.semester === prevSemester) : [];

      const currentStats = calculateBiasStats(semesterScores);
      const prevStats = prevSemesterScores.length > 0 ? calculateBiasStats(prevSemesterScores) : null;

      hasData.value = currentStats.studentCount > 0;

      totalStudents.value = currentStats.studentCount;
      biasedCount.value = currentStats.biasedCount;
      biasedRate.value = currentStats.biasedRate;
      severeCount.value = currentStats.severeCount;
      biasedStudents.value = currentStats.biasStudents.sort((a, b) => b.bias_count - a.bias_count);

      if (prevStats) {
        totalStudentsChange.value = currentStats.studentCount - prevStats.studentCount;
        biasedCountChange.value = currentStats.biasedCount - prevStats.biasedCount;
        biasedRateChange.value = currentStats.biasedRate - prevStats.biasedRate;
        severeCountChange.value = currentStats.severeCount - prevStats.severeCount;
      } else {
        totalStudentsChange.value = 0;
        biasedCountChange.value = 0;
        biasedRateChange.value = 0;
        severeCountChange.value = 0;
      }

      setTimeout(() => {
        if (hasData.value) {
          createSubjectBiasChart(currentStats.biasBySubject);
          createLevelChart(currentStats.biasStudents);
          createClassBiasChart(semesterScores, ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']);
        }
      }, 50);
    };

    const createSubjectBiasChart = (biasBySubject) => {
      if (!subjectBiasChart.value) return;
      if (subjectBiasChartInstance) subjectBiasChartInstance.destroy();

      const ctx = subjectBiasChart.value.getContext('2d');
      subjectBiasChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: Object.keys(biasBySubject),
          datasets: [{
            label: '偏科人数',
            data: Object.values(biasBySubject),
            backgroundColor: 'rgba(239, 68, 68, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          indexAxis: 'y'
        }
      });
    };

    const createLevelChart = (biasStudents) => {
      if (!levelChart.value) return;
      if (levelChartInstance) levelChartInstance.destroy();

      const levels = {
        '无': biasStudents.filter(s => s.bias_level === '无').length,
        '轻度': biasStudents.filter(s => s.bias_level === '轻度').length,
        '中度': biasStudents.filter(s => s.bias_level === '中度').length,
        '重度': biasStudents.filter(s => s.bias_level === '重度').length
      };

      const ctx = levelChart.value.getContext('2d');
      levelChartInstance = new Chart(ctx, {
        type: 'pie',
        data: {
          labels: Object.keys(levels),
          datasets: [{
            data: Object.values(levels),
            backgroundColor: [
              'rgba(148, 163, 184, 0.8)',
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

    const createClassBiasChart = (semesterScores, subjects) => {
      if (!classBiasChart.value) return;
      if (classBiasChartInstance) classBiasChartInstance.destroy();

      const classMap = {};
      semesterScores.forEach(s => {
        const key = `${s.grade}${s.class}`;
        if (!classMap[key]) {
          classMap[key] = { scores: [], studentIds: new Set() };
        }
        classMap[key].scores.push(s.score);
        classMap[key].studentIds.add(s.student_id);
      });

      const classBiasData = [];
      Object.keys(classMap).forEach(key => {
        const cls = classMap[key];
        const avg = cls.scores.reduce((sum, s) => sum + s, 0) / cls.scores.length;
        const biasCount = cls.scores.filter(s => s < avg - 15).length;
        const biasRate = Math.round((biasCount / cls.scores.length) * 100);
        classBiasData.push({ class_name: key, bias_rate: biasRate });
      });

      classBiasData.sort((a, b) => b.bias_rate - a.bias_rate);
      const displayData = classBiasData.slice(0, 12);

      const ctx = classBiasChart.value.getContext('2d');
      classBiasChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: displayData.map(c => c.class_name),
          datasets: [{
            label: '偏科率',
            data: displayData.map(c => c.bias_rate),
            backgroundColor: 'rgba(168, 85, 247, 0.8)',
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

    onMounted(() => {
      updateTime();
      timer = setInterval(updateTime, 1000);
      loadData();
    });

    onUnmounted(() => {
      if (timer) clearInterval(timer);
      if (subjectBiasChartInstance) subjectBiasChartInstance.destroy();
      if (levelChartInstance) levelChartInstance.destroy();
      if (classBiasChartInstance) classBiasChartInstance.destroy();
    });

    return {
      currentTime,
      semesterFilter,
      totalStudents,
      biasedCount,
      biasedRate,
      severeCount,
      biasedStudents,
      totalStudentsChange,
      biasedCountChange,
      biasedRateChange,
      severeCountChange,
      hasData,
      subjectBiasChart,
      levelChart,
      classBiasChart,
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
  margin-bottom: 20px;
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

.stat-card.red {
  border-left-color: #ef4444;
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
}

.stat-label {
  font-size: 14px;
  color: #94a3b8;
}

.stat-desc {
  font-size: 12px;
  color: #64748b;
  margin-top: 4px;
}

.stat-change {
  font-size: 14px;
  font-weight: 600;
  margin-left: 8px;
}

.stat-change.up {
  color: #22c55e;
}

.stat-change.down {
  color: #ef4444;
}

.charts-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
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
  display: flex;
  align-items: center;
  justify-content: center;
}

.empty-chart {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #64748b;
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 12px;
}

.empty-text {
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

.bias-table {
  width: 100%;
  border-collapse: collapse;
  color: white;
}

.bias-table th,
.bias-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.bias-table th {
  background: rgba(255, 255, 255, 0.05);
  font-weight: 600;
  color: #94a3b8;
}

.bias-table tr:hover {
  background: rgba(255, 255, 255, 0.05);
}

.bias-tag {
  display: inline-block;
  padding: 4px 8px;
  background: rgba(239, 68, 68, 0.3);
  color: #ef4444;
  border-radius: 4px;
  font-size: 12px;
  margin-right: 4px;
}

.level-tag {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.level-tag.无 {
  background: rgba(148, 163, 184, 0.3);
  color: #94a3b8;
}

.level-tag.轻度 {
  background: rgba(234, 179, 8, 0.3);
  color: #fbbf24;
}

.level-tag.中度 {
  background: rgba(245, 158, 11, 0.3);
  color: #fb923c;
}

.level-tag.重度 {
  background: rgba(239, 68, 68, 0.3);
  color: #ef4444;
}

.warning-tag {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.warning-tag.正常 {
  background: rgba(34, 197, 94, 0.3);
  color: #22c55e;
}

.warning-tag.注意 {
  background: rgba(234, 179, 8, 0.3);
  color: #fbbf24;
}

.warning-tag.警告 {
  background: rgba(245, 158, 11, 0.3);
  color: #fb923c;
}

.warning-tag.严重 {
  background: rgba(239, 68, 68, 0.3);
  color: #ef4444;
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