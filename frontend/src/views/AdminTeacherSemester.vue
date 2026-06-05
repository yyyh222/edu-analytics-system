<template>
  <div class="admin-teacher-semester">
    <div class="dashboard-header">
      <h1>📅 教师任教信息管理</h1>
      <p>管理教师每个学期的任教情况，包括任课班级和班主任信息</p>
    </div>
    
    <div class="tabs">
      <button 
        :class="['tab-btn', { active: activeTab === 'teacher' }]" 
        @click="activeTab = 'teacher'"
      >
        教师任教记录
      </button>
      <button 
        :class="['tab-btn', { active: activeTab === 'class' }]" 
        @click="activeTab = 'class'"
      >
        班级任课表
      </button>
    </div>

    <div class="management-container">
      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            placeholder="搜索教师姓名或工号" 
            v-model="searchKeyword"
            @input="filterRecords"
          >
          <button class="search-btn">🔍</button>
        </div>
        <div class="filter-row">
          <div class="filter-item">
            <label for="semester">学期：</label>
            <select id="semester" v-model="filters.semester" @change="filterRecords">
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
            <label for="subject">任教科目：</label>
            <select id="subject" v-model="filters.subject" @change="filterRecords">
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
            <label for="isHeadTeacher">是否班主任：</label>
            <select id="isHeadTeacher" v-model="filters.isHeadTeacher" @change="filterRecords">
              <option value="">全部</option>
              <option value="是">是</option>
              <option value="否">否</option>
            </select>
          </div>
        </div>
      </div>

      <div class="action-buttons">
        <button class="btn-primary" @click="addRecord">
          <span class="btn-icon">+</span>
          添加任教信息
        </button>
        <button class="btn-secondary" @click="importRecords">
          <span class="btn-icon">📥</span>
          导入任教信息
        </button>
        <button class="btn-secondary" @click="exportRecords">
          <span class="btn-icon">📤</span>
          导出任教信息
        </button>
        <button class="btn-danger" @click="batchDelete" :disabled="selectedRecords.length === 0">
          <span class="btn-icon">🗑️</span>
          批量删除 ({{ selectedRecords.length }})
        </button>
      </div>

      <div class="table-section">
        <table class="teacher-semester-table">
          <thead>
            <tr>
              <th>
                <input type="checkbox" v-model="selectAll" @change="selectAllRecords">
              </th>
              <th>工号</th>
              <th>教师姓名</th>
              <th>学期</th>
              <th>任教班级</th>
              <th>任教科目</th>
              <th>是否班主任</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="record in paginatedRecords" :key="record.id">
              <td>
                <input 
                  type="checkbox" 
                  v-model="selectedRecords" 
                  :value="record"
                  @change="updateSelectAll"
                >
              </td>
              <td>{{ record.teacher_id }}</td>
              <td>
                <div class="teacher-name">
                  <span class="avatar">{{ record.teacher_name.charAt(0) }}</span>
                  <span>{{ record.teacher_name }}</span>
                </div>
              </td>
              <td>
                <span class="semester-tag">{{ record.semester }}</span>
              </td>
              <td>{{ record.class_name }}</td>
              <td>
                <span class="subject-tag">{{ record.subject }}</span>
              </td>
              <td>
                <span :class="['headteacher-badge', { yes: record.is_head_teacher, no: !record.is_head_teacher }]">
                  {{ record.is_head_teacher ? '是' : '否' }}
                </span>
              </td>
              <td>
                <div class="action-btns">
                  <button class="edit-btn" @click="editRecord(record)" title="编辑">✏️</button>
                  <button class="delete-btn" @click="deleteRecord(record)" title="删除">🗑️</button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredRecords.length === 0" class="no-data">
          <div class="no-data-icon">📋</div>
          <p>暂无任教信息</p>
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
          <span class="total-count">共 {{ filteredRecords.length }} 条记录</span>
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

    <div v-if="activeTab === 'class'" class="management-container">
      <div class="search-filter-section">
        <div class="filter-row">
          <div class="filter-item">
            <label for="classSemester">学期：</label>
            <select id="classSemester" v-model="classFilters.semester" @change="updateClassSchedule">
              <option value="">请选择学期</option>
              <option value="高一上">高一上</option>
              <option value="高一下">高一下</option>
              <option value="高二上">高二上</option>
              <option value="高二下">高二下</option>
              <option value="高三上">高三上</option>
              <option value="高三下">高三下</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="classNameSelect">班级：</label>
            <select id="classNameSelect" v-model="classFilters.className" @change="updateClassSchedule">
              <option value="">请选择班级</option>
              <option v-for="cls in classOptions" :key="cls" :value="cls">{{ cls }}</option>
            </select>
          </div>
        </div>
      </div>

      <div v-if="selectedClassSchedule.length > 0" class="class-schedule-section">
        <h3>{{ classFilters.semester }} - {{ classFilters.className }} 任课安排</h3>
        <table class="class-schedule-table">
          <thead>
            <tr>
              <th>科目</th>
              <th>任课教师</th>
              <th>工号</th>
              <th>是否班主任</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in selectedClassSchedule" :key="item.subject">
              <td>{{ item.subject }}</td>
              <td>{{ item.teacher_name }}</td>
              <td>{{ item.teacher_id }}</td>
              <td>
                <span :class="['headteacher-badge', { yes: item.is_head_teacher, no: !item.is_head_teacher }]">
                  {{ item.is_head_teacher ? '是' : '否' }}
                </span>
              </td>
              <td>
                <button class="edit-btn" @click="editClassScheduleItem(item)">编辑</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <div v-else class="no-data">
        <div class="no-data-icon">📋</div>
        <p>请选择学期和班级查看任课安排</p>
      </div>
    </div>

    <div v-if="editingRecord" class="modal">
      <div class="modal-content">
        <div class="modal-header">
          <h2>{{ editingRecord.id ? '✏️ 编辑任教信息' : '➕ 添加任教信息' }}</h2>
          <button class="modal-close" @click="closeModal">✕</button>
        </div>
        <form @submit.prevent="saveRecord" class="record-form">
          <div class="form-row">
            <div class="form-item">
              <label for="teacherSelect">选择教师 <span class="required">*</span></label>
              <select id="teacherSelect" v-model="editingRecord.teacher_id" required>
                <option value="">请选择教师</option>
                <option v-for="teacher in teachers" :key="teacher.teacher_id" :value="teacher.teacher_id">
                  {{ teacher.teacher_id }} - {{ teacher.name }} ({{ teacher.subject }})
                </option>
              </select>
            </div>
            <div class="form-item">
              <label for="semesterSelect">学期 <span class="required">*</span></label>
              <select id="semesterSelect" v-model="editingRecord.semester" required>
                <option value="">请选择学期</option>
                <option value="高一上">高一上</option>
                <option value="高一下">高一下</option>
                <option value="高二上">高二上</option>
                <option value="高二下">高二下</option>
                <option value="高三上">高三上</option>
                <option value="高三下">高三下</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="className">任教班级 <span class="required">*</span></label>
              <input type="text" id="className" v-model="editingRecord.class_name" placeholder="如：高一1班" required>
            </div>
            <div class="form-item">
              <label for="subjectSelect">任教科目 <span class="required">*</span></label>
              <select id="subjectSelect" v-model="editingRecord.subject" required>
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
              <label for="isHeadTeacher">是否班主任</label>
              <div class="radio-group">
                <label>
                  <input type="radio" v-model="editingRecord.is_head_teacher" :value="true"> 是
                </label>
                <label>
                  <input type="radio" v-model="editingRecord.is_head_teacher" :value="false"> 否
                </label>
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
import { ref, computed, onMounted } from 'vue';
import { generateTeachers, generateTeacherSemesterRecords, getClasses } from '../data/mockData';

