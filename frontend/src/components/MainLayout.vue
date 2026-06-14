<template>
  <div class="main-layout">
    <!-- 顶部导航栏 -->
    <header class="top-nav">
      <div class="logo">
        <span class="logo-icon">📚</span>
        <h1>教育数据分析系统</h1>
      </div>
      <div class="user-info">
        <div class="notification-container">
          <button class="notification-btn">
            <span class="notification-icon">🔔</span>
            <span v-if="notificationCount > 0" class="notification-badge">{{ notificationCount }}</span>
          </button>
        </div>
        <button class="theme-toggle-btn" @click="switchTheme" title="切换主题">
          <div class="theme-toggle-icon-container">
            <span class="theme-toggle-icon">{{ isDarkTheme ? '☀️' : '🌙' }}</span>
          </div>
          <span class="theme-toggle-text">{{ isDarkTheme ? '亮色' : '暗色' }}</span>
        </button>
        <div class="user-profile" @click="toggleUserMenu">
          <div class="user-avatar">
            <span class="avatar-icon">{{ getAvatarText(currentUser) }}</span>
          </div>
          <span class="user-name">{{ currentUser }}</span>
          <span class="user-role">{{ getRoleText(role) }}</span>
          <span class="dropdown-arrow">▼</span>
        </div>
        <!-- 用户下拉菜单 -->
        <div v-if="showUserMenu" class="user-dropdown">
          <router-link to="/dashboard/profile" class="dropdown-item" @click="showUserMenu = false">
            <span class="dropdown-icon">👤</span>
            <span>个人信息</span>
          </router-link>
          <router-link to="/dashboard/settings" class="dropdown-item" @click="showUserMenu = false">
            <span class="dropdown-icon">⚙️</span>
            <span>账户设置</span>
          </router-link>
          <router-link to="/dashboard/change-password" class="dropdown-item" @click="showUserMenu = false">
            <span class="dropdown-icon">📝</span>
            <span>修改密码</span>
          </router-link>
          <div class="dropdown-divider"></div>
          <div class="dropdown-item logout-item">
            <span class="dropdown-icon">🚪</span>
            <a href="/" style="color: inherit; text-decoration: none;" @click="showUserMenu = false">退出登录</a>
          </div>
        </div>
      </div>
    </header>
    
    <div class="layout-content">
      <!-- 侧边栏折叠按钮 -->
      <button class="sidebar-toggle" @click="toggleSidebar" :title="sidebarCollapsed ? '展开侧边栏' : '收起侧边栏'">
        <span class="toggle-icon">{{ sidebarCollapsed ? '▶' : '◀' }}</span>
      </button>
      
      <!-- 左侧导航菜单 -->
      <aside class="side-nav" :class="{ collapsed: sidebarCollapsed }">
        <nav>
          <ul>
            <!-- 系统首页 -->
            <li>
              <router-link :to="getHomePath()" class="nav-item">
                <span class="nav-icon">🏠</span>
                <span class="nav-text">系统首页</span>
              </router-link>
            </li>
            
            <!-- 学生菜单 -->
            <template v-if="role === 'student'">
              <li class="nav-category" @click="toggleCategory('student-learning')">
                <span class="category-text">学习管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('student-learning') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('student-learning') }">
                <li>
                  <router-link to="/student/scores" class="nav-item">
                    <span class="nav-icon">📝</span>
                    <span class="nav-text">成绩查询</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/student/analysis" class="nav-item">
                    <span class="nav-icon">📊</span>
                    <span class="nav-text">成绩分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/student/courses" class="nav-item">
                    <span class="nav-icon">📚</span>
                    <span class="nav-text">我的课程</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/student/schedule" class="nav-item">
                    <span class="nav-icon">📅</span>
                    <span class="nav-text">课程表</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('student-center')">
                <span class="category-text">个人中心</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('student-center') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('student-center') }">
                <li>
                  <router-link to="/student/profile" class="nav-item">
                    <span class="nav-icon">👤</span>
                    <span class="nav-text">个人信息</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/student/plan" class="nav-item">
                    <span class="nav-icon">🎯</span>
                    <span class="nav-text">学习计划</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/student/favorites" class="nav-item">
                    <span class="nav-icon">⭐</span>
                    <span class="nav-text">我的收藏</span>
                  </router-link>
                </li>
              </ul>
            </template>
            
            <!-- 教师菜单 -->
            <template v-if="role === 'teacher'">
              <li class="nav-category" @click="toggleCategory('teacher-teaching')">
                <span class="category-text">教学管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('teacher-teaching') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('teacher-teaching') }">
                <li>
                  <router-link to="/teacher/scores" class="nav-item">
                    <span class="nav-icon">📝</span>
                    <span class="nav-text">成绩录入</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/teacher/scores/analysis" class="nav-item">
                    <span class="nav-icon">📊</span>
                    <span class="nav-text">成绩分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/teacher/scores/statistics" class="nav-item">
                    <span class="nav-icon">📈</span>
                    <span class="nav-text">成绩统计</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('teacher-students')">
                <span class="category-text">学生管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('teacher-students') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('teacher-students') }">
                <li>
                  <router-link to="/teacher/students" class="nav-item">
                    <span class="nav-icon">👥</span>
                    <span class="nav-text">学生列表</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/teacher/students/analysis" class="nav-item">
                    <span class="nav-icon">📊</span>
                    <span class="nav-text">学生分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/teacher/attendance" class="nav-item">
                    <span class="nav-icon">📋</span>
                    <span class="nav-text">考勤管理</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('teacher-visual')">
                <span class="category-text">数据可视化</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('teacher-visual') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('teacher-visual') }">
                <li>
                  <router-link to="/teacher/charts" class="nav-item">
                    <span class="nav-icon">📈</span>
                    <span class="nav-text">图表分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/teacher/dashboard" class="nav-item">
                    <span class="nav-icon">🖥️</span>
                    <span class="nav-text">可视大屏</span>
                  </router-link>
                </li>
              </ul>
            </template>
            
            <!-- 管理员菜单 -->
            <template v-if="role === 'admin'">
              <li class="nav-category" @click="toggleCategory('admin-visual')">
                <span class="category-text">数据可视化</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('admin-visual') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('admin-visual') }">
                <li>
                  <router-link to="/admin/big-screen" class="nav-item">
                    <span class="nav-icon">🖥️</span>
                    <span class="nav-text">数据大屏</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/big-screen/class-compare" class="nav-item">
                    <span class="nav-icon">🏆</span>
                    <span class="nav-text">班级对比</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/big-screen/student-trend" class="nav-item">
                    <span class="nav-icon">📈</span>
                    <span class="nav-text">学生趋势</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/big-screen/bias-distribution" class="nav-item">
                    <span class="nav-icon">🎯</span>
                    <span class="nav-text">偏科分布</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('admin-analysis')">
                <span class="category-text">数据分析</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('admin-analysis') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('admin-analysis') }">
                <li>
                  <router-link to="/admin/data-analysis" class="nav-item">
                    <span class="nav-icon">📊</span>
                    <span class="nav-text">数据概览</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/data-analysis/student-score" class="nav-item">
                    <span class="nav-icon">📝</span>
                    <span class="nav-text">学生成绩分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/data-analysis/class" class="nav-item">
                    <span class="nav-icon">📚</span>
                    <span class="nav-text">班级学情分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/data-analysis/teacher-quality" class="nav-item">
                    <span class="nav-icon">👨‍🏫</span>
                    <span class="nav-text">教师质量分析</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/data-analysis/bias" class="nav-item">
                    <span class="nav-icon">🎯</span>
                    <span class="nav-text">学生偏科诊断</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('admin-user')">
                <span class="category-text">用户与教学管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('admin-user') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('admin-user') }">
                <li>
                  <router-link to="/admin/users/students" class="nav-item">
                    <span class="nav-icon">👨‍🎓</span>
                    <span class="nav-text">学生基础信息</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/semester" class="nav-item">
                    <span class="nav-icon">📅</span>
                    <span class="nav-text">学期信息</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/users/teachers" class="nav-item">
                    <span class="nav-icon">👨‍🏫</span>
                    <span class="nav-text">教师管理</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/teachers/semester" class="nav-item">
                    <span class="nav-icon">📅</span>
                    <span class="nav-text">任教信息</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('admin-data')">
                <span class="category-text">数据管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('admin-data') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('admin-data') }">
                <li>
                  <router-link to="/admin/scores" class="nav-item">
                    <span class="nav-icon">📝</span>
                    <span class="nav-text">成绩管理</span>
                  </router-link>
                </li>
              </ul>
              
              <li class="nav-category" @click="toggleCategory('admin-system')">
                <span class="category-text">系统管理</span>
                <span class="category-arrow" :class="{ expanded: isCategoryExpanded('admin-system') }">▼</span>
              </li>
              <ul class="category-content" :class="{ expanded: isCategoryExpanded('admin-system') }">
                <li>
                  <router-link to="/admin/users/admins" class="nav-item">
                    <span class="nav-icon">⚡</span>
                    <span class="nav-text">管理员</span>
                  </router-link>
                </li>
                <li>
                  <router-link to="/admin/settings" class="nav-item">
                    <span class="nav-icon">⚙️</span>
                    <span class="nav-text">系统设置</span>
                  </router-link>
                </li>
              </ul>
            </template>
            
            <li class="logout-item">
              <a href="/" class="nav-item logout-link">
                <span class="nav-icon">🚪</span>
                <span class="nav-text">退出登录</span>
              </a>
            </li>
          </ul>
        </nav>
      </aside>
      
      <!-- 右侧内容区域 -->
      <main class="main-content">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script>
