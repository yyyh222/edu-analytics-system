<template>
  <div class="class-course-analysis">
    <div class="page-header">
      <h1>📊 班级成绩分析</h1>
      <p>分析各班级各科目的成绩分布和对比</p>
    </div>

    <!-- 学科选择 -->
    <div class="subject-tabs">
      <button 
        v-for="subject in subjects" 
        :key="subject.id"
        :class="['subject-btn', { active: activeSubject === subject.id }]"
        @click="activeSubject = subject.id"
      >
        {{ subject.icon }} {{ subject.name }}
      </button>
    </div>

    <!-- 统计概览 -->
    <div class="overview-section">
      <div class="overview-card">
        <div class="overview-header">
          <span class="overview-title">📈 整体情况</span>
        </div>
        <div class="overview-stats">
          <div class="overview-stat">
            <span class="stat-value">{{ overallStats.avgScore }}</span>
            <span class="stat-label">平均分</span>
          </div>
          <div class="overview-stat">
            <span class="stat-value">{{ overallStats.passRate }}%</span>
            <span class="stat-label">及格率</span>
          </div>
          <div class="overview-stat">
            <span class="stat-value">{{ overallStats.excellentRate }}%</span>
            <span class="stat-label">优秀率</span>
          </div>
          <div class="overview-stat">
            <span class="stat-value">{{ overallStats.stdDev.toFixed(1) }}</span>
            <span class="stat-label">标准差</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 成绩分布 -->
    <div class="distribution-section">
      <h2>📊 成绩分布</h2>
      <div class="distribution-chart">
        <div class="chart-bars">
          <div 
            v-for="(range, index) in scoreDistribution" 
            :key="index"
            class="bar-item"
          >
            <div 
              class="bar-fill" 
              :style="{ height: range.percentage + '%' }"
              :class="getBarClass(index)"
            ></div>
            <span class="bar-label">{{ range.range }}</span>
            <span class="bar-count">{{ range.count }}人</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 班级对比 -->
    <div class="comparison-section">
      <h2>🏆 班级成绩对比</h2>
      <div class="comparison-chart">
        <div class="chart-container">
          <svg viewBox="0 0 600 300" class="bar-chart">
            <!-- Y轴 -->
            <line x1="60" y1="20" x2="60" y2="260" stroke="#ddd" stroke-width="2"/>
            <!-- Y轴刻度 -->
            <text x="50" y="30" fill="#666" font-size="12" text-anchor="end">100</text>
            <text x="50" y="87" fill="#666" font-size="12" text-anchor="end">80</text>
            <text x="50" y="145" fill="#666" font-size="12" text-anchor="end">60</text>
            <text x="50" y="202" fill="#666" font-size="12" text-anchor="end">40</text>
            <text x="50" y="260" fill="#666" font-size="12" text-anchor="end">0</text>
            
            <!-- X轴 -->
            <line x1="60" y1="260" x2="580" y2="260" stroke="#ddd" stroke-width="2"/>
            
            <!-- 柱状图 -->
            <g v-for="(classItem, index) in classData" :key="classItem.class_name">
              <rect
                :x="80 + index * 90"
                :y="260 - (classItem.avg_score * 2.4)"
                width="60"
                :height="classItem.avg_score * 2.4"
                :fill="getBarColor(index)"
                rx="4"
                class="bar-rect"
              />
              <text 
                :x="110 + index * 90" 
                y="275" 
                fill="#666" 
                font-size="11" 
                text-anchor="middle"
              >{{ classItem.class_name.replace('九年级(', '').replace('班', '') }}</text>
              <text 
                :x="110 + index * 90" 
                :y="255 - (classItem.avg_score * 2.4)" 
                fill="#333" 
                font-size="12" 
                font-weight="600"
                text-anchor="middle"
              >{{ classItem.avg_score }}</text>
            </g>
          </svg>
        </div>
      </div>
    </div>

    <!-- 详情表格 -->
    <div class="table-section">
      <h2>📋 详细数据</h2>
      <div class="data-table">
        <table>
          <thead>
            <tr>
              <th>班级</th>
              <th>人数</th>
              <th>平均分</th>
              <th>最高分</th>
              <th>最低分</th>
              <th>及格率</th>
              <th>优秀率</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="classItem in classData" :key="classItem.class_name">
              <td>{{ classItem.class_name }}</td>
              <td>{{ classItem.total_students }}</td>
              <td>{{ classItem.avg_score }}</td>
              <td>{{ classItem.max_score }}</td>
              <td>{{ classItem.min_score }}</td>
              <td>{{ classItem.pass_rate }}%</td>
              <td>{{ classItem.excellent_rate }}%</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const activeSubject = ref('math');

