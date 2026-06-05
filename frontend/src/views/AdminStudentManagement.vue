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
          <div class="stat-icon">👦</div>
          <div class="stat-content">
            <div class="stat-value">{{ maleCount }}</div>
            <div class="stat-label">男生人数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👧</div>
          <div class="stat-content">
            <div class="stat-value">{{ femaleCount }}</div>
            <div class="stat-label">女生人数</div>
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
            <label for="enrollYear">入学年份：</label>
            <select id="enrollYear" v-model="filters.enrollYear" @change="filterStudents">
              <option value="">全部年份</option>
              <option value="2024">2024级</option>
              <option value="2023">2023级</option>
              <option value="2022">2022级</option>
              <option value="2021">2021级</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="status">状态：</label>
            <select id="status" v-model="filters.status" @change="filterStudents">
              <option value="">全部状态</option>
              <option value="在读">在读</option>
              <option value="休学">休学</option>
              <option value="退学">退学</option>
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
              <th>性别</th>
              <th>出生日期</th>
              <th>联系方式</th>
              <th>入学年份</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(student, index) in paginatedStudents" :key="student.id">
              <td>
                <input 
                  type="checkbox" 
                  v-model="selectedStudents" 
                  :value="student"
                  @change="updateSelectAll"
                >
              </td>
              <td>{{ student.student_id }}</td>
              <td>{{ student.name }}</td>
              <td>{{ student.gender === '男' ? '👦' : '👧' }} {{ student.gender }}</td>
              <td>{{ student.birth_date }}</td>
              <td>{{ student.phone }}</td>
              <td>{{ student.enroll_year ? student.enroll_year + '级' : '-' }}</td>
              <td>
                <span :class="['status-tag', student.status]">
                  {{ student.status === '在读' ? '✅' : student.status === '休学' ? '⏸️' : '❌' }}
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
          <h2>{{ editingStudent.id ? '✏️ 编辑学生信息' : '➕ 添加学生' }}</h2>
          <button class="modal-close" @click="closeModal">✕</button>
        </div>
        <form @submit.prevent="saveStudent" class="student-form">
          <div class="form-section">
            <h3>基本信息</h3>
            <div class="form-row">
              <div class="form-item">
                <label for="studentId">学号 <span class="required">*</span></label>
                <input type="text" id="studentId" v-model="editingStudent.student_id" :disabled="editingStudent.id" required>
              </div>
              <div class="form-item">
                <label for="studentName">姓名 <span class="required">*</span></label>
                <input type="text" id="studentName" v-model="editingStudent.name" required>
              </div>
            </div>
            <div class="form-row">
              <div class="form-item">
                <label for="gender">性别 <span class="required">*</span></label>
                <select id="gender" v-model="editingStudent.gender" required>
                  <option value="">请选择</option>
                  <option value="男">男</option>
                  <option value="女">女</option>
                </select>
              </div>
              <div class="form-item">
                <label for="birthDate">出生日期 <span class="required">*</span></label>
                <input type="date" id="birthDate" v-model="editingStudent.birth_date" required>
              </div>
            </div>
            <div class="form-row">
              <div class="form-item">
                <label for="enrollYear">入学年份 <span class="required">*</span></label>
                <select id="enrollYear" v-model="editingStudent.enroll_year" required>
                  <option value="">请选择</option>
                  <option value="2024">2024级</option>
                  <option value="2023">2023级</option>
                  <option value="2022">2022级</option>
                  <option value="2021">2021级</option>
                </select>
              </div>
            </div>
          </div>

          <div class="form-section">
            <h3>联系信息</h3>
            <div class="form-row">
              <div class="form-item">
                <label for="phone">联系电话 <span class="required">*</span></label>
                <input type="tel" id="phone" v-model="editingStudent.phone" required>
              </div>
              <div class="form-item">
                <label for="email">邮箱</label>
                <input type="email" id="email" v-model="editingStudent.email">
              </div>
            </div>
            <div class="form-row">
              <div class="form-item">
                <label for="address">家庭住址</label>
                <input type="text" id="address" v-model="editingStudent.address">
              </div>
              <div class="form-item">
                <label for="status">状态 <span class="required">*</span></label>
                <select id="status" v-model="editingStudent.status" required>
                  <option value="在读">在读</option>
                  <option value="休学">休学</option>
                  <option value="退学">退学</option>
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
import { generateStudents } from '../data/mockData';

export default {
  name: 'AdminStudentManagement',
  data() {
    return {
      students: [],
      searchKeyword: '',
      filters: {
        status: '',
        enrollYear: ''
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
          student.student_id.toLowerCase().includes(keyword)
        );
      }
      
      if (this.filters.status) {
        result = result.filter(student => student.status === this.filters.status);
      }
      
      if (this.filters.enrollYear) {
        result = result.filter(student => student.enroll_year === this.filters.enrollYear);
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
    maleCount() {
      return this.students.filter(s => s.gender === '男').length;
    },
    femaleCount() {
      return this.students.filter(s => s.gender === '女').length;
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
      this.loadMockData();
    },
    loadMockData() {
      this.students = generateStudents(1000);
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
      this.editingStudent = {
        id: null,
        student_id: '',
        name: '',
        gender: '',
        birth_date: '',
        enroll_year: '2024',
        phone: '',
        email: '',
        address: '',
        status: '在读'
      };
    },
    editStudent(student) {
      this.editingStudent = { ...student };
    },
    closeModal() {
      this.editingStudent = null;
    },
    saveStudent() {
      if (this.editingStudent.id) {
        const index = this.students.findIndex(s => s.id === this.editingStudent.id);
        if (index !== -1) {
          this.students[index] = { ...this.editingStudent };
        }
      } else {
        this.editingStudent.id = this.students.length + 1;
        this.students.push({ ...this.editingStudent });
      }
      this.saveData();
      this.editingStudent = null;
    },
    deleteStudent(student) {
      if (confirm(`确定要删除学生 ${student.name} 吗？`)) {
        const index = this.students.findIndex(s => s.id === student.id);
        if (index !== -1) {
          this.students.splice(index, 1);
          this.saveData();
        }
      }
    },
    batchDelete() {
      if (confirm(`确定要删除选中的 ${this.selectedStudents.length} 名学生吗？`)) {
        const ids = this.selectedStudents.map(s => s.id);
        this.students = this.students.filter(s => !ids.includes(s.id));
        this.selectedStudents = [];
        this.selectAll = false;
        this.saveData();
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
            let maxId = this.students.length > 0 ? Math.max(...this.students.map(s => s.id)) : 0;
            let maxStudentId = this.students.length > 0 ? Math.max(...this.students.map(s => parseInt(s.student_id))) : 2024000;
            
            for (let i = 1; i < rows.length; i++) {
              const columns = rows[i].split(',');
              if (columns.length >= 6) {
                importedStudents.push({
                  id: ++maxId,
                  student_id: String(++maxStudentId),
                  name: columns[0]?.trim() || '',
                  gender: columns[1]?.trim() || '',
                  birth_date: columns[2]?.trim() || '',
                  phone: columns[3]?.trim() || '',
                  email: columns[4]?.trim() || '',
                  address: columns[5]?.trim() || '',
                  status: columns[6]?.trim() || '在读'
                });
              }
            }
            
            if (importedStudents.length > 0) {
              this.students.push(...importedStudents);
              this.saveData();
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
      const headers = ['姓名', '性别', '出生日期', '联系电话', '邮箱', '家庭住址', '状态'];
      const rows = this.filteredStudents.map(student => [
        student.name,
        student.gender,
        student.birth_date,
        student.phone,
        student.email,
        student.address,
        student.status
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