<template>
  <div class="analysis-page">
    <div class="page-header">
      <h1>🎯 学生偏科诊断</h1>
      <p>自动识别学生偏科情况并给出学习建议</p>
    </div>

    <div class="analysis-section">
      <div class="section-header">
        <h2>🔍 学生偏科诊断</h2>
        <span class="section-desc">自动识别学生偏科情况</span>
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

        <table class="analysis-table">
          <thead>
            <tr>
              <th>学号</th>
              <th>姓名</th>
              <th>班级</th>
              <th>各科成绩</th>
              <th>偏科科目</th>
              <th>偏科程度</th>
              <th>预警等级</th>
              <th>建议</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="student in analysisData" :key="student.student_id">
              <td>{{ student.student_id }}</td>
              <td>{{ student.student_name }}</td>
              <td>{{ student.class_name }}</td>
              <td>
                <div class="scores-tooltip">
                  <span v-for="(score, sub) in student.subject_scores" :key="sub" 
                    :class="['score-tag', student.bias_subjects.includes(sub) ? 'weak' : '']">
                    {{ sub }}:{{ score }}
                  </span>
                </div>
              </td>
              <td>
                <span v-if="student.bias_subjects.length > 0">
                  <span v-for="sub in student.bias_subjects" :key="sub" class="bias-tag">{{ sub }}</span>
                </span>
                <span v-else class="no-bias">无</span>
              </td>
              <td><span :class="['bias-level-badge', student.bias_level.toLowerCase()]">{{ student.bias_level }}</span></td>
              <td><span :class="['warning-badge', student.warning_level.toLowerCase()]">{{ student.warning_level }}</span></td>
              <td><button class="suggest-btn" @click="showSuggestion(student)">查看建议</button></td>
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

    <!-- 建议弹窗 -->
    <div v-if="showSuggestModal" class="modal-overlay" @click.self="closeSuggestModal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>📖 {{ suggestStudent?.student_name }} 的学习建议</h3>
          <button class="modal-close" @click="closeSuggestModal">×</button>
        </div>
        <div class="modal-body">
          <div class="suggest-section">
            <h4>偏科科目</h4>
            <div class="bias-subjects">
              <span v-for="sub in suggestStudent?.bias_subjects" :key="sub" class="bias-tag">{{ sub }}</span>
              <span v-if="!suggestStudent?.bias_subjects.length" class="no-bias">无偏科</span>
            </div>
          </div>
          <div class="suggest-section">
            <h4>偏科程度</h4>
            <span :class="['bias-level-badge', suggestStudent?.bias_level.toLowerCase()]">{{ suggestStudent?.bias_level }}</span>
          </div>
          <div class="suggest-section">
            <h4>学习建议</h4>
            <div class="suggest-content">
              <p v-if="suggestStudent?.bias_subjects.includes('语文')">
                📚 <strong>语文学习建议：</strong>建议加强基础知识积累，每周完成2篇阅读理解训练，注重文言文和古诗词的背诵与理解。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('数学')">
                🧮 <strong>数学学习建议：</strong>建议多做练习题，建立错题本，重点攻克薄弱章节，定期复习公式和定理。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('英语')">
                🔤 <strong>英语学习建议：</strong>建议每天背诵30个单词，每周完成1-2套阅读理解，加强听力和口语练习。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('物理')">
                ⚡ <strong>物理学习建议：</strong>建议理解基本概念和公式，多做实验题，注重分析物理过程。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('化学')">
                🧪 <strong>化学学习建议：</strong>建议熟记元素周期表和化学反应方程式，多做实验题，理解反应原理。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('生物')">
                🧬 <strong>生物学习建议：</strong>建议理解生命现象的本质，多画图帮助记忆，注重实验设计和数据分析。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('历史')">
                📜 <strong>历史学习建议：</strong>建议建立时间轴，理解历史事件的因果关系，多做材料分析题。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('地理')">
                🌍 <strong>地理学习建议：</strong>建议多看地图，理解地理原理，注重区域特征分析。
              </p>
              <p v-if="suggestStudent?.bias_subjects.includes('政治')">
                📊 <strong>政治学习建议：</strong>建议理解基本概念和原理，关注时事热点，学会用理论分析实际问题。
              </p>
              <p v-if="!suggestStudent?.bias_subjects.length" class="no-bias-text">
                ✅ 该学生暂无明显偏科，建议保持均衡发展，继续保持良好的学习状态。
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, watch } from 'vue';
import axios from 'axios';

