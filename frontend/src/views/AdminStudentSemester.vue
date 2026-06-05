<template>
  <div class="admin-student-semester">
    <div class="dashboard-header">
      <h1>📅 学生学期信息管理</h1>
      <p>管理学生各学期的动态信息（年级、班级、分科、班主任）</p>
    </div>

    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <p>正在加载数据...</p>
    </div>
    <div v-else class="management-container">
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">📊</div>
          <div class="stat-content">
            <div class="stat-value">{{ semesterRecords.length }}</div>
            <div class="stat-label">学期记录数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏫</div>
          <div class="stat-content">
            <div class="stat-value">{{ classCount }}</div>
            <div class="stat-label">班级数量</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👨‍🏫</div>
          <div class="stat-content">
            <div class="stat-value">{{ teacherCount }}</div>
            <div class="stat-label">班主任数量</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🔬</div>
          <div class="stat-content">
            <div class="stat-value">{{ physicsTrackCount }}</div>
            <div class="stat-label">物理类人数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📜</div>
          <div class="stat-content">
            <div class="stat-value">{{ historyTrackCount }}</div>
            <div class="stat-label">历史类人数</div>
          </div>
        </div>
      </div>

      <div class="search-filter-section">
        <div class="search-bar">
          <input 
            type="text" 
            v-model="searchKeyword" 
            placeholder="搜索学号或姓名..."
            @input="filterRecords"
          >
          <button class="search-btn" @click="filterRecords">搜索</button>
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
            <label for="grade">年级：</label>
            <select id="grade" v-model="filters.grade" @change="filterRecords">
              <option value="">全部年级</option>
              <option value="高一">高一</option>
              <option value="高二">高二</option>
              <option value="高三">高三</option>
            </select>
          </div>
          <div class="filter-item">
            <label for="track">分科：</label>
            <select id="track" v-model="filters.track" @change="filterRecords">
              <option value="">全部分科</option>
              <option value="不分科">不分科</option>
              <option value="物理类">物理类</option>
              <option value="历史类">历史类</option>
            </select>
          </div>
        </div>
      </div>

      <div class="table-section">
        <table class="semester-table">
          <thead>
            <tr>
              <th>学号</th>
              <th>姓名</th>
              <th>学期</th>
              <th>年级</th>
              <th>班级</th>
              <th>分科</th>
              <th>班主任</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(record, index) in paginatedRecords" :key="record.id">
              <td>{{ record.student_id }}</td>
              <td>{{ record.student_name }}</td>
              <td><span class="semester-tag">{{ record.semester }}</span></td>
              <td>{{ record.grade }}</td>
              <td>{{ record.class }}</td>
              <td><span :class="getTrackClass(record.track)">{{ record.track }}</span></td>
              <td>{{ getTeacherName(record.teacher_id) }}</td>
              <td>
                <button class="edit-btn" @click="editRecord(record)">编辑</button>
              </td>
            </tr>
          </tbody>
        </table>

        <div v-if="filteredRecords.length === 0" class="empty-state">
          <p>暂无数据</p>
        </div>
      </div>

      <div class="pagination-section">
        <div class="pagination-info">
          第 {{ currentPage }} / {{ totalPages }} 页，共 {{ filteredRecords.length }} 条记录
        </div>
        <div class="pagination-controls">
          <button @click="prevPage" :disabled="currentPage === 1">← 上一页</button>
          <button @click="nextPage" :disabled="currentPage >= totalPages">下一页 →</button>
        </div>
      </div>
    </div>

    <div v-if="showModal" class="modal">
      <div class="modal-content">
        <h2>{{ editingRecord.id ? '编辑学期信息' : '添加学期信息' }}</h2>
        <form @submit.prevent="saveRecord">
          <div class="form-row">
            <div class="form-item">
              <label for="studentId">学号：</label>
              <input type="text" id="studentId" v-model="editingRecord.student_id" required>
            </div>
            <div class="form-item">
              <label for="studentName">姓名：</label>
              <input type="text" id="studentName" v-model="editingRecord.student_name" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="semester">学期：</label>
              <select id="semester" v-model="editingRecord.semester" required>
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
              <select id="grade" v-model="editingRecord.grade" required>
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
              <input type="text" id="class" v-model="editingRecord.class" required>
            </div>
            <div class="form-item">
              <label for="track">分科：</label>
              <select id="track" v-model="editingRecord.track" required>
                <option value="不分科">不分科</option>
                <option value="物理类">物理类</option>
                <option value="历史类">历史类</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="teacher">班主任：</label>
              <select id="teacher" v-model="editingRecord.teacher_id" required>
                <option value="">请选择班主任</option>
                <option v-for="teacher in teachers" :key="teacher.teacher_id" :value="teacher.teacher_id">
                  {{ teacher.teacher_id }} - {{ teacher.name }} ({{ teacher.subject }})
                </option>
              </select>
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
import { generateStudentSemesterRecords, getTeacherNameById, generateTeachers } from '../data/mockData';

