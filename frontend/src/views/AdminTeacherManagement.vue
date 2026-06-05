<template>
  <div class="admin-teacher-management">
    <div class="dashboard-header">
      <h1>👨‍🏫 教师管理</h1>
      <p>管理高中教师信息，支持添加、编辑、导入导出</p>
    </div>

    <div class="management-container">
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">👩‍🏫</div>
          <div class="stat-content">
            <div class="stat-value">{{ teachers.length }}</div>
            <div class="stat-label">教师总数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👨‍🦰</div>
          <div class="stat-content">
            <div class="stat-value">{{ maleCount }}</div>
            <div class="stat-label">男教师</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👩‍🦰</div>
          <div class="stat-content">
            <div class="stat-value">{{ femaleCount }}</div>
            <div class="stat-label">女教师</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏆</div>
          <div class="stat-content">
            <div class="stat-value">{{ seniorCount }}</div>
            <div class="stat-label">高级教师</div>
          </div>
        </div>
      </div>

      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            placeholder="搜索姓名或工号..."
            v-model="searchKeyword"
          >
          <button class="search-btn">🔍</button>
        </div>
        <div class="filter-row">
          <select v-model="filterSubject" class="filter-select">
            <option value="">全部科目</option>
            <option v-for="subject in subjects" :key="subject" :value="subject">{{ subject }}</option>
          </select>
          <select v-model="filterTitle" class="filter-select">
            <option value="">全部职称</option>
            <option v-for="title in titles" :key="title" :value="title">{{ title }}</option>
          </select>
          <select v-model="filterGender" class="filter-select">
            <option value="">全部性别</option>
            <option value="男">男</option>
            <option value="女">女</option>
          </select>
          <select v-model="filterStatus" class="filter-select">
            <option value="">全部状态</option>
            <option value="在职">在职</option>
            <option value="离职">离职</option>
          </select>
        </div>
        <div class="action-buttons">
          <button class="btn btn-primary" @click="addTeacher">➕ 添加</button>
          <button class="btn btn-success" @click="importTeachers">📥 导入</button>
          <button class="btn btn-warning" @click="exportTeachers">📤 导出</button>
          <button class="btn btn-gray" @click="refreshTeachers">🔄 刷新</button>
          <button 
            class="btn btn-danger" 
            @click="batchDeleteTeachers" 
            :disabled="selectedTeachers.length === 0"
          >
            🗑️ 批量删除 ({{ selectedTeachers.length }})
          </button>
        </div>
      </div>

      <div class="table-container">
        <table class="data-table">
          <thead>
            <tr>
              <th>
                <input type="checkbox" v-model="selectAll" @change="toggleSelectAll" />
              </th>
              <th>工号</th>
              <th>姓名</th>
              <th>性别</th>
              <th>任教科目</th>
              <th>职称</th>
              <th>联系方式</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="teacher in filteredTeachers" :key="teacher.id">
              <td><input type="checkbox" v-model="selectedTeachers" :value="teacher.id" @change="updateSelectAll" /></td>
              <td>{{ teacher.teacher_id }}</td>
              <td>{{ teacher.name }}</td>
              <td>{{ teacher.gender }}</td>
              <td><span class="badge badge-subject">{{ teacher.subject }}</span></td>
              <td><span class="badge badge-title">{{ teacher.title }}</span></td>
              <td>{{ teacher.phone }}</td>
              <td><span :class="['badge', teacher.status === '在职' ? 'badge-active' : 'badge-inactive']">{{ teacher.status }}</span></td>
              <td>
                <button class="btn-edit" @click="editTeacher(teacher)">✏️</button>
                <button class="btn-delete" @click="deleteTeacher(teacher)">🗑️</button>
              </td>
            </tr>
          </tbody>
        </table>

        <div class="pagination">
          <button class="page-btn" :disabled="currentPage === 1" @click="prevPage">← 上一页</button>
          <span class="page-info">第 {{ currentPage }} / {{ totalPages }} 页</span>
          <button class="page-btn" :disabled="currentPage === totalPages" @click="nextPage">下一页 →</button>
          <span class="total-count">共 {{ filteredTeachers.length }} 条记录</span>
        </div>
      </div>
    </div>

    <div v-if="editingTeacher" class="modal">
      <div class="modal-content">
        <div class="modal-header">
          <h2>{{ editingTeacher.id ? '✏️ 编辑教师' : '➕ 添加教师' }}</h2>
          <button class="modal-close" @click="closeModal">✕</button>
        </div>
        <form @submit.prevent="saveTeacher" class="modal-form">
          <div class="form-group">
            <label>工号</label>
            <input type="text" v-model="editingTeacher.teacher_id" required :disabled="!!editingTeacher.id">
          </div>
          <div class="form-group">
            <label>姓名</label>
            <input type="text" v-model="editingTeacher.name" required>
          </div>
          <div class="form-group">
            <label>性别</label>
            <select v-model="editingTeacher.gender" required>
              <option value="男">男</option>
              <option value="女">女</option>
            </select>
          </div>
          <div class="form-group">
            <label>任教科目</label>
            <select v-model="editingTeacher.subject" required>
              <option v-for="subject in subjects" :key="subject" :value="subject">{{ subject }}</option>
            </select>
          </div>
          <div class="form-group">
            <label>职称</label>
            <select v-model="editingTeacher.title" required>
              <option v-for="title in titles" :key="title" :value="title">{{ title }}</option>
            </select>
          </div>
          <div class="form-group">
            <label>联系电话</label>
            <input type="text" v-model="editingTeacher.phone">
          </div>
          <div class="form-group">
            <label>邮箱</label>
            <input type="email" v-model="editingTeacher.email">
          </div>
          <div class="form-group">
            <label>状态</label>
            <select v-model="editingTeacher.status" required>
              <option value="在职">在职</option>
              <option value="离职">离职</option>
            </select>
          </div>
          <div class="modal-actions">
            <button type="button" class="btn btn-cancel" @click="closeModal">取消</button>
            <button type="submit" class="btn btn-primary">保存</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import { generateTeachers } from '../data/mockData';

