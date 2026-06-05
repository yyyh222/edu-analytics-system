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

    <!-- 统计指标卡片 -->
    <div class="stats-cards">
      <div class="stat-card blue">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">{{ overallAvgScore.toFixed(1) }}</div>
          <div class="stat-label">总体平均分</div>
          <div class="stat-desc">所有学生所有科目的平均分</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">👍</div>
        <div class="stat-info">
          <div class="stat-value">{{ excellentRate }}%</div>
          <div class="stat-label">优秀率</div>
          <div class="stat-desc">90分以上的学生占比</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <div class="stat-value">{{ passRate }}%</div>
          <div class="stat-label">及格率</div>
          <div class="stat-desc">60分以上的学生占比</div>
        </div>
      </div>
      <div class="stat-card red">
        <div class="stat-icon">⚠️</div>
        <div class="stat-info">
          <div class="stat-value">{{ failCount }}</div>
          <div class="stat-label">不及格人数</div>
          <div class="stat-desc">60分以下的学生数量</div>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-grid">
      <!-- 左侧柱状图区域 -->
      <div class="left-column">
        <div class="chart-box">
          <div class="chart-header">
            <h3>📊 班级平均分对比柱状图</h3>
            <span class="chart-desc">各班的平均分对比</span>
          </div>
          <div class="chart-body">
            <canvas ref="classAvgBarChart"></canvas>
          </div>
        </div>

        <div class="chart-box">
          <div class="chart-header">
            <h3>📈 各科目平均分雷达图</h3>
            <span class="chart-desc">各科目平均水平展示</span>
          </div>
          <div class="chart-body">
            <canvas ref="subjectRadarChart"></canvas>
          </div>
        </div>
      </div>

      <!-- 右侧图表区域 -->
      <div class="right-column">
        <div class="chart-box">
          <div class="chart-header">
            <h3>📉 学生个人成绩趋势曲线图</h3>
            <span class="chart-desc">单个学生从高一到高三的成绩变化</span>
          </div>
          <div class="chart-body">
            <canvas ref="studentTrendChart"></canvas>
          </div>
        </div>

        <div class="chart-box">
          <div class="chart-header">
            <h3>📊 成绩分布直方图</h3>
            <span class="chart-desc">学生成绩分布统计</span>
          </div>
          <div class="chart-body">
            <canvas ref="scoreHistogramChart"></canvas>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, onUnmounted } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents } from '../data/mockData';

Chart.register(...registerables);

