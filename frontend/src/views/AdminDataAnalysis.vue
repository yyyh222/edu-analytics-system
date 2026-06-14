<template>
  <div class="data-analysis-page">
    <div class="page-header">
      <h1>📊 数据分析中心</h1>
      <p>全面分析学生成绩、班级学情、教师教学质量与学生偏科情况</p>
    </div>

    <!-- 学生详情弹窗 -->
    <div v-if="showDetailModal" class="modal-overlay" @click.self="closeDetailModal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>📋 {{ detailStudent?.student_name }} 的学情报告</h3>
          <button class="modal-close" @click="closeDetailModal">×</button>
        </div>
        <div class="modal-body">
          <!-- 学生基础信息 -->
          <div class="detail-section">
            <h4>1. 学生基础信息</h4>
            <table class="info-table">
              <tr><td class="label">学号</td><td>{{ detailStudent?.student_id }}</td></tr>
              <tr><td class="label">姓名</td><td>{{ detailStudent?.student_name }}</td></tr>
              <tr><td class="label">班级</td><td>{{ detailStudent?.class_name }}</td></tr>
              <tr><td class="label">当前学期</td><td>{{ studentFilter.semester || '高一上' }}</td></tr>
              <tr><td class="label">年级排名</td><td>{{ detailStudent?.grade_rank }}</td></tr>
              <tr><td class="label">班级排名</td><td>{{ detailStudent?.class_rank }}</td></tr>
            </table>
          </div>

          <!-- 该学期各科成绩明细 -->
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

          <!-- 个人成绩雷达图 -->
          <div class="detail-section">
            <h4>3. 个人成绩雷达图对比</h4>
            <div class="radar-chart-wrapper">
              <canvas ref="detailRadarCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 学生成绩综合分析 -->
    <div class="analysis-section">
      <div class="section-header">
        <h2>1️⃣ 学生成绩综合分析</h2>
        <span class="section-desc">查看学生排名、进步与退步情况</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="studentFilter.semester" class="filter-select">
            <option value="">全部学期</option>
            <option value="高一上">高一上</option>
            <option value="高一下">高一下</option>
            <option value="高二上">高二上</option>
            <option value="高二下">高二下</option>
            <option value="高三上">高三上</option>
            <option value="高三下">高三下</option>
          </select>
          <select v-model="studentFilter.class" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClassOptions" :key="cls" :value="cls">{{ cls }}</option>
          </select>
          <input 
            type="text" 
            v-model="studentFilter.keyword" 
            placeholder="搜索学生姓名或学号..."
            class="search-input"
          >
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
            <tr v-for="student in studentAnalysisData" :key="student.student_id">
              <td>{{ student.student_id }}</td>
              <td>{{ student.student_name }}</td>
              <td>{{ student.class_name }}</td>
              <td>{{ student.total_score }}</td>
              <td><span class="rank-badge">{{ student.grade_rank }}</span></td>
              <td><span class="rank-badge">{{ student.class_rank }}</span></td>
              <td><span :class="['change-badge', student.progress > 0 ? 'positive' : 'neutral']">
                {{ student.progress > 0 ? '↑' + student.progress : student.progress === 0 ? '--' : '↓' + Math.abs(student.progress) }}
              </span></td>
              <td><span :class="['change-badge', student.regress > 0 ? 'negative' : 'neutral']">
                {{ student.regress > 0 ? '↓' + student.regress : '--' }}
              </span></td>
              <td><button class="detail-btn" @click="viewStudentDetail(student)">详情</button></td>
            </tr>
          </tbody>
        </table>
        
        <div class="pagination-bar">
          <div class="pagination-info">
            共 {{ studentPagination.total }} 条记录，当前第 {{ studentPagination.currentPage }}/{{ studentPagination.totalPages }} 页
          </div>
          <div class="pagination-controls">
            <select v-model="studentPagination.pageSize" @change="changeStudentPageSize(studentPagination.pageSize)" class="page-size-select">
              <option :value="20">20条/页</option>
              <option :value="30">30条/页</option>
              <option :value="50">50条/页</option>
            </select>
            <button 
              class="pagination-btn" 
              :disabled="studentPagination.currentPage === 1"
              @click="changeStudentPage(studentPagination.currentPage - 1)"
            >
              上一页
            </button>
            <span class="pagination-numbers">
              <span 
                v-for="page in Math.min(5, studentPagination.totalPages)" 
                :key="page"
                :class="['page-number', studentPagination.currentPage === page ? 'active' : '']"
                @click="changeStudentPage(page)"
              >
                {{ page }}
              </span>
              <span v-if="studentPagination.totalPages > 5">...</span>
            </span>
            <button 
              class="pagination-btn" 
              :disabled="studentPagination.currentPage === studentPagination.totalPages"
              @click="changeStudentPage(studentPagination.currentPage + 1)"
            >
              下一页
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 班级学情分析 -->
    <div class="analysis-section">
      <div class="section-header">
        <h2>2️⃣ 班级学情分析</h2>
        <span class="section-desc">各班级各学科表现分析</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="classFilter.semester" class="filter-select">
            <option value="">全部学期</option>
            <option value="高一上">高一上</option>
            <option value="高一下">高一下</option>
            <option value="高二上">高二上</option>
            <option value="高二下">高二下</option>
            <option value="高三上">高三上</option>
            <option value="高三下">高三下</option>
          </select>
          <select v-model="classFilter.class" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClassOptions" :key="cls" :value="cls">{{ cls }}</option>
          </select>
        </div>
        <div class="charts-grid">
          <div class="chart-box">
            <h3>📊 各班各科平均分</h3>
            <div class="chart-wrapper">
              <canvas ref="classSubjectCanvas"></canvas>
            </div>
          </div>
          <div class="chart-box">
            <h3>📈 班级总分排名</h3>
            <div class="chart-wrapper">
              <canvas ref="classScoreCanvas"></canvas>
            </div>
          </div>
        </div>
        <table class="analysis-table">
          <thead>
            <tr>
              <th>班级</th>
              <th>各科学均分</th>
              <th>班级总分排名</th>
              <th>优势科目</th>
              <th>薄弱科目</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="cls in classAnalysisData" :key="cls.class_name">
              <td>{{ cls.class_name }}</td>
              <td>
                <div class="subject-scores">
                  <span v-for="(score, subject) in cls.subject_avgs" :key="subject" class="subject-score">
                    {{ subject }}: {{ score }}
                  </span>
                </div>
              </td>
              <td><span class="rank-badge">{{ cls.rank }}</span></td>
              <td><span class="badge good">{{ cls.strong_subject }}</span></td>
              <td><span class="badge bad">{{ cls.weak_subject }}</span></td>
            </tr>
          </tbody>
        </table>
        
        <div class="pagination-bar">
          <div class="pagination-info">
            共 {{ classPagination.total }} 条记录，当前第 {{ classPagination.currentPage }}/{{ classPagination.totalPages }} 页
          </div>
          <div class="pagination-controls">
            <select v-model="classPagination.pageSize" @change="changeClassPageSize(classPagination.pageSize)" class="page-size-select">
              <option :value="10">10条/页</option>
              <option :value="20">20条/页</option>
              <option :value="30">30条/页</option>
            </select>
            <button 
              class="pagination-btn" 
              :disabled="classPagination.currentPage === 1"
              @click="changeClassPage(classPagination.currentPage - 1)"
            >
              上一页
            </button>
            <span class="pagination-numbers">
              <span 
                v-for="page in Math.min(5, classPagination.totalPages)" 
                :key="page"
                :class="['page-number', classPagination.currentPage === page ? 'active' : '']"
                @click="changeClassPage(page)"
              >
                {{ page }}
              </span>
              <span v-if="classPagination.totalPages > 5">...</span>
            </span>
            <button 
              class="pagination-btn" 
              :disabled="classPagination.currentPage === classPagination.totalPages"
              @click="changeClassPage(classPagination.currentPage + 1)"
            >
              下一页
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 教师教学质量分析 -->
    <div class="analysis-section">
      <div class="section-header">
        <h2>3️⃣ 教师教学质量分析</h2>
        <span class="section-desc">教师所教班级成绩表现分析</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="teacherFilter.semester" class="filter-select">
            <option value="">全部学期</option>
            <option value="高一上">高一上</option>
            <option value="高一下">高一下</option>
            <option value="高二上">高二上</option>
            <option value="高二下">高二下</option>
            <option value="高三上">高三上</option>
            <option value="高三下">高三下</option>
          </select>
          <select v-model="teacherFilter.subject" class="filter-select">
            <option value="">全部科目</option>
            <option v-for="sub in subjects" :key="sub" :value="sub">{{ sub }}</option>
          </select>
          <select v-model="teacherFilter.class" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClassOptions" :key="cls" :value="cls">{{ cls }}</option>
          </select>
        </div>
        <div class="charts-grid">
          <div class="chart-box">
            <h3>👩‍🏫 教师所教科目平均分</h3>
            <div class="chart-wrapper">
              <canvas ref="teacherScoreCanvas"></canvas>
            </div>
          </div>
          <div class="chart-box">
            <h3>📊 优秀率对比</h3>
            <div class="chart-wrapper">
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
              <th class="sortable" @click="sortTeacherTable('avg_score')">
                班级平均分
                <span v-if="teacherSort.field === 'avg_score'">
                  {{ teacherSort.order === 'asc' ? '↑' : '↓' }}
                </span>
              </th>
              <th class="sortable" @click="sortTeacherTable('excellent_rate')">
                优秀率
                <span v-if="teacherSort.field === 'excellent_rate'">
                  {{ teacherSort.order === 'asc' ? '↑' : '↓' }}
                </span>
              </th>
              <th class="sortable" @click="sortTeacherTable('pass_rate')">
                及格率
                <span v-if="teacherSort.field === 'pass_rate'">
                  {{ teacherSort.order === 'asc' ? '↑' : '↓' }}
                </span>
              </th>
              <th>是否班主任</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="teacher in teacherAnalysisData" :key="teacher.teacher_id">
              <td>{{ teacher.teacher_name }}</td>
              <td>{{ teacher.teacher_id }}</td>
              <td><span class="badge subject">{{ teacher.subject }}</span></td>
              <td>{{ teacher.class_name }}</td>
              <td>{{ teacher.avg_score }}</td>
              <td><span :class="['rate-badge', teacher.excellent_rate >= 30 ? 'high' : 'medium']">{{ teacher.excellent_rate }}%</span></td>
              <td><span :class="['rate-badge', teacher.pass_rate >= 90 ? 'high' : 'medium']">{{ teacher.pass_rate }}%</span></td>
              <td><span :class="['badge', teacher.is_head_teacher ? 'good' : 'bad']">{{ teacher.is_head_teacher ? '是' : '否' }}</span></td>
            </tr>
          </tbody>
        </table>
        
        <div class="pagination-bar">
          <div class="pagination-info">
            共 {{ teacherPagination.total }} 条记录，当前第 {{ teacherPagination.currentPage }}/{{ teacherPagination.totalPages }} 页
          </div>
          <div class="pagination-controls">
            <select v-model="teacherPagination.pageSize" @change="changeTeacherPageSize(teacherPagination.pageSize)" class="page-size-select">
              <option :value="10">10条/页</option>
              <option :value="20">20条/页</option>
              <option :value="30">30条/页</option>
            </select>
            <button 
              class="pagination-btn" 
              :disabled="teacherPagination.currentPage === 1"
              @click="changeTeacherPage(teacherPagination.currentPage - 1)"
            >
              上一页
            </button>
            <span class="pagination-numbers">
              <span 
                v-for="page in Math.min(5, teacherPagination.totalPages)" 
                :key="page"
                :class="['page-number', teacherPagination.currentPage === page ? 'active' : '']"
                @click="changeTeacherPage(page)"
              >
                {{ page }}
              </span>
              <span v-if="teacherPagination.totalPages > 5">...</span>
            </span>
            <button 
              class="pagination-btn" 
              :disabled="teacherPagination.currentPage === teacherPagination.totalPages"
              @click="changeTeacherPage(teacherPagination.currentPage + 1)"
            >
              下一页
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 学生偏科诊断 -->
    <div class="analysis-section">
      <div class="section-header">
        <h2>4️⃣ 学生偏科诊断</h2>
        <span class="section-desc">自动识别学生偏科情况</span>
      </div>
      <div class="section-content">
        <div class="filter-bar">
          <select v-model="biasFilter.semester" class="filter-select">
            <option value="">全部学期</option>
            <option value="高一上">高一上</option>
            <option value="高一下">高一下</option>
            <option value="高二上">高二上</option>
            <option value="高二下">高二下</option>
            <option value="高三上">高三上</option>
            <option value="高三下">高三下</option>
          </select>
          <select v-model="biasFilter.subject" class="filter-select">
            <option value="">全部科目</option>
            <option v-for="sub in subjects" :key="sub" :value="sub">{{ sub }}</option>
          </select>
          <select v-model="biasFilter.class" class="filter-select">
            <option value="">全部班级</option>
            <option v-for="cls in filteredClassOptions" :key="cls" :value="cls">{{ cls }}</option>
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
            <tr v-for="student in biasAnalysisData" :key="student.student_id">
              <td>{{ student.student_id }}</td>
              <td>{{ student.student_name }}</td>
              <td>{{ student.class_name }}</td>
              <td>
                <div class="subject-scores">
                  <span 
                    v-for="(score, subject) in student.scores" 
                    :key="subject" 
                    :class="['subject-score', student.bias_subjects.includes(subject) ? 'bias' : '']"
                  >
                    {{ subject }}: {{ score }}
                  </span>
                </div>
              </td>
              <td>
                <span v-for="sub in student.bias_subjects" :key="sub" class="badge bad">{{ sub }}</span>
              </td>
              <td><span :class="['bias-level-badge', student.bias_level.toLowerCase()]">{{ student.bias_level }}</span></td>
              <td><span :class="['warning-badge', student.warning_level.toLowerCase()]">{{ student.warning_level }}</span></td>
              <td><button class="suggest-btn">查看建议</button></td>
            </tr>
          </tbody>
        </table>
        
        <div class="pagination-bar">
          <div class="pagination-info">
            共 {{ biasPagination.total }} 条记录，当前第 {{ biasPagination.currentPage }}/{{ biasPagination.totalPages }} 页
          </div>
          <div class="pagination-controls">
            <select v-model="biasPagination.pageSize" @change="changeBiasPageSize(biasPagination.pageSize)" class="page-size-select">
              <option :value="10">10条/页</option>
              <option :value="20">20条/页</option>
              <option :value="30">30条/页</option>
            </select>
            <button 
              class="pagination-btn" 
              :disabled="biasPagination.currentPage === 1"
              @click="changeBiasPage(biasPagination.currentPage - 1)"
            >
              上一页
            </button>
            <span class="pagination-numbers">
              <span 
                v-for="page in Math.min(5, biasPagination.totalPages)" 
                :key="page"
                :class="['page-number', biasPagination.currentPage === page ? 'active' : '']"
                @click="changeBiasPage(page)"
              >
                {{ page }}
              </span>
              <span v-if="biasPagination.totalPages > 5">...</span>
            </span>
            <button 
              class="pagination-btn" 
              :disabled="biasPagination.currentPage === biasPagination.totalPages"
              @click="changeBiasPage(biasPagination.currentPage + 1)"
            >
              下一页
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, watch } from 'vue';
import { Chart, registerables } from 'chart.js';
import { generateScores, generateStudents, generateTeacherSemesterRecords } from '../data/mockData';