export default {
  name: 'AdminTeacherSemester',
  setup() {
    const teachers = ref([]);
    const records = ref([]);
    const searchKeyword = ref('');
    const filters = ref({
      semester: '',
      subject: '',
      isHeadTeacher: ''
    });
    const selectedRecords = ref([]);
    const selectAll = ref(false);
    const currentPage = ref(1);
    const pageSize = ref(10);
    const editingRecord = ref(null);
    const activeTab = ref('teacher');
    const classFilters = ref({
      semester: '',
      className: ''
    });
    const classOptions = ref([]);
    const selectedClassSchedule = ref([]);

    const filteredRecords = computed(() => {
      let result = [...records.value];
      
      if (searchKeyword.value) {
        const keyword = searchKeyword.value.toLowerCase();
        result = result.filter(record => 
          record.teacher_name.toLowerCase().includes(keyword) || 
          record.teacher_id.toLowerCase().includes(keyword)
        );
      }
      
      if (filters.value.semester) {
        result = result.filter(record => record.semester === filters.value.semester);
      }
      
      if (filters.value.subject) {
        result = result.filter(record => record.subject === filters.value.subject);
      }
      
      if (filters.value.isHeadTeacher) {
        const isHead = filters.value.isHeadTeacher === '是';
        result = result.filter(record => record.is_head_teacher === isHead);
      }
      
      return result;
    });

    const paginatedRecords = computed(() => {
      const start = (currentPage.value - 1) * pageSize.value;
      const end = start + pageSize.value;
      return filteredRecords.value.slice(start, end);
    });

    const totalPages = computed(() => Math.ceil(filteredRecords.value.length / pageSize.value) || 1);

    const loadTeachers = () => {
      teachers.value = generateTeachers();
    };

    const loadMockRecords = () => {
      records.value = generateTeacherSemesterRecords();
    };

    const filterRecords = () => {
      currentPage.value = 1;
    };

    const selectAllRecords = () => {
      if (selectAll.value) {
        selectedRecords.value = [...paginatedRecords.value];
      } else {
        selectedRecords.value = [];
      }
    };

    const updateSelectAll = () => {
      selectAll.value = paginatedRecords.value.length > 0 && 
                       paginatedRecords.value.every(r => selectedRecords.value.includes(r));
    };

    const addRecord = () => {
      editingRecord.value = {
        id: null,
        teacher_id: '',
        teacher_name: '',
        semester: '',
        class_name: '',
        subject: '',
        is_head_teacher: false
      };
    };

    const editRecord = (record) => {
      editingRecord.value = { ...record };
    };

    const closeModal = () => {
      editingRecord.value = null;
    };

    const saveRecord = () => {
      const teacher = teachers.value.find(t => t.teacher_id === editingRecord.value.teacher_id);
      editingRecord.value.teacher_name = teacher ? teacher.name : '';
      
      if (editingRecord.value.id) {
        const index = records.value.findIndex(r => r.id === editingRecord.value.id);
        if (index !== -1) {
          records.value[index] = { ...editingRecord.value };
        }
      } else {
        editingRecord.value.id = records.value.length + 1;
        records.value.push({ ...editingRecord.value });
      }
      
      closeModal();
    };

    const deleteRecord = (record) => {
      if (confirm(`确定要删除教师 ${record.teacher_name} 的任教记录吗？`)) {
        records.value = records.value.filter(r => r.id !== record.id);
      }
    };

    const batchDelete = () => {
      if (confirm(`确定要删除选中的 ${selectedRecords.value.length} 条记录吗？`)) {
        const ids = selectedRecords.value.map(r => r.id);
        records.value = records.value.filter(r => !ids.includes(r.id));
        selectedRecords.value = [];
        selectAll.value = false;
      }
    };

    const importRecords = () => {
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
              teacher_name: headers.indexOf('教师姓名'),
              semester: headers.indexOf('学期'),
              class_name: headers.indexOf('任教班级'),
              subject: headers.indexOf('任教科目'),
              is_head_teacher: headers.indexOf('是否班主任')
            };
            
            let successCount = 0;
            let failCount = 0;
            
            for (let i = 1; i < lines.length; i++) {
              const values = lines[i].split(',');
              if (values.length < 6) continue;
              
              const teacherId = values[headerIndex.teacher_id]?.trim();
              const teacherName = values[headerIndex.teacher_name]?.trim();
              const semester = values[headerIndex.semester]?.trim();
              const className = values[headerIndex.class_name]?.trim();
              const subject = values[headerIndex.subject]?.trim();
              const isHead = values[headerIndex.is_head_teacher]?.trim() === '是';
              
              if (!teacherId || !teacherName || !semester || !className || !subject) {
                failCount++;
                continue;
              }
              
              const newRecord = {
                id: records.value.length + 1,
                teacher_id: teacherId,
                teacher_name: teacherName,
                semester: semester,
                class_name: className,
                subject: subject,
                is_head_teacher: isHead
              };
              
              records.value.push(newRecord);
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

    const exportRecords = () => {
      const csvContent = [
        ['工号', '教师姓名', '学期', '任教班级', '任教科目', '是否班主任']
      ].concat(records.value.map(r => [
        r.teacher_id,
        r.teacher_name,
        r.semester,
        r.class_name,
        r.subject,
        r.is_head_teacher ? '是' : '否'
      ])).map(row => row.join(',')).join('\n');
      
      const blob = new Blob([`\uFEFF${csvContent}`], { type: 'text/csv;charset=utf-8;' });
      const link = document.createElement('a');
      link.href = URL.createObjectURL(blob);
      link.download = '教师任教信息.csv';
      link.click();
    };

    const loadClassOptions = () => {
      const classes = getClasses();
      classOptions.value = classes.map(c => c.name);
    };

    const updateClassSchedule = () => {
      if (classFilters.value.semester && classFilters.value.className) {
        selectedClassSchedule.value = records.value.filter(
          r => r.semester === classFilters.value.semester && 
               r.class_name === classFilters.value.className
        ).sort((a, b) => {
          const subjectOrder = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
          return subjectOrder.indexOf(a.subject) - subjectOrder.indexOf(b.subject);
        });
      } else {
        selectedClassSchedule.value = [];
      }
    };

    const editClassScheduleItem = (item) => {
      editingRecord.value = { ...item };
    };

    onMounted(() => {
      loadTeachers();
      loadMockRecords();
      loadClassOptions();
    });

    return {
      teachers,
      records,
      searchKeyword,
      filters,
      selectedRecords,
      selectAll,
      currentPage,
      pageSize,
      editingRecord,
      activeTab,
      classFilters,
      classOptions,
      selectedClassSchedule,
      filteredRecords,
      paginatedRecords,
      totalPages,
      filterRecords,
      selectAllRecords,
      updateSelectAll,
      addRecord,
      editRecord,
      closeModal,
      saveRecord,
      deleteRecord,
      updateClassSchedule,
      editClassScheduleItem,
      batchDelete,
      importRecords,
      exportRecords
    };
  }
};
</script>

<style scoped>
.admin-teacher-semester {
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

.tabs {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
}

.tab-btn {
  padding: 10px 24px;
  border: none;
  border-radius: 8px;
  background: #fff;
  color: #666;
  cursor: pointer;
  font-size: 14px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  transition: all 0.3s;
}

.tab-btn.active {
  background: #4f46e5;
  color: #fff;
}

.tab-btn:hover:not(.active) {
  background: #f1f5f9;
}

.management-container {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  margin-bottom: 20px;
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
  max-width: 400px;
  padding: 10px 16px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
}

.search-btn {
  padding: 10px 20px;
  background: #4f46e5;
  color: #fff;
  border: none;
  border-radius: 8px;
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
  font-weight: 500;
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
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
}

.btn-primary {
  background: #4f46e5;
  color: #fff;
}

.btn-secondary {
  background: #f1f5f9;
  color: #333;
}

.btn-danger {
  background: #ef4444;
  color: #fff;
}

.btn-danger:disabled {
  background: #fecaca;
  cursor: not-allowed;
}

.table-section {
  overflow-x: auto;
}

.teacher-semester-table {
  width: 100%;
  border-collapse: collapse;
}

.teacher-semester-table th,
.teacher-semester-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #f0f0f0;
}

.teacher-semester-table th {
  background: #f8fafc;
  font-weight: 600;
}

.teacher-name {
  display: flex;
  align-items: center;
  gap: 8px;
}

.avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
}

