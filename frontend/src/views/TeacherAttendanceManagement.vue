<template>
  <div class="teacher-attendance-management">
    <div class="dashboard-header">
      <h1>考勤管理</h1>
      <p>管理学生考勤记录和统计分析</p>
    </div>

    <div class="attendance-container">
      <!-- 筛选条件 -->
      <div class="filter-section">
        <div class="filter-row">
          <div class="filter-item">
            <label>班级</label>
            <select v-model="selectedClass" class="filter-select">
              <option value="">选择班级</option>
              <option value="2023级1班">2023级1班</option>
              <option value="2023级2班">2023级2班</option>
              <option value="2022级1班">2022级1班</option>
              <option value="2022级2班">2022级2班</option>
            </select>
          </div>
          <div class="filter-item">
            <label>课程</label>
            <select v-model="selectedCourse" class="filter-select">
              <option value="">选择课程</option>
              <option v-for="course in courses" :key="course.id" :value="course.id">
                {{ course.course_name }} ({{ course.course_code }})
              </option>
            </select>
          </div>
          <div class="filter-item">
            <label>日期</label>
            <input type="date" v-model="selectedDate" class="filter-input" />
          </div>
          <div class="filter-item">
            <button class="filter-button" @click="fetchAttendanceData">
              🔍 查询
            </button>
          </div>
        </div>
      </div>

      <!-- 考勤统计 -->
      <div v-if="attendanceData" class="stats-section">
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-icon">👥</div>
            <div class="stat-content">
              <div class="stat-value">{{ attendanceData.totalStudents }}</div>
              <div class="stat-label">总人数</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">✅</div>
            <div class="stat-content">
              <div class="stat-value">{{ attendanceData.presentCount }}</div>
              <div class="stat-label">出勤</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">❌</div>
            <div class="stat-content">
              <div class="stat-value">{{ attendanceData.absentCount }}</div>
              <div class="stat-label">缺勤</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">⏰</div>
            <div class="stat-content">
              <div class="stat-value">{{ attendanceData.lateCount }}</div>
              <div class="stat-label">迟到</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📋</div>
            <div class="stat-content">
              <div class="stat-value">{{ attendanceData.attendanceRate.toFixed(1) }}%</div>
              <div class="stat-label">出勤率</div>
            </div>
          </div>
        </div>

        <!-- 考勤分布 -->
        <div class="chart-section">
          <h2>考勤分布</h2>
          <div class="chart-container">
            <div ref="attendanceChart" class="chart"></div>
          </div>
        </div>

        <!-- 考勤趋势 -->
        <div class="chart-section">
          <h2>考勤趋势</h2>
          <div class="chart-container">
            <div ref="attendanceTrendChart" class="chart"></div>
          </div>
        </div>

        <!-- 考勤记录 -->
        <div class="table-section">
          <div class="table-header">
            <h2>考勤记录</h2>
            <div class="table-actions">
              <button class="action-button" @click="exportAttendance">导出考勤</button>
              <button class="action-button primary-button" @click="startAttendance">开始考勤</button>
            </div>
          </div>
          <div class="table-container">
            <table class="attendance-table">
              <thead>
                <tr>
                  <th>学生ID</th>
                  <th>学生姓名</th>
                  <th>班级</th>
                  <th>考勤状态</th>
                  <th>时间</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="record in attendanceData.records" :key="record.id">
                  <td>{{ record.student_id }}</td>
                  <td>{{ record.student_name }}</td>
                  <td>{{ record.class }}</td>
                  <td>
                    <span :class="['status-badge', record.status]">
                      {{ getStatusText(record.status) }}
                    </span>
                  </td>
                  <td>{{ record.time }}</td>
                  <td>
                    <button class="action-button edit-button" @click="editAttendance(record)">
                      编辑
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- 未查询状态 -->
      <div v-else class="empty-state">
        <div class="empty-icon">📋</div>
        <p class="empty-text">请选择筛选条件并查询</p>
        <p class="empty-desc">从上方选择班级、课程和日期，然后点击查询按钮</p>
      </div>
    </div>

    <!-- 编辑考勤模态框 -->
    <div v-if="showEditModal" class="modal-overlay" @click="closeEditModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>编辑考勤</h3>
          <button class="close-button" @click="closeEditModal">✕</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label>学生姓名</label>
            <input type="text" v-model="editingRecord.student_name" disabled class="form-input" />
          </div>
          <div class="form-group">
            <label>考勤状态</label>
            <select v-model="editingRecord.status" class="form-select">
              <option value="present">出勤</option>
              <option value="absent">缺勤</option>
              <option value="late">迟到</option>
              <option value="leave">请假</option>
            </select>
          </div>
          <div class="form-group">
            <label>时间</label>
            <input type="datetime-local" v-model="editingRecord.time" class="form-input" />
          </div>
          <div class="form-actions">
            <button class="form-button cancel-button" @click="closeEditModal">取消</button>
            <button class="form-button confirm-button" @click="saveAttendance">保存</button>
          </div>
        </div>
      </div>
    </div>

    <!-- 开始考勤模态框 -->
    <div v-if="showAttendanceModal" class="modal-overlay" @click="closeAttendanceModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>开始考勤</h3>
          <button class="close-button" @click="closeAttendanceModal">✕</button>
        </div>
        <div class="modal-body">
          <div class="attendance-info">
            <p><strong>班级：</strong>{{ selectedClass }}</p>
            <p><strong>课程：</strong>{{ getCourseName(selectedCourse) }}</p>
            <p><strong>日期：</strong>{{ selectedDate }}</p>
          </div>
          <div class="attendance-list">
            <div v-for="student in students" :key="student.id" class="attendance-item">
              <div class="student-info">
                <span class="student-id">{{ student.student_id }}</span>
                <span class="student-name">{{ student.student_name }}</span>
              </div>
              <div class="attendance-actions">
                <button 
                  :class="['attendance-button', student.status === 'present' ? 'active' : '']" 
                  @click="setStudentStatus(student, 'present')"
                >
                  出勤
                </button>
                <button 
                  :class="['attendance-button', student.status === 'absent' ? 'active' : '']" 
                  @click="setStudentStatus(student, 'absent')"
                >
                  缺勤
                </button>
                <button 
                  :class="['attendance-button', student.status === 'late' ? 'active' : '']" 
                  @click="setStudentStatus(student, 'late')"
                >
                  迟到
                </button>
              </div>
            </div>
          </div>
          <div class="form-actions">
            <button class="form-button cancel-button" @click="closeAttendanceModal">取消</button>
            <button class="form-button confirm-button" @click="submitAttendance">提交考勤</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts';

