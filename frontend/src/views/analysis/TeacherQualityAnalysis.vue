<template>
  <div class="analysis-page">
    <div class="page-header">
      <h1>👨‍🏫 教师教学质量分析</h1>
      <p>分析教师教学效果与质量评估</p>
    </div>

    <div class="analysis-section">
      <div class="section-header">
        <h2>🎓 教师教学质量分析</h2>
        <span class="section-desc">评估教师教学效果</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="gradeFilter" class="filter-select">
            <option value="全部">全部年级</option>
            <option value="高一">高一</option>
            <option value="高二">高二</option>
            <option value="高三">高三</option>
          </select>
          <select v-model="subjectFilter" class="filter-select">
            <option value="">全部科目</option>
            <option v-for="sub in subjects" :key="sub" :value="sub">{{ sub }}</option>
          </select>
          <select v-model="classFilter" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClasses" :key="cls" :value="cls">{{ cls }}</option>
          </select>
        </div>

        <div class="charts-row">
          <div class="chart-card">
            <h3>教师所教科目平均分</h3>
            <div class="chart-wrapper" style="height: 200px;">
              <canvas ref="teacherScoreCanvas"></canvas>
            </div>
          </div>
          <div class="chart-card">
            <h3>优秀率对比</h3>
            <div class="chart-wrapper" style="height: 200px;">
              <canvas ref="teacherRateCanvas"></canvas>
            </div>
          </div>
        </div>

        <table class="analysis-table">
          <thead>
            <tr>
              <th>教师姓名</th>
              <th>工号</th>
              <th>任教科目</th>
              <th>所教班级</th>
              <th>班级平均分</th>
              <th>优秀率</th>
              <th>及格率</th>
              <th>是否班主任</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="teacher in analysisData" :key="teacher.teacher_id">
              <td>{{ teacher.teacher_name }}</td>
              <td>{{ teacher.teacher_id }}</td>
              <td>{{ teacher.subject }}</td>
              <td>{{ teacher.class_name }}</td>
              <td>{{ teacher.avg_score }}</td>
              <td><span :class="['rate-badge', teacher.excellent_rate >= 30 ? 'high' : 'medium']">{{ teacher.excellent_rate }}%</span></td>
              <td><span :class="['rate-badge', teacher.pass_rate >= 90 ? 'high' : 'medium']">{{ teacher.pass_rate }}%</span></td>
              <td><span :class="['role-badge', teacher.is_homeroom ? 'homeroom' : 'normal']">{{ teacher.is_homeroom ? '是' : '否' }}</span></td>
            </tr>
          </tbody>
        </table>

        <div class="pagination-bar">
          <div class="pagination-info">
            共 {{ pagination.total }} 条记录，当前第 {{ pagination.currentPage }}/{{ pagination.totalPages }} 页
          </div>
          <div class="pagination-controls">
            <select v-model="pagination.pageSize" @change="changePageSize(pagination.pageSize)" class="page-size-select">
              <option :value="10">10条/页</option>
              <option :value="20">20条/页</option>
              <option :value="30">30条/页</option>
            </select>
            <button class="pagination-btn" :disabled="pagination.currentPage === 1" @click="changePage(pagination.currentPage - 1)">上一页</button>
            <span class="pagination-numbers">
              <span v-for="page in Math.min(5, pagination.totalPages)" :key="page" :class="['page-number', pagination.currentPage === page ? 'active' : '']" @click="changePage(page)">{{ page }}</span>
              <span v-if="pagination.totalPages > 5">...</span>
            </span>
            <button class="pagination-btn" :disabled="pagination.currentPage === pagination.totalPages" @click="changePage(pagination.currentPage + 1)">下一页</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, watch } from 'vue';
import { Chart, registerables } from 'chart.js';
import axios from 'axios';

Chart.register(...registerables);