export default {
  name: 'AdminTeacherManagement',
  setup() {
    const teachers = ref([]);
    const searchKeyword = ref('');
    const filterSubject = ref('');
    const filterTitle = ref('');
    const filterGender = ref('');
    const filterStatus = ref('');
    const selectAll = ref(false);
    const selectedTeachers = ref([]);
    const currentPage = ref(1);
    const pageSize = ref(10);
    const editingTeacher = ref(null);

    const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
    const titles = ['高级教师', '一级教师', '二级教师', '三级教师'];

    const loadMockData = () => {
      teachers.value = generateTeachers();
    };

    const filteredTeachers = computed(() => {
      let result = [...teachers.value];
      
      if (searchKeyword.value) {
        const keyword = searchKeyword.value.toLowerCase();
        result = result.filter(t => t.name.toLowerCase().includes(keyword) || t.teacher_id.includes(keyword));
      }
      if (filterSubject.value) result = result.filter(t => t.subject === filterSubject.value);
      if (filterTitle.value) result = result.filter(t => t.title === filterTitle.value);
      if (filterGender.value) result = result.filter(t => t.gender === filterGender.value);
      if (filterStatus.value) result = result.filter(t => t.status === filterStatus.value);
      
      return result;
    });

    const totalPages = computed(() => Math.max(1, Math.ceil(filteredTeachers.value.length / pageSize.value)));
    
    const maleCount = computed(() => teachers.value.filter(t => t.gender === '男').length);
    const femaleCount = computed(() => teachers.value.filter(t => t.gender === '女').length);
    const seniorCount = computed(() => teachers.value.filter(t => t.title === '高级教师').length);

    const toggleSelectAll = () => {
      if (selectAll.value) {
        selectedTeachers.value = filteredTeachers.value.map(t => t.id);
      } else {
        selectedTeachers.value = [];
      }
    };

    const updateSelectAll = () => {
      selectAll.value = filteredTeachers.value.length > 0 && 
                       filteredTeachers.value.every(t => selectedTeachers.value.includes(t.id));
    };

    const prevPage = () => {
      if (currentPage.value > 1) {
        currentPage.value--;
      }
    };

    const nextPage = () => {
      if (currentPage.value < totalPages.value) {
        currentPage.value++;
      }
    };

    const addTeacher = () => {
      editingTeacher.value = {
        id: null,
        teacher_id: '',
        name: '',
        gender: '男',
        subject: '语文',
        title: '二级教师',
        phone: '',
        email: '',
        status: '在职'
      };
    };

    const editTeacher = (teacher) => {
      editingTeacher.value = { ...teacher };
    };

    const closeModal = () => {
      editingTeacher.value = null;
    };

    const saveTeacher = () => {
      if (editingTeacher.value.id) {
        const index = teachers.value.findIndex(t => t.id === editingTeacher.value.id);
        if (index !== -1) {
          teachers.value[index] = { ...editingTeacher.value };
        }
      } else {
        editingTeacher.value.id = teachers.value.length + 1;
        teachers.value.push({ ...editingTeacher.value });
      }
      closeModal();
    };

    const deleteTeacher = (teacher) => {
      if (confirm(`确定要删除教师 ${teacher.name} 吗？`)) {
        teachers.value = teachers.value.filter(t => t.id !== teacher.id);
      }
    };

    const batchDeleteTeachers = () => {
      if (confirm(`确定要删除选中的 ${selectedTeachers.value.length} 名教师吗？`)) {
        teachers.value = teachers.value.filter(t => !selectedTeachers.value.includes(t.id));
        selectedTeachers.value = [];
        selectAll.value = false;
      }
    };

    const importTeachers = () => {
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
              teacher_id: headers.indexOf('工号'),
              name: headers.indexOf('姓名'),
              gender: headers.indexOf('性别'),
              subject: headers.indexOf('任教科目'),
              title: headers.indexOf('职称'),
              phone: headers.indexOf('联系电话'),
              email: headers.indexOf('邮箱'),
              status: headers.indexOf('状态')
            };
            
            let successCount = 0;
            let failCount = 0;
            
            for (let i = 1; i < lines.length; i++) {
              const values = lines[i].split(',');
              if (values.length < 8) continue;
              
              const teacherId = values[headerIndex.teacher_id]?.trim();
              const name = values[headerIndex.name]?.trim();
              const gender = values[headerIndex.gender]?.trim();
              const subject = values[headerIndex.subject]?.trim();
              const title = values[headerIndex.title]?.trim();
              const phone = values[headerIndex.phone]?.trim();
              const email = values[headerIndex.email]?.trim();
              const status = values[headerIndex.status]?.trim() || '在职';
              
              if (!teacherId || !name || !gender || !subject || !title || !phone || !email) {
                failCount++;
                continue;
              }
              
              const newTeacher = {
                id: teachers.value.length + 1,
                teacher_id: teacherId,
                name: name,
                gender: gender,
                subject: subject,
                title: title,
                phone: phone,
                email: email,
                status: status
              };
              
              teachers.value.push(newTeacher);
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
    };

    const exportTeachers = () => {
      const csvContent = [
        ['工号', '姓名', '性别', '任教科目', '职称', '联系电话', '邮箱', '状态']
      ].concat(teachers.value.map(t => [
        t.teacher_id,
        t.name,
        t.gender,
        t.subject,
        t.title,
        t.phone,
        t.email,
        t.status
      ])).map(row => row.join(',')).join('\n');
      
      const blob = new Blob([`\uFEFF${csvContent}`], { type: 'text/csv;charset=utf-8;' });
      const link = document.createElement('a');
      link.href = URL.createObjectURL(blob);
      link.download = '教师信息.csv';
      link.click();
    };

    const refreshTeachers = () => {
      loadMockData();
    };

    onMounted(() => {
      loadMockData();
    });

    return {
      teachers,
      searchKeyword,
      filterSubject,
      filterTitle,
      filterGender,
      filterStatus,
      selectAll,
      selectedTeachers,
      currentPage,
      pageSize,
      editingTeacher,
      subjects,
      titles,
      filteredTeachers,
      totalPages,
      maleCount,
      femaleCount,
      seniorCount,
      toggleSelectAll,
      updateSelectAll,
      prevPage,
      nextPage,
      addTeacher,
      editTeacher,
      closeModal,
      saveTeacher,
      deleteTeacher,
      batchDeleteTeachers,
      importTeachers,
      exportTeachers,
      refreshTeachers
    };
  }
};
</script>

