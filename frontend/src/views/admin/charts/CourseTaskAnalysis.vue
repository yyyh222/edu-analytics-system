<template>
  <div class="task-analysis">
    <div class="page-header">
      <h1>📝 作业任务分析</h1>
      <p>分析各科作业完成情况和学生表现</p>
    </div>

    <!-- 学科选择 -->
    <div class="subject-filter">
      <select v-model="selectedSubject" class="subject-select">
        <option value="all">全部学科</option>
        <option value="math">数学</option>
        <option value="chinese">语文</option>
        <option value="english">英语</option>
        <option value="physics">物理</option>
        <option value="chemistry">化学</option>
      </select>
    </div>

    <!-- 统计卡片 -->
    <div class="stats-row">
      <div class="stat-card">
        <div class="stat-icon bg-blue">📋</div>
        <div class="stat-content">
          <h3>任务总数</h3>
          <p class="stat-value">{{ totalTasks }}</p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-green">✅</div>
        <div class="stat-content">
          <h3>完成率</h3>
          <p class="stat-value">{{ completionRate }}%</p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-purple">📊</div>
        <div class="stat-content">
          <h3>平均分</h3>
          <p class="stat-value">{{ avgScore }}</p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon bg-orange">⏰</div>
        <div class="stat-content">
          <h3>按时提交率</h3>
          <p class="stat-value">{{ onTimeRate }}%</p>
        </div>
      </div>
    </div>

    <!-- 任务列表 -->
    <div class="task-list">
      <div 
        v-for="task in filteredTasks" 
        :key="task.task_id"
        class="task-card"
      >
        <div class="task-header">
          <div class="task-info">
            <span class="task-subject">{{ getSubjectName(task.subject) }}</span>
            <span class="task-name">{{ task.task_name }}</span>
          </div>
          <span :class="['task-status', task.status]">
            {{ getStatusText(task.status) }}
          </span>
        </div>
        <div class="task-details">
          <div class="detail-item">
            <span class="detail-label">发布时间</span>
            <span class="detail-value">{{ task.publish_time }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">截止时间</span>
            <span class="detail-value">{{ task.due_time }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">完成人数</span>
            <span class="detail-value">{{ task.completed_count }}/{{ task.total_count }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">平均分</span>
            <span class="detail-value">{{ task.average_score }}分</span>
          </div>
        </div>
        <div class="task-progress">
          <div class="progress-info">
            <span>完成进度</span>
            <span>{{ task.completion_rate }}%</span>
          </div>
          <div class="progress-bar">
            <div 
              class="progress-fill" 
              :style="{ width: task.completion_rate + '%' }"
            ></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const selectedSubject = ref('all');

const taskData = [
  { task_id: 'T001', subject: 'math', task_name: '一元二次方程练习', publish_time: '2024-01-15', due_time: '2024-01-20', status: 'completed', completed_count: 118, total_count: 120, average_score: 82.5, completion_rate: 98.3 },
  { task_id: 'T002', subject: 'math', task_name: '二次函数应用题', publish_time: '2024-01-18', due_time: '2024-01-23', status: 'completed', completed_count: 112, total_count: 120, average_score: 76.8, completion_rate: 93.3 },
  { task_id: 'T003', subject: 'chinese', task_name: '诗歌鉴赏练习', publish_time: '2024-01-16', due_time: '2024-01-21', status: 'completed', completed_count: 115, total_count: 120, average_score: 78.3, completion_rate: 95.8 },
  { task_id: 'T004', subject: 'english', task_name: 'Unit 3 词汇练习', publish_time: '2024-01-17', due_time: '2024-01-22', status: 'completed', completed_count: 116, total_count: 120, average_score: 84.2, completion_rate: 96.7 },
  { task_id: 'T005', subject: 'physics', task_name: '牛顿运动定律习题', publish_time: '2024-01-19', due_time: '2024-01-24', status: 'active', completed_count: 98, total_count: 120, average_score: 72.1, completion_rate: 81.7 },
  { task_id: 'T006', subject: 'chemistry', task_name: '元素周期律练习', publish_time: '2024-01-20', due_time: '2024-01-25', status: 'active', completed_count: 85, total_count: 120, average_score: 68.5, completion_rate: 70.8 },
  { task_id: 'T007', subject: 'math', task_name: '圆的性质复习', publish_time: '2024-01-21', due_time: '2024-01-26', status: 'pending', completed_count: 0, total_count: 120, average_score: 0, completion_rate: 0 },
  { task_id: 'T008', subject: 'chinese', task_name: '文言文翻译作业', publish_time: '2024-01-22', due_time: '2024-01-27', status: 'pending', completed_count: 0, total_count: 120, average_score: 0, completion_rate: 0 }
];

const subjectNames = {
  math: '数学',
  chinese: '语文',
  english: '英语',
  physics: '物理',
  chemistry: '化学'
};

const filteredTasks = computed(() => {
  if (selectedSubject.value === 'all') {
    return taskData;
  }
  return taskData.filter(task => task.subject === selectedSubject.value);
});

const totalTasks = computed(() => filteredTasks.value.length);

const completionRate = computed(() => {
  if (filteredTasks.value.length === 0) return 0;
  const sum = filteredTasks.value.reduce((acc, task) => acc + task.completion_rate, 0);
  return (sum / filteredTasks.value.length).toFixed(1);
});

const avgScore = computed(() => {
  const completedTasks = filteredTasks.value.filter(t => t.status === 'completed');
  if (completedTasks.length === 0) return 0;
  const sum = completedTasks.reduce((acc, task) => acc + task.average_score, 0);
  return (sum / completedTasks.length).toFixed(1);
});

const onTimeRate = computed(() => {
  const completedTasks = filteredTasks.value.filter(t => t.status === 'completed');
  if (completedTasks.length === 0) return 0;
  const onTimeCount = completedTasks.filter(t => t.completion_rate >= 90).length;
  return ((onTimeCount / completedTasks.length) * 100).toFixed(1);
});

const getSubjectName = (subject) => subjectNames[subject] || subject;

const getStatusText = (status) => {
  const texts = {
    completed: '已完成',
    active: '进行中',
    pending: '未开始'
  };
  return texts[status] || status;
};
</script>

<style scoped>
.task-analysis {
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

.subject-filter {
  margin-bottom: 24px;
}

.subject-select {
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  background: #fff;
  cursor: pointer;
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.stat-icon.bg-blue {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.stat-icon.bg-green {
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
}

.stat-icon.bg-purple {
  background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
}

.stat-icon.bg-orange {
  background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
}

.stat-content h3 {
  font-size: 13px;
  color: #888;
  margin: 0 0 4px 0;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #333;
  margin: 0;
}

.task-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.task-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.task-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.task-subject {
  padding: 4px 12px;
  background: #667eea;
  color: #fff;
  border-radius: 20px;
  font-size: 12px;
}

.task-name {
  font-size: 15px;
  font-weight: 600;
  color: #333;
}

.task-status {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.task-status.completed {
  background: #dcfce7;
  color: #16a34a;
}

.task-status.active {
  background: #fef3c7;
  color: #d97706;
}

.task-status.pending {
  background: #f3f4f6;
  color: #6b7280;
}

.task-details {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  padding: 16px;
  background: #f9fafb;
  border-radius: 8px;
  margin-bottom: 16px;
}

.detail-item {
  display: flex;
  flex-direction: column;
}

.detail-label {
  font-size: 12px;
  color: #888;
  margin-bottom: 4px;
}

.detail-value {
  font-size: 14px;
  font-weight: 600;
  color: #333;
}

.task-progress {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.progress-info {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  color: #666;
}

.progress-bar {
  height: 6px;
  background: #f0f0f0;
  border-radius: 3px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
  border-radius: 3px;
  transition: width 0.3s ease;
}

@media (max-width: 768px) {
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .task-details {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 480px) {
  .stats-row {
    grid-template-columns: 1fr;
  }
  
  .task-details {
    grid-template-columns: 1fr;
  }
}
</style>