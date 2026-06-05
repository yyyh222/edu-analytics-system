<template>
  <div class="student-course-management">
    <div class="dashboard-header">
      <h1>我的课程</h1>
      <p>管理您的课程信息</p>
    </div>

    <div class="course-container">
      <!-- 课程搜索和筛选 -->
      <div class="search-filter-section">
        <div class="search-box">
          <input 
            type="text" 
            v-model="searchQuery" 
            placeholder="搜索课程..."
            class="search-input"
          />
          <button class="search-button">🔍</button>
        </div>
        <div class="filter-box">
          <select v-model="semesterFilter" class="filter-select">
            <option value="">全部学期</option>
            <option value="2023-2024第一学期">2023-2024第一学期</option>
            <option value="2023-2024第二学期">2023-2024第二学期</option>
            <option value="2024-2025第一学期">2024-2025第一学期</option>
          </select>
        </div>
      </div>

      <!-- 课程列表 -->
      <div class="course-list">
        <div 
          v-for="course in filteredCourses" 
          :key="course.id" 
          class="course-card"
        >
          <div class="course-header">
            <h3 class="course-name">{{ course.course_name }}</h3>
            <span class="course-code">{{ course.course_code }}</span>
          </div>
          <div class="course-info">
            <div class="info-item">
              <span class="info-label">学分：</span>
              <span class="info-value">{{ course.credits }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">学期：</span>
              <span class="info-value">{{ course.semester }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">教师：</span>
              <span class="info-value">{{ course.teacher_name }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">时间：</span>
              <span class="info-value">{{ course.time }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">地点：</span>
              <span class="info-value">{{ course.location }}</span>
            </div>
          </div>
          <div class="course-actions">
            <button class="action-button detail-button">查看详情</button>
            <button class="action-button score-button">查看成绩</button>
          </div>
        </div>
      </div>

      <!-- 空状态 -->
      <div v-if="filteredCourses.length === 0" class="empty-state">
        <div class="empty-icon">📚</div>
        <p class="empty-text">暂无课程数据</p>
        <p class="empty-desc">请联系管理员添加课程</p>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'StudentCourseManagement',
  data() {
    return {
      courses: [],
      searchQuery: '',
      semesterFilter: ''
    };
  },
  mounted() {
    this.fetchCourses();
  },
  computed: {
    filteredCourses() {
      return this.courses.filter(course => {
        const matchesSearch = course.course_name.toLowerCase().includes(this.searchQuery.toLowerCase()) ||
                             course.course_code.toLowerCase().includes(this.searchQuery.toLowerCase());
        const matchesSemester = !this.semesterFilter || course.semester === this.semesterFilter;
        return matchesSearch && matchesSemester;
      });
    }
  },
  methods: {
    async fetchCourses() {
      try {
        const studentId = 1; // 应该从登录信息中获取
        const response = await axios.get(`/api/student/courses?student_id=${studentId}`);
        if (response.data.success) {
          this.courses = response.data.courses;
        }
      } catch (error) {
        console.error('获取课程数据失败:', error);
        // 模拟数据
        this.courses = [
          {
            id: 1,
            course_code: 'MATH101',
            course_name: '高等数学',
            credits: 4,
            semester: '2023-2024第一学期',
            teacher_name: '王教授',
            time: '周一 1-2节',
            location: 'A101'
          },
          {
            id: 2,
            course_code: 'ENGL101',
            course_name: '大学英语',
            credits: 3,
            semester: '2023-2024第一学期',
            teacher_name: '李老师',
            time: '周三 3-4节',
            location: 'B202'
          },
          {
            id: 3,
            course_code: 'COMP101',
            course_name: '计算机基础',
            credits: 3,
            semester: '2023-2024第一学期',
            teacher_name: '张老师',
            time: '周五 5-6节',
            location: 'C303'
          },
          {
            id: 4,
            course_code: 'PHYS101',
            course_name: '大学物理',
            credits: 3,
            semester: '2023-2024第二学期',
            teacher_name: '刘老师',
            time: '周二 1-2节',
            location: 'D404'
          },
          {
            id: 5,
            course_code: 'CHEM101',
            course_name: '大学化学',
            credits: 2,
            semester: '2023-2024第二学期',
            teacher_name: '陈老师',
            time: '周四 3-4节',
            location: 'E505'
          }
        ];
      }
    }
  }
};
</script>

<style scoped>
.student-course-management {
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

.course-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 搜索和筛选区域 */
.search-filter-section {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  align-items: center;
}

.search-box {
  display: flex;
  flex: 1;
  min-width: 300px;
}

.search-input {
  flex: 1;
  padding: 10px 15px;
  border: 1px solid var(--border);
  border-radius: 8px 0 0 8px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
}

.search-input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.search-button {
  padding: 10px 20px;
  border: none;
  border-radius: 0 8px 8px 0;
  background-color: var(--accent);
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.search-button:hover {
  background-color: #2563eb;
}

.filter-box {
  display: flex;
  align-items: center;
}

.filter-select {
  padding: 10px 15px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
}

.filter-select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

/* 课程列表 */
.course-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.course-card {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  transition: all 0.3s ease;
}

.course-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.course-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.course-name {
  color: var(--text);
  font-size: 18px;
  font-weight: 600;
  margin: 0;
}

.course-code {
  background: var(--accent-bg);
  color: var(--accent);
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.course-info {
  margin-bottom: 20px;
}

.info-item {
  display: flex;
  margin-bottom: 8px;
  font-size: 14px;
}

.info-label {
  color: var(--text-secondary);
  width: 60px;
  flex-shrink: 0;
}

.info-value {
  color: var(--text);
  flex: 1;
}

.course-actions {
  display: flex;
  gap: 10px;
}

.action-button {
  flex: 1;
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.action-button:hover {
  background-color: var(--bg-secondary);
  border-color: var(--accent);
}

.detail-button:hover {
  color: var(--accent);
}

.score-button:hover {
  color: var(--success);
  border-color: var(--success);
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 60px 20px;
  background: var(--bg);
  border-radius: 8px;
  border: 1px solid var(--border);
  margin-top: 40px;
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

/* 响应式设计 */
@media (max-width: 768px) {
  .student-course-management {
    padding: 10px;
  }
  
  .search-filter-section {
    flex-direction: column;
    align-items: stretch;
  }
  
  .search-box {
    min-width: unset;
  }
  
  .course-list {
    grid-template-columns: 1fr;
  }
}
</style>