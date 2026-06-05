<template>
  <div class="student-scores">
    <div class="page-header">
      <h2>成绩查询</h2>
      <p>查看你的所有课程成绩</p>
    </div>
    
    <div class="score-filters">
      <el-form :inline="true" class="demo-form-inline">
        <el-form-item label="学期">
          <el-select v-model="filters.semester" placeholder="选择学期">
            <el-option label="2024-2025学年第一学期" value="2024-1" />
            <el-option label="2024-2025学年第二学期" value="2024-2" />
            <el-option label="2023-2024学年第一学期" value="2023-1" />
            <el-option label="2023-2024学年第二学期" value="2023-2" />
          </el-select>
        </el-form-item>
        <el-form-item label="课程类型">
          <el-select v-model="filters.courseType" placeholder="选择课程类型">
            <el-option label="全部" value="all" />
            <el-option label="必修课" value="required" />
            <el-option label="选修课" value="elective" />
            <el-option label="通识课" value="general" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="searchScores">查询</el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </div>
    
    <div class="score-summary">
      <div class="summary-card">
        <div class="summary-title">平均成绩</div>
        <div class="summary-value">{{ averageScore.toFixed(2) }}</div>
      </div>
      <div class="summary-card">
        <div class="summary-title">课程总数</div>
        <div class="summary-value">{{ totalCourses }}</div>
      </div>
      <div class="summary-card">
        <div class="summary-title">优秀课程</div>
        <div class="summary-value">{{ excellentCourses }}</div>
      </div>
      <div class="summary-card">
        <div class="summary-title">及格率</div>
        <div class="summary-value">{{ passRate }}%</div>
      </div>
    </div>
    
    <div class="score-table">
      <el-table :data="filteredScores" style="width: 100%">
        <el-table-column prop="courseName" label="课程名称" width="200" />
        <el-table-column prop="courseType" label="课程类型" width="120">
          <template #default="scope">
            <el-tag :type="getCourseTypeTag(scope.row.courseType)">{{ scope.row.courseType }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="credit" label="学分" width="80" />
        <el-table-column prop="score" label="成绩" width="100">
          <template #default="scope">
            <span :class="getScoreClass(scope.row.score)">{{ scope.row.score }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="grade" label="等级" width="80">
          <template #default="scope">
            <el-tag :type="getGradeTag(scope.row.grade)">{{ scope.row.grade }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="semester" label="学期" width="150" />
        <el-table-column prop="teacher" label="任课教师" width="120" />
        <el-table-column label="操作" width="100">
          <template #default="scope">
            <el-button size="small" type="primary" @click="viewDetails(scope.row)">详情</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>
    
    <div class="score-charts">
      <h3>成绩趋势分析</h3>
      <div class="chart-container">
        <!-- 这里可以添加成绩趋势图表 -->
        <div class="chart-placeholder">
          <div class="chart-icon">📈</div>
          <div class="chart-text">成绩趋势图表</div>
        </div>
      </div>
    </div>
    
    <!-- 成绩详情对话框 -->
    <el-dialog
      v-model="dialogVisible"
      title="课程成绩详情"
      width="500px"
    >
      <div v-if="selectedScore" class="score-details">
        <el-descriptions :column="2">
          <el-descriptions-item label="课程名称">{{ selectedScore.courseName }}</el-descriptions-item>
          <el-descriptions-item label="课程类型">{{ selectedScore.courseType }}</el-descriptions-item>
          <el-descriptions-item label="学分">{{ selectedScore.credit }}</el-descriptions-item>
          <el-descriptions-item label="成绩">{{ selectedScore.score }}</el-descriptions-item>
          <el-descriptions-item label="等级">{{ selectedScore.grade }}</el-descriptions-item>
          <el-descriptions-item label="学期">{{ selectedScore.semester }}</el-descriptions-item>
          <el-descriptions-item label="任课教师">{{ selectedScore.teacher }}</el-descriptions-item>
          <el-descriptions-item label="考试时间">{{ selectedScore.examDate }}</el-descriptions-item>
        </el-descriptions>
        <div class="score-feedback">
          <h4>成绩反馈</h4>
          <p>{{ selectedScore.feedback }}</p>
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
  name: 'StudentScores',
  data() {
    return {
      filters: {
        semester: '',
        courseType: 'all'
      },
      scores: [
        {
          courseName: '高等数学',
          courseType: '必修课',
          credit: 4,
          score: 85,
          grade: 'A',
          semester: '2024-2025学年第一学期',
          teacher: '张老师',
          examDate: '2024-12-25',
          feedback: '表现良好，继续保持'
        },
        {
          courseName: '大学英语',
          courseType: '必修课',
          credit: 3,
          score: 90,
          grade: 'A+',
          semester: '2024-2025学年第一学期',
          teacher: '李老师',
          examDate: '2024-12-26',
          feedback: '优秀，口语能力突出'
        },
        {
          courseName: '计算机基础',
          courseType: '必修课',
          credit: 3,
          score: 88,
          grade: 'A',
          semester: '2024-2025学年第一学期',
          teacher: '王老师',
          examDate: '2024-12-27',
          feedback: '实操能力强'
        },
        {
          courseName: '人工智能导论',
          courseType: '选修课',
          credit: 2,
          score: 92,
          grade: 'A+',
          semester: '2024-2025学年第一学期',
          teacher: '刘老师',
          examDate: '2024-12-28',
          feedback: '创新思维活跃'
        },
        {
          courseName: '体育',
          courseType: '必修课',
          credit: 1,
          score: 80,
          grade: 'B+',
          semester: '2024-2025学年第一学期',
          teacher: '陈老师',
          examDate: '2024-12-29',
          feedback: '体育锻炼积极'
        }
      ],
      dialogVisible: false,
      selectedScore: null
    };
  },
  computed: {
    filteredScores() {
      let result = [...this.scores];
      
      if (this.filters.semester) {
        result = result.filter(score => score.semester === this.filters.semester);
      }
      
      if (this.filters.courseType && this.filters.courseType !== 'all') {
        result = result.filter(score => score.courseType === this.filters.courseType);
      }
      
      return result;
    },
    averageScore() {
      if (this.scores.length === 0) return 0;
      const sum = this.scores.reduce((acc, score) => acc + score.score, 0);
      return sum / this.scores.length;
    },
    totalCourses() {
      return this.scores.length;
    },
    excellentCourses() {
      return this.scores.filter(score => score.score >= 90).length;
    },
    passRate() {
      if (this.scores.length === 0) return 0;
      const passCount = this.scores.filter(score => score.score >= 60).length;
      return Math.round((passCount / this.scores.length) * 100);
    }
  },
  methods: {
    searchScores() {
      // 实际应用中，这里应该调用API获取数据
      console.log('搜索成绩:', this.filters);
    },
    resetFilters() {
      this.filters = {
        semester: '',
        courseType: 'all'
      };
    },
    getCourseTypeTag(type) {
      switch (type) {
        case '必修课': return 'primary';
        case '选修课': return 'success';
        case '通识课': return 'warning';
        default: return 'info';
      }
    },
    getScoreClass(score) {
      if (score >= 90) return 'score-excellent';
      if (score >= 80) return 'score-good';
      if (score >= 60) return 'score-pass';
      return 'score-fail';
    },
    getGradeTag(grade) {
      switch (grade) {
        case 'A+': return 'danger';
        case 'A': return 'warning';
        case 'B+': return 'success';
        case 'B': return 'info';
        case 'C': return 'primary';
        default: return 'default';
      }
    },
    viewDetails(score) {
      this.selectedScore = score;
      this.dialogVisible = true;
    }
  }
};
</script>

<style scoped>
.student-scores {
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

.score-filters {
  margin-bottom: 30px;
  padding: 20px;
  background-color: #f8fafc;
  border-radius: 8px;
}

.score-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.summary-card {
  background-color: #f8fafc;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  transition: transform 0.3s ease;
}

.summary-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.summary-title {
  font-size: 14px;
  color: #64748b;
  margin-bottom: 10px;
}

.summary-value {
  font-size: 24px;
  font-weight: 600;
  color: #1e40af;
}

.score-table {
  margin-bottom: 30px;
}

.score-charts {
  margin-top: 40px;
}

.score-charts h3 {
  margin-bottom: 20px;
  color: #1e40af;
  font-size: 18px;
  font-weight: 600;
}

.chart-container {
  background-color: #f8fafc;
  padding: 30px;
  border-radius: 8px;
  min-height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-placeholder {
  text-align: center;
  color: #94a3b8;
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 10px;
}

.chart-text {
  font-size: 16px;
}

.score-details {
  padding: 20px 0;
}

.score-feedback {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #e2e8f0;
}

.score-feedback h4 {
  margin-bottom: 10px;
  color: #1e40af;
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
  .score-summary {
    grid-template-columns: 1fr 1fr;
  }
  
  .score-filters {
    padding: 15px;
  }
  
  .chart-container {
    padding: 20px;
  }
}
</style>