const subjects = [
  { id: 'math', name: '数学', icon: '📐' },
  { id: 'chinese', name: '语文', icon: '📝' },
  { id: 'english', name: '英语', icon: '🔤' },
  { id: 'physics', name: '物理', icon: '⚡' },
  { id: 'chemistry', name: '化学', icon: '🧪' }
];

const subjectData = {
  math: [
    { class_name: '九年级(1)班', total_students: 32, avg_score: 85.6, max_score: 98, min_score: 65, pass_rate: 96.9, excellent_rate: 43.8 },
    { class_name: '九年级(2)班', total_students: 30, avg_score: 82.3, max_score: 95, min_score: 62, pass_rate: 93.3, excellent_rate: 36.7 },
    { class_name: '九年级(3)班', total_students: 28, avg_score: 88.1, max_score: 99, min_score: 70, pass_rate: 100, excellent_rate: 50.0 },
    { class_name: '九年级(4)班', total_students: 25, avg_score: 79.5, max_score: 92, min_score: 55, pass_rate: 92.0, excellent_rate: 28.0 },
    { class_name: '九年级(5)班', total_students: 22, avg_score: 90.2, max_score: 100, min_score: 75, pass_rate: 100, excellent_rate: 59.1 },
    { class_name: '九年级(6)班', total_students: 31, avg_score: 76.8, max_score: 89, min_score: 52, pass_rate: 87.1, excellent_rate: 22.6 }
  ],
  chinese: [
    { class_name: '九年级(1)班', total_students: 32, avg_score: 82.4, max_score: 95, min_score: 68, pass_rate: 100, excellent_rate: 37.5 },
    { class_name: '九年级(2)班', total_students: 30, avg_score: 79.8, max_score: 92, min_score: 62, pass_rate: 96.7, excellent_rate: 30.0 },
    { class_name: '九年级(3)班', total_students: 28, avg_score: 84.6, max_score: 96, min_score: 70, pass_rate: 100, excellent_rate: 42.9 },
    { class_name: '九年级(4)班', total_students: 25, avg_score: 77.2, max_score: 90, min_score: 58, pass_rate: 96.0, excellent_rate: 24.0 },
    { class_name: '九年级(5)班', total_students: 22, avg_score: 86.8, max_score: 97, min_score: 72, pass_rate: 100, excellent_rate: 50.0 },
    { class_name: '九年级(6)班', total_students: 31, avg_score: 75.3, max_score: 88, min_score: 55, pass_rate: 90.3, excellent_rate: 19.4 }
  ],
  english: [
    { class_name: '九年级(1)班', total_students: 32, avg_score: 84.2, max_score: 96, min_score: 65, pass_rate: 96.9, excellent_rate: 40.6 },
    { class_name: '九年级(2)班', total_students: 30, avg_score: 81.5, max_score: 94, min_score: 60, pass_rate: 93.3, excellent_rate: 33.3 },
    { class_name: '九年级(3)班', total_students: 28, avg_score: 86.9, max_score: 98, min_score: 72, pass_rate: 100, excellent_rate: 46.4 },
    { class_name: '九年级(4)班', total_students: 25, avg_score: 78.8, max_score: 91, min_score: 56, pass_rate: 92.0, excellent_rate: 28.0 },
    { class_name: '九年级(5)班', total_students: 22, avg_score: 88.5, max_score: 99, min_score: 74, pass_rate: 100, excellent_rate: 54.5 },
    { class_name: '九年级(6)班', total_students: 31, avg_score: 75.9, max_score: 89, min_score: 53, pass_rate: 87.1, excellent_rate: 22.6 }
  ],
  physics: [
    { class_name: '九年级(1)班', total_students: 32, avg_score: 80.5, max_score: 95, min_score: 58, pass_rate: 93.8, excellent_rate: 34.4 },
    { class_name: '九年级(2)班', total_students: 30, avg_score: 77.2, max_score: 92, min_score: 52, pass_rate: 90.0, excellent_rate: 26.7 },
    { class_name: '九年级(3)班', total_students: 28, avg_score: 83.8, max_score: 97, min_score: 65, pass_rate: 100, excellent_rate: 42.9 },
    { class_name: '九年级(4)班', total_students: 25, avg_score: 74.5, max_score: 88, min_score: 48, pass_rate: 88.0, excellent_rate: 20.0 },
    { class_name: '九年级(5)班', total_students: 22, avg_score: 85.2, max_score: 98, min_score: 68, pass_rate: 100, excellent_rate: 50.0 },
    { class_name: '九年级(6)班', total_students: 31, avg_score: 72.3, max_score: 86, min_score: 45, pass_rate: 80.6, excellent_rate: 16.1 }
  ],
  chemistry: [
    { class_name: '九年级(1)班', total_students: 32, avg_score: 81.8, max_score: 96, min_score: 60, pass_rate: 96.9, excellent_rate: 37.5 },
    { class_name: '九年级(2)班', total_students: 30, avg_score: 78.5, max_score: 93, min_score: 55, pass_rate: 93.3, excellent_rate: 30.0 },
    { class_name: '九年级(3)班', total_students: 28, avg_score: 85.1, max_score: 97, min_score: 68, pass_rate: 100, excellent_rate: 46.4 },
    { class_name: '九年级(4)班', total_students: 25, avg_score: 75.9, max_score: 89, min_score: 52, pass_rate: 92.0, excellent_rate: 24.0 },
    { class_name: '九年级(5)班', total_students: 22, avg_score: 86.5, max_score: 98, min_score: 70, pass_rate: 100, excellent_rate: 54.5 },
    { class_name: '九年级(6)班', total_students: 31, avg_score: 73.6, max_score: 87, min_score: 48, pass_rate: 83.9, excellent_rate: 19.4 }
  ]
};

