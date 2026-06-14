<template>
  <div class="score-dashboard">
    <div class="dashboard-header">
      <h1>📊 数据可视化大屏</h1>
      <p>实时展示成绩数据分析与可视化</p>
    </div>

    <div class="stats-overview">
      <div class="stat-card main">
        <div class="stat-icon">📈</div>
        <div class="stat-content">
          <div class="stat-value">{{ overallAvgScore.toFixed(1) }}</div>
          <div class="stat-label">总体平均分</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">🏆</div>
        <div class="stat-content">
          <div class="stat-value">{{ excellentRate }}%</div>
          <div class="stat-label">优秀率</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">⚠️</div>
        <div class="stat-content">
          <div class="stat-value">{{ failRate }}%</div>
          <div class="stat-label">不及格率</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">📝</div>
        <div class="stat-content">
          <div class="stat-value">{{ totalRecords }}</div>
          <div class="stat-label">成绩记录数</div>
        </div>
      </div>
    </div>

    <div class="chart-row">
      <div class="chart-container">
        <h3>📊 班级平均分对比</h3>
        <div class="chart-wrapper">
          <canvas ref="classAvgChart"></canvas>
        </div>
      </div>

      <div class="chart-container">
        <h3>📈 学生成绩趋势</h3>
        <div class="chart-wrapper">
          <canvas ref="scoreTrendChart"></canvas>
        </div>
      </div>
    </div>

    <div class="chart-row">
      <div class="chart-container">
        <h3>🍕 选科组合占比</h3>
        <div class="chart-wrapper">
          <canvas ref="subjectPieChart"></canvas>
        </div>
      </div>

      <div class="chart-container">
        <h3>📊 各科优秀率统计</h3>
        <div class="chart-wrapper">
          <canvas ref="subjectRateChart"></canvas>
        </div>
      </div>

      <div class="chart-container">
        <h3>📉 成绩分布直方图</h3>
        <div class="chart-wrapper">
          <canvas ref="scoreDistChart"></canvas>
        </div>
      </div>
    </div>

    <div class="bottom-row">
      <div class="chart-container full-width">
        <h3>📋 各班级各科成绩对比</h3>
        <div class="chart-wrapper">
          <canvas ref="classSubjectChart"></canvas>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

