<template>
  <div class="student-collection">
    <div class="dashboard-header">
      <h1>我的收藏</h1>
      <p>管理您收藏的课程和资料</p>
    </div>

    <div class="collection-container">
      <!-- 收藏分类标签 -->
      <div class="collection-tabs">
        <button 
          v-for="tab in collectionTabs" 
          :key="tab.value"
          :class="['tab-button', activeTab === tab.value ? 'active' : '']"
          @click="activeTab = tab.value"
        >
          {{ tab.label }}
        </button>
      </div>

      <!-- 收藏内容区域 -->
      <div class="collection-content">
        <!-- 收藏课程 -->
        <div v-if="activeTab === 'courses'" class="collection-section">
          <div class="section-header">
            <h2>收藏课程</h2>
            <span class="item-count">{{收藏课程数量}} 门课程</span>
          </div>
          <div class="course-collection-list">
            <div 
              v-for="course in collectedCourses" 
              :key="course.id" 
              class="course-collection-card"
            >
              <div class="course-info">
                <h3 class="course-name">{{ course.course_name }}</h3>
                <p class="course-code">{{ course.course_code }}</p>
                <div class="course-meta">
                  <span class="meta-item">
                    <i class="meta-icon">👨‍🏫</i>
                    {{ course.teacher_name }}
                  </span>
                  <span class="meta-item">
                    <i class="meta-icon">📚</i>
                    {{ course.credits }} 学分
                  </span>
                  <span class="meta-item">
                    <i class="meta-icon">📅</i>
                    {{ course.semester }}
                  </span>
                </div>
              </div>
              <div class="course-actions">
                <button class="action-button view-button">查看</button>
                <button class="action-button remove-button" @click="removeCollection('courses', course.id)">
                  取消收藏
                </button>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="collectedCourses.length === 0" class="empty-state">
            <div class="empty-icon">📚</div>
            <p class="empty-text">暂无收藏课程</p>
            <p class="empty-desc">浏览课程页面时可以收藏感兴趣的课程</p>
          </div>
        </div>

        <!-- 收藏资料 -->
        <div v-else-if="activeTab === 'materials'" class="collection-section">
          <div class="section-header">
            <h2>收藏资料</h2>
            <span class="item-count">{{收藏资料数量}} 份资料</span>
          </div>
          <div class="material-collection-list">
            <div 
              v-for="material in collectedMaterials" 
              :key="material.id" 
              class="material-collection-card"
            >
              <div class="material-icon">
                <i v-if="material.type === 'document'">📄</i>
                <i v-else-if="material.type === 'video'">🎥</i>
                <i v-else-if="material.type === 'audio'">🎵</i>
                <i v-else>📁</i>
              </div>
              <div class="material-info">
                <h3 class="material-name">{{ material.name }}</h3>
                <p class="material-description">{{ material.description }}</p>
                <div class="material-meta">
                  <span class="meta-item">{{ material.size }}</span>
                  <span class="meta-item">{{ material.upload_date }}</span>
                </div>
              </div>
              <div class="material-actions">
                <button class="action-button download-button">下载</button>
                <button class="action-button remove-button" @click="removeCollection('materials', material.id)">
                  取消收藏
                </button>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="collectedMaterials.length === 0" class="empty-state">
            <div class="empty-icon">📄</div>
            <p class="empty-text">暂无收藏资料</p>
            <p class="empty-desc">浏览资料页面时可以收藏有用的资料</p>
          </div>
        </div>

        <!-- 收藏笔记 -->
        <div v-else-if="activeTab === 'notes'" class="collection-section">
          <div class="section-header">
            <h2>收藏笔记</h2>
            <span class="item-count">{{收藏笔记数量}} 条笔记</span>
          </div>
          <div class="note-collection-list">
            <div 
              v-for="note in collectedNotes" 
              :key="note.id" 
              class="note-collection-card"
            >
              <div class="note-header">
                <h3 class="note-title">{{ note.title }}</h3>
                <span class="note-date">{{ note.date }}</span>
              </div>
              <div class="note-content">{{ note.content }}</div>
              <div class="note-meta">
                <span class="meta-item">
                  <i class="meta-icon">📚</i>
                  {{ note.course_name }}
                </span>
                <span class="meta-item">
                  <i class="meta-icon">👨‍🏫</i>
                  {{ note.teacher_name }}
                </span>
              </div>
              <div class="note-actions">
                <button class="action-button view-button">查看</button>
                <button class="action-button remove-button" @click="removeCollection('notes', note.id)">
                  取消收藏
                </button>
              </div>
            </div>
          </div>
          <!-- 空状态 -->
          <div v-if="collectedNotes.length === 0" class="empty-state">
            <div class="empty-icon">📝</div>
            <p class="empty-text">暂无收藏笔记</p>
            <p class="empty-desc">浏览笔记页面时可以收藏重要的笔记</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentCollection',
  data() {
    return {
      activeTab: 'courses',
      collectionTabs: [
        { label: '课程', value: 'courses' },
        { label: '资料', value: 'materials' },
        { label: '笔记', value: 'notes' }
      ],
      collectedCourses: [
        {
          id: 1,
          course_code: 'COMP101',
          course_name: '计算机基础',
          teacher_name: '张老师',
          credits: 3,
          semester: '2023-2024第一学期'
        },
        {
          id: 2,
          course_code: 'MATH101',
          course_name: '高等数学',
          teacher_name: '王教授',
          credits: 4,
          semester: '2023-2024第一学期'
        }
      ],
      collectedMaterials: [
        {
          id: 1,
          name: '高等数学课件',
          description: '高等数学上册课件，包含函数、极限、微积分等内容',
          type: 'document',
          size: '10MB',
          upload_date: '2024-03-15'
        },
        {
          id: 2,
          name: '计算机基础视频教程',
          description: '计算机基础入门视频教程，适合初学者',
          type: 'video',
          size: '500MB',
          upload_date: '2024-03-10'
        }
      ],
      collectedNotes: [
        {
          id: 1,
          title: '高等数学重要公式总结',
          content: '总结了高等数学中常用的重要公式，包括导数、积分、极限等',
          course_name: '高等数学',
          teacher_name: '王教授',
          date: '2024-03-20'
        },
        {
          id: 2,
          title: '计算机基础知识点整理',
          content: '整理了计算机基础课程的重要知识点，包括计算机组成、操作系统等',
          course_name: '计算机基础',
          teacher_name: '张老师',
          date: '2024-03-18'
        }
      ]
    };
  },
  computed: {
    '收藏课程数量'() {
      return this.collectedCourses.length;
    },
    '收藏资料数量'() {
      return this.collectedMaterials.length;
    },
    '收藏笔记数量'() {
      return this.collectedNotes.length;
    }
  },
  methods: {
    removeCollection(type, id) {
      if (type === 'courses') {
        this.collectedCourses = this.collectedCourses.filter(course => course.id !== id);
      } else if (type === 'materials') {
        this.collectedMaterials = this.collectedMaterials.filter(material => material.id !== id);
      } else if (type === 'notes') {
        this.collectedNotes = this.collectedNotes.filter(note => note.id !== id);
      }
    }
  }
};
</script>