export default {
  name: 'AdminStudentSemester',
  data() {
    return {
      semesterRecords: [],
      teachers: [],
      searchKeyword: '',
      filters: {
        semester: '',
        grade: '',
        track: ''
      },
      currentPage: 1,
      pageSize: 10,
      loading: true,
      showModal: false,
      editingRecord: {
        id: null,
        student_id: '',
        student_name: '',
        semester: '',
        grade: '',
        class: '',
        track: '不分科',
        teacher_id: ''
      }
    };
  },
  computed: {
    filteredRecords() {
      let result = [...this.semesterRecords];
      
      if (this.searchKeyword) {
        const keyword = this.searchKeyword.toLowerCase();
        result = result.filter(record => 
          record.student_name.toLowerCase().includes(keyword) || 
          record.student_id.toLowerCase().includes(keyword)
        );
      }
      
      if (this.filters.semester) {
        result = result.filter(record => record.semester === this.filters.semester);
      }
      
      if (this.filters.grade) {
        result = result.filter(record => record.grade === this.filters.grade);
      }
      
      if (this.filters.track) {
        result = result.filter(record => record.track === this.filters.track);
      }
      
      return result;
    },
    paginatedRecords() {
      const start = (this.currentPage - 1) * this.pageSize;
      const end = start + this.pageSize;
      return this.filteredRecords.slice(start, end);
    },
    totalPages() {
      return Math.ceil(this.filteredRecords.length / this.pageSize) || 1;
    },
    classCount() {
      return [...new Set(this.semesterRecords.map(r => r.class))].length;
    },
    teacherCount() {
      return [...new Set(this.semesterRecords.map(r => r.teacher))].length;
    },
    physicsTrackCount() {
      return this.semesterRecords.filter(r => r.track === '物理类').length;
    },
    historyTrackCount() {
      return this.semesterRecords.filter(r => r.track === '历史类').length;
    }
  },
  mounted() {
    this.loadMockDataAsync();
  },
  methods: {
    async loadMockDataAsync() {
      this.loading = true;
      await this.loadMockData();
      this.loading = false;
    },
    loadMockData() {
      return new Promise((resolve) => {
        this.semesterRecords = generateStudentSemesterRecords();
        this.teachers = generateTeachers();
        resolve();
      });
    },
    filterRecords() {
      this.currentPage = 1;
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
    getTrackClass(track) {
      switch(track) {
        case '物理类': return 'track-physics';
        case '历史类': return 'track-history';
        default: return 'track-none';
      }
    },
    getTeacherName(teacherId) {
      const name = getTeacherNameById(teacherId);
      return name === '未知' ? '未知' : name + '老师';
    },
    editRecord(record) {
      this.editingRecord = { ...record };
      this.showModal = true;
    },
    closeModal() {
      this.showModal = false;
      this.editingRecord = {
        id: null,
        student_id: '',
        student_name: '',
        semester: '',
        grade: '',
        class: '',
        track: '不分科',
        teacher_id: ''
      };
    },
    saveRecord() {
      if (this.editingRecord.id) {
        const index = this.semesterRecords.findIndex(r => r.id === this.editingRecord.id);
        if (index !== -1) {
          this.semesterRecords[index] = { ...this.editingRecord };
        }
      } else {
        this.editingRecord.id = this.semesterRecords.length + 1;
        this.semesterRecords.push({ ...this.editingRecord });
      }
      this.closeModal();
    }
  }
};
</script>

<style scoped>
.admin-student-semester {
  padding: 20px;
  min-height: 100vh;
  background: #f5f7fa;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 400px;
  gap: 16px;
}

.loading-spinner {
  width: 48px;
  height: 48px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #4f46e5;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-container p {
  color: #666;
  font-size: 14px;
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
  grid-template-columns: repeat(5, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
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
  font-weight: 700;
  color: #1a1a2e;
}

.stat-label {
  font-size: 12px;
  color: #888;
}

.search-filter-section {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.search-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}

.search-bar input {
  flex: 1;
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
}

.search-btn {
  padding: 10px 24px;
  background: #4f46e5;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
}

.search-btn:hover {
  background: #4338ca;
}

.filter-row {
  display: flex;
  gap: 24px;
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
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
}

.table-section {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.semester-table {
  width: 100%;
  border-collapse: collapse;
}

.semester-table th,
.semester-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.semester-table th {
  background: #f8f9fa;
  font-weight: 600;
  color: #444;
}

.semester-tag {
  background: #e0e7ff;
  color: #4338ca;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.track-physics {
  background: #d1fae5;
  color: #065f46;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.track-history {
  background: #fef3c7;
  color: #92400e;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.track-none {
  background: #f3f4f6;
  color: #6b7280;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.empty-state {
  text-align: center;
  padding: 40px;
  color: #999;
}

.pagination-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.pagination-info {
  font-size: 14px;
  color: #666;
}

.pagination-controls button {
  padding: 8px 16px;
  border: 1px solid #ddd;
  background: #fff;
  border-radius: 6px;
  cursor: pointer;
  margin-left: 8px;
}

.pagination-controls button:hover:not(:disabled) {
  background: #f0f0f0;
}

.pagination-controls button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 1024px) {
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .filter-row {
    flex-wrap: wrap;
  }
}
</style>
