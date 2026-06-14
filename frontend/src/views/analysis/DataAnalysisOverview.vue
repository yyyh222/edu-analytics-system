<template>
  <div class="overview-page">
    <div class="page-header">
      <h1>📊 数据分析中心</h1>
      <p>全面分析学生成绩、班级学情、教师质量与学生偏科情况</p>
    </div>

    <div class="stats-cards">
      <div class="stat-card" @click="$router.push('/admin/users/students')">
        <div class="stat-icon student">📝</div>
        <div class="stat-info">
          <div class="stat-value">{{ studentStats.total }}</div>
          <div class="stat-label">学生总数</div>
        </div>
        <div class="stat-arrow">→</div>
      </div>
      <div class="stat-card" @click="$router.push('/admin/data-analysis/class')">
        <div class="stat-icon class">🏫</div>
        <div class="stat-info">
          <div class="stat-value">{{ classStats.total }}</div>
          <div class="stat-label">班级总数</div>
        </div>
        <div class="stat-arrow">→</div>
      </div>
      <div class="stat-card" @click="$router.push('/admin/data-analysis/teacher-quality')">
        <div class="stat-icon teacher">👨‍🏫</div>
        <div class="stat-info">
          <div class="stat-value">{{ teacherStats.total }}</div>
          <div class="stat-label">教师总数</div>
        </div>
        <div class="stat-arrow">→</div>
      </div>
      <div class="stat-card" @click="$router.push('/admin/data-analysis/bias')">
        <div class="stat-icon bias">🎯</div>
        <div class="stat-info">
          <div class="stat-value">{{ biasStats.biasedCount }}</div>
          <div class="stat-label">偏科学生数</div>
        </div>
        <div class="stat-arrow">→</div>
      </div>
    </div>

    <div class="charts-section">
      <div class="chart-card">
        <div class="chart-header">
          <h3>📈 年级平均分 TOP3</h3>
        </div>
        <div class="chart-wrapper" style="height: 200px;">
          <canvas ref="gradeChart"></canvas>
        </div>
      </div>
      <div class="chart-card">
        <div class="chart-header">
          <h3>🎯 偏科科目分布</h3>
        </div>
        <div class="chart-wrapper" style="height: 200px;">
          <canvas ref="biasChart"></canvas>
        </div>
      </div>
    </div>

    <div class="quick-links">
      <h3>快捷导航</h3>
      <div class="link-grid">
        <div class="link-card" @click="$router.push('/admin/data-analysis/student-score')">
          <div class="link-icon">📝</div>
          <div class="link-content">
            <h4>学生成绩分析</h4>
            <p>查看学生排名、进步与退步情况</p>
          </div>
        </div>
        <div class="link-card" @click="$router.push('/admin/data-analysis/class')">
          <div class="link-icon">📚</div>
          <div class="link-content">
            <h4>班级学情分析</h4>
            <p>对比不同班级的学习情况</p>
          </div>
        </div>
        <div class="link-card" @click="$router.push('/admin/data-analysis/teacher-quality')">
          <div class="link-icon">👨‍🏫</div>
          <div class="link-content">
            <h4>教师教学质量分析</h4>
            <p>评估教师教学效果</p>
          </div>
        </div>
        <div class="link-card" @click="$router.push('/admin/data-analysis/bias')">
          <div class="link-icon">🎯</div>
          <div class="link-content">
            <h4>学生偏科诊断</h4>
            <p>自动识别学生偏科情况</p>
          </div>
        </div>
      </div>
    </div>

    <div class="summary-section">
      <h3>📊 数据分析概览</h3>
      <div class="summary-grid">
        <div class="summary-item">
          <span class="summary-label">年级平均分</span>
          <span class="summary-value">{{ classStats.avgScore }}分</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">优秀率</span>
          <span class="summary-value">{{ classStats.excellentRate }}%</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">及格率</span>
          <span class="summary-value">{{ classStats.passRate }}%</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">偏科率</span>
          <span class="summary-value">{{ biasStats.rate }}%</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { Chart, registerables } from 'chart.js';
import axios from 'axios';

Chart.register(...registerables);

