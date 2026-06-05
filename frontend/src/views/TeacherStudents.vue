<template>
  <div class="teacher-students">
    <div class="page-header">
      <h2>学生列表</h2>
      <p>管理你所教授课程的学生</p>
    </div>
    
    <div class="student-filters">
      <el-form :inline="true" class="demo-form-inline">
        <el-form-item label="课程">
          <el-select v-model="filters.course" placeholder="选择课程">
            <el-option label="高等数学" value="math" />
            <el-option label="大学英语" value="english" />
            <el-option label="计算机基础" value="cs" />
            <el-option label="人工智能导论" value="ai" />
          </el-select>
        </el-form-item>
        <el-form-item label="班级">
          <el-select v-model="filters.class" placeholder="选择班级">
            <el-option label="计科2024-1班" value="cs2024-1" />
            <el-option label="计科2024-2班" value="cs2024-2" />
            <el-option label="软工2024-1班" value="se2024-1" />
            <el-option label="软工2024-2班" value="se2024-2" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input v-model="filters.search" placeholder="学生姓名或学号" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="searchStudents">查询</el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </div>
    
    <div class="student-stats">
      <div class="stat-card">
        <div class="stat-icon">👥</div>
        <div class="stat-info">
          <div class="stat-value">{{ totalStudents }}</div>
          <div class="stat-label">总学生数</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">🎓</div>
        <div class="stat-info">
          <div class="stat-value">{{ maleStudents }}</div>
          <div class="stat-label">男生</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">👩‍🎓</div>
        <div class="stat-info">
          <div class="stat-value">{{ femaleStudents }}</div>
          <div class="stat-label">女生</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <div class="stat-value">{{ avgScore.toFixed(2) }}</div>
          <div class="stat-label">平均成绩</div>
        </div>
      </div>
    </div>
    
    <div class="student-table">
      <el-table :data="filteredStudents" style="width: 100%">
        <el-table-column type="selection" width="55" />
        <el-table-column prop="studentId" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80">
          <template #default="scope">
            <el-tag :type="scope.row.gender === '男' ? 'primary' : 'success'">{{ scope.row.gender }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="class" label="班级" width="120" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="score" label="成绩" width="100">
          <template #default="scope">
            <span :class="getScoreClass(scope.row.score)">{{ scope.row.score }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="attendance" label="出勤率" width="100">
          <template #default="scope">
            <el-progress :percentage="scope.row.attendance" :color="getAttendanceColor(scope.row.attendance)" :stroke-width="8" />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180">
          <template #default="scope">
            <el-button size="small" @click="viewStudentDetails(scope.row)">详情</el-button>
            <el-button size="small" type="primary" @click="editScore(scope.row)">改分</el-button>
            <el-button size="small" type="danger" @click="removeStudent(scope.row)">移除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="table-footer">
        <el-pagination
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
          :current-page="currentPage"
          :page-sizes="[10, 20, 50, 100]"
          :page-size="pageSize"
          layout="total, sizes, prev, pager, next, jumper"
          :total="filteredStudents.length"
        />
      </div>
    </div>
    
    <!-- 学生详情对话框 -->
    <el-dialog
      v-model="dialogVisible"
      title="学生详情"
      width="600px"
    >
      <div v-if="selectedStudent" class="student-details">
        <el-descriptions :column="2">
          <el-descriptions-item label="学号">{{ selectedStudent.studentId }}</el-descriptions-item>
          <el-descriptions-item label="姓名">{{ selectedStudent.name }}</el-descriptions-item>
          <el-descriptions-item label="性别">{{ selectedStudent.gender }}</el-descriptions-item>
          <el-descriptions-item label="出生日期">{{ selectedStudent.birthdate }}</el-descriptions-item>
          <el-descriptions-item label="班级">{{ selectedStudent.class }}</el-descriptions-item>
          <el-descriptions-item label="专业">{{ selectedStudent.major }}</el-descriptions-item>
          <el-descriptions-item label="联系方式">{{ selectedStudent.phone }}</el-descriptions-item>
          <el-descriptions-item label="电子邮箱">{{ selectedStudent.email }}</el-descriptions-item>
          <el-descriptions-item label="课程成绩" :span="2">{{ selectedStudent.score }}</el-descriptions-item>
          <el-descriptions-item label="出勤率" :span="2">{{ selectedStudent.attendance }}%</el-descriptions-item>
        </el-descriptions>
        <div class="student-performance">
          <h4>学习表现</h4>
          <div class="performance-item">
            <span class="performance-label">课堂参与：</span>
            <span class="performance-value">{{ selectedStudent.participation }}</span>
          </div>
          <div class="performance-item">
            <span class="performance-label">作业完成：</span>
            <span class="performance-value">{{ selectedStudent.homework }}</span>
          </div>
          <div class="performance-item">
            <span class="performance-label">考试表现：</span>
            <span class="performance-value">{{ selectedStudent.examPerformance }}</span>
          </div>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">关闭</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
export default {
  name: 'TeacherStudents',
  data() {
    return {
      filters: {
        course: '',
        class: '',
        search: ''
      },
      currentPage: 1,
      pageSize: 10,
      dialogVisible: false,
      selectedStudent: null,
      students: [
        {
          studentId: '20240001',
          name: '张三',
          gender: '男',
          birthdate: '2000-01-01',
          class: '计科2024-1班',
          major: '计算机科学与技术',
          phone: '13800138000',
          email: 'zhangsan@example.com',
          score: 85,
          attendance: 95,
          participation: '优秀',
          homework: '良好',
          examPerformance: '优秀'
        },
        {
          studentId: '20240002',
          name: '李四',
          gender: '女',
          birthdate: '2000-02-02',
          class: '计科2024-1班',
          major: '计算机科学与技术',
          phone: '13800138001',
          email: 'lisi@example.com',
          score: 90,
          attendance: 100,
          participation: '优秀',
          homework: '优秀',
          examPerformance: '优秀'
        },
        {
          studentId: '20240003',
          name: '王五',
          gender: '男',
          birthdate: '2000-03-03',
          class: '计科2024-2班',
          major: '计算机科学与技术',
          phone: '13800138002',
          email: 'wangwu@example.com',
          score: 78,
          attendance: 90,
          participation: '良好',
          homework: '良好',
          examPerformance: '良好'
        },
        {
          studentId: '20240004',
          name: '赵六',
          gender: '女',
          birthdate: '2000-04-04',
          class: '计科2024-2班',
          major: '计算机科学与技术',
          phone: '13800138003',
          email: 'zhaoliu@example.com',
          score: 92,
          attendance: 98,
          participation: '优秀',
          homework: '优秀',
          examPerformance: '优秀'
        },
        {
          studentId: '20240005',
          name: '孙七',
          gender: '男',
          birthdate: '2000-05-05',
          class: '软工2024-1班',
          major: '软件工程',
          phone: '13800138004',
          email: 'sunqi@example.com',
          score: 88,
          attendance: 92,
          participation: '良好',
          homework: '优秀',
          examPerformance: '良好'
        }
      ]
    };
  },
  computed: {
    filteredStudents() {
      let result = [...this.students];
      
      if (this.filters.course) {
        // 实际应用中，这里应该根据课程筛选学生
      }
      
      if (this.filters.class) {
        result = result.filter(student => student.class === this.filters.class);
      }
      
      if (this.filters.search) {
        const keyword = this.filters.search.toLowerCase();
        result = result.filter(student => 
          student.name.toLowerCase().includes(keyword) || 
          student.studentId.toLowerCase().includes(keyword)
        );
      }
      
      return result;
    },
    totalStudents() {
      return this.students.length;
    },
    maleStudents() {
      return this.students.filter(student => student.gender === '男').length;
    },
    femaleStudents() {
      return this.students.filter(student => student.gender === '女').length;
    },
    avgScore() {
      if (this.students.length === 0) return 0;
      const sum = this.students.reduce((acc, student) => acc + student.score, 0);
      return sum / this.students.length;
    }
  },
  methods: {
    searchStudents() {
      console.log('搜索学生:', this.filters);
    },
    resetFilters() {
      this.filters = {
        course: '',
        class: '',
        search: ''
      };
    },
    handleSizeChange(size) {
      this.pageSize = size;
    },
    handleCurrentChange(current) {
      this.currentPage = current;
    },
    getScoreClass(score) {
      if (score >= 90) return 'score-excellent';
      if (score >= 80) return 'score-good';
      if (score >= 60) return 'score-pass';
      return 'score-fail';
    },
    getAttendanceColor(attendance) {
      if (attendance >= 95) return '#10b981';
      if (attendance >= 80) return '#3b82f6';
      if (attendance >= 60) return '#f59e0b';
      return '#ef4444';
    },
    viewStudentDetails(student) {
      this.selectedStudent = student;
      this.dialogVisible = true;
    },
    editScore(student) {
      // 实际应用中，这里应该打开改分对话框
      console.log('编辑成绩:', student);
    },
    removeStudent(student) {
      // 实际应用中，这里应该删除学生
      console.log('移除学生:', student);
    }
  }
};
</script>

<style scoped>
.teacher-students {
  padding: 20px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.page-header {
  margin-bottom: 30px;
}

.page-header h2 {
  margin: 0 0 10px 0;
  color: #1e40af;
  font-size: 24px;
  font-weight: 600;
}

.page-header p {
  margin: 0;
  color: #64748b;
  font-size: 14px;
}

.student-filters {
  margin-bottom: 30px;
  padding: 20px;
  background-color: #f8fafc;
  border-radius: 8px;
}

.student-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background-color: #f8fafc;
  padding: 20px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  gap: 15px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  font-size: 32px;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #eff6ff;
  border-radius: 8px;
  color: #1e40af;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: #1e40af;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 14px;
  color: #64748b;
}

.student-table {
  margin-top: 30px;
}

.table-footer {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.student-details {
  padding: 20px 0;
}

.student-performance {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #e2e8f0;
}

.student-performance h4 {
  margin-bottom: 15px;
  color: #1e40af;
  font-size: 16px;
  font-weight: 600;
}

.performance-item {
  margin-bottom: 10px;
  font-size: 14px;
}

.performance-label {
  color: #64748b;
  margin-right: 10px;
}

.performance-value {
  color: #1e293b;
  font-weight: 500;
}

.score-excellent {
  color: #10b981;
  font-weight: 600;
}

.score-good {
  color: #3b82f6;
  font-weight: 600;
}

.score-pass {
  color: #f59e0b;
  font-weight: 600;
}

.score-fail {
  color: #ef4444;
  font-weight: 600;
}

@media (max-width: 768px) {
  .student-stats {
    grid-template-columns: 1fr 1fr;
  }
  
  .student-filters {
    padding: 15px;
  }
  
  .table-footer {
    justify-content: center;
  }
}
</style>