export default {
  name: 'StudentBiasAnalysis',
  setup() {
    const scores = ref([]);
    const students = ref([]);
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

    const showSuggestModal = ref(false);
    const suggestStudent = ref(null);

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

      const studentMap = {};
      filteredScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          const student = students.value.find(st => Number(st.student_id) === Number(s.student_id));
          studentMap[key] = {
            student_id: s.student_id,
            student_name: student?.name || '未知',
            class_name: `${s.grade}${String(s.class_id).padStart(2, '0')}`,
            subject_scores: {},
            total_score: 0
          };
        }
        studentMap[key].subject_scores[s.subject] = Math.round(s.score);
        studentMap[key].total_score += Math.round(s.score);
      });

      const studentData = Object.values(studentMap).map(student => {
        const avg_score = student.total_score / subjects.length;
        const bias_subjects = subjects.filter(sub => {
          const score = student.subject_scores[sub] || 0;
          return score < avg_score - 15;
        });

        let bias_level = '无';
        let warning_level = '正常';
        if (bias_subjects.length === 1) {
          bias_level = '轻度';
          warning_level = '注意';
        } else if (bias_subjects.length === 2) {
          bias_level = '中度';
          warning_level = '警告';
        } else if (bias_subjects.length >= 3) {
          bias_level = '重度';
          warning_level = '严重';
        }

        return {
          ...student,
          bias_subjects,
          bias_level,
          warning_level
        };
      });

      let filtered = studentData;
      if (subjectFilter.value) {
        filtered = filtered.filter(s => s.bias_subjects.includes(subjectFilter.value));
      }
      if (classFilter.value) {
        filtered = filtered.filter(s => s.class_name === classFilter.value);
      }

      pagination.value.total = filtered.length;
      pagination.value.totalPages = Math.ceil(filtered.length / pagination.value.pageSize);
      const start = (pagination.value.currentPage - 1) * pagination.value.pageSize;
      const end = start + pagination.value.pageSize;
      analysisData.value = filtered.slice(start, end);
    };

    const showSuggestion = (student) => {
      suggestStudent.value = student;
      showSuggestModal.value = true;
    };

    const closeSuggestModal = () => {
      showSuggestModal.value = false;
      suggestStudent.value = null;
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
              const classes = [...new Set(scores.value.map(s => `${s.grade}${String(s.class_id).padStart(2, '0')}`))].sort();
              classOptions.value = classes;
              updateFilteredClasses();
              calculateAnalysis();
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
      showSuggestModal,
      suggestStudent,
      showSuggestion,
      closeSuggestModal,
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

.scores-tooltip {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}

.score-tag {
  padding: 2px 6px;
  background: #f1f5f9;
  border-radius: 4px;
  font-size: 12px;
}

.score-tag.weak {
  background: #fee2e2;
  color: #991b1b;
}

.bias-tag {
  display: inline-block;
  padding: 4px 8px;
  background: #fee2e2;
  color: #991b1b;
  border-radius: 4px;
  font-size: 12px;
  margin-right: 4px;
}

.no-bias {
  color: #6b7280;
  font-size: 12px;
}

.bias-level-badge {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.bias-level-badge.无 {
  background: #e0e7ff;
  color: #4338ca;
}

.bias-level-badge.轻度 {
  background: #fef3c7;
  color: #b45309;
}

.bias-level-badge.中度 {
  background: #fed7aa;
  color: #c2410c;
}

.bias-level-badge.重度 {
  background: #fee2e2;
  color: #991b1b;
}

.warning-badge {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.warning-badge.正常 {
  background: #dcfce7;
  color: #166534;
}

.warning-badge.注意 {
  background: #fef3c7;
  color: #b45309;
}

.warning-badge.警告 {
  background: #fed7aa;
  color: #c2410c;
}

.warning-badge.严重 {
  background: #fee2e2;
  color: #991b1b;
}

.suggest-btn {
  padding: 6px 12px;
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
}

.suggest-btn:hover {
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
  max-width: 600px;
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

.suggest-section {
  margin-bottom: 20px;
}

.suggest-section h4 {
  font-size: 14px;
  font-weight: 600;
  color: #334155;
  margin: 0 0 8px 0;
}

.bias-subjects {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.suggest-content {
  background: #f8fafc;
  padding: 16px;
  border-radius: 8px;
}

.suggest-content p {
  font-size: 14px;
  line-height: 1.6;
  margin: 0 0 12px 0;
  color: #334155;
}

.suggest-content p:last-child {
  margin-bottom: 0;
}

.no-bias-text {
  color: #166534 !important;
  background: #dcfce7;
  padding: 12px;
  border-radius: 4px;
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