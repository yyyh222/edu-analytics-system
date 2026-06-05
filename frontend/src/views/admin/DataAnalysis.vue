<template>
  <div class="data-analysis-container">
    <div class="analysis-sidebar">
      <h3>📊 数据分析</h3>
      <div class="menu-list">
        <div 
          v-for="item in menuItems" 
          :key="item.key"
          :class="['menu-item', { active: activeMenu === item.key }]"
          @click="handleMenuSelect(item.key)"
        >
          <span class="menu-icon">{{ item.icon }}</span>
          <span class="menu-text">{{ item.label }}</span>
        </div>
      </div>
    </div>
    <div class="analysis-content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute();
const router = useRouter();
const activeMenu = ref('course-chapter');

const menuItems = [
  { key: 'course-chapter', label: '学科章节分析', icon: '📚' },
  { key: 'course-task', label: '作业任务分析', icon: '✅' },
  { key: 'class-member', label: '班级学生分析', icon: '👥' },
  { key: 'class-course', label: '班级成绩分析', icon: '📈' },
  { key: 'study-statistics', label: '学习行为分析', icon: '📊' },
  { key: 'ml-analysis', label: '智能分析中心', icon: '🧠' }
];

const handleMenuSelect = (key) => {
  activeMenu.value = key;
  router.push(`/admin/analysis/${key}`);
};

const updateActiveMenu = () => {
  const path = route.path;
  const found = menuItems.find(item => path.includes(item.key));
  if (found) {
    activeMenu.value = found.key;
  } else {
    activeMenu.value = 'course-chapter';
    router.push('/admin/analysis/course-chapter');
  }
};

watch(() => route.path, updateActiveMenu);

onMounted(() => {
  updateActiveMenu();
});
</script>

<style scoped>
.data-analysis-container {
  display: flex;
  height: calc(100vh - 60px);
  overflow: hidden;
}

.analysis-sidebar {
  width: 200px;
  background-color: #ffffff;
  border-right: 1px solid #ebeef5;
  padding: 20px 0;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.06);
}

.analysis-sidebar h3 {
  padding: 0 20px 20px;
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  border-bottom: 1px solid #ebeef5;
}

.menu-list {
  margin-top: 10px;
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  border-left: 3px solid transparent;
  color: #606266;
}

.menu-item:hover {
  background-color: #f5f7fa;
  color: #667eea;
}

.menu-item.active {
  background-color: #f0f5ff;
  color: #667eea;
  border-left-color: #667eea;
  font-weight: 500;
}

.menu-icon {
  font-size: 18px;
  width: 24px;
  text-align: center;
}

.menu-text {
  font-size: 14px;
}

.analysis-content {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background-color: #f5f7fa;
  min-height: 100%;
  box-sizing: border-box;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .analysis-sidebar {
    width: 160px;
  }
  
  .menu-text {
    font-size: 12px;
  }
  
  .analysis-content {
    padding: 10px;
  }
}
</style>