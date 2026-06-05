<template>
  <div class="student-plan">
    <div class="page-header">
      <h2>学习计划</h2>
      <p>制定和管理你的学习计划</p>
    </div>
    
    <div class="plan-actions">
      <el-button type="primary" @click="addPlan">
        <span class="add-icon">➕</span>
        添加学习计划
      </el-button>
      <el-button @click="exportPlan">
        <span class="export-icon">📤</span>
        导出计划
      </el-button>
    </div>
    
    <div class="plan-stats">
      <div class="stat-card">
        <div class="stat-icon">📅</div>
        <div class="stat-info">
          <div class="stat-value">{{ totalPlans }}</div>
          <div class="stat-label">总计划数</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <div class="stat-value">{{ completedPlans }}</div>
          <div class="stat-label">已完成</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">⏳</div>
        <div class="stat-info">
          <div class="stat-value">{{ inProgressPlans }}</div>
          <div class="stat-label">进行中</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <div class="stat-value">{{ completionRate }}%</div>
          <div class="stat-label">完成率</div>
        </div>
      </div>
    </div>
    
    <div class="plan-tabs">
      <el-tabs v-model="activeTab">
        <el-tab-pane label="全部" name="all">
          <div class="plan-list">
            <div v-for="plan in plans" :key="plan.id" class="plan-card" :class="plan.status">
              <div class="plan-header">
                <h4 class="plan-title">{{ plan.title }}</h4>
                <el-tag :type="getStatusTag(plan.status)">{{ plan.status }}</el-tag>
              </div>
              <div class="plan-info">
                <div class="info-item">
                  <span class="info-label">开始时间：</span>
                  <span class="info-value">{{ plan.startDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">结束时间：</span>
                  <span class="info-value">{{ plan.endDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">优先级：</span>
                  <span class="info-value">{{ plan.priority }}</span>
                </div>
              </div>
              <div class="plan-description">
                {{ plan.description }}
              </div>
              <div class="plan-progress">
                <div class="progress-info">
                  <span>进度</span>
                  <span>{{ plan.progress }}%</span>
                </div>
                <el-progress :percentage="plan.progress" :status="getProgressStatus(plan.progress)" />
              </div>
              <div class="plan-actions">
                <el-button size="small" @click="editPlan(plan)">编辑</el-button>
                <el-button size="small" type="primary" @click="viewPlanDetails(plan)">详情</el-button>
                <el-button size="small" type="success" v-if="plan.status === '进行中'" @click="completePlan(plan)">完成</el-button>
              </div>
            </div>
          </div>
        </el-tab-pane>
        <el-tab-pane label="进行中" name="inProgress">
          <div class="plan-list">
            <div v-for="plan in inProgressPlansList" :key="plan.id" class="plan-card" :class="plan.status">
              <div class="plan-header">
                <h4 class="plan-title">{{ plan.title }}</h4>
                <el-tag :type="getStatusTag(plan.status)">{{ plan.status }}</el-tag>
              </div>
              <div class="plan-info">
                <div class="info-item">
                  <span class="info-label">开始时间：</span>
                  <span class="info-value">{{ plan.startDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">结束时间：</span>
                  <span class="info-value">{{ plan.endDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">优先级：</span>
                  <span class="info-value">{{ plan.priority }}</span>
                </div>
              </div>
              <div class="plan-description">
                {{ plan.description }}
              </div>
              <div class="plan-progress">
                <div class="progress-info">
                  <span>进度</span>
                  <span>{{ plan.progress }}%</span>
                </div>
                <el-progress :percentage="plan.progress" :status="getProgressStatus(plan.progress)" />
              </div>
              <div class="plan-actions">
                <el-button size="small" @click="editPlan(plan)">编辑</el-button>
                <el-button size="small" type="primary" @click="viewPlanDetails(plan)">详情</el-button>
                <el-button size="small" type="success" @click="completePlan(plan)">完成</el-button>
              </div>
            </div>
          </div>
        </el-tab-pane>
        <el-tab-pane label="已完成" name="completed">
          <div class="plan-list">
            <div v-for="plan in completedPlansList" :key="plan.id" class="plan-card" :class="plan.status">
              <div class="plan-header">
                <h4 class="plan-title">{{ plan.title }}</h4>
                <el-tag :type="getStatusTag(plan.status)">{{ plan.status }}</el-tag>
              </div>
              <div class="plan-info">
                <div class="info-item">
                  <span class="info-label">开始时间：</span>
                  <span class="info-value">{{ plan.startDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">结束时间：</span>
                  <span class="info-value">{{ plan.endDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">优先级：</span>
                  <span class="info-value">{{ plan.priority }}</span>
                </div>
              </div>
              <div class="plan-description">
                {{ plan.description }}
              </div>
              <div class="plan-progress">
                <div class="progress-info">
                  <span>进度</span>
                  <span>{{ plan.progress }}%</span>
                </div>
                <el-progress :percentage="plan.progress" :status="getProgressStatus(plan.progress)" />
              </div>
              <div class="plan-actions">
                <el-button size="small" @click="viewPlanDetails(plan)">详情</el-button>
              </div>
            </div>
          </div>
        </el-tab-pane>
      </el-tabs>
    </div>
    
    <!-- 添加/编辑计划对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑学习计划' : '添加学习计划'"
      width="500px"
    >
      <el-form :model="planForm" label-width="100px">
        <el-form-item label="计划标题">
          <el-input v-model="planForm.title" />
        </el-form-item>
        <el-form-item label="开始时间">
          <el-date-picker
            v-model="planForm.startDate"
            type="date"
            placeholder="选择日期"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="结束时间">
          <el-date-picker
            v-model="planForm.endDate"
            type="date"
            placeholder="选择日期"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="优先级">
          <el-select v-model="planForm.priority">
            <el-option label="高" value="高" />
            <el-option label="中" value="中" />
            <el-option label="低" value="低" />
          </el-select>
        </el-form-item>
        <el-form-item label="计划内容">
          <el-input
            v-model="planForm.description"
            type="textarea"
            rows="4"
          />
        </el-form-item>
        <el-form-item label="进度">
          <el-slider v-model="planForm.progress" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="planForm.status">
            <el-option label="进行中" value="进行中" />
            <el-option label="已完成" value="已完成" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="savePlan">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
export default {
  name: 'StudentPlan',
  data() {
    return {
      activeTab: 'all',
      dialogVisible: false,
      isEdit: false,
      selectedPlan: null,
      planForm: {
        title: '',
        startDate: '',
        endDate: '',
        priority: '中',
        description: '',
        progress: 0,
        status: '进行中'
      },
      plans: [
        {
          id: 1,
          title: '高等数学复习',
          startDate: '2024-01-01',
          endDate: '2024-01-15',
          priority: '高',
          description: '复习高等数学上册的所有知识点，重点是微积分部分',
          progress: 75,
          status: '进行中'
        },
        {
          id: 2,
          title: '英语四级备考',
          startDate: '2024-01-01',
          endDate: '2024-06-15',
          priority: '中',
          description: '每天背单词，做真题，提高英语水平',
          progress: 40,
          status: '进行中'
        },
        {
          id: 3,
          title: '计算机基础实验',
          startDate: '2023-12-15',
          endDate: '2023-12-30',
          priority: '高',
          description: '完成计算机基础课程的所有实验',
          progress: 100,
          status: '已完成'
        },
        {
          id: 4,
          title: '人工智能导论学习',
          startDate: '2024-01-10',
          endDate: '2024-02-10',
          priority: '中',
          description: '学习人工智能的基本概念和应用',
          progress: 20,
          status: '进行中'
        }
      ]
    };
  },
  computed: {
    totalPlans() {
      return this.plans.length;
    },
    completedPlans() {
      return this.plans.filter(plan => plan.status === '已完成').length;
    },
    inProgressPlans() {
      return this.plans.filter(plan => plan.status === '进行中').length;
    },
    completionRate() {
      if (this.plans.length === 0) return 0;
      return Math.round((this.completedPlans / this.plans.length) * 100);
    },
    inProgressPlansList() {
      return this.plans.filter(plan => plan.status === '进行中');
    },
    completedPlansList() {
      return this.plans.filter(plan => plan.status === '已完成');
    }
  },
  methods: {
    addPlan() {
      this.isEdit = false;
      this.planForm = {
        title: '',
        startDate: '',
        endDate: '',
        priority: '中',
        description: '',
        progress: 0,
        status: '进行中'
      };
      this.dialogVisible = true;
    },
    editPlan(plan) {
      this.isEdit = true;
      this.selectedPlan = plan;
      this.planForm = { ...plan };
      this.dialogVisible = true;
    },
    savePlan() {
      if (this.isEdit) {
        // 编辑现有计划
        const index = this.plans.findIndex(p => p.id === this.selectedPlan.id);
        if (index !== -1) {
          this.plans[index] = { ...this.planForm };
        }
      } else {
        // 添加新计划
        const newPlan = {
          ...this.planForm,
          id: this.plans.length + 1
        };
        this.plans.push(newPlan);
      }
      this.dialogVisible = false;
      this.$message.success(this.isEdit ? '计划更新成功' : '计划添加成功');
    },
    viewPlanDetails(plan) {
      // 实际应用中，这里可以打开详情对话框
      console.log('查看计划详情:', plan);
    },
    completePlan(plan) {
      plan.status = '已完成';
      plan.progress = 100;
      this.$message.success('计划已标记为完成');
    },
    exportPlan() {
      // 实际应用中，这里应该导出计划为PDF或Excel
      this.$message.success('计划导出成功');
    },
    getStatusTag(status) {
      switch (status) {
        case '进行中': return 'warning';
        case '已完成': return 'success';
        default: return 'info';
      }
    },
    getProgressStatus(progress) {
      if (progress === 100) return 'success';
      if (progress >= 50) return '';
      return 'exception';
    }
  }
};
</script>

<style scoped>
.student-plan {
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

.plan-actions {
  display: flex;
  gap: 10px;
  margin-bottom: 30px;
}

.add-icon,
.export-icon {
  margin-right: 5px;
}

.plan-stats {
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

.plan-tabs {
  margin-top: 30px;
}

.plan-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.plan-card {
  background-color: #f8fafc;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border-left: 4px solid #3b82f6;
}

.plan-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.plan-card.已完成 {
  border-left-color: #10b981;
}

.plan-card.进行中 {
  border-left-color: #f59e0b;
}

.plan-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.plan-title {
  margin: 0;
  color: #1e40af;
  font-size: 16px;
  font-weight: 600;
  flex: 1;
}

.plan-info {
  margin-bottom: 15px;
}

.info-item {
  margin-bottom: 8px;
  font-size: 14px;
}

.info-label {
  color: #64748b;
  margin-right: 5px;
}

.info-value {
  color: #1e293b;
  font-weight: 500;
}

.plan-description {
  margin-bottom: 15px;
  font-size: 14px;
  line-height: 1.5;
  color: #64748b;
}

.plan-progress {
  margin-bottom: 20px;
}

.progress-info {
  display: flex;
  justify-content: space-between;
  margin-bottom: 5px;
  font-size: 14px;
  color: #64748b;
}

.plan-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
}

@media (max-width: 768px) {
  .plan-list {
    grid-template-columns: 1fr;
  }
  
  .plan-stats {
    grid-template-columns: 1fr 1fr;
  }
  
  .plan-actions {
    flex-direction: column;
  }
}
</style>