export default {
  name: 'TeacherAttendanceManagement',
  data() {
    return {
      courses: [
        { id: 1, course_code: 'MATH101', course_name: '高等数学' },
        { id: 2, course_code: 'COMP101', course_name: '计算机基础' },
        { id: 3, course_code: 'PHYS101', course_name: '大学物理' }
      ],
      selectedClass: '',
      selectedCourse: '',
      selectedDate: new Date().toISOString().split('T')[0],
      attendanceData: null,
      students: [],
      showEditModal: false,
      showAttendanceModal: false,
      editingRecord: {},
      attendanceChart: null,
      attendanceTrendChart: null
    };
  },
  mounted() {
    this.fetchCourses();
    window.addEventListener('resize', this.resizeCharts);
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.resizeCharts);
    this.disposeCharts();
  },
  methods: {
    fetchCourses() {
      // 模拟数据，实际应该从API获取
      this.courses = [
        { id: 1, course_code: 'MATH101', course_name: '高等数学' },
        { id: 2, course_code: 'COMP101', course_name: '计算机基础' },
        { id: 3, course_code: 'PHYS101', course_name: '大学物理' }
      ];
    },
    fetchAttendanceData() {
      // 模拟数据，实际应该从API获取
      this.attendanceData = {
        totalStudents: 45,
        presentCount: 38,
        absentCount: 3,
        lateCount: 4,
        attendanceRate: 84.4,
        records: [
          { id: 1, student_id: '2023001', student_name: '张三', class: '2023级1班', status: 'present', time: '2024-01-01 08:30' },
          { id: 2, student_id: '2023002', student_name: '李四', class: '2023级1班', status: 'late', time: '2024-01-01 08:45' },
          { id: 3, student_id: '2023003', student_name: '王五', class: '2023级2班', status: 'absent', time: '-' },
          { id: 4, student_id: '2023004', student_name: '赵六', class: '2023级2班', status: 'present', time: '2024-01-01 08:25' },
          { id: 5, student_id: '2023005', student_name: '钱七', class: '2023级1班', status: 'present', time: '2024-01-01 08:30' },
          { id: 6, student_id: '2023006', student_name: '孙八', class: '2023级2班', status: 'late', time: '2024-01-01 08:50' },
          { id: 7, student_id: '2023007', student_name: '周九', class: '2023级1班', status: 'present', time: '2024-01-01 08:28' },
          { id: 8, student_id: '2023008', student_name: '吴十', class: '2023级2班', status: 'absent', time: '-' },
          { id: 9, student_id: '2023009', student_name: '郑十一', class: '2023级1班', status: 'late', time: '2024-01-01 08:40' },
          { id: 10, student_id: '2023010', student_name: '王十二', class: '2023级2班', status: 'present', time: '2024-01-01 08:32' }
        ]
      };
      this.initCharts();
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
    getCourseName(courseId) {
      const course = this.courses.find(c => c.id == courseId);
      return course ? course.course_name : '';
    },
    exportAttendance() {
      // 模拟导出功能
      alert('考勤数据已导出');
    },
    startAttendance() {
      // 模拟获取学生列表
      this.students = [
        { id: 1, student_id: '2023001', student_name: '张三', status: 'present' },
        { id: 2, student_id: '2023002', student_name: '李四', status: 'present' },
        { id: 3, student_id: '2023003', student_name: '王五', status: 'present' },
        { id: 4, student_id: '2023004', student_name: '赵六', status: 'present' },
        { id: 5, student_id: '2023005', student_name: '钱七', status: 'present' }
      ];
      this.showAttendanceModal = true;
    },
    setStudentStatus(student, status) {
      student.status = status;
    },
    submitAttendance() {
      // 模拟提交考勤
      alert('考勤已提交');
      this.closeAttendanceModal();
      this.fetchAttendanceData();
    },
    editAttendance(record) {
      this.editingRecord = { ...record };
      this.showEditModal = true;
    },
    saveAttendance() {
      // 模拟保存考勤
      alert('考勤已更新');
      this.closeEditModal();
      this.fetchAttendanceData();
    },
    closeEditModal() {
      this.showEditModal = false;
      this.editingRecord = {};
    },
    closeAttendanceModal() {
      this.showAttendanceModal = false;
      this.students = [];
    },
    initCharts() {
      this.initAttendanceChart();
      this.initAttendanceTrendChart();
    },
    initAttendanceChart() {
      if (!this.$refs.attendanceChart) return;
      
      this.attendanceChart = echarts.init(this.$refs.attendanceChart);
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{a} <br/>{b}: {c} ({d}%)'
        },
        legend: {
          orient: 'vertical',
          left: 'left',
          data: ['出勤', '缺勤', '迟到', '请假']
        },
        series: [
          {
            name: '考勤状态',
            type: 'pie',
            radius: '50%',
            data: [
              { value: this.attendanceData.presentCount, name: '出勤' },
              { value: this.attendanceData.absentCount, name: '缺勤' },
              { value: this.attendanceData.lateCount, name: '迟到' },
              { value: 0, name: '请假' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            itemStyle: {
              color: function(params) {
                const colors = ['#10b981', '#ef4444', '#f59e0b', '#6366f1'];
                return colors[params.dataIndex];
              }
            }
          }
        ]
      };
      
      this.attendanceChart.setOption(option);
    },
    initAttendanceTrendChart() {
      if (!this.$refs.attendanceTrendChart) return;
      
      this.attendanceTrendChart = echarts.init(this.$refs.attendanceTrendChart);
      
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        legend: {
          data: ['出勤率']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: ['第1周', '第2周', '第3周', '第4周', '第5周', '第6周', '第7周', '第8周']
        },
        yAxis: {
          type: 'value',
          name: '出勤率(%)',
          min: 0,
          max: 100
        },
        series: [
          {
            name: '出勤率',
            type: 'line',
            data: [90, 85, 88, 92, 86, 84, 87, 84.4],
            smooth: true,
            itemStyle: {
              color: '#3b82f6'
            },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(59, 130, 246, 0.5)' },
                { offset: 1, color: 'rgba(59, 130, 246, 0.1)' }
              ])
            }
          }
        ]
      };
      
      this.attendanceTrendChart.setOption(option);
    },
    resizeCharts() {
      if (this.attendanceChart) {
        this.attendanceChart.resize();
      }
      if (this.attendanceTrendChart) {
        this.attendanceTrendChart.resize();
      }
    },
    disposeCharts() {
      if (this.attendanceChart) {
        this.attendanceChart.dispose();
        this.attendanceChart = null;
      }
      if (this.attendanceTrendChart) {
        this.attendanceTrendChart.dispose();
        this.attendanceTrendChart = null;
      }
    }
  }
};
</script>