<style scoped>
.admin-teacher-management {
  padding: 20px;
  min-height: 100vh;
  background: #f5f7fa;
}

.dashboard-header {
  margin-bottom: 24px;
}

.dashboard-header h1 {
  font-size: 24px;
  margin-bottom: 8px;
}

.dashboard-header p {
  color: #666;
}

.management-container {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  display: flex;
  align-items: center;
  gap: 12px;
}

.stat-icon {
  width: 48px;
  height: 48px;
  background: #667eea;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.stat-content {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #1a1a2e;
  margin: 4px 0 0 0;
}

.stat-label {
  font-size: 12px;
  color: #888;
  margin: 0;
}

.search-filter-section {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  align-items: center;
  margin-bottom: 24px;
  padding: 16px;
  background: #f8fafc;
  border-radius: 8px;
}

.search-bar {
  display: flex;
  gap: 8px;
}

.search-bar input {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  width: 200px;
}

.search-btn {
  padding: 8px 12px;
  background: #409eff;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.filter-row {
  display: flex;
  gap: 12px;
}

.filter-select {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
}

.action-buttons {
  display: flex;
  gap: 8px;
  margin-left: auto;
}

.btn {
  padding: 8px 16px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
}

.btn-primary {
  background: #667eea;
  color: white;
}