export default {
  name: 'DataAnalysisOverview',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const teachers = ref([]);
    const teacherRecords = ref([]);

    const studentStats = ref({ total: 0 });
    const classStats = ref({ total: 0, avgScore: 0, excellentRate: 0, passRate: 0 });
    const teacherStats = ref({ total: 0 });
    const biasStats = ref({ biasedCount: 0, rate: 0 });

    const gradeChart = ref(null);
    const biasChart = ref(null);
    let gradeChartInstance = null;
    let biasChartInstance = null;

    const loadData = () => {
      axios.get('/api/admin/scores?limit=20000')
        .then(response => {
          if (response.data && response.data.success) {
            scores.value = response.data.scores;
          }
        })
        .catch(error => {
          console.error('加载成绩数据失败:', error);
        })
        .finally(() => {
          axios.get('/api/admin/students?limit=2000')
            .then(response => {
              if (response.data && response.data.success) {
                students.value = response.data.students;
              }
            })
            .catch(error => {
              console.error('加载学生数据失败:', error);
            })
            .finally(() => {
              axios.get('/api/admin/teachers?limit=200')
                .then(response => {
                  if (response.data && response.data.success) {
                    teachers.value = response.data.teachers;
                  }
                })
                .catch(error => {
                  console.error('加载教师数据失败:', error);
                })
                .finally(() => {
                  studentStats.value.total = students.value.length;
                  teacherStats.value.total = teachers.value.length;
                  
                  const classes = [...new Set(scores.value.map(s => `${s.grade}${String(s.class_id).padStart(2, '0')}`))];
                  classStats.value.total = classes.length;
                  
                  if (scores.value.length > 0) {
                    const avgScore = Math.round(scores.value.reduce((sum, s) => sum + s.score, 0) / scores.value.length);
                    classStats.value.avgScore = avgScore;
                    classStats.value.excellentRate = Math.round((scores.value.filter(s => s.score >= 85).length / scores.value.length) * 100);
                    classStats.value.passRate = Math.round((scores.value.filter(s => s.score >= 60).length / scores.value.length) * 100);
                  }
                  
                  calculateBiasStats(scores.value);
                  
                  setTimeout(() => {
                    createGradeChart(scores.value);
                    createBiasChart(scores.value);
                  }, 50);
                });
              });
        });
    };

    const calculateBiasStats = (semesterScores) => {
      const studentMap = {};
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          studentMap[key] = { scores: [], total: 0 };
        }
        studentMap[key].scores.push(s.score);
        studentMap[key].total += s.score;
      });

      let biasedCount = 0;
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      
      Object.values(studentMap).forEach(student => {
        const avg = student.total / subjects.length;
        const biasSubjects = student.scores.filter(score => score < avg - 15);
        if (biasSubjects.length > 0) {
          biasedCount++;
        }
      });
      
      biasStats.value.biasedCount = biasedCount;
      biasStats.value.rate = Math.round((biasedCount / Object.keys(studentMap).length) * 100);
    };

    const createGradeChart = (semesterScores) => {
      if (!gradeChart.value) return;
      if (gradeChartInstance) {
        gradeChartInstance.destroy();
        gradeChartInstance = null;
      }

      const gradeMap = {};
      semesterScores.forEach(s => {
        if (!gradeMap[s.grade]) {
          gradeMap[s.grade] = [];
        }
        gradeMap[s.grade].push(s.score);
      });

      const grades = Object.keys(gradeMap);
      const avgScores = grades.map(g => Math.round(gradeMap[g].reduce((sum, s) => sum + s, 0) / gradeMap[g].length));

      const ctx = gradeChart.value.getContext('2d');
      gradeChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: grades,
          datasets: [{
            label: '年级平均分',
            data: avgScores,
            backgroundColor: [
              'rgba(64, 158, 255, 0.8)',
              'rgba(34, 197, 94, 0.8)',
              'rgba(251, 146, 60, 0.8)'
            ],
            borderRadius: 8,
            barThickness: 40
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              grid: { display: false }
            },
            x: {
              grid: { display: false }
            }
          },
          plugins: {
            legend: { display: false }
          }
        }
      });
    };

    const createBiasChart = (semesterScores) => {
      if (!biasChart.value) return;
      if (biasChartInstance) {
        biasChartInstance.destroy();
        biasChartInstance = null;
      }

      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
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

      const biasCount = {};
      subjects.forEach(sub => biasCount[sub] = 0);

      Object.values(studentMap).forEach(student => {
        const avg = student.total / student.count;
        subjects.forEach(sub => {
          const score = student.scores[sub] || 0;
          if (score < avg - 15) {
            biasCount[sub]++;
          }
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
            ],
            borderWidth: 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              position: 'right',
              labels: {
                padding: 12,
                usePointStyle: true
              }
            }
          }
        }
      });
    };

    onMounted(() => {
      loadData();
    });

    return {
      studentStats,
      classStats,
      teacherStats,
      biasStats,
      gradeChart,
      biasChart
    };
  }
};
</script>

<style scoped>
.overview-page {
  padding: 20px;
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 28px;
  font-weight: 600;
  color: #1e293b;
  margin: 0 0 8px 0;
}

.page-header p {
  font-size: 14px;
  color: #64748b;
  margin: 0;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.stat-icon.student {
  background: #dbeafe;
}

.stat-icon.class {
  background: #dcfce7;
}

.stat-icon.teacher {
  background: #fef3c7;
}

.stat-icon.bias {
  background: #fce7f3;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #1e293b;
}

.stat-label {
  font-size: 14px;
  color: #64748b;
}

.stat-arrow {
  font-size: 20px;
  color: #94a3b8;
}

.charts-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 24px;
}

.chart-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.chart-header {
  margin-bottom: 12px;
}

.chart-header h3 {
  font-size: 16px;
  font-weight: 600;
  color: #334155;
  margin: 0;
}

.chart-wrapper {
  width: 100%;
}

.quick-links {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  margin-bottom: 24px;
}

.quick-links h3 {
  font-size: 18px;
  font-weight: 600;
  color: #1e293b;
  margin: 0 0 20px 0;
}

.link-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.link-card {
  display: flex;
  gap: 16px;
  padding: 20px;
  background: #f8fafc;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.link-card:hover {
  background: #f1f5f9;
  transform: translateX(4px);
}

.link-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: #3b82f6;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
}

.link-content h4 {
  font-size: 16px;
  font-weight: 600;
  color: #1e293b;
  margin: 0 0 4px 0;
}

.link-content p {
  font-size: 13px;
  color: #64748b;
  margin: 0;
}

.summary-section {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.summary-section h3 {
  font-size: 18px;
  font-weight: 600;
  color: #1e293b;
  margin: 0 0 20px 0;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.summary-item {
  text-align: center;
  padding: 16px;
  background: #f8fafc;
  border-radius: 8px;
}

.summary-label {
  display: block;
  font-size: 13px;
  color: #64748b;
  margin-bottom: 8px;
}

.summary-value {
  display: block;
  font-size: 24px;
  font-weight: 700;
  color: #3b82f6;
}

@media (max-width: 1024px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  .charts-section {
    grid-template-columns: 1fr;
  }
  .link-grid {
    grid-template-columns: 1fr;
  }
  .summary-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  .summary-grid {
    grid-template-columns: 1fr;
  }
}
</style>