export default {
  name: 'MainLayout',
  data() {
    // 从localStorage获取用户信息
    const userInfo = localStorage.getItem('userInfo');
    let role = 'student';
    let currentUser = '用户名';
    let userId = null;
    
    if (userInfo) {
      try {
        const info = JSON.parse(userInfo);
        currentUser = info.username || '用户名';
        role = info.role || 'student';
        userId = info.id;
      } catch (error) {
        console.error('解析用户信息失败:', error);
      }
    }
    
    return {
      currentUser,
      role,
      expandedSubmenus: {},
      expandedCategories: {
        // 默认展开所有分类
        'student-learning': true,
        'student-center': true,
        'teacher-teaching': true,
        'teacher-students': true,
        'teacher-visual': true,
        'admin-visual': true,
        'admin-analysis': true,
        'admin-user': true,
        'admin-data': true,
        'admin-system': true
      },
      showUserMenu: false,
      notificationCount: 0,
      userId,
      isDarkTheme: false,
      sidebarCollapsed: false
    };
  },
  methods: {
    toggleSubmenu(key) {
      this.expandedSubmenus[key] = !this.expandedSubmenus[key];
    },
    isExpanded(key) {
      return this.expandedSubmenus[key] || false;
    },
    toggleSidebar() {
      this.sidebarCollapsed = !this.sidebarCollapsed;
    },
    toggleCategory(key) {
      this.expandedCategories[key] = !this.expandedCategories[key];
    },
    isCategoryExpanded(key) {
      return this.expandedCategories[key] || false;
    },
    getHomePath() {
      switch (this.role) {
        case 'admin':
          return '/admin';
        case 'teacher':
          return '/teacher';
        case 'student':
        default:
          return '/student';
      }
    },
    toggleUserMenu() {
      this.showUserMenu = !this.showUserMenu;
    },
    getAvatarText(username) {
      // 获取用户名的首字母作为头像文本
      return username ? username.charAt(0).toUpperCase() : 'U';
    },
    getRoleText(role) {
      switch (role) {
        case 'admin':
          return '管理员';
        case 'teacher':
          return '教师';
        case 'student':
          return '学生';
        default:
          return '';
      }
    },
    async fetchNotificationCount() {
      if (!this.userId) return;
      
      try {
        const response = await fetch(`http://127.0.0.1:5000/api/notifications/count?user_id=${this.userId}`);
        const data = await response.json();
        if (data.success) {
          this.notificationCount = data.count;
        }
      } catch (error) {
        console.error('获取通知数量失败:', error);
      }
    }
  },
  mounted() {
    // 获取通知数量
    this.fetchNotificationCount();
    
    // 应用保存的主题
    const savedTheme = localStorage.getItem('theme') || 'light';
    console.log('加载保存的主题:', savedTheme);
    document.documentElement.classList.remove('light-theme', 'dark-theme');
    const themeClass = savedTheme === 'dark' ? 'dark-theme' : 'light-theme';
    document.documentElement.classList.add(themeClass);
    this.isDarkTheme = savedTheme === 'dark';
    console.log('应用主题类:', themeClass);
    console.log('当前主题类:', document.documentElement.classList);
    console.log('初始化isDarkTheme:', this.isDarkTheme);
    
    // 主题切换方法
    this.switchTheme = function() {
      const currentTheme = document.documentElement.classList.contains('dark-theme') ? 'dark' : 'light';
      const newTheme = currentTheme === 'light' ? 'dark' : 'light';
      console.log('切换主题:', currentTheme, '→', newTheme);
      
      // 切换主题类
      document.documentElement.classList.remove('light-theme', 'dark-theme');
      document.documentElement.classList.add(newTheme === 'dark' ? 'dark-theme' : 'light-theme');
      
      // 保存主题到localStorage
      localStorage.setItem('theme', newTheme);
      console.log('保存主题到localStorage:', newTheme);
      
      // 更新isDarkTheme变量
      this.isDarkTheme = newTheme === 'dark';
      console.log('更新isDarkTheme:', this.isDarkTheme);
      
      // 更新主题切换按钮图标
      const themeIcon = document.querySelector('.theme-toggle-icon');
      if (themeIcon) {
        themeIcon.textContent = newTheme === 'dark' ? '☀️' : '🌙';
      }
    };
  }
};
</script>