export default {
  name: 'TeacherQualityAnalysis',
  setup() {
    const scores = ref([]);
    const teachers = ref([]);
    const teacherRecords = ref([]);
    const analysisData = ref([]);
    
    const gradeFilter = ref('全部');
    const subjectFilter = ref('');
    const classFilter = ref('');
    
    const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];

    const pagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const teacherScoreCanvas = ref(null);
    const teacherRateCanvas = ref(null);
    let scoreChart = null;
    let rateChart = null;

    const classOptions = ref([]);
    const filteredClasses = ref([]);

    const updateFilteredClasses = () => {
      let filtered = classOptions.value;
      if (gradeFilter.value && gradeFilter.value !== '全部') {
        filtered = filtered.filter(cls => cls.startsWith(gradeFilter.value));
      }
      filteredClasses.value = filtered.sort((a, b) => {
        const numA = parseInt(a.match(/\d+/)[0]);
        const numB = parseInt(b.match(/\d+/)[0]);
        return numA - numB;
      });
    };

    const calculateAnalysis = () => {
      // 根据年级筛选数据
      let filteredScores = gradeFilter.value === '全部' 
        ? scores.value 
        : scores.value.filter(s => s.grade === gradeFilter.value);

      const teacherData = [];
      teacherRecords.value.forEach(record => {
        const teacher = teachers.value.find(t => t.teacher_id === record.teacher_id);
        const classScores = filteredScores.filter(s => 
          String(s.class_id).padStart(2, '0') === record.class_name.slice(-2) && 
          s.subject === record.subject &&
          s.grade === record.class_name.slice(0, 2)
        );

        if (classScores.length > 0) {
          const avg_score = Math.round(classScores.reduce((sum, s) => sum + s.score, 0) / classScores.length);
          const excellent_count = classScores.filter(s => s.score >= 85).length;
          const pass_count = classScores.filter(s => s.score >= 60).length;

          teacherData.push({
            teacher_id: record.teacher_id,
            teacher_name: teacher?.name || '未知',
            subject: record.subject,
            class_name: record.class_name,
            avg_score,
            excellent_rate: Math.round((excellent_count / classScores.length) * 100),
            pass_rate: Math.round((pass_count / classScores.length) * 100),
            is_homeroom: record.is_homeroom
          });
        }
      });

      let filtered = teacherData;
      if (subjectFilter.value) {
        filtered = filtered.filter(t => t.subject === subjectFilter.value);
      }
      if (classFilter.value) {
        filtered = filtered.filter(t => t.class_name === classFilter.value);
      }

      pagination.value.total = filtered.length;
      pagination.value.totalPages = Math.ceil(filtered.length / pagination.value.pageSize);
      const start = (pagination.value.currentPage - 1) * pagination.value.pageSize;
      const end = start + pagination.value.pageSize;
      analysisData.value = filtered.slice(start, end);

      setTimeout(() => {
        createTeacherScoreChart(filtered);
        createRateChart(filtered);
      }, 50);
    };

    const createTeacherScoreChart = (teacherData) => {
      if (!teacherScoreCanvas.value) return;
      if (scoreChart) {
        scoreChart.destroy();
        scoreChart = null;
      }

      const displayData = teacherData.slice(0, 8);
      const ctx = teacherScoreCanvas.value.getContext('2d');
      scoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: displayData.map(t => `${t.teacher_name}(${t.subject})`),
          datasets: [{
            label: '班级平均分',
            data: displayData.map(t => t.avg_score),
            backgroundColor: 'rgba(251, 146, 60, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            y: {
              beginAtZero: true,
              max: 100
            }
          },
          plugins: {
            legend: { display: false }
          }
        }
      });
    };

    const createRateChart = (teacherData) => {
      if (!teacherRateCanvas.value) return;
      if (rateChart) {
        rateChart.destroy();
        rateChart = null;
      }

      const displayData = teacherData.slice(0, 6);
      const ctx = teacherRateCanvas.value.getContext('2d');
      rateChart = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: displayData.map(t => t.teacher_name),
          datasets: [{
            label: '优秀率',
            data: displayData.map(t => t.excellent_rate),
            backgroundColor: 'rgba(34, 197, 94, 0.2)',
            borderColor: 'rgba(34, 197, 94, 1)',
            borderWidth: 2
          }, {
            label: '及格率',
            data: displayData.map(t => t.pass_rate),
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
              max: 100,
              beginAtZero: true,
              ticks: { stepSize: 20 }
            }
          }
        }
      });
    };

    const changePage = (page) => {
      if (page >= 1 && page <= pagination.value.totalPages) {
        pagination.value.currentPage = page;
        calculateAnalysis();
      }
    };

    const changePageSize = (size) => {
      pagination.value.pageSize = size;
      pagination.value.currentPage = 1;
      calculateAnalysis();
    };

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
              axios.get('/api/admin/teacher-classes?limit=500')
                .then(response => {
                  if (response.data && response.data.success) {
                    teacherRecords.value = response.data.records;
                  }
                })
                .catch(error => {
                  console.error('加载教师任课数据失败:', error);
                })
                .finally(() => {
                  const classes = [...new Set(teacherRecords.value.map(tr => tr.class_name))].sort();
                  classOptions.value = classes;
                  updateFilteredClasses();
                  calculateAnalysis();
                });
            });
        });
    };

    watch(gradeFilter, () => {
      updateFilteredClasses();
      pagination.value.currentPage = 1;
      calculateAnalysis();
    });

    watch([subjectFilter, classFilter], () => {
      pagination.value.currentPage = 1;
      calculateAnalysis();
    });

    onMounted(() => {
      loadData();
      calculateAnalysis();
    });

    return {
      gradeFilter,
      subjectFilter,
      classFilter,
      subjects,
      analysisData,
      filteredClasses,
      pagination,
      teacherScoreCanvas,
      teacherRateCanvas,
      changePage,
      changePageSize
    };
  }
};
</script>

