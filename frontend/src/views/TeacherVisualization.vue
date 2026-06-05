<template>
  <div class="teacher-visualization">
    <div class="page-header">
      <h2>可视大屏</h2>
      <p>实时监控和分析教学数据</p>
    </div>
    
    <div class="dashboard-grid">
      <div class="dashboard-header">
        <div class="dashboard-title">
          <h3>教学数据大屏</h3>
          <p>{{ currentDate }}</p>
        </div>
        <div class="dashboard-controls">
          <el-select v-model="selectedCourse" placeholder="选择课程">
            <el-option label="全部课程" value="all" />
            <el-option label="高等数学" value="math" />
            <el-option label="大学英语" value="english" />
            <el-option label="计算机基础" value="cs" />
            <el-option label="人工智能导论" value="ai" />
          </el-select>
          <el-button type="primary" size="small" @click="refreshData">刷新数据</el-button>
        </div>
      </div>
      
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">👥</div>
          <div class="stat-info">
            <div class="stat-value">{{ totalStudents }}</div>
            <div class="stat-label">总学生数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📚</div>
          <div class="stat-info">
            <div class="stat-value">{{ totalCourses }}</div>
            <div class="stat-label">课程数</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📈</div>
          <div class="stat-info">
            <div class="stat-value">{{ avgScore.toFixed(2) }}</div>
            <div class="stat-label">平均成绩</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📋</div>
          <div class="stat-info">
            <div class="stat-value">{{ attendanceRate }}%</div>
            <div class="stat-label">平均出勤率</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏆</div>
          <div class="stat-info">
            <div class="stat-value">{{ excellentRate }}%</div>
            <div class="stat-label">优秀率</div>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">✅</div>
          <div class="stat-info">
            <div class="stat-value">{{ passRate }}%</div>
            <div class="stat-label">及格率</div>
          </div>
        </div>
      </div>
      
      <div class="charts-row">
        <div class="chart-container">
          <h4>成绩分布</h4>
          <div class="chart-placeholder">
            <div class="chart-icon">📊</div>
            <div class="chart-text">成绩分布图表</div>
          </div>
        </div>
        <div class="chart-container">
          <h4>出勤率趋势</h4>
          <div class="chart-placeholder">
            <div class="chart-icon">📈</div>
            <div class="chart-text">出勤率趋势图表</div>
          </div>
        </div>
      </div>
      
      <div class="charts-row">
        <div class="chart-container">
          <h4>班级对比</h4>
          <div class="chart-placeholder">
            <div class="chart-icon">📋</div>
            <div class="chart-text">班级对比图表</div>
          </div>
        </div>
        <div class="chart-container">
          <h4>学生进步</h4>
          <div class="chart-placeholder">
            <div class="chart-icon">🎯</div>
            <div class="chart-text">学生进步图表</div>
          </div>
        </div>
      </div>
      
      <div class="table-container">
        <h4>最近成绩更新</h4>
        <el-table :data="recentScores" style="width: 100%">
          <el-table-column prop="studentName" label="学生姓名" width="120" />
          <el-table-column prop="courseName" label="课程名称" width="150" />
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
          <el-table-column prop="updateTime" label="更新时间" width="180" />
        </el-table>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TeacherVisualization',
  data() {
    return {
      selectedCourse: 'all',
      currentDate: new Date().toLocaleString(),
      totalStudents: 200,
      totalCourses: 8,
      avgScore: 82.5,
      attendanceRate: 92,
      excellentRate: 35,
      passRate: 98,
      recentScores: [
        {
          studentName: '张三',
          courseName: '高等数学',
          score: 85,
          grade: 'A',
          updateTime: '2024-01-15 14:30:00'
        },
        {
          studentName: '李四',
          courseName: '大学英语',
          score: 90,
          grade: 'A+',
          updateTime: '2024-01-15 14:25:00'
        },
        {
          studentName: '王五',
          courseName: '计算机基础',
          score: 78,
          grade: 'B+',
          updateTime: '2024-01-15 14:20:00'
        },
        {
          studentName: '赵六',
          courseName: '人工智能导论',
          score: 92,
          grade: 'A+',
          updateTime: '2024-01-15 14:15:00'
        },
        {
          studentName: '孙七',
          courseName: '高等数学',
          score: 88,
          grade: 'A',
          updateTime: '2024-01-15 14:10:00'
        }
      ]
    };
  },
  methods: {
    refreshData() {
      // 实际应用中，这里应该调用API刷新数据
      this.currentDate = new Date().toLocaleString();
      this.$message.success('数据已刷新');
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
    }
  }
};
</script>

<style scoped>
.teacher-visualization {
  padding: 20px;
  background-color: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow);
  min-height: calc(100vh - 60px);
}

.page-header {
  margin-bottom: 30px;
  text-align: center;
}

.page-header h2 {
  margin: 0 0 10px 0;
  color: var(--text);
  font-size: 28px;
  font-weight: 600;
}

.page-header p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 16px;
}

.dashboard-grid {
  background-color: var(--bg);
  border-radius: 8px;
  padding: 30px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 2px solid var(--border);
}

.dashboard-title h3 {
  margin: 0 0 5px 0;
  color: var(--text);
  font-size: 20px;
  font-weight: 600;
}

.dashboard-title p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
}

.dashboard-controls {
  display: flex;
  gap: 10px;
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background-color: var(--bg-secondary);
  padding: 25px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  gap: 15px;
  box-shadow: var(--shadow-sm);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border: 1px solid var(--border);
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
}

.stat-icon {
  font-size: 32px;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--accent-bg);
  border-radius: 8px;
  color: var(--accent);
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 5px;
}

.stat-label {
  font-size: 14px;
  color: var(--text-secondary);
}

.charts-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 30px;
}

.chart-container {
  background-color: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.chart-container h4 {
  margin: 0 0 20px 0;
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
}

.chart-placeholder {
  height: 300px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--text-secondary);
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 20px;
}

.chart-text {
  font-size: 16px;
  font-weight: 500;
  color: var(--text-secondary);
}

.table-container {
  background-color: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.table-container h4 {
  margin: 0 0 20px 0;
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
}

.score-excellent {
  color: var(--success);
  font-weight: 600;
}

.score-good {
  color: var(--accent);
  font-weight: 600;
}

.score-pass {
  color: var(--warning);
  font-weight: 600;
}

.score-fail {
  color: var(--error);
  font-weight: 600;
}

@media (max-width: 768px) {
  .dashboard-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .charts-row {
    grid-template-columns: 1fr;
  }
  
  .dashboard-grid {
    padding: 20px;
  }
}
</style>