export default {
  name: 'AdminBigScreen',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const currentTime = ref('');
    const classAvgBarChart = ref(null);
    const subjectRadarChart = ref(null);
    const studentTrendChart = ref(null);
    const scoreHistogramChart = ref(null);

    const overallAvgScore = computed(() => {
      if (scores.value.length === 0) return 0;
      const validScores = scores.value.filter(s => s.full_score > 0);
      if (validScores.length === 0) return 0;
      return validScores.reduce((sum, s) => sum + (s.score / s.full_score) * 100, 0) / validScores.length;
    });

    const excellentRate = computed(() => {
      if (scores.value.length === 0) return 0;
      const excellent = scores.value.filter(s => {
        const percent = (s.score / s.full_score) * 100;
        return percent >= 90;
      }).length;
      return ((excellent / scores.value.length) * 100).toFixed(1);
    });

    const passRate = computed(() => {
      if (scores.value.length === 0) return 0;
      const passed = scores.value.filter(s => {
        const percent = (s.score / s.full_score) * 100;
        return percent >= 60;
      }).length;
      return ((passed / scores.value.length) * 100).toFixed(1);
    });

    const failCount = computed(() => {
      return scores.value.filter(s => {
        const percent = (s.score / s.full_score) * 100;
        return percent < 60;
      }).length;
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

    const calculateClassAverages = () => {
      const classMap = {};
      scores.value.forEach(s => {
        const className = s.class;
        if (!classMap[className]) {
          classMap[className] = { total: 0, count: 0 };
        }
        classMap[className].total += (s.score / s.full_score) * 100;
        classMap[className].count++;
      });
      const labels = Object.keys(classMap).sort();
      const values = labels.map(name => (classMap[name].total / classMap[name].count).toFixed(1));
      return { labels, values };
    };

    const calculateSubjectAverages = () => {
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const subjectMap = {};
      subjects.forEach(s => subjectMap[s] = { total: 0, count: 0 });
      
      scores.value.forEach(s => {
        if (subjectMap[s.subject]) {
          subjectMap[s.subject].total += (s.score / s.full_score) * 100;
          subjectMap[s.subject].count++;
        }
      });
      
      return subjects.map(s => {
        const data = subjectMap[s];
        return data.count > 0 ? (data.total / data.count).toFixed(1) : 0;
      });
    };

    const calculateStudentTrend = () => {
      const studentScores = {};
      scores.value.forEach(s => {
        const key = `${s.student_id}_${s.semester}`;
        if (!studentScores[key]) {
          studentScores[key] = { total: 0, count: 0, semester: s.semester };
        }
        studentScores[key].total += (s.score / s.full_score) * 100;
        studentScores[key].count++;
      });

      const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const avgScores = semesters.map(sem => {
        const key = `${students.value[0]?.student_id || '0001'}_${sem}`;
        const data = studentScores[key];
        return data ? (data.total / data.count).toFixed(1) : 0;
      });

      return { semesters, avgScores };
    };

    const calculateScoreDistribution = () => {
      const ranges = ['0-59', '60-69', '70-79', '80-89', '90-100'];
      const distribution = [0, 0, 0, 0, 0];
      
      scores.value.forEach(s => {
        const percent = (s.score / s.full_score) * 100;
        if (percent < 60) distribution[0]++;
        else if (percent < 70) distribution[1]++;
        else if (percent < 80) distribution[2]++;
        else if (percent < 90) distribution[3]++;
        else distribution[4]++;
      });

      return { ranges, distribution };
    };

    const createClassAvgBarChart = () => {
      const ctx = classAvgBarChart.value.getContext('2d');
      const classAvgs = calculateClassAverages();

      classAvgBarChart.value = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: classAvgs.labels.slice(0, 8),
          datasets: [{
            label: '平均分',
            data: classAvgs.values.slice(0, 8),
            backgroundColor: classAvgs.values.slice(0, 8).map(v => {
              const val = parseFloat(v);
              return val >= 80 ? 'rgba(72, 187, 120, 0.8)' :
                     val >= 60 ? 'rgba(245, 192, 58, 0.8)' :
                     'rgba(245, 108, 108, 0.8)';
            }),
            borderColor: classAvgs.values.slice(0, 8).map(v => {
              const val = parseFloat(v);
              return val >= 80 ? 'rgba(72, 187, 120, 1)' :
                     val >= 60 ? 'rgba(245, 192, 58, 1)' :
                     'rgba(245, 108, 108, 1)';
            }),
            borderWidth: 2,
            borderRadius: 6,
            barThickness: 40
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: function(context) {
                  return `平均分: ${context.parsed.y}分`;
                }
              }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' },
              ticks: { font: { size: 12 } }
            },
            x: {
              grid: { display: false },
              ticks: { font: { size: 11 }, rotation: 45 }
            }
          }
        }
      });
    };

    const createSubjectRadarChart = () => {
      const ctx = subjectRadarChart.value.getContext('2d');
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const avgScores = calculateSubjectAverages();

      subjectRadarChart.value = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: subjects,
          datasets: [{
            label: '平均分',
            data: avgScores,
            backgroundColor: 'rgba(64, 158, 255, 0.2)',
            borderColor: 'rgba(64, 158, 255, 1)',
            borderWidth: 2,
            pointBackgroundColor: 'rgba(64, 158, 255, 1)',
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
            pointRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: function(context) {
                  return `${context.label}: ${context.parsed.r}分`;
                }
              }
            }
          },
          scales: {
            r: {
              beginAtZero: true,
              max: 100,
              ticks: { 
                stepSize: 20,
                font: { size: 10 }
              },
              pointLabels: {
                font: { size: 11 }
              },
              grid: { color: 'rgba(0,0,0,0.1)' },
              angleLines: { color: 'rgba(0,0,0,0.1)' }
            }
          }
        }
      });
    };

    const createStudentTrendChart = () => {
      const ctx = studentTrendChart.value.getContext('2d');
      const trendData = calculateStudentTrend();

      studentTrendChart.value = new Chart(ctx, {
        type: 'line',
        data: {
          labels: trendData.semesters,
          datasets: [{
            label: '平均分',
            data: trendData.avgScores,
            borderColor: 'rgba(156, 136, 255, 1)',
            backgroundColor: 'rgba(156, 136, 255, 0.1)',
            fill: true,
            tension: 0.4,
            pointBackgroundColor: 'rgba(156, 136, 255, 1)',
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
            pointRadius: 6,
            pointHoverRadius: 8
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: {
            intersect: false,
            mode: 'index'
          },
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: function(context) {
                  return `${context.parsed.y}分`;
                }
              }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { color: 'rgba(0,0,0,0.1)' },
              ticks: { font: { size: 12 } }
            },
            x: {
              grid: { display: false },
              ticks: { font: { size: 11 } }
            }
          }
        }
      });
    };

    const createScoreHistogramChart = () => {
      const ctx = scoreHistogramChart.value.getContext('2d');
      const distData = calculateScoreDistribution();

      scoreHistogramChart.value = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: distData.ranges,
          datasets: [{
            label: '人数',
            data: distData.distribution,
            backgroundColor: [
              'rgba(245, 108, 108, 0.8)',
              'rgba(245, 192, 58, 0.8)',
              'rgba(147, 197, 253, 0.8)',
              'rgba(72, 187, 120, 0.8)',
              'rgba(156, 136, 255, 0.8)'
            ],
            borderColor: [
              'rgba(245, 108, 108, 1)',
              'rgba(245, 192, 58, 1)',
              'rgba(147, 197, 253, 1)',
              'rgba(72, 187, 120, 1)',
              'rgba(156, 136, 255, 1)'
            ],
            borderWidth: 2,
            borderRadius: 6,
            barThickness: 50
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: function(context) {
                  return `人数: ${context.parsed.y}人`;
                }
              }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              grid: { color: 'rgba(0,0,0,0.1)' },
              ticks: { font: { size: 12 } }
            },
            x: {
              grid: { display: false },
              ticks: { font: { size: 12 } }
            }
          }
        }
      });
    };

    const loadData = () => {
      scores.value = generateScores();
      students.value = generateStudents();
    };

    const createCharts = () => {
      createClassAvgBarChart();
      createSubjectRadarChart();
      createStudentTrendChart();
      createScoreHistogramChart();
    };

    const destroyCharts = () => {
      if (classAvgBarChart.value) classAvgBarChart.value.destroy();
      if (subjectRadarChart.value) subjectRadarChart.value.destroy();
      if (studentTrendChart.value) studentTrendChart.value.destroy();
      if (scoreHistogramChart.value) scoreHistogramChart.value.destroy();
    };

    onMounted(() => {
      loadData();
      updateTime();
      const timer = setInterval(updateTime, 1000);
      
      setTimeout(() => {
        createCharts();
      }, 100);

      onUnmounted(() => {
        clearInterval(timer);
        destroyCharts();
      });
    });

    return {
      scores,
      students,
      currentTime,
      classAvgBarChart,
      subjectRadarChart,
      studentTrendChart,
      scoreHistogramChart,
      overallAvgScore,
      excellentRate,
      passRate,
      failCount
    };
  }
};
</script>