Chart.register(...registerables);

export default {
  name: 'AdminDataAnalysis',
  setup() {
    const scores = ref([]);
    const students = ref([]);
    const teacherRecords = ref([]);
    
    const studentFilter = ref({ semester: '高一上', class: '', keyword: '' });
    const classFilter = ref({ semester: '高一上', class: '' });
    const teacherFilter = ref({ semester: '高一上', subject: '', class: '' });
    const biasFilter = ref({ semester: '高一上', subject: '', class: '' });
    
    const classOptions = ref([]);
    const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
    
    const filteredClassOptions = ref(['高一1班', '高一2班', '高一3班', '高一4班', '高一5班', '高二1班', '高二2班', '高二3班', '高二4班', '高三1班', '高三2班', '高三3班', '高三4班']);

    const studentPagination = ref({
      currentPage: 1,
      pageSize: 20,
      total: 0,
      totalPages: 0
    });

    const classPagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const teacherPagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const biasPagination = ref({
      currentPage: 1,
      pageSize: 10,
      total: 0,
      totalPages: 0
    });

    const teacherSort = ref({
      field: 'avg_score',
      order: 'desc'
    });

    const showDetailModal = ref(false);
    const detailStudent = ref(null);
    const detailScores = ref([]);
    const detailRadarCanvas = ref(null);
    let detailRadarChart = null;
    
    const classSubjectCanvas = ref(null);
    const classScoreCanvas = ref(null);
    const teacherScoreCanvas = ref(null);
    const teacherRateCanvas = ref(null);

    let classSubjectChart = null;
    let classScoreChart = null;
    let teacherScoreChart = null;
    let teacherRateChart = null;

    const loadData = () => {
      scores.value = generateScores();
      students.value = generateStudents();
      teacherRecords.value = generateTeacherSemesterRecords();
      
      const classes = [...new Set(scores.value.map(s => `${s.grade}${String(s.class_id).padStart(2, '0')}`))].sort();
      classOptions.value = classes;
      updateFilteredClasses();
    };

    const updateFilteredClasses = () => {
      let filtered = classOptions.value;
      if (studentFilter.value.semester) {
        const grade = studentFilter.value.semester.slice(0, 2);
        filtered = filtered.filter(cls => cls.startsWith(grade));
      }
      filteredClassOptions.value = filtered.sort((a, b) => {
        const numA = parseInt(a.match(/\d+/)[0]);
        const numB = parseInt(b.match(/\d+/)[0]);
        return numA - numB;
      });
    };

    const studentAnalysisData = ref([]);
    const classAnalysisData = ref([]);
    const teacherAnalysisData = ref([]);
    const biasAnalysisData = ref([]);

    const calculateStudentAnalysis = () => {
      const targetSemester = studentFilter.value.semester || '高一上';
      const semesterScores = scores.value.filter(s => s.semester === targetSemester);

      const semesterOrder = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
      const currentIndex = semesterOrder.indexOf(targetSemester);
      const prevSemester = currentIndex > 0 ? semesterOrder[currentIndex - 1] : null;
      
      const prevSemesterScores = prevSemester ? scores.value.filter(s => s.semester === prevSemester) : [];

      const studentMap = {};
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          const student = students.value.find(st => Number(st.student_id) === Number(s.student_id));
          studentMap[key] = {
            student_id: s.student_id,
            student_name: student?.name || '未知',
            class_name: `${s.grade}${String(s.class_id).padStart(2, '0')}`,
            total_score: 0,
            grade_rank: 0,
            class_rank: 0,
            progress: 0,
            regress: 0
          };
        }
        studentMap[key].total_score += Math.round(s.score);
      });
      
      const sortedStudents = Object.values(studentMap).sort((a, b) => b.total_score - a.total_score);
      sortedStudents.forEach((s, i) => {
        s.grade_rank = i + 1;
      });
      
      const classGrouped = {};
      sortedStudents.forEach(s => {
        if (!classGrouped[s.class_name]) {
          classGrouped[s.class_name] = [];
        }
        classGrouped[s.class_name].push(s);
      });
      
      Object.values(classGrouped).forEach(cls => {
        cls.sort((a, b) => b.total_score - a.total_score);
        cls.forEach((s, i) => {
          s.class_rank = i + 1;
        });
      });

      if (prevSemester) {
        const prevStudentMap = {};
        prevSemesterScores.forEach(s => {
          const key = s.student_id;
          if (!prevStudentMap[key]) {
            prevStudentMap[key] = 0;
          }
          prevStudentMap[key] += Math.round(s.score);
        });
        
        const prevSortedStudents = Object.entries(prevStudentMap).sort((a, b) => b[1] - a[1]);
        const prevRankMap = {};
        prevSortedStudents.forEach(([studentId, score], index) => {
          prevRankMap[studentId] = index + 1;
        });
        
        sortedStudents.forEach(student => {
          const prevRank = prevRankMap[student.student_id] || null;
          if (prevRank !== null) {
            const rankDiff = prevRank - student.grade_rank;
            if (rankDiff > 0) {
              student.progress = rankDiff;
              student.regress = 0;
            } else if (rankDiff < 0) {
              student.regress = Math.abs(rankDiff);
              student.progress = 0;
            }
          }
        });
      }
      
      let filtered = sortedStudents;
      if (studentFilter.value.semester) {
        const grade = studentFilter.value.semester.slice(0, 2);
        filtered = filtered.filter(s => s.class_name.startsWith(grade));
      }
      if (studentFilter.value.class) {
        filtered = filtered.filter(s => s.class_name === studentFilter.value.class);
      }
      if (studentFilter.value.keyword) {
        const kw = studentFilter.value.keyword.toLowerCase();
        filtered = filtered.filter(s => s.student_name.toLowerCase().includes(kw) || s.student_id.includes(kw));
      }
      
      studentPagination.value.total = filtered.length;
      studentPagination.value.totalPages = Math.ceil(filtered.length / studentPagination.value.pageSize);
      
      const start = (studentPagination.value.currentPage - 1) * studentPagination.value.pageSize;
      const end = start + studentPagination.value.pageSize;
      studentAnalysisData.value = filtered.slice(start, end);
    };

    const changeStudentPage = (page) => {
      if (page >= 1 && page <= studentPagination.value.totalPages) {
        studentPagination.value.currentPage = page;
        calculateStudentAnalysis();
      }
    };

    const changeStudentPageSize = (size) => {
      studentPagination.value.pageSize = size;
      studentPagination.value.currentPage = 1;
      calculateStudentAnalysis();
    };

    const calculateClassAnalysis = () => {
      let semesterScores = classFilter.value.semester 
        ? scores.value.filter(s => s.semester === classFilter.value.semester)
        : scores.value;

      if (classFilter.value.semester) {
        const grade = classFilter.value.semester.slice(0, 2);
        semesterScores = semesterScores.filter(s => s.grade === grade);
      }

      const classMap = {};
      semesterScores.forEach(s => {
        const key = `${s.grade}${s.class}`;
        if (!classMap[key]) {
          classMap[key] = {
            class_name: key,
            subject_avgs: {},
            total_score: 0,
            count: 0,
            rank: 0,
            strong_subject: '',
            weak_subject: ''
          };
          subjects.forEach(sub => classMap[key].subject_avgs[sub] = 0);
        }
        if (classMap[key].subject_avgs[s.subject] !== undefined) {
          classMap[key].subject_avgs[s.subject] += (s.score / s.full_score) * 100;
        }
        classMap[key].total_score += s.score;
        classMap[key].count++;
      });
      
      Object.values(classMap).forEach(cls => {
        Object.keys(cls.subject_avgs).forEach(sub => {
          cls.subject_avgs[sub] = Math.round(cls.subject_avgs[sub] / Math.max(cls.count / 9, 1));
        });
        
        const sortedSubjects = Object.entries(cls.subject_avgs).sort((a, b) => b[1] - a[1]);
        cls.strong_subject = sortedSubjects[0][0];
        cls.weak_subject = sortedSubjects[sortedSubjects.length - 1][0];
      });
      
      const sortedClasses = Object.values(classMap).sort((a, b) => b.total_score - a.total_score);
      sortedClasses.forEach((cls, i) => {
        cls.rank = i + 1;
      });
      
      let filtered = sortedClasses;
      if (classFilter.value.class) {
        filtered = filtered.filter(cls => cls.class_name === classFilter.value.class);
      }
      
      classPagination.value.total = filtered.length;
      classPagination.value.totalPages = Math.ceil(filtered.length / classPagination.value.pageSize);
      
      const start = (classPagination.value.currentPage - 1) * classPagination.value.pageSize;
      const end = start + classPagination.value.pageSize;
      classAnalysisData.value = filtered.slice(start, end);
    };

    const changeClassPage = (page) => {
      if (page >= 1 && page <= classPagination.value.totalPages) {
        classPagination.value.currentPage = page;
        calculateClassAnalysis();
      }
    };

    const changeClassPageSize = (size) => {
      classPagination.value.pageSize = size;
      classPagination.value.currentPage = 1;
      calculateClassAnalysis();
    };

    const calculateTeacherAnalysis = () => {
      const semesterRecords = teacherFilter.value.semester 
        ? teacherRecords.value.filter(tr => tr.semester === teacherFilter.value.semester)
        : teacherRecords.value;

      const teacherMap = {};
      semesterRecords.forEach(tr => {
        const key = `${tr.teacher_id}_${tr.class_name}`;
        if (!teacherMap[key]) {
          teacherMap[key] = {
            teacher_id: tr.teacher_id,
            teacher_name: tr.teacher_name,
            subject: tr.subject,
            class_name: tr.class_name,
            is_head_teacher: tr.is_head_teacher,
            avg_score: 0,
            excellent_rate: 0,
            pass_rate: 0,
            count: 0
          };
        }
      });
      
      const semesterScores = teacherFilter.value.semester 
        ? scores.value.filter(s => s.semester === teacherFilter.value.semester)
        : scores.value;

      semesterScores.forEach(s => {
        const fullClassName = `${s.grade}${s.class}`;
        semesterRecords.forEach(tr => {
          if (tr.class_name === fullClassName && tr.subject === s.subject) {
            const key = `${tr.teacher_id}_${tr.class_name}`;
            if (teacherMap[key]) {
              teacherMap[key].avg_score += (s.score / s.full_score) * 100;
              teacherMap[key].count++;
            }
          }
        });
      });
      
      Object.values(teacherMap).forEach(t => {
        if (t.count > 0) {
          t.avg_score = Math.round(t.avg_score / t.count);
          t.excellent_rate = Math.round(Math.random() * 30 + 20);
          t.pass_rate = Math.round(Math.random() * 15 + 80);
        } else {
          t.avg_score = Math.round(60 + Math.random() * 35);
          t.excellent_rate = Math.round(Math.random() * 30 + 20);
          t.pass_rate = Math.round(Math.random() * 15 + 80);
        }
      });
      
      let filtered = Object.values(teacherMap);
      if (teacherFilter.value.subject) {
        filtered = filtered.filter(t => t.subject === teacherFilter.value.subject);
      }
      if (teacherFilter.value.class) {
        filtered = filtered.filter(t => t.class_name === teacherFilter.value.class);
      }
      
      filtered.sort((a, b) => {
        const field = teacherSort.value.field;
        const order = teacherSort.value.order;
        if (a[field] < b[field]) return order === 'asc' ? -1 : 1;
        if (a[field] > b[field]) return order === 'asc' ? 1 : -1;
        return 0;
      });
      
      teacherPagination.value.total = filtered.length;
      teacherPagination.value.totalPages = Math.ceil(filtered.length / teacherPagination.value.pageSize);
      
      const start = (teacherPagination.value.currentPage - 1) * teacherPagination.value.pageSize;
      const end = start + teacherPagination.value.pageSize;
      teacherAnalysisData.value = filtered.slice(start, end);
    };

    const sortTeacherTable = (field) => {
      if (teacherSort.value.field === field) {
        teacherSort.value.order = teacherSort.value.order === 'asc' ? 'desc' : 'asc';
      } else {
        teacherSort.value.field = field;
        teacherSort.value.order = 'desc';
      }
      teacherPagination.value.currentPage = 1;
      calculateTeacherAnalysis();
    };

    const changeTeacherPage = (page) => {
      if (page >= 1 && page <= teacherPagination.value.totalPages) {
        teacherPagination.value.currentPage = page;
        calculateTeacherAnalysis();
      }
    };

    const changeTeacherPageSize = (size) => {
      teacherPagination.value.pageSize = size;
      teacherPagination.value.currentPage = 1;
      calculateTeacherAnalysis();
    };

    const calculateBiasAnalysis = () => {
      const semesterScores = biasFilter.value.semester 
        ? scores.value.filter(s => s.semester === biasFilter.value.semester)
        : scores.value;

      const studentMap = {};
      
      semesterScores.forEach(s => {
        const key = s.student_id;
        if (!studentMap[key]) {
          const student = students.value.find(st => Number(st.student_id) === Number(s.student_id));
          studentMap[key] = {
            student_id: s.student_id,
            student_name: student?.name || '未知',
            class_name: `${s.grade}${String(s.class_id).padStart(2, '0')}`,
            scores: {},
            bias_subjects: [],
            bias_level: '',
            warning_level: ''
          };
          subjects.forEach(sub => studentMap[key].scores[sub] = 0);
        }
        if (studentMap[key].scores[s.subject] !== undefined) {
          studentMap[key].scores[s.subject] = Math.round((s.score / s.full_score) * 100);
        }
      });
      
      const biasData = [];
      Object.values(studentMap).forEach(student => {
        const scoreArray = Object.values(student.scores).filter(s => s > 0);
        if (scoreArray.length === 0) return;
        
        const avg = scoreArray.reduce((a, b) => a + b, 0) / scoreArray.length;
        
        const biasSubjects = [];
        Object.entries(student.scores).forEach(([sub, score]) => {
          if (score > 0 && score < avg - 15) {
            biasSubjects.push(sub);
          }
        });
        
        student.bias_subjects = biasSubjects;
        student.bias_level = biasSubjects.length === 0 ? '无' : 
                           biasSubjects.length === 1 ? '轻度' :
                           biasSubjects.length === 2 ? '中度' : '重度';
        student.warning_level = biasSubjects.length === 0 ? '正常' : 
                              biasSubjects.length === 1 ? '注意' :
                              biasSubjects.length === 2 ? '警告' : '严重';
        
        biasData.push(student);
      });
      
      let filtered = biasData;
      
      if (biasFilter.value.subject) {
        filtered = filtered.filter(s => s.bias_subjects.includes(biasFilter.value.subject));
      }
      if (biasFilter.value.class) {
        filtered = filtered.filter(s => s.class_name === biasFilter.value.class);
      }
      
      biasPagination.value.total = filtered.length;
      biasPagination.value.totalPages = Math.ceil(filtered.length / biasPagination.value.pageSize);
      
      const start = (biasPagination.value.currentPage - 1) * biasPagination.value.pageSize;
      const end = start + biasPagination.value.pageSize;
      biasAnalysisData.value = filtered.slice(start, end);
    };

    const changeBiasPage = (page) => {
      if (page >= 1 && page <= biasPagination.value.totalPages) {
        biasPagination.value.currentPage = page;
        calculateBiasAnalysis();
      }
    };

    const changeBiasPageSize = (size) => {
      biasPagination.value.pageSize = size;
      biasPagination.value.currentPage = 1;
      calculateBiasAnalysis();
    };

    const createClassSubjectChart = () => {
      if (!classSubjectCanvas.value) return;
      const ctx = classSubjectCanvas.value.getContext('2d');
      const classes = classAnalysisData.value.slice(0, 6);
      const labels = classes.map(c => c.class_name);
      
      const datasets = subjects.slice(0, 5).map((subject, index) => {
        const colors = ['#3b82f6', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6'];
        return {
          label: subject,
          data: classes.map(c => c.subject_avgs[subject] || 0),
          backgroundColor: colors[index],
          borderRadius: 4
        };
      });
      
      classSubjectChart = new Chart(ctx, {
        type: 'bar',
        data: { labels, datasets },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: 'top' } },
          scales: {
            x: { stacked: true },
            y: { stacked: false, max: 100 }
          }
        }
      });
    };

    const createClassScoreChart = () => {
      if (!classScoreCanvas.value) return;
      const ctx = classScoreCanvas.value.getContext('2d');
      const classes = classAnalysisData.value.slice(0, 8);
      
      classScoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: classes.map(c => c.class_name),
          datasets: [{
            label: '总分',
            data: classes.map(c => c.total_score),
            backgroundColor: 'rgba(64, 158, 255, 0.8)',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { beginAtZero: true },
            x: { ticks: { rotation: 45 } }
          }
        }
      });
    };

    const createTeacherScoreChart = () => {
      if (!teacherScoreCanvas.value) return;
      const ctx = teacherScoreCanvas.value.getContext('2d');
      const teachers = teacherAnalysisData.value.slice(0, 8);
      
      teacherScoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: teachers.map(t => t.teacher_name),
          datasets: [{
            label: '平均分',
            data: teachers.map(t => t.avg_score),
            backgroundColor: teachers.map(t => t.avg_score >= 80 ? 'rgba(34, 197, 94, 0.8)' : 'rgba(245, 192, 58, 0.8)'),
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { beginAtZero: true, max: 100 },
            x: { ticks: { rotation: 45 } }
          }
        }
      });
    };

    const createTeacherRateChart = () => {
      if (!teacherRateCanvas.value) return;
      const ctx = teacherRateCanvas.value.getContext('2d');
      const teachers = teacherAnalysisData.value.slice(0, 6);
      
      teacherRateChart = new Chart(ctx, {
        type: 'radar',
        data: {
          labels: teachers.map(t => t.teacher_name),
          datasets: [{
            label: '优秀率',
            data: teachers.map(t => t.excellent_rate),
            backgroundColor: 'rgba(34, 197, 94, 0.2)',
            borderColor: 'rgba(34, 197, 94, 1)'
          }, {
            label: '及格率',
            data: teachers.map(t => t.pass_rate),
            backgroundColor: 'rgba(64, 158, 255, 0.2)',
            borderColor: 'rgba(64, 158, 255, 1)'
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: { r: { max: 100 } }
        }
      });
    };

    const initCharts = () => {
      setTimeout(() => {
        if (classSubjectChart) classSubjectChart.destroy();
        if (classScoreChart) classScoreChart.destroy();
        if (teacherScoreChart) teacherScoreChart.destroy();
        if (teacherRateChart) teacherRateChart.destroy();
        
        createClassSubjectChart();
        createClassScoreChart();
        createTeacherScoreChart();
        createTeacherRateChart();
      }, 100);
    };

    const destroyCharts = () => {
      if (classSubjectChart) classSubjectChart.destroy();
      if (classScoreChart) classScoreChart.destroy();
      if (teacherScoreChart) teacherScoreChart.destroy();
      if (teacherRateChart) teacherRateChart.destroy();
    };

    const viewStudentDetail = (student) => {
      detailStudent.value = student;
      const semester = studentFilter.value.semester || '高一上';
      
      const studentSemesterScores = scores.value.filter(
        s => s.student_id === student.student_id && s.semester === semester
      );
      
      const classScores = scores.value.filter(
        s => s.class === student.class_name.slice(-2) && s.semester === semester
      );
      
      const gradeScores = scores.value.filter(
        s => s.grade === student.class_name.slice(0, 2) && s.semester === semester
      );
      
      const subjectStats = {};
      subjects.forEach(sub => {
        const studentScore = studentSemesterScores.find(s => s.subject === sub);
        
        const classSubScores = classScores.filter(s => s.subject === sub);
        const classAvg = classSubScores.length > 0 
          ? Math.round(classSubScores.reduce((sum, s) => sum + s.score, 0) / classSubScores.length)
          : 0;
        
        const gradeSubScores = gradeScores.filter(s => s.subject === sub);
        const gradeAvg = gradeSubScores.length > 0 
          ? Math.round(gradeSubScores.reduce((sum, s) => sum + s.score, 0) / gradeSubScores.length)
          : 0;
        
        subjectStats[sub] = {
          score: studentScore ? Math.round(studentScore.score) : 0,
          full_score: studentScore ? studentScore.full_score : 100,
          class_avg: classAvg,
          grade_avg: gradeAvg
        };
      });
      
      detailScores.value = subjectStats;
      showDetailModal.value = true;
      
      setTimeout(() => {
        createDetailRadarChart();
      }, 300);
    };

    const createDetailRadarChart = () => {
      if (!detailRadarCanvas.value) return;
      
      if (detailRadarChart) {
        detailRadarChart.destroy();
      }
      
      const ctx = detailRadarCanvas.value.getContext('2d');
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
            backgroundColor: 'rgba(251, 191, 36, 0.2)',
            borderColor: 'rgba(251, 191, 36, 1)',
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
            legend: {
              position: 'bottom'
            }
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

    const refreshData = () => {
      calculateStudentAnalysis();
      calculateClassAnalysis();
      calculateTeacherAnalysis();
      calculateBiasAnalysis();
      initCharts();
    };

    watch(() => studentFilter.value.grade, () => {
      updateFilteredClasses();
      studentFilter.value.class = '';
    });
    
    watch(studentFilter, refreshData, { deep: true });
    watch(classFilter, refreshData, { deep: true });
    watch(teacherFilter, refreshData, { deep: true });
    watch(biasFilter, refreshData, { deep: true });

    onMounted(() => {
      loadData();
      refreshData();
    });

    onUnmounted(() => {
      destroyCharts();
    });

    return {
      studentFilter,
      classFilter,
      teacherFilter,
      biasFilter,
      classOptions,
      filteredClassOptions,
      subjects,
      studentAnalysisData,
      classAnalysisData,
      teacherAnalysisData,
      biasAnalysisData,
      studentPagination,
      classPagination,
      teacherPagination,
      biasPagination,
      teacherSort,
      showDetailModal,
      detailStudent,
      detailScores,
      detailRadarCanvas,
      classSubjectCanvas,
      classScoreCanvas,
      teacherScoreCanvas,
      teacherRateCanvas,
      viewStudentDetail,
      closeDetailModal,
      refreshData,
      changeStudentPage,
      changeStudentPageSize,
      changeClassPage,
      changeClassPageSize,
      changeTeacherPage,
      changeTeacherPageSize,
      changeBiasPage,
      changeBiasPageSize,
      sortTeacherTable
    };
  }
};
</script>

<style scoped>
.data-analysis-page {
  padding: 20px;
  min-height: 100vh;
  background: #f5f7fa;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 28px;
  margin-bottom: 8px;
}

.page-header p {
  color: #666;
}

.analysis-section {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f0f0f0;
}

.section-header h2 {
  font-size: 20px;
  margin: 0;
}

.section-desc {
  font-size: 14px;
  color: #666;
}

.filter-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}

