<template>
  <div class="teacher-attendance">
    <div class="dashboard-header">
      <h1>考勤管理</h1>
      <p>管理学生考勤记录</p>
    </div>

    <div class="attendance-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
          <div class="filter-item">
            <label for="course">课程：</label>
            <select id="course" v-model="filters.courseId" @change="fetchAttendanceData">
              <option value="">请选择课程</option>
              <option v-for="course in courses" :key="course.id" :value="course.id">
                {{ course.name }} ({{ course.code }})
              </option>
            </select>
          </div>
          <div class="filter-item">
            <label for="date">日期：</label>
            <input type="date" id="date" v-model="filters.date" @change="fetchAttendanceData">
          </div>
          <div class="filter-item">
            <label for="status">考勤状态：</label>
            <select id="status" v-model="filters.status" @change="filterAttendance">
              <option value="">全部</option>
              <option value="present">出勤</option>
              <option value="absent">缺勤</option>
              <option value="late">迟到</option>
              <option value="leave">请假</option>
            </select>
          </div>
        </div>
      </div>

      <!-- 考勤统计 -->
      <div class="stats-section">
        <h2>考勤统计</h2>
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-icon">👥</div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.totalStudents }}</div>
              <div class="stat-label">总学生数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">✅</div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.presentCount }}</div>
              <div class="stat-label">出勤人数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">❌</div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.absentCount }}</div>
              <div class="stat-label">缺勤人数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">⏰</div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.lateCount }}</div>
              <div class="stat-label">迟到人数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📋</div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.leaveCount }}</div>
              <div class="stat-label">请假人数</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 考勤记录表格 -->
      <div class="table-section">
        <div class="table-header">
          <h2>考勤记录</h2>
          <div class="table-actions">
            <button class="btn-primary" @click="addAttendance">添加考勤</button>
            <button class="btn-secondary" @click="exportAttendance">导出考勤</button>
          </div>
        </div>
        <table class="attendance-table">
          <thead>
            <tr>
              <th>学号</th>
              <th>学生姓名</th>
              <th>考勤状态</th>
              <th>迟到时间</th>
              <th>请假原因</th>
              <th>备注</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(record, index) in filteredAttendance" :key="index">
              <td>{{ record.student_id }}</td>
              <td>{{ record.name }}</td>
              <td :class="['status', record.status]">
                {{ getStatusText(record.status) }}
              </td>
              <td>{{ record.late_time || '-' }}</td>
              <td>{{ record.leave_reason || '-' }}</td>
              <td>{{ record.remark || '-' }}</td>
              <td>
                <button class="edit-btn" @click="editAttendance(record)">编辑</button>
                <button class="delete-btn" @click="deleteAttendance(record)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredAttendance.length === 0" class="no-data">
          <div class="no-data-icon">📋</div>
          <p>暂无考勤记录</p>
        </div>
      </div>

      <!-- 考勤趋势 -->
      <div class="chart-section">
        <h2>考勤趋势</h2>
        <div class="chart-container">
          <div class="chart-placeholder">
            <div class="chart-icon">📈</div>
            <p>考勤趋势图表</p>
            <p class="chart-desc">显示考勤状态的变化趋势</p>
          </div>
        </div>
      </div>

      <!-- 考勤状态分布 -->
      <div class="chart-section">
        <h2>考勤状态分布</h2>
        <div class="chart-container">
          <div class="chart-placeholder">
            <div class="chart-icon">📊</div>
            <p>考勤状态分布图表</p>
            <p class="chart-desc">显示各考勤状态的分布情况</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 考勤编辑模态框 -->
    <div v-if="editingAttendance" class="modal">
      <div class="modal-content">
        <h2>{{ editingAttendance.id ? '编辑考勤' : '添加考勤' }}</h2>
        <form @submit.prevent="saveAttendance">
          <div class="form-row">
            <div class="form-item">
              <label for="studentId">学号：</label>
              <input type="text" id="studentId" v-model="editingAttendance.student_id" required>
            </div>
            <div class="form-item">
              <label for="studentName">学生姓名：</label>
              <input type="text" id="studentName" v-model="editingAttendance.name" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-item">
              <label for="attendanceStatus">考勤状态：</label>
              <select id="attendanceStatus" v-model="editingAttendance.status" required>
                <option value="present">出勤</option>
                <option value="absent">缺勤</option>
                <option value="late">迟到</option>
                <option value="leave">请假</option>
              </select>
            </div>
            <div class="form-item" v-if="editingAttendance.status === 'late'">
              <label for="lateTime">迟到时间：</label>
              <input type="time" id="lateTime" v-model="editingAttendance.late_time">
            </div>
            <div class="form-item" v-if="editingAttendance.status === 'leave'">
              <label for="leaveReason">请假原因：</label>
              <input type="text" id="leaveReason" v-model="editingAttendance.leave_reason">
            </div>
          </div>
          <div class="form-row">
            <div class="form-item full-width">
              <label for="remark">备注：</label>
              <textarea id="remark" v-model="editingAttendance.remark" rows="3"></textarea>
            </div>
          </div>
          <div class="modal-actions">
            <button type="button" class="btn-secondary" @click="editingAttendance = null">取消</button>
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
  name: 'TeacherAttendance',
  data() {
    return {
      courses: [],
      filters: {
        courseId: '',
        date: '',
        status: ''
      },
      stats: {
        totalStudents: 0,
        presentCount: 0,
        absentCount: 0,
        lateCount: 0,
        leaveCount: 0
      },
      attendance: [],
      editingAttendance: null
    };
  },
  computed: {
    filteredAttendance() {
      if (!this.filters.status) return this.attendance;
      return this.attendance.filter(record => record.status === this.filters.status);
    }
  },
  mounted() {
    this.fetchCourses();
  },
  methods: {
    async fetchCourses() {
      try {
        // 模拟API调用
        this.courses = [
          { id: 1, name: '高等数学', code: 'MATH101' },
          { id: 2, name: '大学英语', code: 'ENGL101' },
          { id: 3, name: '计算机基础', code: 'COMP101' }
        ];
      } catch (error) {
        console.error('获取课程列表失败:', error);
      }
    },
    async fetchAttendanceData() {
      if (!this.filters.courseId || !this.filters.date) return;
      
      try {
        // 模拟API调用
        setTimeout(() => {
          this.attendance = [
            { id: 1, student_id: '2023001', name: '张三', status: 'present', late_time: '', leave_reason: '', remark: '' },
            { id: 2, student_id: '2023002', name: '李四', status: 'late', late_time: '08:30', leave_reason: '', remark: '迟到30分钟' },
            { id: 3, student_id: '2023003', name: '王五', status: 'absent', late_time: '', leave_reason: '', remark: '' },
            { id: 4, student_id: '2023004', name: '赵六', status: 'leave', late_time: '', leave_reason: '病假', remark: '提供了病假证明' },
            { id: 5, student_id: '2023005', name: '钱七', status: 'present', late_time: '', leave_reason: '', remark: '' },
            { id: 6, student_id: '2023006', name: '孙八', status: 'late', late_time: '08:15', leave_reason: '', remark: '迟到15分钟' },
            { id: 7, student_id: '2023007', name: '周九', status: 'present', late_time: '', leave_reason: '', remark: '' },
            { id: 8, student_id: '2023008', name: '吴十', status: 'absent', late_time: '', leave_reason: '', remark: '' },
            { id: 9, student_id: '2023009', name: '郑十一', status: 'present', late_time: '', leave_reason: '', remark: '' },
            { id: 10, student_id: '2023010', name: '王十二', status: 'leave', late_time: '', leave_reason: '事假', remark: '家中有事' }
          ];
          
          this.calculateStats();
        }, 500);
      } catch (error) {
        console.error('获取考勤数据失败:', error);
      }
    },
    calculateStats() {
      this.stats.totalStudents = this.attendance.length;
      this.stats.presentCount = this.attendance.filter(record => record.status === 'present').length;
      this.stats.absentCount = this.attendance.filter(record => record.status === 'absent').length;
      this.stats.lateCount = this.attendance.filter(record => record.status === 'late').length;
      this.stats.leaveCount = this.attendance.filter(record => record.status === 'leave').length;
    },
    getStatusText(status) {
      const statusMap = {
        present: '出勤',
        absent: '缺勤',
        late: '迟到',
        leave: '请假'
      };
      return statusMap[status] || status;
    },
    filterAttendance() {
      // 筛选逻辑在computed中处理
    },
    addAttendance() {
      this.editingAttendance = {
        id: null,
        student_id: '',
        name: '',
        status: 'present',
        late_time: '',
        leave_reason: '',
        remark: ''
      };
    },
    editAttendance(record) {
      this.editingAttendance = { ...record };
    },
    saveAttendance() {
      if (this.editingAttendance.id) {
        // 编辑现有记录
        const index = this.attendance.findIndex(record => record.id === this.editingAttendance.id);
        if (index !== -1) {
          this.attendance[index] = { ...this.editingAttendance };
        }
      } else {
        // 添加新记录
        const newId = Math.max(...this.attendance.map(record => record.id), 0) + 1;
        this.attendance.push({
          ...this.editingAttendance,
          id: newId
        });
      }
      
      this.calculateStats();
      this.editingAttendance = null;
    },
    deleteAttendance(record) {
      if (confirm('确定要删除这条考勤记录吗？')) {
        this.attendance = this.attendance.filter(item => item.id !== record.id);
        this.calculateStats();
      }
    },
    exportAttendance() {
      // 模拟导出功能
      alert('考勤数据导出功能已触发');
    }
  }
};
</script>

