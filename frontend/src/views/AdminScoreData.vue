<template>
  <div class="admin-score-data">
    <div class="dashboard-header">
      <h1>📊 成绩管理</h1>
      <p>管理学生成绩数据，支持批量导入、统计分析</p>
    </div>

    <div class="score-container">
      <!-- 统计卡片 -->
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">📝</div>
          <div class="stat-content">
            <div class="stat-value">{{ totalScoreCount }}</div>
            <div class="stat-label">成绩记录数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏆</div>
          <div class="stat-content">
            <div class="stat-value">{{ excellentCount }}</div>
            <div class="stat-label">优秀人数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📈</div>
          <div class="stat-content">
            <div class="stat-value">{{ avgScore.toFixed(1) }}</div>
            <div class="stat-label">平均分</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">⚠️</div>
          <div class="stat-content">
            <div class="stat-value">{{ failedCount }}</div>
            <div class="stat-label">不及格人数</div>
          </div>
        </div>
      </div>

      <!-- 搜索和筛选 -->
      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            placeholder="搜索学生姓名或学号" 
            v-model="searchKeyword"
            @input="filterScores"
          >
          <button class="search-btn">🔍</button>
        </div>
        <div class="filter-row">
          <div class="filter-item">
            <label for="semester">学期：</label>
            <select id="semester" v-model="filters.semester" @change="filterScores">
              <option value="">全部学期</option>
              <option value="高一上">高一上</option>
              <option value="高一下">高一下</option>
              <option value="高二上">高二上</option>
              <option value="高二下">高二下</option>
              <option value="高三上">高三上</option>
              <option value="高三下">高三下</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="grade">年级：</label>
            <select id="grade" v-model="filters.grade" @change="filterScores">
              <option value="">全部年级</option>
              <option value="高一">高一</option>
              <option value="高二">高二</option>
              <option value="高三">高三</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="class">班级：</label>
            <select id="class" v-model="filters.class" @change="filterScores">
              <option value="">全部班级</option>
              <option v-for="cls in classOptions" :key="cls" :value="cls">{{ cls }}</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="subject">科目：</label>
            <select id="subject" v-model="filters.subject" @change="filterScores">
              <option value="">全部科目</option>
              <option value="语文">语文</option>
              <option value="数学">数学</option>
              <option value="英语">英语</option>
              <option value="物理">物理</option>
              <option value="化学">化学</option>
              <option value="生物">生物</option>
              <option value="历史">历史</option>
              <option value="地理">地理</option>
              <option value="政治">政治</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="level">等级：</label>
            <select id="level" v-model="filters.level" @change="filterScores">
              <option value="">全部等级</option>
              <option value="优秀">优秀</option>
              <option value="良好">良好</option>
              <option value="中等">中等</option>
              <option value="及格">及格</option>
              <option value="不及格">不及格</option>
            </select>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <button class="btn-primary" @click="addScore">➕ 添加成绩</button>
        <button class="btn-secondary" @click="importScores">📥 导入成绩</button>
        <button class="btn-secondary" @click="exportScores">📤 导出成绩</button>
        <button class="btn-danger" @click="batchDelete" :disabled="selectedScores.length === 0">🗑️ 批量删除</button>
        <button class="btn-secondary" @click="refreshScores">🔄 刷新</button>
      </div>

      <!-- 成绩表格 -->
      <div class="table-section">
        <table class="score-table">
          <thead>
            <tr>
              <th>
                <input type="checkbox" v-model="selectAll" @change="toggleSelectAll">
              </th>
              <th>学号</th>
              <th>学生姓名</th>
              <th>学期</th>
              <th>年级</th>
              <th>班级</th>
              <th>科目</th>
              <th>满分</th>
              <th>成绩</th>
              <th>等级</th>
              <th>任课教师</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(score, index) in paginatedScores" :key="score.id">
              <td>
                <input 
                  type="checkbox" 
                  v-model="selectedScores" 
                  :value="score.id"
                  @change="updateSelectAll"
                >
              </td>
              <td>{{ score.student_id }}</td>
              <td>{{ score.student_name }}</td>
              <td><span class="semester-tag">{{ score.semester }}</span></td>
              <td>{{ score.grade }}</td>
              <td>{{ score.class }}</td>
              <td>{{ score.subject }}</td>
              <td>{{ score.full_score }}</td>
              <td>{{ score.score }}</td>
              <td :class="['level-tag', getLevelClass(score.level)]">{{ score.level }}</td>
              <td>{{ score.teacher_name }}</td>
              <td>
                <button class="edit-btn" @click="editScore(score)">编辑</button>
                <button class="delete-btn" @click="deleteScore(score)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredScores.length === 0" class="no-data">
          <div class="no-data-icon">📊</div>
          <p>暂无成绩数据</p>
        </div>
      </div>

      <!-- 分页 -->
      <div class="pagination">
        <button 
          class="page-btn" 
          :disabled="currentPage === 1"
          @click="prevPage"
        >
          ← 上一页
        </button>
        <span class="page-info">
          第 {{ currentPage }} / {{ totalPages }} 页，共 {{ filteredScores.length }} 条记录
        </span>
        <button 
          class="page-btn" 
          :disabled="currentPage === totalPages"
          @click="nextPage"
        >
          下一页 →
        </button>
      </div>
    </div>

    <!-- 成绩编辑模态框 -->
    <div v-if="showModal" class="modal">
      <div class="modal-content">
        <h2>{{ editingScore.id ? '编辑成绩' : '添加成绩' }}</h2>
        <form @submit.prevent="saveScore">
          <div class="form-row">
            <div class="form-item">
              <label for="studentId">学号：</label>
              <input type="text" id="studentId" v-model="editingScore.student_id" required>
            </div>
            <div class="form-item">
              <label for="studentName">学生姓名：</label>
              <input type="text" id="studentName" v-model="editingScore.student_name" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="semester">学期：</label>
              <select id="semester" v-model="editingScore.semester" required>
                <option value="">请选择学期</option>
                <option value="高一上">高一上</option>
                <option value="高一下">高一下</option>
                <option value="高二上">高二上</option>
                <option value="高二下">高二下</option>
                <option value="高三上">高三上</option>
                <option value="高三下">高三下</option>
              </select>
            </div>
            <div class="form-item">
              <label for="grade">年级：</label>
              <select id="grade" v-model="editingScore.grade" required>
                <option value="">请选择年级</option>
                <option value="高一">高一</option>
                <option value="高二">高二</option>
                <option value="高三">高三</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="class">班级：</label>
              <input type="text" id="class" v-model="editingScore.class" required>
            </div>
            <div class="form-item">
              <label for="subject">科目：</label>
              <select id="subject" v-model="editingScore.subject" required>
                <option value="">请选择科目</option>
                <option value="语文">语文</option>
                <option value="数学">数学</option>
                <option value="英语">英语</option>
                <option value="物理">物理</option>
                <option value="化学">化学</option>
                <option value="生物">生物</option>
                <option value="历史">历史</option>
                <option value="地理">地理</option>
                <option value="政治">政治</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="fullScore">满分：</label>
              <input type="number" id="fullScore" v-model.number="editingScore.full_score" min="1" required>
            </div>
            <div class="form-item">
              <label for="score">成绩：</label>
              <input type="number" id="score" v-model.number="editingScore.score" min="0" :max="editingScore.full_score" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="teacherName">任课教师：</label>
              <input type="text" id="teacherName" v-model="editingScore.teacher_name" readonly class="readonly-input">
              <button type="button" class="btn-refresh-teacher" @click="refreshTeacherName">🔄 刷新</button>
            </div>
          </div>
          <div class="modal-actions">
            <button type="button" class="btn-secondary" @click="closeModal">取消</button>
            <button type="submit" class="btn-primary">保存</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { generateScores, calculateGrade, getClasses, generateTeacherSemesterRecords } from '../data/mockData';