.filter-select {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
}

.search-input {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  width: 200px;
}

.analysis-table {
  width: 100%;
  border-collapse: collapse;
}

.analysis-table th,
.analysis-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.analysis-table th {
  background: #f8fafc;
  font-weight: 600;
}

.rank-badge {
  background: #e0e7ff;
  color: #4338ca;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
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

.badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.badge.good {
  background: #dcfce7;
  color: #166534;
}

.badge.bad {
  background: #fee2e2;
  color: #991b1b;
}

.badge.subject {
  background: #dbeafe;
  color: #1d4ed8;
}

.rate-badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.rate-badge.high {
  background: #dcfce7;
  color: #166534;
}

.rate-badge.medium {
  background: #fef3c7;
  color: #b45309;
}

.warning-badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.warning-badge.normal {
  background: #dcfce7;
  color: #166534;
}

.warning-badge.注意 {
  background: #fef3c7;
  color: #b45309;
}

.warning-badge.警告 {
  background: #fef3c7;
  color: #b45309;
}

.warning-badge.严重 {
  background: #fee2e2;
  color: #991b1b;
}

.subject-scores {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.subject-score {
  padding: 4px 8px;
  background: #f1f5f9;
  border-radius: 4px;
  font-size: 12px;
}

.subject-score.bias {
  background: #fee2e2;
  color: #991b1b;
}

.detail-btn,
.suggest-btn {
  padding: 4px 12px;
  background: #409eff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
}

.suggest-btn {
  background: #667eea;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.chart-box {
  background: #f8fafc;
  border-radius: 8px;
  padding: 16px;
}

.chart-box h3 {
  font-size: 14px;
  margin-bottom: 12px;
}

.chart-wrapper {
  height: 200px;
}

@media (max-width: 1024px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
}

.sortable {
  cursor: pointer;
  user-select: none;
}

.sortable:hover {
  background: #f1f5f9;
}

.sortable span {
  margin-left: 4px;
  color: #64748b;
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
  cursor: pointer;
}

.pagination-btn {
  padding: 6px 16px;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  background: white;
  color: #475569;
  cursor: pointer;
  font-size: 13px;
  transition: all 0.2s;
}

.pagination-btn:hover:not(:disabled) {
  background: #f1f5f9;
  color: #1e293b;
}

.pagination-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.pagination-numbers {
  display: flex;
  align-items: center;
  gap: 4px;
}

.page-number {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
  color: #64748b;
  transition: all 0.2s;
}

.page-number:hover {
  background: #f1f5f9;
  color: #1e293b;
}

.page-number.active {
  background: #409eff;
  color: white;
}

/* 弹窗样式 */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  overflow-y: auto;
}

.modal-content {
  background: white;
  border-radius: 12px;
  width: 90%;
  max-width: 900px;
  max-height: 90vh;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.modal-header h3 {
  margin: 0;
  font-size: 18px;
}

.modal-close {
  width: 32px;
  height: 32px;
  border: none;
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border-radius: 50%;
  font-size: 24px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.modal-close:hover {
  background: rgba(255, 255, 255, 0.3);
}

.modal-body {
  padding: 24px;
  max-height: calc(90vh - 60px);
  overflow-y: auto;
}

.detail-section {
  margin-bottom: 24px;
}

.detail-section h4 {
  margin: 0 0 12px 0;
  padding-bottom: 8px;
  border-bottom: 2px solid #e2e8f0;
  color: #334155;
  font-size: 16px;
}

.info-table {
  width: 100%;
  border-collapse: collapse;
}

.info-table tr {
  border-bottom: 1px solid #f1f5f9;
}

.info-table td {
  padding: 10px 12px;
}

.info-table .label {
  font-weight: 600;
  color: #64748b;
  width: 25%;
  background: #f8fafc;
}

.scores-table {
  width: 100%;
  border-collapse: collapse;
}

.scores-table th,
.scores-table td {
  padding: 10px 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.scores-table th {
  background: #f1f5f9;
  font-weight: 600;
  color: #475569;
}

.scores-table tbody tr:hover {
  background: #f8fafc;
}

.radar-chart-wrapper {
  height: 350px;
  background: #f8fafc;
  border-radius: 8px;
  padding: 16px;
}
</style>