<style scoped>
.big-screen {
  min-height: 100vh;
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  padding: 24px;
  color: #fff;
}

.screen-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.header-left h1 {
  font-size: 28px;
  margin: 0 0 8px 0;
  background: linear-gradient(90deg, #60a5fa, #a78bfa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header-left p {
  color: #94a3b8;
  margin: 0;
  font-size: 14px;
}

.current-time {
  font-size: 18px;
  font-weight: 600;
  color: #fbbf24;
  font-family: 'Courier New', monospace;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 16px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: transform 0.3s, box-shadow 0.3s;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.stat-card.blue {
  border-left: 4px solid #3b82f6;
}

.stat-card.green {
  border-left: 4px solid #22c55e;
}

.stat-card.orange {
  border-left: 4px solid #f97316;
}

.stat-card.red {
  border-left: 4px solid #ef4444;
}

.stat-icon {
  font-size: 32px;
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  margin: 0 0 4px 0;
}

.stat-label {
  font-size: 14px;
  color: #94a3b8;
  margin: 0 0 4px 0;
}

.stat-desc {
  font-size: 12px;
  color: #64748b;
  margin: 0;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.left-column,
.right-column {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.chart-box {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 16px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.chart-header h3 {
  font-size: 16px;
  margin: 0;
}

.chart-desc {
  font-size: 12px;
  color: #64748b;
}

.chart-body {
  height: 300px;
}

@media (max-width: 1200px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .charts-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  
  .screen-header {
    flex-direction: column;
    gap: 12px;
  }
}
</style>