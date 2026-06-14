<template>
  <div class="analysis-page">
    <div class="page-header">
      <h1>📈 班级学情分析</h1>
      <p>分析班级整体成绩情况与各科表现</p>
    </div>

    <div class="analysis-section">
      <div class="section-header">
        <h2>📚 班级学情分析</h2>
        <span class="section-desc">对比不同班级的学习情况</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="gradeFilter" class="filter-select">
            <option value="全部">全部年级</option>
            <option value="高一">高一</option>
            <option value="高二">高二</option>
            <option value="高三">高三</option>
          </select>
          <select v-model="classFilter" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClasses" :key="cls" :value="cls">{{ cls }}</option>
          </select>
        </div>

        <div class="charts-row">
          <div class="chart-card">
            <h3>班级平均分对比</h3>
            <div class="chart-wrapper" style="height: 200px;">
              <canvas ref="classScoreCanvas"></canvas>
            </div>
          </div>
          <div class="chart-card">
            <h3>各科平均分</h3>
            <div class="chart-wrapper" style="height: 200px;">
              <canvas ref="classSubjectCanvas"></canvas>
            </div>
          </div>
        </div>

        <table class="analysis-table">
          <thead>
            <tr>
              <th>班级</th>
              <th>年级</th>
              <th>班级人数</th>
              <th>平均分</th>
              <th>最高分</th>
              <th>最低分</th>
              <th>优秀率</th>
              <th>及格率</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="cls in analysisData" :key="cls.class_name">
              <td>{{ cls.class_name }}</td>
              <td>{{ cls.grade }}</td>
              <td>{{ cls.student_count }}</td>
              <td>{{ cls.avg_score }}</td>
              <td>{{ cls.max_score }}</td>
              <td>{{ cls.min_score }}</td>
              <td><span :class="['rate-badge', cls.excellent_rate >= 30 ? 'high' : 'medium']">{{ cls.excellent_rate }}%</span></td>
              <td><span :class="['rate-badge', cls.pass_rate >= 90 ? 'high' : 'medium']">{{ cls.pass_rate }}%</span></td>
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
  name: 'ClassAnalysis',
  setup() {
    const scores = ref([]);
    const analysisData = ref([]);
    const gradeFilter = ref('全部');
    const classFilter = ref('');

    const pagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const classScoreCanvas = ref(null);
    const classSubjectCanvas = ref(null);
    let scoreChart = null;
    let subjectChart = null;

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
      
      const classMap = {};
      filteredScores.forEach(s => {
        const classNum = String(s.class_id).padStart(2, '0');
        const key = `${s.grade}${classNum}`;
        if (!classMap[key]) {
          classMap[key] = {
            class_name: key,
            grade: s.grade,
            student_count: new Set(),
            scores: []
          };
        }
        classMap[key].student_count.add(s.student_id);
        classMap[key].scores.push(s.score);
      });

      const classData = Object.values(classMap).map(cls => {
        const allScores = cls.scores;
        const avg_score = Math.round(allScores.reduce((sum, s) => sum + s, 0) / allScores.length);
        const max_score = Math.round(Math.max(...allScores));
        const min_score = Math.round(Math.min(...allScores));
        const excellent_count = allScores.filter(s => s >= 85).length;
        const pass_count = allScores.filter(s => s >= 60).length;
        
        return {
          class_name: cls.class_name,
          grade: cls.grade,
          student_count: cls.student_count.size,
          avg_score,
          max_score,
          min_score,
          excellent_rate: Math.round((excellent_count / allScores.length) * 100),
          pass_rate: Math.round((pass_count / allScores.length) * 100)
        };
      }).sort((a, b) => b.avg_score - a.avg_score);

      let filtered = classData;
      if (classFilter.value) {
        filtered = filtered.filter(c => c.class_name === classFilter.value);
      }

      pagination.value.total = filtered.length;
      pagination.value.totalPages = Math.ceil(filtered.length / pagination.value.pageSize);
      const start = (pagination.value.currentPage - 1) * pagination.value.pageSize;
      const end = start + pagination.value.pageSize;
      analysisData.value = filtered.slice(start, end);

      setTimeout(() => {
        createClassScoreChart(filtered);
        createSubjectChart(semesterScores);
      }, 50);
    };

    const createClassScoreChart = (classData) => {
      if (!classScoreCanvas.value) return;
      if (scoreChart) {
        scoreChart.destroy();
        scoreChart = null;
      }

      const displayData = classData.slice(0, 10);
      const ctx = classScoreCanvas.value.getContext('2d');
      scoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: displayData.map(c => c.class_name),
          datasets: [{
            label: '班级平均分',
            data: displayData.map(c => c.avg_score),
            backgroundColor: 'rgba(64, 158, 255, 0.8)',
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

    const createSubjectChart = (semesterScores) => {
      if (!classSubjectCanvas.value) return;
      if (subjectChart) {
        subjectChart.destroy();
        subjectChart = null;
      }

      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const subjectAverages = subjects.map(sub => {
        const subScores = semesterScores.filter(s => s.subject === sub);
        if (subScores.length === 0) return 0;
        return Math.round(subScores.reduce((sum, s) => sum + s.score, 0) / subScores.length);
      });

      const ctx = classSubjectCanvas.value.getContext('2d');
      subjectChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: subjects,
          datasets: [{
            label: '科目平均分',
            data: subjectAverages,
            backgroundColor: 'rgba(34, 197, 94, 0.8)',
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
          const classes = [...new Set(scores.value.map(s => `${s.grade}${String(s.class_id).padStart(2, '0')}`))].sort();
          classOptions.value = classes;
          updateFilteredClasses();
          calculateAnalysis();
        });
    };

    watch(gradeFilter, () => {
      updateFilteredClasses();
      pagination.value.currentPage = 1;
      calculateAnalysis();
    });

    watch(classFilter, () => {
      pagination.value.currentPage = 1;
      calculateAnalysis();
    });

    onMounted(() => {
      loadData();
      calculateAnalysis();
    });

    return {
      gradeFilter,
      classFilter,
      analysisData,
      filteredClasses,
      pagination,
      classScoreCanvas,
      classSubjectCanvas,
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