export default {
  name: 'AdminScoreDashboard',
  data() {
    return {
      scores: [],
      classAvgChart: null,
      scoreTrendChart: null,
      subjectPieChart: null,
      subjectRateChart: null,
      scoreDistChart: null,
      classSubjectChart: null
    };
  },
  computed: {
    totalRecords() {
      return this.scores.length;
    },
    overallAvgScore() {
      if (this.scores.length === 0) return 0;
      const validScores = this.scores.filter(s => s.full_score > 0);
      if (validScores.length === 0) return 0;
      return validScores.reduce((sum, s) => sum + (s.score / s.full_score) * 100, 0) / validScores.length;
    },
    excellentRate() {
      if (this.scores.length === 0) return 0;
      const excellent = this.scores.filter(s => {
        const percent = (s.score / s.full_score) * 100;
        return percent >= 90;
      }).length;
      return ((excellent / this.scores.length) * 100).toFixed(1);
    },
    failRate() {
      if (this.scores.length === 0) return 0;
      const failed = this.scores.filter(s => {
        const percent = (s.score / s.full_score) * 100;
        return percent < 60;
      }).length;
      return ((failed / this.scores.length) * 100).toFixed(1);
    }
  },
  mounted() {
    this.loadData();
  },
  beforeUnmount() {
    this.destroyCharts();
  },
  methods: {
    loadData() {
      axios.get('/api/admin/scores?limit=20000')
        .then(response => {
          if (response.data && response.data.success) {
            this.scores = response.data.scores;
            console.log('成绩数据加载成功，共', this.scores.length, '条');
            this.$nextTick(() => {
              this.createCharts();
            });
          }
        })
        .catch(error => {
          console.error('加载成绩数据失败:', error);
        });
    },
    destroyCharts() {
      if (this.classAvgChart) this.classAvgChart.destroy();
      if (this.scoreTrendChart) this.scoreTrendChart.destroy();
      if (this.subjectPieChart) this.subjectPieChart.destroy();
      if (this.subjectRateChart) this.subjectRateChart.destroy();
      if (this.scoreDistChart) this.scoreDistChart.destroy();
      if (this.classSubjectChart) this.classSubjectChart.destroy();
    },
    createCharts() {
      this.createClassAvgChart();
      this.createScoreTrendChart();
      this.createSubjectPieChart();
      this.createSubjectRateChart();
      this.createScoreDistChart();
      this.createClassSubjectChart();
    },
    createClassAvgChart() {
      const ctx = this.$refs.classAvgChart.getContext('2d');
      const classAvgs = this.calculateClassAverages();
      
      this.classAvgChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: classAvgs.labels,
          datasets: [{
            label: '平均分',
            data: classAvgs.values,
            backgroundColor: classAvgs.values.map(v => 
              v >= 80 ? 'rgba(72, 187, 120, 0.8)' :
              v >= 60 ? 'rgba(245, 192, 58, 0.8)' :
              'rgba(245, 108, 108, 0.8)'
            ),
            borderRadius: 4,
            barThickness: 30
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' }
            },
            x: {
              grid: { display: false }
            }
          }
        }
      });
    },
    createScoreTrendChart() {
      const ctx = this.$refs.scoreTrendChart.getContext('2d');
      const trendData = this.calculateSemesterTrend();
      
      this.scoreTrendChart = new Chart(ctx, {
        type: 'line',
        data: {
          labels: trendData.semesters,
          datasets: [{
            label: '平均分',
            data: trendData.avgScores,
            borderColor: 'rgb(64, 158, 255)',
            backgroundColor: 'rgba(64, 158, 255, 0.1)',
            fill: true,
            tension: 0.4,
            pointBackgroundColor: 'rgb(64, 158, 255)',
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
            pointRadius: 6
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' }
            },
            x: {
              grid: { display: false }
            }
          }
        }
      });
    },
    createSubjectPieChart() {
      const ctx = this.$refs.subjectPieChart.getContext('2d');
      const subjectData = this.calculateSubjectDistribution();
      
      this.subjectPieChart = new Chart(ctx, {
        type: 'pie',
        data: {
          labels: subjectData.labels,
          datasets: [{
            data: subjectData.values,
            backgroundColor: [
              'rgba(64, 158, 255, 0.8)',
              'rgba(72, 187, 120, 0.8)',
              'rgba(245, 192, 58, 0.8)',
              'rgba(245, 108, 108, 0.8)',
              'rgba(155, 89, 182, 0.8)',
              'rgba(0, 188, 212, 0.8)',
              'rgba(255, 152, 0, 0.8)',
              'rgba(121, 85, 72, 0.8)',
              'rgba(103, 58, 183, 0.8)'
            ],
            borderWidth: 2,
            borderColor: '#fff'
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              position: 'right',
              labels: { padding: 15 }
            }
          }
        }
      });
    },
    createSubjectRateChart() {
      const ctx = this.$refs.subjectRateChart.getContext('2d');
      const rateData = this.calculateSubjectRates();
      
      this.subjectRateChart = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: rateData.subjects,
          datasets: [{
            label: '优秀率',
            data: rateData.excellentRates,
            backgroundColor: 'rgba(72, 187, 120, 0.2)',
            borderColor: 'rgba(72, 187, 120, 1)',
            borderWidth: 2
          }, {
            label: '及格率',
            data: rateData.passRates,
            backgroundColor: 'rgba(64, 158, 255, 0.2)',
            borderColor: 'rgba(64, 158, 255, 1)',
            borderWidth: 2
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            r: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' },
              pointLabels: { font: { size: 10 } }
            }
          }
        }
      });
    },
    createScoreDistChart() {
      const ctx = this.$refs.scoreDistChart.getContext('2d');
      const distData = this.calculateScoreDistribution();
      
      this.scoreDistChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: distData.bins,
          datasets: [{
            label: '人数',
            data: distData.counts,
            backgroundColor: distData.bins.map((bin, i) => 
              i < 2 ? 'rgba(245, 108, 108, 0.8)' :
              i < 4 ? 'rgba(245, 192, 58, 0.8)' :
              i < 6 ? 'rgba(72, 187, 120, 0.8)' :
              'rgba(64, 158, 255, 0.8)'
            ),
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          },
          scales: {
            y: {
              beginAtZero: true,
              grid: { color: 'rgba(0,0,0,0.1)' }
            },
            x: {
              grid: { display: false }
            }
          }
        }
      });
    },
    createClassSubjectChart() {
      const ctx = this.$refs.classSubjectChart.getContext('2d');
      const classSubjectData = this.calculateClassSubjectData();
      
      this.classSubjectChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: classSubjectData.classes,
          datasets: classSubjectData.datasets
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              position: 'top',
              labels: { padding: 15 }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' }
            },
            x: {
              stacked: true,
              grid: { display: false }
            }
          }
        }
      });
    },
    calculateClassAverages() {
      const classMap = {};
      this.scores.forEach(score => {
        const className = score.grade + score.class;
        if (!classMap[className]) {
          classMap[className] = { total: 0, count: 0 };
        }
        classMap[className].total += (score.score / score.full_score) * 100;
        classMap[className].count++;
      });
      
      const sortedClasses = Object.entries(classMap)
        .sort((a, b) => a[0].localeCompare(b[0]))
        .slice(0, 10);
      
      return {
        labels: sortedClasses.map(([name]) => name),
        values: sortedClasses.map(([, data]) => (data.total / data.count))
      };
    },
    calculateSemesterTrend() {
      const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const semesterMap = {};
      
      semesters.forEach(s => semesterMap[s] = { total: 0, count: 0 });
      
      this.scores.forEach(score => {
        if (semesterMap[score.semester]) {
          semesterMap[score.semester].total += (score.score / score.full_score) * 100;
          semesterMap[score.semester].count++;
        }
      });
      
      return {
        semesters: semesters,
        avgScores: semesters.map(s => semesterMap[s].count > 0 ? 
          semesterMap[s].total / semesterMap[s].count : 0)
      };
    },
    calculateSubjectDistribution() {
      const subjectMap = { '物理类': 0, '历史类': 0 };
      const physicsSubjects = ['物理', '化学', '生物'];
      const historySubjects = ['历史', '地理', '政治'];
      
      this.scores.forEach(score => {
        if (physicsSubjects.includes(score.subject)) {
          subjectMap['物理类']++;
        } else if (historySubjects.includes(score.subject)) {
          subjectMap['历史类']++;
        }
      });
      
      return {
        labels: Object.keys(subjectMap),
        values: Object.values(subjectMap)
      };
    },
    calculateSubjectRates() {
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const excellentRates = [];
      const passRates = [];
      
      subjects.forEach(subject => {
        const subjectScores = this.scores.filter(s => s.subject === subject);
        if (subjectScores.length === 0) {
          excellentRates.push(0);
          passRates.push(0);
          return;
        }
        
        const excellent = subjectScores.filter(s => (s.score / s.full_score) * 100 >= 90).length;
        const pass = subjectScores.filter(s => (s.score / s.full_score) * 100 >= 60).length;
        
        excellentRates.push((excellent / subjectScores.length) * 100);
        passRates.push((pass / subjectScores.length) * 100);
      });
      
      return { subjects, excellentRates, passRates };
    },
    calculateScoreDistribution() {
      const bins = ['0-19', '20-39', '40-59', '60-79', '80-89', '90-100'];
      const counts = [0, 0, 0, 0, 0, 0];
      
      this.scores.forEach(score => {
        const percent = Math.round((score.score / score.full_score) * 100);
        if (percent < 20) counts[0]++;
        else if (percent < 40) counts[1]++;
        else if (percent < 60) counts[2]++;
        else if (percent < 80) counts[3]++;
        else if (percent < 90) counts[4]++;
        else counts[5]++;
      });
      
      return { bins, counts };
    },
    calculateClassSubjectData() {
      const subjects = ['语文', '数学', '英语', '物理', '化学'];
      const classes = ['高一1班', '高一2班', '高一3班', '高一4班', '高一5班'];
      const colors = [
        'rgba(64, 158, 255, 0.7)',
        'rgba(72, 187, 120, 0.7)',
        'rgba(245, 192, 58, 0.7)',
        'rgba(245, 108, 108, 0.7)',
        'rgba(155, 89, 182, 0.7)'
      ];
      
      const datasets = subjects.map((subject, idx) => {
        const data = classes.map(cls => {
          const clsScores = this.scores.filter(s => 
            s.grade === '高一' && s.class === cls.replace('高一', '') && s.subject === subject
          );
          if (clsScores.length === 0) return 0;
          return clsScores.reduce((sum, s) => sum + (s.score / s.full_score) * 100, 0) / clsScores.length;
        });
        
        return {
          label: subject,
          data: data,
          backgroundColor: colors[idx],
          borderColor: colors[idx].replace('0.7', '1'),
          borderWidth: 1
        };
      });
      
      return { classes, datasets };
    }
  }
};
</script>

<style scoped>
.score-dashboard {
  padding: 20px;
  background: #f5f7fa;
  min-height: 100vh;
}

.dashboard-header {
  margin-bottom: 20px;
}

.dashboard-header h1 {
  font-size: 28px;
  margin: 0 0 5px 0;
}

.dashboard-header p {
  color: #666;
  margin: 0;
}

.stats-overview {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 15px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  min-width: 180px;
}

.stat-card.main {
  flex: 1;
  min-width: 250px;
}

.stat-icon {
  font-size: 36px;
}

.stat-content {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 13px;
  color: #666;
}

.chart-row {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.chart-container {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  flex: 1;
  min-width: 300px;
}

.chart-container.full-width {
  width: 100%;
}

.chart-container h3 {
  margin: 0 0 15px 0;
  font-size: 16px;
  color: #333;
}

.chart-wrapper {
  height: 250px;
}

.bottom-row {
  display: flex;
  gap: 20px;
}

.bottom-row .chart-wrapper {
  height: 300px;
}
</style>