export default {
  name: 'AdminScoreData',
  data() {
    return {
      scores: [],
      teacherSemesterRecords: [],
      searchKeyword: '',
      filters: {
        semester: '',
        grade: '',
        class: '',
        subject: '',
        level: ''
      },
      selectedScores: [],
      selectAll: false,
      currentPage: 1,
      pageSize: 10,
      showModal: false,
      editingScore: {
        id: null,
        student_id: '',
        student_name: '',
        semester: '',
        grade: '',
        class: '',
        subject: '',
        score: 0,
        full_score: 100,
        teacher_id: '',
        teacher_name: '',
        level: ''
      },
      classOptions: []
    };
  },
  computed: {
    filteredScores() {
      let result = [...this.scores];
      
      if (this.searchKeyword) {
        const keyword = this.searchKeyword.toLowerCase();
        result = result.filter(score => 
          score.student_name.toLowerCase().includes(keyword) || 
          score.student_id.toLowerCase().includes(keyword)
        );
      }
      
      if (this.filters.semester) {
        result = result.filter(score => score.semester === this.filters.semester);
      }
      
      if (this.filters.grade) {
        result = result.filter(score => score.grade === this.filters.grade);
      }
      
      if (this.filters.class) {
        result = result.filter(score => score.class === this.filters.class);
      }
      
      if (this.filters.subject) {
        result = result.filter(score => score.subject === this.filters.subject);
      }
      
      if (this.filters.level) {
        result = result.filter(score => score.level === this.filters.level);
      }
      
      return result;
    },
    paginatedScores() {
      const start = (this.currentPage - 1) * this.pageSize;
      const end = start + this.pageSize;
      return this.filteredScores.slice(start, end);
    },
    totalPages() {
      return Math.ceil(this.filteredScores.length / this.pageSize) || 1;
    },
    totalScoreCount() {
      return this.scores.length;
    },
    excellentCount() {
      return this.scores.filter(s => s.level === '优秀').length;
    },
    failedCount() {
      return this.scores.filter(s => s.level === '不及格').length;
    },
    avgScore() {
      if (this.scores.length === 0) return 0;
      const validScores = this.scores.filter(s => s.full_score > 0);
      if (validScores.length === 0) return 0;
      return validScores.reduce((sum, s) => sum + (s.score / s.full_score) * 100, 0) / validScores.length;
    }
  },
  mounted() {
    this.loadMockData();
    this.loadClassOptions();
    this.loadTeacherSemesterRecords();
  },
  methods: {
    loadMockData() {
      const rawScores = generateScores();
      this.scores = rawScores.map(s => ({
        ...s,
        level: calculateGrade(s.score, s.full_score)
      }));
    },
    loadClassOptions() {
      const classes = getClasses();
      this.classOptions = classes.map(c => c.name.replace(/班$/, '') + '班');
    },
    loadTeacherSemesterRecords() {
      this.teacherSemesterRecords = generateTeacherSemesterRecords();
    },
    getTeacherByClassAndSubject(semester, className, subject) {
      const record = this.teacherSemesterRecords.find(
        r => r.semester === semester && 
             r.class_name === className && 
             r.subject === subject
      );
      return record ? record.teacher_name : '未知';
    },
    filterScores() {
      this.currentPage = 1;
    },
    toggleSelectAll() {
      if (this.selectAll) {
        this.selectedScores = this.paginatedScores.map(s => s.id);
      } else {
        this.selectedScores = [];
      }
    },
    updateSelectAll() {
      this.selectAll = this.selectedScores.length === this.paginatedScores.length;
    },
    prevPage() {
      if (this.currentPage > 1) {
        this.currentPage--;
      }
    },
    nextPage() {
      if (this.currentPage < this.totalPages) {
        this.currentPage++;
      }
    },
    getLevelClass(level) {
      switch(level) {
        case '优秀': return 'level-excellent';
        case '良好': return 'level-good';
        case '中等': return 'level-medium';
        case '及格': return 'level-pass';
        case '不及格': return 'level-fail';
        default: return '';
      }
    },
    addScore() {
      this.editingScore = {
        id: null,
        student_id: '',
        student_name: '',
        semester: '',
        grade: '',
        class: '',
        subject: '',
        score: 0,
        full_score: 100,
        teacher_id: '',
        teacher_name: '',
        level: ''
      };
      this.showModal = true;
    },
    editScore(score) {
      this.editingScore = { ...score };
      this.showModal = true;
    },
    closeModal() {
      this.showModal = false;
      this.editingScore = {
        id: null,
        student_id: '',
        student_name: '',
        semester: '',
        grade: '',
        class: '',
        subject: '',
        score: 0,
        full_score: 100,
        teacher_id: '',
        teacher_name: '',
        level: ''
      };
    },
    refreshTeacherName() {
      if (this.editingScore.semester && this.editingScore.class && this.editingScore.subject) {
        const fullClassName = this.editingScore.grade + this.editingScore.class;
        this.editingScore.teacher_name = this.getTeacherByClassAndSubject(
          this.editingScore.semester, 
          fullClassName, 
          this.editingScore.subject
        );
      }
    },
    saveScore() {
      if (this.editingScore.semester && this.editingScore.class && this.editingScore.subject) {
        const fullClassName = this.editingScore.grade + this.editingScore.class;
        this.editingScore.teacher_name = this.getTeacherByClassAndSubject(
          this.editingScore.semester, 
          fullClassName, 
          this.editingScore.subject
        );
      }
      
      const level = calculateGrade(this.editingScore.score, this.editingScore.full_score);
      this.editingScore.level = level;
      
      if (this.editingScore.id) {
        const index = this.scores.findIndex(s => s.id === this.editingScore.id);
        if (index !== -1) {
          this.scores[index] = { ...this.editingScore };
        }
      } else {
        this.editingScore.id = this.scores.length + 1;
        this.scores.push({ ...this.editingScore });
      }
      this.closeModal();
    },
    deleteScore(score) {
      if (confirm(`确定要删除 ${score.student_name} 的 ${score.subject} 成绩吗？`)) {
        this.scores = this.scores.filter(s => s.id !== score.id);
      }
    },
    batchDelete() {
      if (confirm(`确定要删除选中的 ${this.selectedScores.length} 条成绩吗？`)) {
        this.scores = this.scores.filter(s => !this.selectedScores.includes(s.id));
        this.selectedScores = [];
        this.selectAll = false;
      }
    },
    importScores() {
      const input = document.createElement('input');
      input.type = 'file';
      input.accept = '.csv,.xlsx,.xls';
      input.onchange = (e) => {
        const file = e.target.files[0];
        if (!file) return;
        
        const reader = new FileReader();
        reader.onload = (event) => {
          try {
            const content = event.target.result;
            const lines = content.split('\n').filter(line => line.trim());
            if (lines.length < 2) {
              alert('文件内容为空或格式不正确');
              return;
            }
            
            const headers = lines[0].split(',').map(h => h.trim());
            const headerIndex = {
              student_id: headers.indexOf('学号'),
              student_name: headers.indexOf('姓名'),
              semester: headers.indexOf('学期'),
              grade: headers.indexOf('年级'),
              class: headers.indexOf('班级'),
              subject: headers.indexOf('科目'),
              full_score: headers.indexOf('满分'),
              score: headers.indexOf('成绩'),
              teacher_name: headers.indexOf('任课教师')
            };
            
            let successCount = 0;
            let failCount = 0;
            
            for (let i = 1; i < lines.length; i++) {
              const values = lines[i].split(',');
              if (values.length < 9) continue;
              
              const studentId = values[headerIndex.student_id]?.trim();
              const studentName = values[headerIndex.student_name]?.trim();
              const semester = values[headerIndex.semester]?.trim();
              const grade = values[headerIndex.grade]?.trim();
              const className = values[headerIndex.class]?.trim();
              const subject = values[headerIndex.subject]?.trim();
              const fullScore = parseFloat(values[headerIndex.full_score]?.trim()) || 100;
              const score = parseFloat(values[headerIndex.score]?.trim());
              const teacherName = values[headerIndex.teacher_name]?.trim();
              
              if (!studentId || !studentName || !semester || !grade || !className || !subject || isNaN(score)) {
                failCount++;
                continue;
              }
              
              const level = calculateGrade(score, fullScore);
              
              const newScore = {
                id: this.scores.length + 1,
                student_id: studentId,
                student_name: studentName,
                semester: semester,
                grade: grade,
                class: className,
                subject: subject,
                full_score: fullScore,
                score: score,
                teacher_name: teacherName || '未知',
                level: level
              };
              
              this.scores.push(newScore);
              successCount++;
            }
            
            alert(`导入完成！成功: ${successCount}条, 失败: ${failCount}条`);
          } catch (error) {
            alert('文件解析失败，请确保文件格式正确');
            console.error(error);
          }
        };
        reader.readAsText(file, 'UTF-8');
      };
      input.click();
    },
    exportScores() {
      const csvContent = [
        ['学号', '姓名', '学期', '年级', '班级', '科目', '满分', '成绩', '等级', '任课教师']
      ].concat(this.scores.map(s => [
        s.student_id,
        s.student_name,
        s.semester,
        s.grade,
        s.class,
        s.subject,
        s.full_score,
        s.score,
        s.level,
        s.teacher_name
      ])).map(row => row.join(',')).join('\n');
      
      const blob = new Blob([`\uFEFF${csvContent}`], { type: 'text/csv;charset=utf-8;' });
      const link = document.createElement('a');
      link.href = URL.createObjectURL(blob);
      link.download = '成绩数据.csv';
      link.click();
    },
    refreshScores() {
      this.loadMockData();
      this.selectedScores = [];
      this.selectAll = false;
      this.currentPage = 1;
    }
  }
};
</script>