.semester-tag {
  background: #e0e7ff;
  color: #4338ca;
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 12px;
}

.subject-tag {
  background: #d1fae5;
  color: #065f46;
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 12px;
}

.headteacher-badge {
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 12px;
}

.headteacher-badge.yes {
  background: #10b981;
  color: #fff;
}

.headteacher-badge.no {
  background: #f3f4f6;
  color: #6b7280;
}

.action-btns {
  display: flex;
  gap: 8px;
}

.edit-btn, .delete-btn {
  padding: 6px 10px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.edit-btn {
  background: #f1f5f9;
}

.delete-btn {
  background: #fee2e2;
}

.no-data {
  text-align: center;
  padding: 40px;
  color: #999;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.pagination {
  display: flex;
  align-items: center;
  justify-content: center;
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
  background: #f5f5f5;
  cursor: not-allowed;
  color: #999;
}

.page-info {
  display: flex;
  gap: 16px;
  color: #666;
}

.total-count {
  color: #999;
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
}

.modal-close {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: #999;
}

.record-form {
  padding: 24px;
}

.form-row {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.form-item {
  flex: 1;
  min-width: 200px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
}

.form-item input,
.form-item select {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
  box-sizing: border-box;
}

.radio-group {
  display: flex;
  gap: 20px;
}

.radio-group label {
  font-weight: normal;
}

.required {
  color: #ef4444;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
}

.class-schedule-section h3 {
  margin-bottom: 16px;
  color: #333;
  font-size: 16px;
}

.class-schedule-table {
  width: 100%;
  border-collapse: collapse;
}

.class-schedule-table th,
.class-schedule-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #f0f0f0;
}

.class-schedule-table th {
  background: #f8fafc;
  font-weight: 600;
}
</style>