<style scoped>
.analysis-page {
  padding: 20px;
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  font-weight: 600;
  color: #1e293b;
  margin: 0 0 8px 0;
}

.page-header p {
  font-size: 14px;
  color: #64748b;
  margin: 0;
}

.analysis-section {
  background: white;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  margin-bottom: 24px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  border-bottom: 1px solid #e2e8f0;
}

.section-header h2 {
  font-size: 16px;
  font-weight: 600;
  color: #1e293b;
  margin: 0;
}

.section-desc {
  font-size: 13px;
  color: #64748b;
}

.section-content {
  padding: 16px 20px;
}

.filter-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.filter-select {
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  font-size: 14px;
  background: white;
  min-width: 120px;
}

.charts-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 20px;
}

.chart-card {
  background: #f8fafc;
  padding: 16px;
  border-radius: 8px;
}

.chart-card h3 {
  font-size: 14px;
  font-weight: 600;
  color: #475569;
  margin: 0 0 12px 0;
}

.chart-wrapper {
  width: 100%;
}

.analysis-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.analysis-table th,
.analysis-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.analysis-table th {
  background: #f8fafc;
  font-weight: 600;
  color: #475569;
}

.rate-badge {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.rate-badge.high {
  background: #dcfce7;
  color: #166534;
}

.rate-badge.medium {
  background: #fef3c7;
  color: #b45309;
}

.role-badge {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.role-badge.homeroom {
  background: #dbeafe;
  color: #1d4ed8;
}

.role-badge.normal {
  background: #f3f4f6;
  color: #6b7280;
}

.pagination-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background: #f8fafc;
  border-radius: 0 0 8px 8px;
  margin-top: -1px;
  border-top: 1px solid #e2e8f0;
}

.pagination-info {
  font-size: 13px;
  color: #64748b;
}

.pagination-controls {
  display: flex;
  align-items: center;
  gap: 12px;
}

.page-size-select {
  padding: 6px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  font-size: 13px;
  background: white;
}

.pagination-btn {
  padding: 6px 12px;
  border: 1px solid #e2e8f0;
  background: white;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
}

.pagination-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.pagination-btn:hover:not(:disabled) {
  background: #f1f5f9;
}

.pagination-numbers {
  display: flex;
  gap: 4px;
}

.page-number {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
}

.page-number:hover {
  background: #f1f5f9;
}

.page-number.active {
  background: #3b82f6;
  color: white;
}

@media (max-width: 768px) {
  .charts-row {
    grid-template-columns: 1fr;
  }
}
</style>