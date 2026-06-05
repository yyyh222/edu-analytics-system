<template>
  <div class="student-personal-plan">
    <div class="dashboard-header">
      <h1>个人计划</h1>
      <p>管理您的学习目标和任务</p>
    </div>

    <div class="plan-container">
      <!-- 计划分类标签 -->
      <div class="plan-tabs">
        <button 
          v-for="tab in planTabs" 
          :key="tab.value"
          :class="['tab-button', activeTab === tab.value ? 'active' : '']"
          @click="activeTab = tab.value"
        >
          {{ tab.label }}
        </button>
      </div>

      <!-- 计划内容区域 -->
      <div class="plan-content">
        <!-- 长期目标 -->
        <div v-if="activeTab === 'long-term'" class="plan-section">
          <div class="section-header">
            <h2>长期目标</h2>
            <button class="add-button" @click="showAddModal('long-term')">
              ➕ 添加目标
            </button>
          </div>
          <div class="goal-list">
            <div 
              v-for="goal in longTermGoals" 
              :key="goal.id" 
              class="goal-card"
            >
              <div class="goal-header">
                <h3 class="goal-title">{{ goal.title }}</h3>
                <div class="goal-actions">
                  <button class="action-icon" @click="editGoal(goal, 'long-term')">✏️</button>
                  <button class="action-icon" @click="deleteGoal(goal.id, 'long-term')">🗑️</button>
                </div>
              </div>
              <div class="goal-description">{{ goal.description }}</div>
              <div class="goal-meta">
                <span class="goal-deadline">截止日期: {{ goal.deadline }}</span>
                <div class="goal-progress">
                  <div class="progress-bar">
                    <div 
                      class="progress-fill" 
                      :style="{ width: goal.progress + '%' }"
                    ></div>
                  </div>
                  <span class="progress-text">{{ goal.progress }}%</span>
                </div>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="longTermGoals.length === 0" class="empty-state">
            <div class="empty-icon">🎯</div>
            <p class="empty-text">暂无长期目标</p>
            <p class="empty-desc">点击上方按钮添加您的长期学习目标</p>
          </div>
        </div>

        <!-- 短期任务 -->
        <div v-else-if="activeTab === 'short-term'" class="plan-section">
          <div class="section-header">
            <h2>短期任务</h2>
            <button class="add-button" @click="showAddModal('short-term')">
              ➕ 添加任务
            </button>
          </div>
          <div class="task-list">
            <div 
              v-for="task in shortTermTasks" 
              :key="task.id" 
              class="task-item"
            >
              <div class="task-checkbox">
                <input 
                  type="checkbox" 
                  :checked="task.completed" 
                  @change="toggleTaskCompletion(task.id)"
                />
              </div>
              <div class="task-content">
                <div class="task-title" :class="{ 'completed': task.completed }">{{ task.title }}</div>
                <div class="task-meta">
                  <span class="task-deadline">{{ task.deadline }}</span>
                  <span class="task-priority" :class="task.priority">
                    {{ task.priority === 'high' ? '高' : task.priority === 'medium' ? '中' : '低' }}
                  </span>
                </div>
              </div>
              <div class="task-actions">
                <button class="action-icon" @click="editTask(task)">✏️</button>
                <button class="action-icon" @click="deleteTask(task.id)">🗑️</button>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="shortTermTasks.length === 0" class="empty-state">
            <div class="empty-icon">✅</div>
            <p class="empty-text">暂无短期任务</p>
            <p class="empty-desc">点击上方按钮添加您的短期学习任务</p>
          </div>
        </div>

        <!-- 学习计划 -->
        <div v-else-if="activeTab === 'study-plan'" class="plan-section">
          <div class="section-header">
            <h2>学习计划</h2>
            <button class="add-button" @click="showAddModal('study-plan')">
              ➕ 添加计划
            </button>
          </div>
          <div class="study-plan-list">
            <div 
              v-for="plan in studyPlans" 
              :key="plan.id" 
              class="study-plan-card"
            >
              <div class="plan-header">
                <h3 class="plan-title">{{ plan.title }}</h3>
                <span class="plan-duration">{{ plan.duration }}</span>
              </div>
              <div class="plan-description">{{ plan.description }}</div>
              <div class="plan-details">
                <div class="plan-item" v-for="(item, index) in plan.items" :key="index">
                  <span class="item-number">{{ index + 1 }}.</span>
                  <span class="item-content">{{ item }}</span>
                </div>
              </div>
              <div class="plan-actions">
                <button class="action-button">查看详情</button>
                <button class="action-button edit-button">编辑</button>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="studyPlans.length === 0" class="empty-state">
            <div class="empty-icon">📅</div>
            <p class="empty-text">暂无学习计划</p>
            <p class="empty-desc">点击上方按钮添加您的学习计划</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 添加/编辑模态框 -->
    <div v-if="showModal" class="modal-overlay" @click="closeModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>{{ isEditing ? '编辑' : '添加' }} {{ modalType === 'long-term' ? '长期目标' : modalType === 'short-term' ? '短期任务' : '学习计划' }}</h3>
          <button class="close-button" @click="closeModal">✕</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="savePlan">
            <div class="form-group">
              <label>标题</label>
              <input 
                type="text" 
                v-model="formData.title" 
                required 
                class="form-input"
              />
            </div>
            <div class="form-group">
              <label>描述</label>
              <textarea 
                v-model="formData.description" 
                class="form-textarea"
              ></textarea>
            </div>
            <div class="form-group" v-if="modalType === 'long-term'">
              <label>截止日期</label>
              <input 
                type="date" 
                v-model="formData.deadline" 
                required 
                class="form-input"
              />
            </div>
            <div class="form-group" v-if="modalType === 'long-term'">
              <label>进度</label>
              <input 
                type="range" 
                v-model="formData.progress" 
                min="0" 
                max="100" 
                class="form-range"
              />
              <span class="progress-value">{{ formData.progress }}%</span>
            </div>
            <div class="form-group" v-if="modalType === 'short-term'">
              <label>截止日期</label>
              <input 
                type="date" 
                v-model="formData.deadline" 
                required 
                class="form-input"
              />
            </div>
            <div class="form-group" v-if="modalType === 'short-term'">
              <label>优先级</label>
              <select v-model="formData.priority" class="form-select">
                <option value="high">高</option>
                <option value="medium">中</option>
                <option value="low">低</option>
              </select>
            </div>
            <div class="form-group" v-if="modalType === 'study-plan'">
              <label>持续时间</label>
              <input 
                type="text" 
                v-model="formData.duration" 
                placeholder="例如：2024年3月-2024年6月" 
                class="form-input"
              />
            </div>
            <div class="form-group" v-if="modalType === 'study-plan'">
              <label>计划内容</label>
              <div v-for="(item, index) in formData.items" :key="index" class="plan-item-input">
                <input 
                  type="text" 
                  v-model="formData.items[index]" 
                  placeholder="输入计划项" 
                  class="form-input"
                />
                <button type="button" class="remove-item" @click="removePlanItem(index)">🗑️</button>
              </div>
              <button type="button" class="add-item" @click="addPlanItem">
                ➕ 添加计划项
              </button>
            </div>
            <div class="modal-actions">
              <button type="button" class="cancel-button" @click="closeModal">取消</button>
              <button type="submit" class="save-button">保存</button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentPersonalPlan',
  data() {
    return {
      activeTab: 'long-term',
      planTabs: [
        { label: '长期目标', value: 'long-term' },
        { label: '短期任务', value: 'short-term' },
        { label: '学习计划', value: 'study-plan' }
      ],
      longTermGoals: [
        {
          id: 1,
          title: '通过英语六级考试',
          description: '在2024年6月前通过英语六级考试，分数达到550分以上',
          deadline: '2024-06-15',
          progress: 60
        },
        {
          id: 2,
          title: '学习Web前端开发',
          description: '掌握HTML、CSS、JavaScript、Vue等前端技术，能够独立开发网站',
          deadline: '2024-12-31',
          progress: 30
        }
      ],
      shortTermTasks: [
        {
          id: 1,
          title: '完成高等数学作业',
          deadline: '2024-04-15',
          priority: 'high',
          completed: false
        },
        {
          id: 2,
          title: '复习英语单词',
          deadline: '2024-04-12',
          priority: 'medium',
          completed: true
        },
        {
          id: 3,
          title: '阅读计算机基础教材',
          deadline: '2024-04-20',
          priority: 'low',
          completed: false
        }
      ],
      studyPlans: [
        {
          id: 1,
          title: '2024年春季学期学习计划',
          description: '2024年春季学期的学习安排',
          duration: '2024年3月-2024年6月',
          items: [
            '每周一、三、五上午学习高等数学',
            '每周二、四下午学习英语',
            '每周六全天学习计算机课程',
            '每周日复习一周所学内容'
          ]
        }
      ],
      showModal: false,
      modalType: '',
      isEditing: false,
      editingId: null,
      formData: {
        title: '',
        description: '',
        deadline: '',
        progress: 0,
        priority: 'medium',
        duration: '',
        items: ['']
      }
    };
  },
  methods: {
    showAddModal(type) {
      this.modalType = type;
      this.isEditing = false;
      this.editingId = null;
      this.formData = {
        title: '',
        description: '',
        deadline: '',
        progress: 0,
        priority: 'medium',
        duration: '',
        items: ['']
      };
      this.showModal = true;
    },
    editGoal(goal, type) {
      this.modalType = type;
      this.isEditing = true;
      this.editingId = goal.id;
      this.formData = { ...goal };
      this.showModal = true;
    },
    editTask(task) {
      this.modalType = 'short-term';
      this.isEditing = true;
      this.editingId = task.id;
      this.formData = { ...task };
      this.showModal = true;
    },
    closeModal() {
      this.showModal = false;
    },
    savePlan() {
      if (this.isEditing) {
        if (this.modalType === 'long-term') {
          const index = this.longTermGoals.findIndex(g => g.id === this.editingId);
          if (index !== -1) {
            this.longTermGoals[index] = { ...this.formData };
          }
        } else if (this.modalType === 'short-term') {
          const index = this.shortTermTasks.findIndex(t => t.id === this.editingId);
          if (index !== -1) {
            this.shortTermTasks[index] = { ...this.formData };
          }
        }
      } else {
        if (this.modalType === 'long-term') {
          this.longTermGoals.push({
            ...this.formData,
            id: Date.now()
          });
        } else if (this.modalType === 'short-term') {
          this.shortTermTasks.push({
            ...this.formData,
            id: Date.now(),
            completed: false
          });
        } else if (this.modalType === 'study-plan') {
          this.studyPlans.push({
            ...this.formData,
            id: Date.now()
          });
        }
      }
      this.closeModal();
    },
    deleteGoal(id, type) {
      if (type === 'long-term') {
        this.longTermGoals = this.longTermGoals.filter(g => g.id !== id);
      }
    },
    deleteTask(id) {
      this.shortTermTasks = this.shortTermTasks.filter(t => t.id !== id);
    },
    toggleTaskCompletion(id) {
      const task = this.shortTermTasks.find(t => t.id === id);
      if (task) {
        task.completed = !task.completed;
      }
    },
    addPlanItem() {
      this.formData.items.push('');
    },
    removePlanItem(index) {
      if (this.formData.items.length > 1) {
        this.formData.items.splice(index, 1);
      }
    }
  }
};
</script>

