<template>
  <div class="admin-student-management">
    <div class="dashboard-header">
      <h1>📚 学生基础信息管理</h1>
      <p>管理学生的固定基本信息（学号、姓名、性别等）</p>
    </div>

    <div class="management-container">
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">👥</div>
          <div class="stat-content">
            <div class="stat-value">{{ students.length }}</div>
            <div class="stat-label">总学生数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🔬</div>
          <div class="stat-content">
            <div class="stat-value">{{ scienceCount }}</div>
            <div class="stat-label">理科人数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📚</div>
          <div class="stat-content">
            <div class="stat-value">{{ artsCount }}</div>
            <div class="stat-label">文科人数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">✅</div>
          <div class="stat-content">
            <div class="stat-value">{{ activeCount }}</div>
            <div class="stat-label">在读人数</div>
          </div>
        </div>
      </div>

      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            placeholder="搜索学生姓名或学号" 
            v-model="searchKeyword"
            @input="filterStudents"
          >
          <button class="search-btn">🔍</button>
        </div>
        <div class="filter-row">
          <div class="filter-item">
            <label for="grade">年级：</label>
            <select id="grade" v-model="filters.grade" @change="filterStudents">
              <option value="">全部年级</option>
              <option value="高一">高一</option>
              <option value="高二">高二</option>
              <option value="高三">高三</option>
              <option value="毕业">毕业</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="status">状态：</label>
            <select id="status" v-model="filters.status" @change="filterStudents">
              <option value="">全部状态</option>
              <option value="在读">在读</option>
              <option value="毕业">毕业</option>
            </select>
          </div>
        </div>
      </div>

      <div class="action-buttons">
        <button class="btn-primary" @click="addStudent">
          <span class="btn-icon">+</span>
          添加学生
        </button>
        <button class="btn-secondary" @click="importStudents">
          <span class="btn-icon">📥</span>
          导入学生
        </button>
        <button class="btn-secondary" @click="exportStudents">
          <span class="btn-icon">📤</span>
          导出学生
        </button>
        
        <button class="btn-danger" @click="batchDelete" :disabled="selectedStudents.length === 0">
          <span class="btn-icon">🗑️</span>
          批量删除 ({{ selectedStudents.length }})
        </button>
      </div>

      <div class="table-section">
        <table class="student-table">
          <thead>
            <tr>
              <th>
                <input type="checkbox" v-model="selectAll" @change="selectAllStudents">
              </th>
              <th>学号</th>
              <th>姓名</th>
              <th>班级方向</th>
              <th>入学日期</th>
              <th>毕业日期</th>
              <th>年级</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(student, index) in paginatedStudents" :key="student.student_id">
              <td>
                <input 
                  type="checkbox" 
                  v-model="selectedStudents" 
                  :value="student"
                  @change="updateSelectAll"
                >
              </td>
              <td>{{ student.student_no }}</td>
              <td>{{ student.name }}</td>
              <td>{{ student.track === '理科' ? '🔬' : '📚' }} {{ student.track }}</td>
              <td>{{ student.enrollment_date ? student.enrollment_date : '-' }}</td>
              <td>{{ student.graduation_date ? student.graduation_date : '-' }}</td>
              <td>
                <span :class="['grade-tag', student.grade]">
                  {{ student.grade }}
                </span>
              </td>
              <td>
                <span :class="['status-tag', student.status]">
                  {{ student.status === '在读' ? '✅' : '🎓' }}
                  {{ student.status }}
                </span>
              </td>
              <td>
                <button class="edit-btn" @click="editStudent(student)">✏️ 编辑</button>
                <button class="delete-btn" @click="deleteStudent(student)">🗑️ 删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredStudents.length === 0" class="no-data">
          <div class="no-data-icon">👥</div>
          <p>暂无学生数据</p>
        </div>
      </div>

      <div class="pagination">
        <button 
          class="page-btn" 
          :disabled="currentPage === 1"
          @click="currentPage--"
        >
          ← 上一页
        </button>
        <div class="page-info">
          <span>第 {{ currentPage }} / {{ totalPages }} 页</span>
          <span class="total-count">共 {{ filteredStudents.length }} 条记录</span>
        </div>
        <div class="page-jump">
          <input 
            type="number" 
            v-model="jumpPage" 
            min="1" 
            :max="totalPages"
            placeholder="页码"
            @keyup.enter="jumpToPage"
            class="jump-input"
          >
          <button class="jump-btn" @click="jumpToPage">跳转</button>
        </div>
        <button 
          class="page-btn" 
          :disabled="currentPage === totalPages"
          @click="currentPage++"
        >
          下一页 →
        </button>
      </div>
    </div>

    <div v-if="editingStudent" class="modal">
      <div class="modal-content">
        <div class="modal-header">
          <h2>{{ editingStudent.student_id ? '✏️ 编辑学生信息' : '➕ 添加学生' }}</h2>
          <button class="modal-close" @click="closeModal">✕</button>
        </div>
        <form @submit.prevent="saveStudent" class="student-form">
          <div class="form-section">
            <h3>基本信息</h3>
            <div class="form-row">
              <div class="form-item">
                <label for="studentNo">学号 <span class="required">*</span></label>
                <input type="text" id="studentNo" v-model="editingStudent.student_no" :disabled="editingStudent.student_id" required>
              </div>
              <div class="form-item">
                <label for="studentName">姓名 <span class="required">*</span></label>
                <input type="text" id="studentName" v-model="editingStudent.name" required>
              </div>
            </div>
            <div class="form-row">
              <div class="form-item">
                <label for="track">班级方向 <span class="required">*</span></label>
                <select id="track" v-model="editingStudent.track" required>
                  <option value="">请选择</option>
                  <option value="理科">理科</option>
                  <option value="文科">文科</option>
                </select>
              </div>
              <div class="form-item">
                <label for="grade">年级 <span class="required">*</span></label>
                <select id="grade" v-model="editingStudent.grade" required>
                  <option value="">请选择</option>
                  <option value="高一">高一</option>
                  <option value="高二">高二</option>
                  <option value="高三">高三</option>
                  <option value="毕业">毕业</option>
                </select>
              </div>
            </div>
            <div class="form-row">
              <div class="form-item">
                <label for="enrollmentDate">入学日期 <span class="required">*</span></label>
                <input type="date" id="enrollmentDate" v-model="editingStudent.enrollment_date" required>
              </div>
              <div class="form-item">
                <label for="graduationDate">毕业日期</label>
                <input type="date" id="graduationDate" v-model="editingStudent.graduation_date">
              </div>
            </div>
          </div>

          <div class="form-section">
            <h3>状态信息</h3>
            <div class="form-row">
              <div class="form-item">
                <label for="status">状态 <span class="required">*</span></label>
                <select id="status" v-model="editingStudent.status" required>
                  <option value="在读">在读</option>
                  <option value="毕业">毕业</option>
                </select>
              </div>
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
import axios from 'axios';

