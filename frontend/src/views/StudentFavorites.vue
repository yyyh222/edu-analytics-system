<template>
  <div class="student-favorites">
    <div class="page-header">
      <h2>我的收藏</h2>
      <p>查看你收藏的课程和资源</p>
    </div>
    
    <div class="favorite-tabs">
      <el-tabs v-model="activeTab">
        <el-tab-pane label="课程收藏" name="courses">
          <div class="favorite-list">
            <div v-for="course in favoriteCourses" :key="course.id" class="favorite-card">
              <div class="favorite-header">
                <div class="favorite-type">
                  <el-tag type="primary">课程</el-tag>
                </div>
                <button class="remove-btn" @click="removeFromFavorites('courses', course.id)">
                  <span class="remove-icon">✕</span>
                </button>
              </div>
              <h4 class="favorite-title">{{ course.name }}</h4>
              <div class="favorite-info">
                <div class="info-item">
                  <span class="info-label">任课教师：</span>
                  <span class="info-value">{{ course.teacher }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">课程类型：</span>
                  <span class="info-value">{{ course.type }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">学分：</span>
                  <span class="info-value">{{ course.credit }}</span>
                </div>
              </div>
              <div class="favorite-actions">
                <el-button size="small" type="primary" @click="viewCourseDetails(course)">查看详情</el-button>
                <el-button size="small" @click="goToCourse(course)">进入课程</el-button>
              </div>
            </div>
            <div v-if="favoriteCourses.length === 0" class="empty-state">
              <div class="empty-icon">📚</div>
              <div class="empty-text">暂无收藏的课程</div>
              <el-button type="primary" @click="goToCourses">去选课</el-button>
            </div>
          </div>
        </el-tab-pane>
        <el-tab-pane label="资源收藏" name="resources">
          <div class="favorite-list">
            <div v-for="resource in favoriteResources" :key="resource.id" class="favorite-card">
              <div class="favorite-header">
                <div class="favorite-type">
                  <el-tag type="success">资源</el-tag>
                </div>
                <button class="remove-btn" @click="removeFromFavorites('resources', resource.id)">
                  <span class="remove-icon">✕</span>
                </button>
              </div>
              <h4 class="favorite-title">{{ resource.title }}</h4>
              <div class="favorite-info">
                <div class="info-item">
                  <span class="info-label">资源类型：</span>
                  <span class="info-value">{{ resource.type }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">上传时间：</span>
                  <span class="info-value">{{ resource.uploadDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">大小：</span>
                  <span class="info-value">{{ resource.size }}</span>
                </div>
              </div>
              <div class="favorite-actions">
                <el-button size="small" type="primary" @click="downloadResource(resource)">下载</el-button>
                <el-button size="small" @click="viewResourceDetails(resource)">查看详情</el-button>
              </div>
            </div>
            <div v-if="favoriteResources.length === 0" class="empty-state">
              <div class="empty-icon">📄</div>
              <div class="empty-text">暂无收藏的资源</div>
              <el-button type="primary" @click="goToResources">浏览资源</el-button>
            </div>
          </div>
        </el-tab-pane>
        <el-tab-pane label="笔记收藏" name="notes">
          <div class="favorite-list">
            <div v-for="note in favoriteNotes" :key="note.id" class="favorite-card">
              <div class="favorite-header">
                <div class="favorite-type">
                  <el-tag type="warning">笔记</el-tag>
                </div>
                <button class="remove-btn" @click="removeFromFavorites('notes', note.id)">
                  <span class="remove-icon">✕</span>
                </button>
              </div>
              <h4 class="favorite-title">{{ note.title }}</h4>
              <div class="favorite-info">
                <div class="info-item">
                  <span class="info-label">关联课程：</span>
                  <span class="info-value">{{ note.course }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">创建时间：</span>
                  <span class="info-value">{{ note.createDate }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">字数：</span>
                  <span class="info-value">{{ note.wordCount }}字</span>
                </div>
              </div>
              <div class="favorite-content">
                {{ note.content.substring(0, 100) }}...
              </div>
              <div class="favorite-actions">
                <el-button size="small" type="primary" @click="viewNoteDetails(note)">查看详情</el-button>
                <el-button size="small" @click="editNote(note)">编辑</el-button>
              </div>
            </div>
            <div v-if="favoriteNotes.length === 0" class="empty-state">
              <div class="empty-icon">📝</div>
              <div class="empty-text">暂无收藏的笔记</div>
              <el-button type="primary" @click="goToNotes">创建笔记</el-button>
            </div>
          </div>
        </el-tab-pane>
      </el-tabs>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentFavorites',
  data() {
    return {
      activeTab: 'courses',
      favoriteCourses: [
        {
          id: 1,
          name: '人工智能导论',
          teacher: '刘老师',
          type: '选修课',
          credit: 2
        },
        {
          id: 2,
          name: '计算机网络',
          teacher: '赵老师',
          type: '必修课',
          credit: 3
        }
      ],
      favoriteResources: [
        {
          id: 1,
          title: '高等数学复习资料',
          type: 'PDF文档',
          uploadDate: '2024-01-01',
          size: '2.5MB'
        },
        {
          id: 2,
          title: '计算机基础实验指导',
          type: 'Word文档',
          uploadDate: '2023-12-15',
          size: '1.8MB'
        }
      ],
      favoriteNotes: [
        {
          id: 1,
          title: '高等数学第一章笔记',
          course: '高等数学',
          createDate: '2024-01-05',
          wordCount: 1200,
          content: '这是高等数学第一章的笔记，主要内容包括函数的定义、极限的概念、导数的计算等。通过学习这些内容，我们可以掌握微积分的基本概念和方法...'
        },
        {
          id: 2,
          title: '计算机网络协议总结',
          course: '计算机网络',
          createDate: '2024-01-10',
          wordCount: 800,
          content: '计算机网络协议是网络通信的规则和标准，包括TCP/IP协议族、HTTP协议、FTP协议等。这些协议确保了网络通信的可靠性和安全性...'
        }
      ]
    };
  },
  methods: {
    removeFromFavorites(type, id) {
      if (type === 'courses') {
        this.favoriteCourses = this.favoriteCourses.filter(course => course.id !== id);
      } else if (type === 'resources') {
        this.favoriteResources = this.favoriteResources.filter(resource => resource.id !== id);
      } else if (type === 'notes') {
        this.favoriteNotes = this.favoriteNotes.filter(note => note.id !== id);
      }
      this.$message.success('已从收藏中移除');
    },
    viewCourseDetails(course) {
      // 实际应用中，这里应该打开课程详情对话框
      console.log('查看课程详情:', course);
    },
    goToCourse(course) {
      // 实际应用中，这里应该跳转到课程页面
      console.log('进入课程:', course);
    },
    downloadResource(resource) {
      // 实际应用中，这里应该触发资源下载
      console.log('下载资源:', resource);
      this.$message.success('资源下载中...');
    },
    viewResourceDetails(resource) {
      // 实际应用中，这里应该打开资源详情对话框
      console.log('查看资源详情:', resource);
    },
    viewNoteDetails(note) {
      // 实际应用中，这里应该打开笔记详情对话框
      console.log('查看笔记详情:', note);
    },
    editNote(note) {
      // 实际应用中，这里应该打开笔记编辑对话框
      console.log('编辑笔记:', note);
    },
    goToCourses() {
      // 实际应用中，这里应该跳转到课程列表页面
      this.$router.push('/student/courses');
    },
    goToResources() {
      // 实际应用中，这里应该跳转到资源列表页面
      console.log('跳转到资源列表');
    },
    goToNotes() {
      // 实际应用中，这里应该跳转到笔记列表页面
      console.log('跳转到笔记列表');
    }
  }
};
</script>

<style scoped>
.student-favorites {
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

.favorite-tabs {
  margin-top: 30px;
}

.favorite-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.favorite-card {
  background-color: #f8fafc;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.favorite-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.favorite-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.favorite-type {
  display: flex;
  gap: 10px;
}

.remove-btn {
  background: none;
  border: none;
  color: #64748b;
  cursor: pointer;
  font-size: 16px;
  padding: 4px;
  border-radius: 4px;
  transition: all 0.3s ease;
}

.remove-btn:hover {
  background-color: #fef2f2;
  color: #ef4444;
}

.favorite-title {
  margin: 0 0 15px 0;
  color: #1e40af;
  font-size: 16px;
  font-weight: 600;
}

.favorite-info {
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

.favorite-content {
  margin-bottom: 15px;
  font-size: 14px;
  line-height: 1.5;
  color: #64748b;
}

.favorite-actions {
  display: flex;
  gap: 10px;
}

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 60px 20px;
  background-color: #f8fafc;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 20px;
  color: #94a3b8;
}

.empty-text {
  font-size: 16px;
  color: #64748b;
  margin-bottom: 20px;
}

@media (max-width: 768px) {
  .favorite-list {
    grid-template-columns: 1fr;
  }
}
</style>