<style scoped>
.main-layout {
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

/* 顶部导航栏 */
.top-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  height: 60px;
  background-color: var(--nav-bg);
  color: var(--nav-text);
  box-shadow: var(--shadow);
  border-bottom: 1px solid var(--border);
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo-icon {
  font-size: 24px;
}

.logo h1 {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 20px;
  position: relative;
}

.notification-container {
  position: relative;
}

.notification-btn {
  background: none;
  border: none;
  color: var(--nav-text);
  font-size: 18px;
  cursor: pointer;
  padding: 8px;
  border-radius: 50%;
  transition: all 0.3s ease;
  position: relative;
  background-color: var(--bg-tertiary);
}

.notification-btn:hover {
  background-color: var(--accent-bg);
  transform: scale(1.1);
}

.notification-badge {
  position: absolute;
  top: 0;
  right: 0;
  background-color: #ef4444;
  color: white;
  font-size: 10px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 10px;
  min-width: 16px;
  text-align: center;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  padding: 8px 12px;
  border-radius: 20px;
  transition: all 0.3s ease;
  background-color: var(--bg-tertiary);
  color: var(--nav-text);
}

.user-profile:hover {
  background-color: var(--accent-bg);
  transform: translateY(-1px);
}

/* 深色主题下的用户信息 */
html.dark-theme .user-profile {
  background-color: rgba(255, 255, 255, 0.05);
  color: var(--nav-text);
}

html.dark-theme .user-profile:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

/* 主题切换按钮 */
.theme-toggle-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  background: none;
  border: 1px solid var(--border);
  color: var(--nav-text);
  font-size: 14px;
  cursor: pointer;
  padding: 6px 12px;
  border-radius: 20px;
  transition: all 0.3s ease;
  background-color: var(--bg-tertiary);
  box-shadow: var(--shadow-sm);
}