export default {
  name: 'AdminStudentManagement',
  data() {
    return {
      students: [],
      searchKeyword: '',
      filters: {
        status: '',
        grade: ''
      },
      selectedStudents: [],
      selectAll: false,
      currentPage: 1,
      pageSize: 10,
      jumpPage: '',
      editingStudent: null
    };
  },
  computed: {
    filteredStudents() {
      let result = [...this.students];
      
      if (this.searchKeyword) {
        const keyword = this.searchKeyword.toLowerCase();
        result = result.filter(student => 
          student.name.toLowerCase().includes(keyword) || 
          student.student_no.toLowerCase().includes(keyword)
        );
      }
      
      if (this.filters.status) {
        result = result.filter(student => student.status === this.filters.status);
      }
      
      if (this.filters.grade) {
        result = result.filter(student => student.grade === this.filters.grade);
      }
      
      return result;
    },
    paginatedStudents() {
      const start = (this.currentPage - 1) * this.pageSize;
      const end = start + this.pageSize;
      return this.filteredStudents.slice(start, end);
    },
    totalPages() {
      return Math.ceil(this.filteredStudents.length / this.pageSize) || 1;
    },
    scienceCount() {
      return this.students.filter(s => s.track === '理科').length;
    },
    artsCount() {
      return this.students.filter(s => s.track === '文科').length;
    },
    activeCount() {
      return this.students.filter(s => s.status === '在读').length;
    }
  },
  mounted() {
    this.loadData();
  },
  methods: {
    loadData() {
      // 从后端API加载所有数据
      console.log('开始加载学生数据...');
      axios.get('/api/admin/students?limit=2000')
        .then(response => {
          console.log('API响应:', response);
          console.log('响应数据:', response.data);
          if (response.data && response.data.success) {
            this.students = response.data.students;
            console.log('学生数据加载成功，共', this.students.length, '条');
          }
        })
        .catch(error => {
          console.error('加载学生数据失败:', error);
        });
    },
    generateMockStudents() {
      const grades = ['高一', '高二', '高三', '毕业'];
      const tracks = ['理科', '文科'];
      const firstNames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄'];
      const lastNames = ['伟', '强', '磊', '洋', '勇', '杰', '涛', '明', '芳', '娜', '静', '丽'];
      const students = [];
      
      let id = 1;
      for (const grade of grades) {
        const count = grade === '毕业' ? 100 : 300;
        for (let i = 0; i < count; i++) {
          const gradeCode = grade === '高一' ? '2026' : grade === '高二' ? '2025' : grade === '高三' ? '2024' : '2021';
          students.push({
            student_id: id++,
            student_no: `${gradeCode}${String(i + 1).padStart(3, '0')}`,
            name: firstNames[Math.floor(Math.random() * firstNames.length)] + 
                  lastNames[Math.floor(Math.random() * lastNames.length)],
            track: tracks[Math.floor(Math.random() * tracks.length)],
            grade: grade,
            status: grade === '毕业' ? '毕业' : '在读',
            enrollment_date: `${parseInt(gradeCode)}-09-01`,
            graduation_date: grade === '毕业' ? `${parseInt(gradeCode) + 3}-06-30` : null
          });
        }
      }
      return students;
    },
    filterStudents() {
      this.currentPage = 1;
    },
    selectAllStudents() {
      if (this.selectAll) {
        this.selectedStudents = [...this.paginatedStudents];
      } else {
        this.selectedStudents = [];
      }
    },
    updateSelectAll() {
      this.selectAll = this.paginatedStudents.length > 0 && 
                       this.paginatedStudents.every(s => this.selectedStudents.includes(s));
    },
    addStudent() {
      const currentYear = new Date().getFullYear();
      this.editingStudent = {
        student_id: null,
        student_no: '',
        name: '',
        track: '理科',
        grade: '高一',
        status: '在读',
        enrollment_date: `${currentYear}-09-01`,
        graduation_date: ''
      };
    },
    editStudent(student) {
      this.editingStudent = { ...student };
    },
    closeModal() {
      this.editingStudent = null;
    },
    async saveStudent() {
      if (this.editingStudent.student_id) {
        // 编辑学生 - 调用PUT API
        try {
          const response = await axios.put(`/api/admin/students/${this.editingStudent.student_id}`, {
            name: this.editingStudent.name,
            track: this.editingStudent.track
          });
          if (response.data.success) {
            const index = this.students.findIndex(s => s.student_id === this.editingStudent.student_id);
            if (index !== -1) {
              this.students[index] = { ...this.editingStudent };
            }
            alert('学生信息更新成功');
          } else {
            alert('更新失败: ' + response.data.message);
          }
        } catch (error) {
          console.error('更新学生失败:', error);
          alert('更新失败，请重试');
        }
      } else {
        // 添加学生 - 调用POST API
        try {
          const response = await axios.post('/api/admin/students', {
            name: this.editingStudent.name,
            student_no: this.editingStudent.student_no,
            track: this.editingStudent.track
          });
          if (response.data.success) {
            // 重新加载数据以获取新学生的ID
            await this.loadData();
            alert('学生添加成功');
          } else {
            alert('添加失败: ' + response.data.message);
          }
        } catch (error) {
          console.error('添加学生失败:', error);
          alert('添加失败，请重试');
        }
      }
      this.editingStudent = null;
    },
    async deleteStudent(student) {
      if (confirm(`确定要删除学生 ${student.name} 吗？`)) {
        try {
          const response = await axios.delete(`/api/admin/students/${student.student_id}`);
          if (response.data.success) {
            const index = this.students.findIndex(s => s.student_id === student.student_id);
            if (index !== -1) {
              this.students.splice(index, 1);
            }
            alert('删除成功');
          } else {
            alert('删除失败: ' + response.data.message);
          }
        } catch (error) {
          console.error('删除学生失败:', error);
          alert('删除失败，请重试');
        }
      }
    },
    async batchDelete() {
      if (confirm(`确定要删除选中的 ${this.selectedStudents.length} 名学生吗？`)) {
        try {
          // 逐个删除
          for (const student of this.selectedStudents) {
            await axios.delete(`/api/admin/students/${student.student_id}`);
          }
          const ids = this.selectedStudents.map(s => s.student_id);
          this.students = this.students.filter(s => !ids.includes(s.student_id));
          this.selectedStudents = [];
          this.selectAll = false;
          alert('批量删除成功');
        } catch (error) {
          console.error('批量删除失败:', error);
          alert('批量删除失败，请重试');
        }
      }
    },
    importStudents() {
      const input = document.createElement('input');
      input.type = 'file';
      input.accept = '.csv';
      input.onchange = (e) => {
        const file = e.target.files[0];
        if (file) {
          const reader = new FileReader();
          reader.onload = (event) => {
            const content = event.target.result;
            const rows = content.split('\n').filter(row => row.trim());
            const importedStudents = [];
            let maxId = this.students.length > 0 ? Math.max(...this.students.map(s => s.student_id)) : 0;
            
            for (let i = 1; i < rows.length; i++) {
              const columns = rows[i].split(',');
              if (columns.length >= 4) {
                importedStudents.push({
                  student_id: ++maxId,
                  student_no: columns[0]?.trim() || '',
                  name: columns[1]?.trim() || '',
                  track: columns[2]?.trim() || '理科',
                  grade: columns[3]?.trim() || '高一',
                  status: columns[4]?.trim() || '在读',
                  enrollment_date: columns[5]?.trim() || '',
                  graduation_date: columns[6]?.trim() || ''
                });
              }
            }
            
            if (importedStudents.length > 0) {
              this.students.push(...importedStudents);
              alert(`成功导入 ${importedStudents.length} 名学生`);
            } else {
              alert('未找到有效数据');
            }
          };
          reader.readAsText(file);
        }
      };
      input.click();
    },
    exportStudents() {
      const headers = ['学号', '姓名', '班级方向', '年级', '状态', '入学日期', '毕业日期'];
      const rows = this.filteredStudents.map(student => [
        student.student_no,
        student.name,
        student.track,
        student.grade,
        student.status,
        student.enrollment_date || '',
        student.graduation_date || ''
      ]);
      
      const csvContent = [headers, ...rows].map(row => row.join(',')).join('\n');
      const blob = new Blob(['\uFEFF' + csvContent], { type: 'text/csv;charset=utf-8;' });
      const link = document.createElement('a');
      const url = URL.createObjectURL(blob);
      link.setAttribute('href', url);
      link.setAttribute('download', `学生数据_${new Date().toLocaleDateString()}.csv`);
      link.style.visibility = 'hidden';
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    },
    jumpToPage() {
      const page = parseInt(this.jumpPage);
      if (page && page >= 1 && page <= this.totalPages) {
        this.currentPage = page;
      } else {
        alert(`请输入有效页码（1-${this.totalPages}）`);
      }
      this.jumpPage = '';
    }
  }
};
</script>

