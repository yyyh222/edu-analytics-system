<template>
  <div class="class-analysis">
    <div class="page-header">
      <h1>👥 班级学生分析</h1>
      <p>分析各班学生的整体学习情况和成绩分布</p>
    </div>

    <!-- 年级选择 -->
    <div class="grade-filter">
      <select v-model="selectedGrade" class="grade-select">
        <option value="all">全部年级</option>
        <option value="grade7">七年级</option>
        <option value="grade8">八年级</option>
        <option value="grade9">九年级</option>
      </select>
    </div>

    <!-- 统计卡片 -->
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-icon">🏫</div>
        <div class="stat-info">
          <span class="stat-label">班级总数</span>
          <span class="stat-value">{{ classData.length }}</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">👨‍🎓</div>
        <div class="stat-info">
          <span class="stat-label">学生总数</span>
          <span class="stat-value">{{ totalStudents }}</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <span class="stat-label">平均成绩</span>
          <span class="stat-value">{{ avgScore }}</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <span class="stat-label">及格率</span>
          <span class="stat-value">{{ passRate }}%</span>
        </div>
      </div>
    </div>

    <!-- 班级排名 -->
    <div class="ranking-section">
      <h2>🏆 班级综合排名</h2>
      <div class="ranking-list">
        <div 
          v-for="(classItem, index) in rankedClasses" 
          :key="classItem.class_name"
          class="ranking-item"
        >
          <div class="rank-badge" :class="getRankClass(index)">
            {{ index + 1 }}
          </div>
          <div class="class-info">
            <span class="class-name">{{ classItem.class_name }}</span>
            <span class="class-detail">{{ classItem.total_students }}人 · 平均分{{ classItem.avg_score }}</span>
          </div>
          <div class="class-score">
            <span class="score-label">综合评分</span>
            <span class="score-value">{{ classItem.composite_score.toFixed(1) }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 班级详情 -->
    <div class="class-detail-section">
      <h2>📋 班级详情</h2>
      <div class="class-grid">
        <div 
          v-for="classItem in classData" 
          :key="classItem.class_name"
          class="class-card"
        >
          <div class="class-header">
            <span class="class-title">{{ classItem.class_name }}</span>
            <span class="student-count">{{ classItem.total_students }}人</span>
          </div>
          <div class="class-stats">
            <div class="stat-row">
              <span class="stat-label">平均分</span>
              <span class="stat-value">{{ classItem.avg_score }}分</span>
            </div>
            <div class="stat-row">
              <span class="stat-label">及格率</span>
              <span class="stat-value">{{ classItem.pass_rate }}%</span>
            </div>
            <div class="stat-row">
              <span class="stat-label">优秀率</span>
              <span class="stat-value">{{ classItem.excellent_rate }}%</span>
            </div>
          </div>
          <div class="progress-section">
            <div class="progress-item">
              <span class="progress-label">及格率</span>
              <div class="progress-bar">
                <div 
                  class="progress-fill" 
                  :style="{ width: classItem.pass_rate + '%' }"
                  :class="getProgressClass(classItem.pass_rate)"
                ></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const selectedGrade = ref('all');

const classData = [
  { class_name: '九年级(1)班', total_students: 32, avg_score: 85.6, pass_rate: 96.9, excellent_rate: 43.8, composite_score: 92.5 },
  { class_name: '九年级(2)班', total_students: 30, avg_score: 82.3, pass_rate: 93.3, excellent_rate: 36.7, composite_score: 87.8 },
  { class_name: '九年级(3)班', total_students: 28, avg_score: 88.1, pass_rate: 100, excellent_rate: 50.0, composite_score: 94.2 },
  { class_name: '九年级(4)班', total_students: 25, avg_score: 79.5, pass_rate: 92.0, excellent_rate: 28.0, composite_score: 82.6 },
  { class_name: '九年级(5)班', total_students: 22, avg_score: 90.2, pass_rate: 100, excellent_rate: 59.1, composite_score: 96.8 },
  { class_name: '九年级(6)班', total_students: 31, avg_score: 76.8, pass_rate: 87.1, excellent_rate: 22.6, composite_score: 78.4 }
];

const totalStudents = computed(() => {
  return classData.reduce((sum, c) => sum + c.total_students, 0);
});

const avgScore = computed(() => {
  if (classData.length === 0) return 0;
  return (classData.reduce((sum, c) => sum + c.avg_score, 0) / classData.length).toFixed(1);
});

const passRate = computed(() => {
  if (classData.length === 0) return 0;
  return (classData.reduce((sum, c) => sum + c.pass_rate, 0) / classData.length).toFixed(1);
});

const rankedClasses = computed(() => {
  return [...classData].sort((a, b) => b.composite_score - a.composite_score);
});

const getRankClass = (index) => {
  if (index === 0) return 'gold';
  if (index === 1) return 'silver';
  if (index === 2) return 'bronze';
  return 'normal';
};

const getProgressClass = (rate) => {
  if (rate >= 95) return 'high';
  if (rate >= 80) return 'medium';
  return 'low';
};
</script>

<style scoped>
.class-analysis {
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

.grade-filter {
  margin-bottom: 24px;
}

.grade-select {
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  background: #fff;
  cursor: pointer;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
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
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.stat-icon {
  font-size: 28px;
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-label {
  font-size: 12px;
  color: #888;
}

.stat-value {
  font-size: 20px;
  font-weight: 600;
  color: #333;
}

.ranking-section {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.ranking-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.ranking-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.ranking-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 12px 16px;
  background: #f9fafb;
  border-radius: 8px;
}

.rank-badge {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 700;
  background: #e5e7eb;
  color: #6b7280;
}

.rank-badge.gold {
  background: linear-gradient(135deg, #fbbf24, #f59e0b);
  color: #fff;
}

.rank-badge.silver {
  background: linear-gradient(135deg, #9ca3af, #6b7280);
  color: #fff;
}

.rank-badge.bronze {
  background: linear-gradient(135deg, #d97706, #b45309);
  color: #fff;
}

.class-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.class-name {
  font-size: 15px;
  font-weight: 600;
  color: #333;
}

.class-detail {
  font-size: 12px;
  color: #888;
}

.class-score {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
}

.score-label {
  font-size: 12px;
  color: #888;
}

.score-value {
  font-size: 20px;
  font-weight: 700;
  color: #667eea;
}

.class-detail-section {
  margin-top: 24px;
}

.class-detail-section h2 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
}

.class-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.class-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.class-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.class-title {
  font-size: 15px;
  font-weight: 600;
  color: #333;
}

.student-count {
  font-size: 13px;
  color: #667eea;
  font-weight: 500;
}

.class-stats {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 16px;
}

.stat-row {
  display: flex;
  justify-content: space-between;
}

.stat-row .stat-label {
  font-size: 13px;
  color: #888;
}

.stat-row .stat-value {
  font-size: 14px;
  font-weight: 600;
  color: #333;
}

.progress-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.progress-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.progress-label {
  font-size: 12px;
  color: #888;
}

.progress-bar {
  height: 6px;
  background: #f0f0f0;
  border-radius: 3px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  border-radius: 3px;
  transition: width 0.3s ease;
}

.progress-fill.high {
  background: linear-gradient(90deg, #10b981, #34d399);
}

.progress-fill.medium {
  background: linear-gradient(90deg, #f59e0b, #fbbf24);
}

.progress-fill.low {
  background: linear-gradient(90deg, #ef4444, #f87171);
}

@media (max-width: 1024px) {
  .class-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .class-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
}
</style>