.theme-toggle-icon-container {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background-color: var(--accent-bg);
  transition: all 0.3s ease;
}

.theme-toggle-btn:hover {
  background-color: var(--accent-bg);
  transform: translateY(-1px);
  box-shadow: var(--shadow);
}

.theme-toggle-btn:hover .theme-toggle-icon-container {
  background-color: var(--accent);
  color: white;
}

/* 深色主题下的主题切换按钮 */
html.dark-theme .theme-toggle-btn {
  background-color: rgba(255, 255, 255, 0.05);
  border-color: rgba(255, 255, 255, 0.2);
}

html.dark-theme .theme-toggle-btn:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

html.dark-theme .theme-toggle-icon-container {
  background-color: rgba(255, 255, 255, 0.1);
}

html.dark-theme .theme-toggle-btn:hover .theme-toggle-icon-container {
  background-color: var(--accent);
  color: white;
}

.theme-toggle-icon {
  font-size: 16px;
}

.theme-toggle-text {
  font-weight: 500;
}

.user-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background-color: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 14px;
  transition: all 0.3s ease;
  color: var(--nav-text);
}

.user-avatar:hover {
  background-color: rgba(255, 255, 255, 0.3);
  transform: scale(1.1);
}

.user-name {
  font-size: 14px;
  font-weight: 500;
  white-space: nowrap;
  color: var(--nav-text);
}

.user-role {
  font-size: 12px;
  color: var(--text-secondary);
  background-color: var(--bg-tertiary);
  padding: 2px 8px;
  border-radius: 10px;
  border: 1px solid var(--border);
}

/* 深色主题下的用户头像和名称 */
html.dark-theme .user-avatar {
  background-color: rgba(255, 255, 255, 0.2);
  color: var(--nav-text);
}

html.dark-theme .user-avatar:hover {
  background-color: rgba(255, 255, 255, 0.3);
}

html.dark-theme .user-name {
  color: var(--nav-text);
}