<style scoped>
.student-collection {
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

.collection-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 收藏分类标签 */
.collection-tabs {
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

/* 收藏内容区域 */
.collection-content {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.collection-section {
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

.item-count {
  color: var(--text-secondary);
  font-size: 14px;
  background: var(--bg-secondary);
  padding: 4px 8px;
  border-radius: 4px;
}

/* 收藏课程 */
.course-collection-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.course-collection-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  background: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
  transition: all 0.3s ease;
}

.course-collection-card:hover {
  box-shadow: var(--shadow);
}

.course-info {
  flex: 1;
}

.course-name {
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 4px 0;
}

.course-code {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0 0 10px 0;
}

.course-meta {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 4px;
  color: var(--text-secondary);
  font-size: 13px;
}

.meta-icon {
  font-size: 14px;
}

.course-actions {
  display: flex;
  gap: 10px;
  flex-shrink: 0;
}

.action-button {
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
  color: var(--accent);
}

.view-button:hover {
  color: var(--accent);
  border-color: var(--accent);
}

.remove-button:hover {
  color: var(--error);
  border-color: var(--error);
}

.download-button:hover {
  color: var(--success);
  border-color: var(--success);
}

/* 收藏资料 */
.material-collection-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.material-collection-card {
  display: flex;
  gap: 15px;
  padding: 15px;
  background: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
  transition: all 0.3s ease;
}

.material-collection-card:hover {
  box-shadow: var(--shadow);
}

.material-icon {
  font-size: 48px;
  flex-shrink: 0;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--bg);
  border-radius: 8px;
  border: 1px solid var(--border);
}

.material-info {
  flex: 1;
}

.material-name {
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 4px 0;
}

.material-description {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0 0 10px 0;
  line-height: 1.4;
}

.material-meta {
  display: flex;
  gap: 15px;
}

.material-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex-shrink: 0;
}

/* 收藏笔记 */
.note-collection-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.note-collection-card {
  padding: 15px;
  background: var(--bg-secondary);
  border-radius: 8px;
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--border);
  transition: all 0.3s ease;
}

.note-collection-card:hover {
  box-shadow: var(--shadow);
}

.note-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.note-title {
  color: var(--text);
  font-size: 16px;
  font-weight: 600;
  margin: 0;
}

.note-date {
  color: var(--text-secondary);
  font-size: 13px;
  background: var(--bg);
  padding: 2px 6px;
  border-radius: 4px;
}

.note-content {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0 0 10px 0;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.note-meta {
  display: flex;
  gap: 15px;
  margin-bottom: 15px;
}

.note-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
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

/* 响应式设计 */
@media (max-width: 768px) {
  .student-collection {
    padding: 10px;
  }
  
  .collection-tabs {
    flex-wrap: wrap;
  }
  
  .tab-button {
    flex: 1;
    min-width: 100px;
  }
  
  .course-collection-card {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .course-actions {
    align-self: flex-end;
  }
  
  .material-collection-card {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .material-icon {
    align-self: center;
  }
  
  .material-actions {
    flex-direction: row;
    align-self: flex-end;
  }
}
</style>