<style scoped>
.student-personal-plan {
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

.plan-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 计划分类标签 */
.plan-tabs {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}

.tab-button {
  padding: 10px 20px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.tab-button:hover {
  background-color: var(--bg-secondary);
  border-color: var(--accent);
}

.tab-button.active {
  background-color: var(--accent);
  color: white;
  border-color: var(--accent);
}

/* 计划内容区域 */
.plan-content {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.plan-section {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.section-header h2 {
  color: var(--text);
  font-size: 18px;
  margin: 0;
}

.add-button {
  padding: 8px 16px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--accent);
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.add-button:hover {
  background-color: #2563eb;
}

/* 长期目标 */
.goal-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.goal-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 15px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.goal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.goal-title {
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.goal-actions {
  display: flex;
  gap: 5px;
}

.action-icon {
  background: none;
  border: none;
  font-size: 16px;
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
  transition: background-color 0.3s ease;
}

.action-icon:hover {
  background-color: var(--bg);
}

.goal-description {
  color: var(--text-secondary);
  font-size: 14px;
  margin-bottom: 15px;
  line-height: 1.4;
}

.goal-meta {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.goal-deadline {
  color: var(--text-secondary);
  font-size: 14px;
}

.goal-progress {
  display: flex;
  align-items: center;
  gap: 10px;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background-color: var(--border);
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background-color: var(--success);
  transition: width 0.3s ease;
}

.progress-text {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
  min-width: 40px;
}

/* 短期任务 */
.task-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 12px;
  background: var(--bg-secondary);
  border-radius: 8px;
  border: 1px solid var(--border);
  transition: all 0.3s ease;
}

.task-item:hover {
  box-shadow: var(--shadow-sm);
}

.task-checkbox input {
  width: 18px;
  height: 18px;
  cursor: pointer;
}

.task-content {
  flex: 1;
}

.task-title {
  color: var(--text);
  font-size: 15px;
  font-weight: 500;
  margin-bottom: 4px;
  transition: text-decoration 0.3s ease;
}

.task-title.completed {
  text-decoration: line-through;
  color: var(--text-secondary);
}

.task-meta {
  display: flex;
  gap: 15px;
  font-size: 13px;
  color: var(--text-secondary);
}

.task-priority {
  padding: 2px 8px;
  border-radius: 10px;
  font-weight: 500;
  font-size: 12px;
}

.task-priority.high {
  background: var(--error-bg);
  color: var(--error);
}

.task-priority.medium {
  background: var(--warning-bg);
  color: var(--warning);
}

.task-priority.low {
  background: var(--success-bg);
  color: var(--success);
}

/* 学习计划 */
.study-plan-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.study-plan-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 15px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
}

.plan-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.plan-title {
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.plan-duration {
  background: var(--accent-bg);
  color: var(--accent);
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.plan-description {
  color: var(--text-secondary);
  font-size: 14px;
  margin-bottom: 15px;
  line-height: 1.4;
}

.plan-details {
  margin-bottom: 15px;
}

.plan-item {
  display: flex;
  gap: 10px;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text);
}

.item-number {
  font-weight: 600;
  color: var(--accent);
  min-width: 20px;
}

.plan-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
}

.action-button {
  padding: 6px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.action-button:hover {
  background-color: var(--bg-secondary);
  border-color: var(--accent);
  color: var(--accent);
}

.edit-button:hover {
  color: var(--warning);
  border-color: var(--warning);
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 60px 20px;
  background: var(--bg-secondary);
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
  max-width: 500px;
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--border);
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
  gap: 15px;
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
.form-textarea,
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
.form-textarea:focus,
.form-select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.form-textarea {
  resize: vertical;
  min-height: 100px;
}

.form-range {
  width: 100%;
  cursor: pointer;
}

.progress-value {
  font-size: 14px;
  color: var(--text);
  font-weight: 500;
  text-align: center;
}

.plan-item-input {
  display: flex;
  gap: 10px;
  align-items: center;
}

.remove-item {
  background: none;
  border: none;
  font-size: 16px;
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
  transition: background-color 0.3s ease;
}

.remove-item:hover {
  background-color: var(--bg-secondary);
}

.add-item {
  padding: 8px 16px;
  border: 1px dashed var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text-secondary);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 5px;
}

.add-item:hover {
  border-color: var(--accent);
  color: var(--accent);
}

.modal-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
  margin-top: 20px;
  padding-top: 15px;
  border-top: 1px solid var(--border);
}

.cancel-button {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.cancel-button:hover {
  background-color: var(--bg-secondary);
}

.save-button {
  padding: 8px 16px;
  border: 1px solid var(--accent);
  border-radius: 6px;
  background-color: var(--accent);
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.save-button:hover {
  background-color: #2563eb;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .student-personal-plan {
    padding: 10px;
  }
  
  .plan-tabs {
    flex-wrap: wrap;
  }
  
  .tab-button {
    flex: 1;
    min-width: 100px;
  }
  
  .task-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .task-content {
    width: 100%;
  }
  
  .modal-content {
    width: 95%;
    padding: 15px;
  }
}
</style>