const classData = computed(() => subjectData[activeSubject.value] || []);

const overallStats = computed(() => {
  if (classData.value.length === 0) {
    return { avgScore: 0, passRate: 0, excellentRate: 0, stdDev: 0 };
  }
  
  const scores = classData.value.map(c => c.avg_score);
  const avgScore = scores.reduce((sum, s) => sum + s, 0) / scores.length;
  const passRate = classData.value.reduce((sum, c) => sum + c.pass_rate, 0) / classData.value.length;
  const excellentRate = classData.value.reduce((sum, c) => sum + c.excellent_rate, 0) / classData.value.length;
  
  const variance = scores.reduce((sum, s) => sum + Math.pow(s - avgScore, 2), 0) / scores.length;
  const stdDev = Math.sqrt(variance);
  
  return {
    avgScore: avgScore.toFixed(1),
    passRate: passRate.toFixed(1),
    excellentRate: excellentRate.toFixed(1),
    stdDev
  };
});

const scoreDistribution = computed(() => {
  const distribution = [
    { range: '0-59', count: 0, percentage: 0 },
    { range: '60-69', count: 0, percentage: 0 },
    { range: '70-79', count: 0, percentage: 0 },
    { range: '80-89', count: 0, percentage: 0 },
    { range: '90-100', count: 0, percentage: 0 }
  ];
  
  let totalStudents = 0;
  classData.value.forEach(c => {
    totalStudents += c.total_students;
    
    // 根据平均分估算各分数段人数
    const avgScore = c.avg_score;
    const students = c.total_students;
    
    if (avgScore >= 90) {
      distribution[4].count += Math.floor(students * 0.6);
      distribution[3].count += Math.floor(students * 0.3);
      distribution[2].count += students - distribution[4].count - distribution[3].count;
    } else if (avgScore >= 80) {
      distribution[3].count += Math.floor(students * 0.5);
      distribution[2].count += Math.floor(students * 0.3);
      distribution[4].count += Math.floor(students * 0.15);
      distribution[1].count += students - distribution[3].count - distribution[2].count - distribution[4].count;
    } else if (avgScore >= 70) {
      distribution[2].count += Math.floor(students * 0.4);
      distribution[3].count += Math.floor(students * 0.25);
      distribution[1].count += Math.floor(students * 0.25);
      distribution[0].count += students - distribution[2].count - distribution[3].count - distribution[1].count;
    } else if (avgScore >= 60) {
      distribution[1].count += Math.floor(students * 0.5);
      distribution[2].count += Math.floor(students * 0.3);
      distribution[0].count += students - distribution[1].count - distribution[2].count;
    } else {
      distribution[0].count += Math.floor(students * 0.6);
      distribution[1].count += students - distribution[0].count;
    }
  });
  
  const maxCount = Math.max(...distribution.map(d => d.count));
  distribution.forEach(d => {
    d.percentage = maxCount > 0 ? (d.count / maxCount) * 100 : 0;
  });
  
  return distribution;
});

