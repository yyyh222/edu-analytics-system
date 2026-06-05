<template>
  <div class="analysis-page">
    <div class="page-header">
      <h1>📊 学生成绩分析</h1>
      <p>全面分析学生成绩、排名与进步情况</p>
    </div>

    <!-- 学生详情弹窗 -->
    <div v-if="showDetailModal" class="modal-overlay" @click.self="closeDetailModal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>📋 {{ detailStudent?.student_name }} 的学情报告</h3>
          <button class="modal-close" @click="closeDetailModal">×</button>
        </div>
        <div class="modal-body">
          <div class="detail-section">
            <h4>1. 学生基础信息</h4>
            <table class="info-table">
              <tr><td class="label">学号</td><td>{{ detailStudent?.student_id }}</td></tr>
              <tr><td class="label">姓名</td><td>{{ detailStudent?.student_name }}</td></tr>
              <tr><td class="label">班级</td><td>{{ detailStudent?.class_name }}</td></tr>
              <tr><td class="label">当前学期</td><td>{{ semesterFilter || '高一上' }}</td></tr>
              <tr><td class="label">年级排名</td><td>{{ detailStudent?.grade_rank }}</td></tr>
              <tr><td class="label">班级排名</td><td>{{ detailStudent?.class_rank }}</td></tr>
            </table>
          </div>
          <div class="detail-section">
            <h4>2. 该学期各科成绩明细</h4>
            <table class="scores-table">
              <thead>
                <tr>
                  <th>科目</th>
                  <th>成绩</th>
                  <th>满分</th>
                  <th>班级平均分</th>
                  <th>年级平均分</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(stat, subject) in detailScores" :key="subject">
                  <td>{{ subject }}</td>
                  <td>{{ stat.score }}</td>
                  <td>{{ stat.full_score }}</td>
                  <td>{{ stat.class_avg }}</td>
                  <td>{{ stat.grade_avg }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="detail-section">
            <h4>3. 成绩对比分析</h4>
            <div class="chart-wrapper" style="height: 250px;">
              <canvas ref="detailRadarCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="analysis-section">
      <div class="section-header">
        <h2>📝 学生成绩综合分析</h2>
        <span class="section-desc">查看学生排名、进步与退步情况</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="semesterFilter" class="filter-select">
            <option value="高一上">高一上</option>
            <option value="高一下">高一下</option>
            <option value="高二上">高二上</option>
            <option value="高二下">高二下</option>
            <option value="高三上">高三上</option>
            <option value="高三下">高三下</option>
          </select>
          <select v-model="classFilter" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClasses" :key="cls" :value="cls">{{ cls }}</option>
          </select>
          <input 
            type="text" 
            v-model="keyword" 
            placeholder="搜索学生姓名或学号..." 
            class="filter-input"
            @input="debounceSearch"
          />
        </div>

        <table class="analysis-table">
          <thead>
            <tr>
              <th>学号</th>
              <th>姓名</th>
              <th>班级</th>
              <th>总分</th>
              <th>年级排名</th>
              <th>班级排名</th>
              <th>进步名次</th>
              <th>退步名次</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="student in analysisData" :key="student.student_id">
              <td>{{ student.student_id }}</td>
              <td>{{ student.student_name }}</td>
              <td>{{ student.class_name }}</td>
              <td>{{ student.total_score }}</td>
              <td><span class="rank-badge">{{ student.grade_rank }}</span></td>
              <td><span class="rank-badge">{{ student.class_rank }}</span></td>
              <td><span :class="['change-badge', student.progress > 0 ? 'positive' : student.progress < 0 ? 'negative' : 'neutral']">{{ student.progress > 0 ? '+' : '' }}{{ student.progress }}</span></td>
              <td><span :class="['change-badge', student.regress > 0 ? 'negative' : 'neutral']">{{ student.regress > 0 ? '+' : '' }}{{ student.regress }}</span></td>
              <td><button class="detail-btn" @click="viewStudentDetail(student)">详情</button></td>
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
import { ref, onMounted, onUnmounted, watch } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents } from '../../data/mockData.js';

Chart.register(...registerables);