<style scoped>
.teacher-attendance-management {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
  background-color: var(--bg-secondary);
  min-height: calc(100vh - 60px);
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: var(--text);
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0;
}

.attendance-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 筛选条件 */
.filter-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.filter-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  align-items: flex-end;
}

.filter-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 200px;
  flex: 1;
}

.filter-item label {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.filter-select,
.filter-input {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: border-color 0.3s ease;
}

.filter-select:focus,
.filter-input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.filter-button {
  padding: 10px 24px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--accent);
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  height: 40px;
}

.filter-button:hover {
  background-color: #2563eb;
}

/* 考勤统计 */
.stats-section {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.stat-icon {
  font-size: 24px;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--accent-bg);
  border-radius: 8px;
  color: var(--accent);
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: var(--text-secondary);
}

/* 图表区域 */
.chart-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.chart-section h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 18px;
}

.chart-container {
  height: 300px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

.chart {
  width: 100%;
  height: 100%;
}

/* 表格区域 */
.table-section {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.table-header h2 {
  color: var(--text);
  font-size: 18px;
  margin: 0;
}

.table-actions {
  display: flex;
  gap: 10px;
}

.action-button {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.action-button:hover {
  background-color: var(--bg-secondary);
}

.primary-button {
  background-color: var(--accent);
  color: white;
  border-color: var(--accent);
}

.primary-button:hover {
  background-color: #2563eb;
  color: white;
}

.table-container {
  overflow-x: auto;
}

.attendance-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.attendance-table th,
.attendance-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
  color: var(--text);
}

.attendance-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
}

.attendance-table tr:hover {
  background-color: var(--bg-secondary);
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-badge.present {
  background-color: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.status-badge.absent {
  background-color: rgba(239, 68, 68, 0.1);
  color: #ef4444;
}

.status-badge.late {
  background-color: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.status-badge.leave {
  background-color: rgba(99, 102, 241, 0.1);
  color: #6366f1;
}

.edit-button {
  padding: 6px 12px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--accent);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.edit-button:hover {
  background-color: var(--accent);
  color: white;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 60px 20px;
  background: var(--bg);
  border-radius: 8px;
  border: 1px solid var(--border);
  margin-top: 20px;
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 20px;
  color: var(--text-secondary);
}

.empty-text {
  color: var(--text);
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 8px;
}

.empty-desc {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0;
}

/* 模态框 */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  width: 90%;
  max-width: 600px;
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--border);
  max-height: 80vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}

.modal-header h3 {
  color: var(--text);
  font-size: 18px;
  margin: 0;
}

.close-button {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 0;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  transition: background-color 0.3s ease;
}

.close-button:hover {
  background-color: var(--bg-secondary);
}

.modal-body {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.form-input,
.form-select {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  transition: border-color 0.3s ease;
}

.form-input:focus,
.form-select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.form-input:disabled {
  background-color: var(--bg-secondary);
  cursor: not-allowed;
}

.form-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
  margin-top: 10px;
}

.form-button {
  padding: 10px 20px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.cancel-button {
  background-color: var(--bg);
  color: var(--text);
}

.cancel-button:hover {
  background-color: var(--bg-secondary);
}

.confirm-button {
  background-color: var(--accent);
  color: white;
  border-color: var(--accent);
}

.confirm-button:hover {
  background-color: #2563eb;
}

/* 考勤开始模态框 */
.attendance-info {
  background: var(--bg-secondary);
  padding: 15px;
  border-radius: 6px;
  border: 1px solid var(--border);
}

.attendance-info p {
  margin: 5px 0;
  color: var(--text);
}

.attendance-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  max-height: 400px;
  overflow-y: auto;
}

.attendance-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  background: var(--bg-secondary);
  border-radius: 6px;
  border: 1px solid var(--border);
}

.student-info {
  display: flex;
  gap: 15px;
}

.student-id {
  color: var(--text-secondary);
  font-size: 14px;
}

.student-name {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.attendance-actions {
  display: flex;
  gap: 5px;
}

.attendance-button {
  padding: 4px 10px;
  border: 1px solid var(--border);
  border-radius: 4px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.attendance-button.active {
  background-color: var(--accent);
  color: white;
  border-color: var(--accent);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .teacher-attendance-management {
    padding: 10px;
  }
  
  .filter-row {
    flex-direction: column;
    align-items: stretch;
  }
  
  .filter-item {
    min-width: unset;
  }
  
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-container {
    height: 250px;
  }
  
  .table-header {
    flex-direction: column;
    align-items: stretch;
    gap: 10px;
  }
  
  .table-actions {
    justify-content: center;
  }
  
  .attendance-item {
    flex-direction: column;
    align-items: stretch;
    gap: 10px;
  }
  
  .attendance-actions {
    justify-content: center;
  }
  
  .modal-content {
    width: 95%;
    padding: 15px;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
  
  .attendance-table th,
  .attendance-table td {
    padding: 8px 10px;
    font-size: 14px;
  }
  
  .chart-container {
    height: 200px;
  }
}
</style>