<style scoped>
.admin-score-data {
  padding: 20px;
}

.dashboard-header {
  margin-bottom: 20px;
}

.dashboard-header h1 {
  font-size: 24px;
  margin: 0 0 5px 0;
}

.dashboard-header p {
  color: #666;
  margin: 0;
}

.stats-row {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.stat-card {
  background: white;
  border-radius: 8px;
  padding: 15px 20px;
  display: flex;
  align-items: center;
  gap: 15px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  min-width: 150px;
}

.stat-icon {
  font-size: 28px;
}

.stat-content {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 12px;
  color: #666;
}

.score-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.search-filter-section {
  margin-bottom: 20px;
}

.search-bar {
  display: flex;
  gap: 10px;
  margin-bottom: 15px;
}

.search-bar input {
  flex: 1;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.search-btn {
  padding: 10px 20px;
  background: #409eff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.filter-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.filter-item label {
  font-size: 14px;
  color: #666;
}

.filter-item select {
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.action-buttons {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.btn-primary {
  padding: 10px 20px;
  background: #409eff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-secondary {
  padding: 10px 20px;
  background: #67c23a;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-danger {
  padding: 10px 20px;
  background: #f56c6c;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-danger:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.table-section {
  overflow-x: auto;
}

.score-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.score-table th, .score-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.score-table th {
  background: #f5f7fa;
  font-weight: bold;
}

.semester-tag {
  background: #e8f4fd;
  color: #409eff;
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.level-tag {
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.level-excellent {
  background: #e8f5e9;
  color: #67c23a;
}

.level-good {
  background: #e3f2fd;
  color: #409eff;
}

.level-medium {
  background: #fff3e0;
  color: #e6a23c;
}

.level-pass {
  background: #f0f9eb;
  color: #85ce61;
}

.level-fail {
  background: #fef0f0;
  color: #f56c6c;
}

.edit-btn, .delete-btn {
  padding: 5px 10px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  margin-right: 5px;
}

.edit-btn {
  background: #409eff;
  color: white;
}

.delete-btn {
  background: #f56c6c;
  color: white;
}

.no-data {
  text-align: center;
  padding: 40px;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 10px;
}

.no-data p {
  color: #999;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-top: 20px;
}

.page-btn {
  padding: 8px 16px;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
}

.page-btn:disabled {
  background: #f5f5f5;
  cursor: not-allowed;
}

.page-info {
  font-size: 14px;
  color: #666;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  padding: 20px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-content h2 {
  margin: 0 0 20px 0;
}

.form-row {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
  flex-wrap: wrap;
}

.form-item {
  flex: 1;
  min-width: 200px;
}

.form-item label {
  display: block;
  margin-bottom: 5px;
  font-size: 14px;
  color: #666;
}

.form-item input, .form-item select {
    width: 100%;
    padding: 8px;
    border: 1px solid #ddd;
    border-radius: 4px;
    font-size: 14px;
    box-sizing: border-box;
  }
  
  .form-item .readonly-input {
    background: #f5f7fa;
    color: #666;
    cursor: not-allowed;
  }
  
  .btn-refresh-teacher {
    margin-top: 5px;
    padding: 5px 10px;
    background: #409eff;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
  }

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}
</style>