const getBarClass = (index) => {
  const classes = ['fail', 'pass', 'medium', 'good', 'excellent'];
  return classes[index];
};

const getBarColor = (index) => {
  const colors = [
    '#ef4444', '#f59e0b', '#3b82f6', '#10b981', '#8b5cf6'
  ];
  return colors[index % colors.length];
};
</script>

<style scoped>
.class-course-analysis {
  padding: 24px;
  min-height: 100vh;
  background: #f5f7fa;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  font-weight: 600;
  color: #333;
  margin: 0 0 8px 0;
}

.page-header p {
  font-size: 14px;
  color: #666;
  margin: 0;
}

.subject-tabs {
  display: flex;
  gap: 12px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

.subject-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  background: #fff;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.subject-btn:hover {
  background: #f0f2f5;
}

.subject-btn.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.overview-section {
  margin-bottom: 24px;
}

.overview-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  padding: 24px;
  color: #fff;
}

.overview-header {
  margin-bottom: 20px;
}

.overview-title {
  font-size: 18px;
  font-weight: 600;
}

.overview-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

.overview-stat {
  text-align: center;
}

.overview-stat .stat-value {
  font-size: 32px;
  font-weight: 700;
  display: block;
}

.overview-stat .stat-label {
  font-size: 13px;
  opacity: 0.9;
}

.distribution-section {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.distribution-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.distribution-chart {
  display: flex;
  justify-content: center;
}

.chart-bars {
  display: flex;
  gap: 32px;
  align-items: flex-end;
  height: 200px;
}

.bar-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.bar-fill {
  width: 48px;
  border-radius: 8px 8px 0 0;
  transition: height 0.5s ease;
}

.bar-fill.fail {
  background: linear-gradient(180deg, #ef4444, #f87171);
}

.bar-fill.pass {
  background: linear-gradient(180deg, #f59e0b, #fbbf24);
}

.bar-fill.medium {
  background: linear-gradient(180deg, #3b82f6, #60a5fa);
}

.bar-fill.good {
  background: linear-gradient(180deg, #10b981, #34d399);
}

.bar-fill.excellent {
  background: linear-gradient(180deg, #8b5cf6, #a78bfa);
}

.bar-label {
  font-size: 12px;
  color: #666;
}

.bar-count {
  font-size: 12px;
  font-weight: 600;
  color: #333;
}

.comparison-section {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.comparison-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.chart-container {
  display: flex;
  justify-content: center;
}

.bar-chart {
  width: 100%;
  max-width: 600px;
}

.bar-rect {
  transition: height 0.5s ease;
}

.table-section {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.table-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.data-table table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #f0f0f0;
}

.data-table th {
  background: #f9fafb;
  font-weight: 600;
  color: #333;
}

.data-table tr:hover {
  background: #f9fafb;
}

@media (max-width: 768px) {
  .overview-stats {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-bars {
    gap: 16px;
  }
  
  .bar-fill {
    width: 32px;
  }
  
  .data-table {
    overflow-x: auto;
  }
}

@media (max-width: 480px) {
  .overview-stats {
    grid-template-columns: 1fr;
  }
}
</style>