<style scoped>
.teacher-attendance {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: #1e40af;
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.attendance-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 筛选区域 */
.filter-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.filter-row {
  display: flex;
  gap: 20px;
  align-items: center;
  flex-wrap: wrap;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.filter-item label {
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
  min-width: 60px;
}

.filter-item select,
.filter-item input[type="date"] {
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  min-width: 180px;
}

.filter-item select:focus,
.filter-item input[type="date"]:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

/* 统计区域 */
.stats-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.stats-section h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 18px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 15px;
}

.stat-card {
  background: white;
  border-radius: 8px;
  padding: 15px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  display: flex;
  align-items: center;
  gap: 12px;
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  font-size: 20px;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #eff6ff;
  border-radius: 6px;
  color: #3b82f6;
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 20px;
  font-weight: 600;
  color: #1e40af;
  margin-bottom: 2px;
}

.stat-label {
  font-size: 12px;
  color: #64748b;
}

/* 表格区域 */
.table-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.table-header h2 {
  color: #1e40af;
  font-size: 18px;
  margin: 0;
}

.table-actions {
  display: flex;
  gap: 10px;
}

.btn-primary {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #2563eb;
}

.btn-secondary {
  background: #64748b;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: #475569;
}

.attendance-table {
  width: 100%;
  border-collapse: collapse;
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.attendance-table th,
.attendance-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

.attendance-table th {
  background-color: #f8fafc;
  font-weight: 600;
  color: #1e40af;
}

.attendance-table tr:hover {
  background-color: #f8fafc;
}

.status {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.status.present {
  background: #dcfce7;
  color: #166534;
}

.status.absent {
  background: #fee2e2;
  color: #b91c1c;
}

.status.late {
  background: #fef3c7;
  color: #92400e;
}

.status.leave {
  background: #dbeafe;
  color: #1e40af;
}

.edit-btn {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 4px 8px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  margin-right: 5px;
  transition: all 0.3s ease;
}

.edit-btn:hover {
  background: #2563eb;
}

.delete-btn {
  background: #ef4444;
  color: white;
  border: none;
  padding: 4px 8px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.3s ease;
}

.delete-btn:hover {
  background: #dc2626;
}

.no-data {
  text-align: center;
  padding: 60px;
  color: #64748b;
}

.no-data-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.no-data p {
  margin: 0;
  font-size: 16px;
}

/* 图表区域 */
.chart-section {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.chart-section h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 18px;
}

.chart-container {
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f8fafc;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
}

.chart-placeholder {
  text-align: center;
  color: #64748b;
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.chart-placeholder p {
  margin: 8px 0;
  font-size: 16px;
  font-weight: 500;
}

.chart-desc {
  font-size: 14px !important;
  color: #94a3b8 !important;
}

/* 模态框 */
.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  width: 100%;
  max-width: 600px;
  animation: fadeIn 0.3s ease;
}

.modal-content h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 20px;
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

.form-item.full-width {
  flex: 100%;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.form-item input,
.form-item select,
.form-item textarea {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.form-item input:focus,
.form-item select:focus,
.form-item textarea:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 25px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .teacher-attendance {
    padding: 10px;
  }
  
  .filter-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .filter-item {
    width: 100%;
  }
  
  .filter-item select,
  .filter-item input[type="date"] {
    flex: 1;
    min-width: auto;
  }
  
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .table-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .table-actions {
    width: 100%;
    justify-content: space-between;
  }
  
  .attendance-table th,
  .attendance-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
  
  .form-row {
    flex-direction: column;
    gap: 15px;
  }
  
  .form-item {
    width: 100%;
    min-width: auto;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>