<style scoped>
.admin-student-management {
  padding: 20px;
  min-height: 100vh;
  background: #f5f7fa;
}

.dashboard-header {
  margin-bottom: 24px;
}

.dashboard-header h1 {
  font-size: 24px;
  color: #333;
  margin: 0 0 8px 0;
}

.dashboard-header p {
  color: #666;
  margin: 0;
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.stat-icon {
  font-size: 36px;
  width: 50px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
}

.stat-content {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 14px;
  color: #666;
}

.management-container {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.search-filter-section {
  margin-bottom: 20px;
}

.search-bar {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
}

.search-bar input {
  flex: 1;
  padding: 12px 16px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
}

.search-btn {
  padding: 12px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 8px;
  color: #fff;
  font-size: 16px;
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
  color: #333;
}

.filter-item select {
  padding: 8px 12px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
}

.action-buttons {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.btn-primary, .btn-secondary, .btn-danger {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.btn-secondary {
  background: #f0f0f0;
  color: #333;
}

.btn-danger {
  background: #ff4d4f;
  color: #fff;
}

.btn-danger:disabled {
  background: #ffccc7;
  cursor: not-allowed;
}

.btn-icon {
  font-size: 14px;
}

.table-section {
  overflow-x: auto;
}

.student-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.student-table th, .student-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #f0f0f0;
}

.student-table th {
  background: #fafafa;
  font-weight: 600;
  color: #333;
}

.student-table tbody tr:hover {
  background: #f9f9f9;
}

.status-tag {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
}

.status-tag.在读 {
  background: #f6ffed;
  color: #52c41a;
}

.status-tag.休学 {
  background: #fff7e6;
  color: #fa8c16;
}

.status-tag.退学 {
  background: #fff1f0;
  color: #ff4d4f;
}

.grade-tag {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.grade-tag.高一 {
  background: #e6f7ff;
  color: #1890ff;
}

.grade-tag.高二 {
  background: #f6ffed;
  color: #52c41a;
}

.grade-tag.高三 {
  background: #fff7e6;
  color: #fa8c16;
}

.grade-tag.毕业 {
  background: #f5f5f5;
  color: #666;
}

.edit-btn, .delete-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
  margin-right: 6px;
}

.edit-btn {
  background: #e6f7ff;
  color: #1890ff;
}

.delete-btn {
  background: #fff1f0;
  color: #ff4d4f;
}

.no-data {
  text-align: center;
  padding: 40px;
  color: #999;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 12px;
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
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  background: #fff;
  cursor: pointer;
}

.page-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.page-info {
  font-size: 14px;
  color: #666;
}

.page-jump {
  display: flex;
  align-items: center;
  gap: 8px;
}

.jump-input {
  width: 60px;
  padding: 6px 8px;
  border: 1px solid #e0e0e0;
  border-radius: 4px;
  font-size: 14px;
  text-align: center;
}

.jump-btn {
  padding: 6px 12px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
}

.total-count {
  margin-left: 12px;
  color: #999;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: #fff;
  border-radius: 12px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 24px;
  border-bottom: 1px solid #f0f0f0;
}

.modal-header h2 {
  margin: 0;
  font-size: 18px;
}

.modal-close {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: #999;
}

.student-form {
  padding: 24px;
}

.form-section {
  margin-bottom: 24px;
}

.form-section h3 {
  font-size: 14px;
  color: #333;
  margin: 0 0 16px 0;
  padding-bottom: 8px;
  border-bottom: 1px solid #f0f0f0;
}

.form-row {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
  margin-bottom: 16px;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-item label {
  font-size: 14px;
  color: #333;
}

.required {
  color: #ff4d4f;
}

.form-item input, .form-item select {
  padding: 10px 12px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid #f0f0f0;
}
</style>