html.dark-theme .user-role {
  color: rgba(255, 255, 255, 0.7);
  background-color: rgba(255, 255, 255, 0.1);
  border-color: rgba(255, 255, 255, 0.2);
}

.dropdown-arrow {
  font-size: 10px;
  transition: transform 0.3s ease;
}

.user-profile:hover .dropdown-arrow {
  transform: rotate(180deg);
}

/* 用户下拉菜单 */
.user-dropdown {
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 8px;
  background-color: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow-lg);
  min-width: 180px;
  z-index: 1000;
  overflow: hidden;
  animation: dropdownFadeIn 0.3s ease;
  border: 1px solid var(--border);
}

@keyframes dropdownFadeIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.dropdown-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  color: var(--text);
  text-decoration: none;
}

.dropdown-item:hover {
  background-color: var(--accent-bg);
}

.dropdown-icon {
  font-size: 16px;
  width: 20px;
  text-align: center;
}

.dropdown-divider {
  height: 1px;
  background-color: var(--border);
  margin: 4px 0;
}

.dropdown-item.logout-item {
  color: var(--error);
}

.dropdown-item.logout-item:hover {
  background-color: #fef2f2;
}

/* 布局内容 */
.layout-content {
  display: flex;
  flex: 1;
  overflow: hidden;
}

/* 侧边栏折叠按钮 */
.sidebar-toggle {
  width: 24px;
  height: 48px;
  background-color: var(--bg-secondary);
  border: 1px solid var(--border);
  border-right: none;
  border-radius: 4px 0 0 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  position: absolute;
  left: 180px;
  top: 50%;
  transform: translateY(-50%);
  z-index: 100;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.08);
}

.sidebar-toggle:hover {
  background-color: var(--accent-bg);
  color: var(--accent);
}

.toggle-icon {
  font-size: 14px;
  font-weight: bold;
  color: var(--text-secondary);
}

.sidebar-toggle:hover .toggle-icon {
  color: var(--accent);
}

/* 左侧导航菜单 */
.side-nav {
  width: 180px;
  background-color: var(--bg);
  border-right: 1px solid var(--border);
  overflow-y: auto;
  overflow-x: hidden;
  box-shadow: 2px 0 12px rgba(0, 0, 0, 0.08);
  padding: 12px 0;
  max-height: calc(100vh - 60px);
  scrollbar-width: thin;
  scrollbar-color: var(--accent) transparent;
  transition: width 0.3s ease;
  position: relative;
}

.side-nav.collapsed {
  width: 56px;
}

.side-nav::-webkit-scrollbar {
  width: 4px;
}

.side-nav::-webkit-scrollbar-track {
  background: transparent;
}

.side-nav::-webkit-scrollbar-thumb {
  background-color: var(--accent);
  border-radius: 2px;
}

.side-nav nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

/* 分类标题 */
.nav-category {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 14px 6px;
  font-size: 12px;
  font-weight: 600;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.4px;
  margin-top: 8px;
  margin-bottom: 4px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.nav-category:hover {
  color: var(--accent);
  background-color: rgba(0, 0, 0, 0.02);
}

.category-text {
  flex: 1;
}

.category-arrow {
  font-size: 10px;
  color: var(--text-secondary);
  transition: transform 0.2s ease;
}

.category-arrow.expanded {
  transform: rotate(180deg);
}

/* 分类内容区域 */
.category-content {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.3s ease;
}

.category-content.expanded {
  max-height: 400px;
}

/* 导航项 */
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 14px;
  text-decoration: none;
  color: var(--text);
  transition: all 0.25s ease;
  border-left: 3px solid transparent;
  font-size: 14px;
  border-radius: 0 6px 6px 0;
  margin: 2px 4px;
  position: relative;
  overflow: hidden;
}

.nav-item:hover {
  background: linear-gradient(90deg, var(--accent-bg) 0%, rgba(0,0,0,0) 100%);
  color: var(--accent);
  border-left-color: var(--accent);
  transform: translateX(4px);
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.1);
}

.nav-item.router-link-active {
  background: linear-gradient(90deg, var(--accent-bg) 0%, rgba(0,0,0,0) 100%);
  color: var(--accent);
  border-left-color: var(--accent);
  font-weight: 500;
  box-shadow: 0 3px 15px rgba(0, 0, 0, 0.15);
}

.nav-item.router-link-active::after {
  content: '';
  position: absolute;
  right: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 4px;
  height: 24px;
  background-color: var(--accent);
  border-radius: 4px 0 0 4px;
}