.btn-success {
  background: #34d399;
  color: white;
}

.btn-warning {
  background: #fbbf24;
  color: white;
}

.btn-gray {
  background: #94a3b8;
  color: white;
}

.btn-danger {
  background: #ef4444;
  color: white;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.table-container {
  overflow-x: auto;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.data-table th {
  background: #f8fafc;
  font-weight: 600;
  color: #374151;
}

.badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.badge-subject {
  background: #dbeafe;
  color: #1d4ed8;
}

.badge-title {
  background: #fef3c7;
  color: #b45309;
}

.badge-active {
  background: #dcfce7;
  color: #166534;
}

.badge-inactive {
  background: #fee2e2;
  color: #991b1b;
}

.btn-edit {
  margin-right: 8px;
  padding: 4px 8px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-delete {
  padding: 4px 8px;
  background: #ef4444;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.pagination {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 12px;
  padding: 16px;
  border-top: 1px solid #e2e8f0;
}

.page-btn {
  padding: 6px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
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

.total-count {
  margin-left: auto;
  font-size: 14px;
  color: #666;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: #fff;
  border-radius: 12px;
  width: 90%;
  max-width: 500px;
  padding: 24px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.modal-header h2 {
  margin: 0;
}

.modal-close {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
}

.modal-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  margin-bottom: 8px;
  font-weight: 500;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  box-sizing: border-box;
}

.form-group input:disabled {
  background: #f5f5f5;
  cursor: not-allowed;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 16px;
}

.btn-cancel {
  background: #f1f5f9;
  color: #333;
}
</style>