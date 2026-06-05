<template>
  <div class="teacher-charts">
    <div class="page-header">
      <h2>图表分析</h2>
      <p>通过图表可视化分析学生和课程数据</p>
    </div>
    
    <div class="chart-filters">
      <el-form :inline="true" class="demo-form-inline">
        <el-form-item label="课程">
          <el-select v-model="filters.course" placeholder="选择课程">
            <el-option label="高等数学" value="math" />
            <el-option label="大学英语" value="english" />
            <el-option label="计算机基础" value="cs" />
            <el-option label="人工智能导论" value="ai" />
          </el-select>
        </el-form-item>
        <el-form-item label="学期">
          <el-select v-model="filters.semester" placeholder="选择学期">
            <el-option label="2024-2025学年第一学期" value="2024-1" />
            <el-option label="2024-2025学年第二学期" value="2024-2" />
            <el-option label="2023-2024学年第一学期" value="2023-1" />
            <el-option label="2023-2024学年第二学期" value="2023-2" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="updateCharts">更新图表</el-button>
        </el-form-item>
      </el-form>
    </div>
    
    <div class="chart-grid">
      <div class="chart-card">
        <div class="chart-header">
          <h3>成绩分布</h3>
          <el-select v-model="chartType" size="small">
            <el-option label="柱状图" value="bar" />
            <el-option label="饼图" value="pie" />
            <el-option label="折线图" value="line" />
          </el-select>
        </div>
        <div class="chart-content">
          <div class="chart-placeholder">
            <div class="chart-icon">📊</div>
            <div class="chart-text">成绩分布图表</div>
            <div class="chart-desc">展示学生成绩的分布情况</div>
          </div>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-header">
          <h3>出勤率趋势</h3>
        </div>
        <div class="chart-content">
          <div class="chart-placeholder">
            <div class="chart-icon">📈</div>
            <div class="chart-text">出勤率趋势图表</div>
            <div class="chart-desc">展示学生出勤率的变化趋势</div>
          </div>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-header">
          <h3>班级对比</h3>
        </div>
        <div class="chart-content">
          <div class="chart-placeholder">
            <div class="chart-icon">📋</div>
            <div class="chart-text">班级对比图表</div>
            <div class="chart-desc">不同班级的成绩和表现对比</div>
          </div>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-header">
          <h3>学生进步</h3>
        </div>
        <div class="chart-content">
          <div class="chart-placeholder">
            <div class="chart-icon">🎯</div>
            <div class="chart-text">学生进步图表</div>
            <div class="chart-desc">展示学生成绩的进步情况</div>
          </div>
        </div>
      </div>
      
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>课程综合分析</h3>
        </div>
        <div class="chart-content">
          <div class="chart-placeholder">
            <div class="chart-icon">📊</div>
            <div class="chart-text">课程综合分析图表</div>
            <div class="chart-desc">综合分析课程的各项指标</div>
          </div>
        </div>
      </div>
    </div>
    
    <div class="data-insights">
      <h3>数据洞察</h3>
      <div class="insights-grid">
        <div class="insight-card">
          <div class="insight-icon">💡</div>
          <div class="insight-content">
            <h4>成绩分布</h4>
            <p>大部分学生成绩集中在80-90分之间，优秀率为35%</p>
          </div>
        </div>
        <div class="insight-card">
          <div class="insight-icon">📈</div>
          <div class="insight-content">
            <h4>出勤率</h4>
            <p>平均出勤率为92%，其中软工2024-1班出勤率最高</p>
          </div>
        </div>
        <div class="insight-card">
          <div class="insight-icon">🎯</div>
          <div class="insight-content">
            <h4>进步学生</h4>
            <p>有15名学生在最近一次考试中成绩有显著提升</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TeacherCharts',
  data() {
    return {
      filters: {
        course: '',
        semester: '2024-2025学年第一学期'
      },
      chartType: 'bar'
    };
  },
  methods: {
    updateCharts() {
      // 实际应用中，这里应该根据筛选条件更新图表数据
      console.log('更新图表:', this.filters);
    }
  }
};
</script>

<style scoped>
.teacher-charts {
  padding: 20px;
  background-color: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow);
  min-height: calc(100vh - 60px);
}

.page-header {
  margin-bottom: 30px;
}

.page-header h2 {
  margin: 0 0 10px 0;
  color: var(--text);
  font-size: 24px;
  font-weight: 600;
}

.page-header p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
}

.chart-filters {
  margin-bottom: 30px;
  padding: 20px;
  background-color: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.chart-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}

.chart-card {
  background-color: var(--bg);
  border-radius: 8px;
  box-shadow: var(--shadow-sm);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border: 1px solid var(--border);
}

.chart-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
}

.chart-card.full-width {
  grid-column: 1 / -1;
  min-height: 400px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid var(--border);
}

.chart-header h3 {
  margin: 0;
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
}

.chart-content {
  padding: 30px;
  min-height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--bg-secondary);
}

.chart-placeholder {
  text-align: center;
  color: var(--text-secondary);
}

.chart-icon {
  font-size: 48px;
  margin-bottom: 20px;
}

.chart-text {
  font-size: 16px;
  font-weight: 500;
  margin-bottom: 10px;
  color: var(--text-secondary);
}

.chart-desc {
  font-size: 14px;
  color: var(--text-secondary);
}

.data-insights {
  margin-top: 40px;
}

.data-insights h3 {
  margin-bottom: 20px;
  color: var(--text);
  font-size: 18px;
  font-weight: 600;
}

.insights-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.insight-card {
  background-color: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow-sm);
  display: flex;
  gap: 15px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border: 1px solid var(--border);
}

.insight-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
}

.insight-icon {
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

.insight-content {
  flex: 1;
}

.insight-content h4 {
  margin: 0 0 10px 0;
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
}

.insight-content p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .chart-grid {
    grid-template-columns: 1fr;
  }
  
  .insights-grid {
    grid-template-columns: 1fr;
  }
  
  .chart-filters {
    padding: 15px;
  }
  
  .chart-content {
    padding: 20px;
  }
}
</style>