.nav-icon {
  font-size: 20px;
  width: 24px;
  text-align: center;
  flex-shrink: 0;
  transition: all 0.25s ease;
}

.nav-item:hover .nav-icon {
  transform: scale(1.1);
  filter: brightness(1.2);
}

.nav-text {
  flex: 1;
  font-size: 14px;
  font-weight: 450;
  transition: all 0.25s ease;
}

.nav-item:hover .nav-text {
  font-weight: 500;
}

/* 折叠状态下隐藏文字 */
.side-nav.collapsed .nav-text,
.side-nav.collapsed .nav-category .category-text,
.side-nav.collapsed .category-arrow {
  display: none;
}

.side-nav.collapsed .nav-item {
  justify-content: center;
  padding: 12px 8px;
  border-radius: 6px;
}

.side-nav.collapsed .nav-item.router-link-active::after {
  display: none;
}

.side-nav.collapsed .nav-category {
  padding: 8px;
  justify-content: center;
}

.side-nav.collapsed .sidebar-toggle {
  left: 56px;
}

/* 折叠状态下显示提示 */
.side-nav.collapsed .nav-item {
  position: relative;
}

.side-nav.collapsed .nav-item::after {
  content: attr(data-title);
  position: absolute;
  left: 100%;
  top: 50%;
  transform: translateY(-50%);
  background-color: var(--bg-secondary);
  color: var(--text);
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 12px;
  white-space: nowrap;
  opacity: 0;
  visibility: hidden;
  transition: all 0.2s ease;
  z-index: 1000;
  box-shadow: var(--shadow-lg);
  margin-left: 8px;
}

.side-nav.collapsed .nav-item:hover::after {
  opacity: 1;
  visibility: visible;
}

/* 子菜单样式 */
.nav-submenu {
  margin-bottom: 4px;
}

.nav-submenu-title {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 16px;
  cursor: pointer;
  color: var(--text);
  transition: all 0.25s ease;
  border-left: 3px solid transparent;
  border-radius: 0 6px 6px 0;
  margin: 2px 4px;
  position: relative;
  overflow: hidden;
}

.nav-submenu-title:hover {
  background: linear-gradient(90deg, var(--accent-bg) 0%, rgba(0,0,0,0) 100%);
  color: var(--accent);
  border-left-color: var(--accent);
  transform: translateX(4px);
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.1);
}

.nav-submenu-title:hover .nav-icon {
  transform: scale(1.1);
  filter: brightness(1.2);
}

.nav-arrow {
  font-size: 12px;
  transition: transform 0.2s ease;
  flex-shrink: 0;
  margin-left: auto;
  color: var(--text-secondary);
}

.nav-submenu-title:hover .nav-arrow {
  color: var(--accent);
}

.nav-submenu.expanded .nav-arrow {
  transform: rotate(180deg);
}

.nav-submenu-content {
  padding-left: 32px;
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.3s ease;
}

.nav-submenu.expanded .nav-submenu-content {
  max-height: 250px;
}

.nav-submenu-content .nav-item {
  padding-left: 8px;
  border-left: none;
  margin: 2px 0;
  border-radius: 4px;
  font-size: 13px;
  background: rgba(0,0,0,0.02);
  padding: 8px 12px;
}

.nav-submenu-content .nav-item:hover {
  border-left: none;
  padding-left: 12px;
  transform: translateX(4px);
  background: linear-gradient(90deg, var(--accent-bg) 0%, rgba(0,0,0,0) 100%);
}

.nav-submenu-content .nav-item.router-link-active {
  background: linear-gradient(90deg, var(--accent-bg) 0%, rgba(0,0,0,0) 100%);
  border-left: none;
}

.nav-submenu-content .nav-item.router-link-active::after {
  left: -4px;
  right: auto;
  width: 3px;
  height: 16px;
  border-radius: 0 3px 3px 0;
}

.logout-item {
  margin-top: 16px;
  margin-bottom: 12px;
}

.logout-link {
  color: #ef4444 !important;
}

.logout-link:hover {
  background-color: #fef2f2 !important;
  border-left-color: #ef4444 !important;
  transform: translateX(2px);
}

/* 右侧内容区域 */
.main-content {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background-color: var(--bg);
}

/* 过渡动画 */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .side-nav {
    width: 200px;
  }
  
  .logo h1 {
    font-size: 16px;
  }
  
  .main-content {
    padding: 10px;
  }
}
</style>