export default {
  name: 'StudentScoreAnalysis',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const analysisData = ref([]);
    const semesterFilter = ref('高一上');
    const classFilter = ref('');
    const keyword = ref('');
    const debouncedKeyword = ref('');
    
    const pagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const showDetailModal = ref(false);
    const detailStudent = ref(null);
    const detailScores = ref({});
    const detailRadarCanvas = ref(null);
    let detailRadarChart = null;

    const classOptions = ref([]);
    
    const filteredClasses = ref([]);
    const updateFilteredClasses = () => {
      let filtered = classOptions.value;
      if (semesterFilter.value) {
        const grade = semesterFilter.value.slice(0, 2);
        filtered = filtered.filter(cls => cls.startsWith(grade));
      }
      filteredClasses.value = filtered.sort((a, b) => {
        const numA = parseInt(a.match(/\d+/)[0]);
        const numB = parseInt(b.match(/\d+/)[0]);
        return numA - numB;
      });
    };

    const debounceSearch = () => {
      clearTimeout(window.debounceTimer);
      window.debounceTimer = setTimeout(() => {
        debouncedKeyword.value = keyword.value;
        calculateAnalysis();
      }, 300);
    };

    const calculateAnalysis = () => {
      const targetSemester = semesterFilter.value;
      const semesterScores = scores.value.filter(s => s.semester === targetSemester);
      const semesterOrder = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const currentIndex = semesterOrder.indexOf(targetSemester);
      const prevSemester = currentIndex > 0 ? semesterOrder[currentIndex - 1] : null;
      const prevSemesterScores = prevSemester ? scores.value.filter(s => s.semester === prevSemester) : [];

      const studentMap = {};
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          const student = students.value.find(st => st.student_id === s.student_id);
          studentMap[key] = {
            student_id: s.student_id,
            student_name: student?.name || '未知',
            class_name: `${s.grade}${s.class}`,
            total_score: 0,
            grade_rank: 0,
            class_rank: 0,
            progress: 0,
            regress: 0
          };
        }
        studentMap[key].total_score += Math.round(s.score);
      });

      const prevStudentMap = {};
      prevSemesterScores.forEach(s => {
        const key = s.student_id;
        if (!prevStudentMap[key]) {
          prevStudentMap[key] = 0;
        }
        prevStudentMap[key] += Math.round(s.score);
      });

      const sortedStudents = Object.values(studentMap).sort((a, b) => b.total_score - a.total_score);
      sortedStudents.forEach((s, index) => {
        s.grade_rank = index + 1;
      });

      const classStudentsMap = {};
      sortedStudents.forEach(s => {
        if (!classStudentsMap[s.class_name]) {
          classStudentsMap[s.class_name] = [];
        }
        classStudentsMap[s.class_name].push(s);
      });

      Object.keys(classStudentsMap).forEach(cls => {
        classStudentsMap[cls].sort((a, b) => b.total_score - a.total_score);
        classStudentsMap[cls].forEach((s, index) => {
          s.class_rank = index + 1;
        });
      });

      sortedStudents.forEach(s => {
        const prevScore = prevStudentMap[s.student_id] || s.total_score;
        const diff = prevScore - s.total_score;
        if (diff > 0) {
          s.regress = Math.floor(diff / 10) + 1;
        } else if (diff < 0) {
          s.progress = Math.floor(Math.abs(diff) / 10) + 1;
        }
      });

      let filtered = sortedStudents;
      if (classFilter.value) {
        filtered = filtered.filter(s => s.class_name === classFilter.value);
      }
      if (debouncedKeyword.value) {
        const kw = debouncedKeyword.value.toLowerCase();
        filtered = filtered.filter(s => 
          s.student_name.toLowerCase().includes(kw) || 
          s.student_id.includes(kw)
        );
      }

      pagination.value.total = filtered.length;
      pagination.value.totalPages = Math.ceil(filtered.length / pagination.value.pageSize);
      const start = (pagination.value.currentPage - 1) * pagination.value.pageSize;
      const end = start + pagination.value.pageSize;
      analysisData.value = filtered.slice(start, end);
    };

    const viewStudentDetail = (student) => {
      detailStudent.value = student;
      const semester = semesterFilter.value || '高一上';
      
      const studentSemesterScores = scores.value.filter(s => s.student_id === student.student_id && s.semester === semester);
      const classScores = scores.value.filter(s => s.class === student.class_name.slice(-2) && s.semester === semester);
      const gradeScores = scores.value.filter(s => s.grade === student.class_name.slice(0, 2) && s.semester === semester);
      
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      const subjectStats = {};
      subjects.forEach(sub => {
        const studentScore = studentSemesterScores.find(s => s.subject === sub);
        const classSubScores = classScores.filter(s => s.subject === sub);
        const gradeSubScores = gradeScores.filter(s => s.subject === sub);
        
        subjectStats[sub] = {
          score: studentScore ? Math.round(studentScore.score) : 0,
          full_score: studentScore ? studentScore.full_score : 100,
          class_avg: classSubScores.length > 0 ? Math.round(classSubScores.reduce((sum, s) => sum + s.score, 0) / classSubScores.length) : 0,
          grade_avg: gradeSubScores.length > 0 ? Math.round(gradeSubScores.reduce((sum, s) => sum + s.score, 0) / gradeSubScores.length) : 0
        };
      });
      
      detailScores.value = subjectStats;
      showDetailModal.value = true;
      
      setTimeout(() => {
        createDetailRadarChart();
      }, 100);
    };

    const createDetailRadarChart = () => {
      if (!detailRadarCanvas.value) return;
      if (detailRadarChart) {
        detailRadarChart.destroy();
        detailRadarChart = null;
      }
      
      const ctx = detailRadarCanvas.value.getContext('2d');
      const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
      
      const studentData = subjects.map(sub => {
        const stat = detailScores.value[sub];
        return Math.round((stat.score / stat.full_score) * 100);
      });
      
      const classData = subjects.map(sub => {
        const stat = detailScores.value[sub];
        return Math.round((stat.class_avg / stat.full_score) * 100);
      });
      
      const gradeData = subjects.map(sub => {
        const stat = detailScores.value[sub];
        return Math.round((stat.grade_avg / stat.full_score) * 100);
      });
      
      detailRadarChart = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: subjects,
          datasets: [{
            label: '学生成绩',
            data: studentData,
            backgroundColor: 'rgba(64, 158, 255, 0.2)',
            borderColor: 'rgba(64, 158, 255, 1)',
            borderWidth: 2
          }, {
            label: '班级平均分',
            data: classData,
            backgroundColor: 'rgba(34, 197, 94, 0.2)',
            borderColor: 'rgba(34, 197, 94, 1)',
            borderWidth: 2
          }, {
            label: '年级平均分',
            data: gradeData,
            backgroundColor: 'rgba(251, 146, 60, 0.2)',
            borderColor: 'rgba(251, 146, 60, 1)',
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
          },
          plugins: {
            legend: { position: 'bottom' }
          }
        }
      });
    };

    const closeDetailModal = () => {
      showDetailModal.value = false;
      if (detailRadarChart) {
        detailRadarChart.destroy();
        detailRadarChart = null;
      }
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
      scores.value = generateScores();
      students.value = generateStudents();
      const classes = [...new Set(scores.value.map(s => `${s.grade}${s.class}`))].sort();
      classOptions.value = classes;
      updateFilteredClasses();
    };

    watch(semesterFilter, () => {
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

    onUnmounted(() => {
      if (detailRadarChart) {
        detailRadarChart.destroy();
      }
    });

    return {
      semesterFilter,
      classFilter,
      keyword,
      analysisData,
      filteredClasses,
      pagination,
      showDetailModal,
      detailStudent,
      detailScores,
      detailRadarCanvas,
      viewStudentDetail,
      closeDetailModal,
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

.filter-input {
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  font-size: 14px;
  min-width: 200px;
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

.rank-badge {
  display: inline-block;
  padding: 4px 10px;
  background: #e0e7ff;
  color: #4338ca;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.change-badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.change-badge.positive {
  background: #dcfce7;
  color: #166534;
}

.change-badge.negative {
  background: #fee2e2;
  color: #991b1b;
}

.change-badge.neutral {
  background: #f3f4f6;
  color: #6b7280;
}

.detail-btn {
  padding: 6px 12px;
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
}

.detail-btn:hover {
  background: #2563eb;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  width: 90%;
  max-width: 900px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  border-bottom: 1px solid #e2e8f0;
}

.modal-header h3 {
  margin: 0;
  font-size: 18px;
}

.modal-close {
  width: 32px;
  height: 32px;
  border: none;
  background: #f1f5f9;
  border-radius: 50%;
  font-size: 20px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-body {
  padding: 20px;
}

.detail-section {
  margin-bottom: 24px;
}

.detail-section h4 {
  font-size: 14px;
  font-weight: 600;
  color: #334155;
  margin: 0 0 12px 0;
}

.info-table {
  width: 100%;
  border-collapse: collapse;
}

.info-table td {
  padding: 8px 12px;
  border-bottom: 1px solid #e2e8f0;
}

.info-table .label {
  font-weight: 500;
  color: #64748b;
  width: 30%;
}

.scores-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

.scores-table th,
.scores-table td {
  padding: 8px 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.scores-table th {
  background: #f8fafc;
}

.chart-wrapper {
  width: 100%;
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
</style>