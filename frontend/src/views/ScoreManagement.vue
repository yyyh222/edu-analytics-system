<template>
  <div class="score-management">
    <div class="dashboard-header">
      <h1>成绩管理</h1>
      <p>管理学生成绩信息</p>
    </div>
    
    <!-- 加载状态 -->
    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <p>加载中...</p>
    </div>
    
    <!-- 错误提示 -->
    <div v-else-if="error" class="error-container">
      <div class="error-icon">⚠️</div>
      <p>{{ error }}</p>
      <button class="retry-btn" @click="fetchCourses">重试</button>
    </div>
    
    <div v-else>
      <!-- 选择课程 -->
      <div class="course-selector">
        <label>选择课程：</label>
        <select v-model="selectedCourseId" @change="fetchScores">
          <option value="">请选择课程</option>
          <option v-for="course in courses" :key="course.id" :value="course.id">
            {{ course.course_name }} ({{ course.course_code }})
          </option>
        </select>
      </div>
      
      <!-- 添加成绩按钮 -->
      <div v-if="selectedCourseId" style="display: flex; gap: 10px; margin-bottom: 20px;">
        <button class="add-btn" @click="showAddModal = true">添加成绩</button>
        <button class="add-btn" @click="importScores">导入成绩</button>
        <button class="add-btn" @click="exportScores">导出成绩</button>
        <button class="add-btn" @click="refreshData">
          <span class="btn-icon">↻</span>
          刷新数据
        </button>
      </div>
      
      <!-- 成绩列表 -->
      <table v-if="selectedCourseId" class="score-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>学生用户名</th>
            <th>学生姓名</th>
            <th>成绩</th>
            <th>学期</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="score in scores" :key="score.id">
            <td>{{ score.id }}</td>
            <td>{{ score.username }}</td>
            <td>{{ score.student_name }}</td>
            <td>{{ score.score }}</td>
            <td>{{ score.semester }}</td>
            <td>
              <button class="edit-btn" @click="editScore(score)">编辑</button>
              <button class="delete-btn" @click="deleteScore(score.id)">删除</button>
            </td>
          </tr>
          <tr v-if="scores.length === 0">
            <td colspan="6" class="empty-message">暂无成绩数据</td>
          </tr>
        </tbody>
      </table>
    </div>
    
    <!-- 添加成绩模态框 -->
    <div v-if="showAddModal" class="modal">
      <div class="modal-content">
        <h2>添加成绩</h2>
        <form @submit.prevent="addScore">
          <div class="form-group">
            <label>学生</label>
            <select v-model="newScore.student_id" required>
              <option v-for="student in students" :key="student.id" :value="student.id">
                {{ student.name }} ({{ student.username }})
              </option>
            </select>
          </div>
          <div class="form-group">
            <label>课程</label>
            <select v-model="newScore.course_id" required disabled>
              <option v-for="course in courses" :key="course.id" :value="course.id">
                {{ course.course_name }} ({{ course.course_code }})
              </option>
            </select>
          </div>
          <div class="form-group">
            <label>成绩</label>
            <input type="number" v-model="newScore.score" required min="0" max="100" step="0.1">
          </div>
          <div class="form-group">
            <label>学期</label>
            <input type="text" v-model="newScore.semester" required placeholder="例如：2023-2024-1">
          </div>
          <div class="form-actions">
            <button type="submit" class="submit-btn" :disabled="submitting">
              {{ submitting ? '提交中...' : '保存' }}
            </button>
            <button type="button" class="cancel-btn" @click="showAddModal = false" :disabled="submitting">取消</button>
          </div>
        </form>
      </div>
    </div>
    
    <!-- 编辑成绩模态框 -->
    <div v-if="showEditModal" class="modal">
      <div class="modal-content">
        <h2>编辑成绩</h2>
        <form @submit.prevent="updateScore">
          <div class="form-group">
            <label>学生</label>
            <input type="text" v-model="editScoreForm.student_name" disabled>
          </div>
          <div class="form-group">
            <label>课程</label>
            <input type="text" v-model="editScoreForm.course_name" disabled>
          </div>
          <div class="form-group">
            <label>成绩</label>
            <input type="number" v-model="editScoreForm.score" required min="0" max="100" step="0.1">
          </div>
          <div class="form-group">
            <label>学期</label>
            <input type="text" v-model="editScoreForm.semester" required placeholder="例如：2023-2024-1">
          </div>
          <div class="form-actions">
            <button type="submit" class="submit-btn" :disabled="submitting">
              {{ submitting ? '提交中...' : '保存' }}
            </button>
            <button type="button" class="cancel-btn" @click="showEditModal = false" :disabled="submitting">取消</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      courses: [],
      students: [],
      scores: [],
      selectedCourseId: '',
      showAddModal: false,
      showEditModal: false,
      loading: false,
      submitting: false,
      error: '',
      newScore: {
        student_id: '',
        course_id: '',
        score: 0,
        semester: ''
      },
      editScoreForm: {
        id: '',
        student_id: '',
        student_name: '',
        course_id: '',
        course_name: '',
        score: 0,
        semester: ''
      }
    };
  },
  mounted() {
    this.fetchCourses();
    this.fetchStudents();
  },
  methods: {
    async fetchCourses() {
      this.loading = true;
      this.error = '';
      
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/courses');
        if (response.data.success) {
          this.courses = response.data.courses;
        } else {
          this.error = response.data.message || '获取课程列表失败';
        }
      } catch (error) {
        console.error('获取课程列表失败:', error);
        this.error = '网络错误，请检查后端服务是否运行';
        
        // 模拟数据，用于开发测试
        this.courses = [
          { id: 1, course_name: '高等数学', course_code: 'MATH101' },
          { id: 2, course_name: '大学英语', course_code: 'ENGL101' },
          { id: 3, course_name: '计算机基础', course_code: 'COMP101' }
        ];
      } finally {
        this.loading = false;
      }
    },
    async fetchStudents() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/admin/users');
        if (response.data.success) {
          this.students = response.data.users.filter(user => user.role === 'student');
        } else {
          console.error('获取学生列表失败:', response.data.message);
        }
      } catch (error) {
        console.error('获取学生列表失败:', error);
        
        // 模拟数据，用于开发测试
        this.students = [
          { id: 1, name: '张三', username: 'zhangsan' },
          { id: 2, name: '李四', username: 'lisi' },
          { id: 3, name: '王五', username: 'wangwu' }
        ];
      }
    },
    async fetchScores() {
      if (!this.selectedCourseId) {
        this.scores = [];
        return;
      }
      
      this.loading = true;
      
      try {
        const response = await axios.get(`http://127.0.0.1:5000/api/courses/${this.selectedCourseId}/scores`);
        if (response.data.success) {
          this.scores = response.data.scores;
        } else {
          this.scores = [];
        }
      } catch (error) {
        console.error('获取成绩列表失败:', error);
        this.scores = [];
        
        // 模拟数据，用于开发测试
        this.scores = [
          { id: 1, student_id: 1, student_name: '张三', username: 'zhangsan', score: 85, semester: '2023-2024-1' },
          { id: 2, student_id: 2, student_name: '李四', username: 'lisi', score: 92, semester: '2023-2024-1' },
          { id: 3, student_id: 3, student_name: '王五', username: 'wangwu', score: 75, semester: '2023-2024-1' }
        ];
      } finally {
        this.loading = false;
      }
    },
    async addScore() {
      this.submitting = true;
      
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/scores', this.newScore);
        if (response.data.success) {
          this.showAddModal = false;
          this.newScore = {
            student_id: '',
            course_id: this.selectedCourseId,
            score: 0,
            semester: ''
          };
          this.fetchScores();
          alert('成绩添加成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('添加成绩失败:', error);
        alert('添加成绩失败，请检查网络连接');
      } finally {
        this.submitting = false;
      }
    },
    editScore(score) {
      this.editScoreForm = {
        id: score.id,
        student_id: score.student_id,
        student_name: score.student_name,
        course_id: this.selectedCourseId,
        course_name: this.courses.find(c => c.id == this.selectedCourseId)?.course_name || '',
        score: score.score,
        semester: score.semester
      };
      this.showEditModal = true;
    },
    async updateScore() {
      this.submitting = true;
      
      try {
        const response = await axios.put(`http://127.0.0.1:5000/api/scores/${this.editScoreForm.id}`, {
          score: this.editScoreForm.score,
          semester: this.editScoreForm.semester
        });
        if (response.data.success) {
          this.showEditModal = false;
          this.fetchScores();
          alert('成绩更新成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('更新成绩失败:', error);
        alert('更新成绩失败，请检查网络连接');
      } finally {
        this.submitting = false;
      }
    },
    async deleteScore(scoreId) {
      if (confirm('确定要删除这个成绩吗？')) {
        try {
          const response = await axios.delete(`http://127.0.0.1:5000/api/scores/${scoreId}`);
          if (response.data.success) {
            this.fetchScores();
            alert('成绩删除成功');
          } else {
            alert(response.data.message);
          }
        } catch (error) {
          console.error('删除成绩失败:', error);
          alert('删除成绩失败，请检查网络连接');
        }
      }
    },
    refreshData() {
      if (this.selectedCourseId) {
        this.fetchScores();
      } else {
        this.fetchCourses();
        this.fetchStudents();
      }
    },
    toast(message, duration = 2000) {
      // 创建toast元素
      const toast = document.createElement('div');
      toast.style.cssText = `
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: rgba(41, 128, 185, 0.9);
        color: white;
        padding: 12px 24px;
        border-radius: 6px;
        z-index: 9999;
        font-size: 14px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.15);
      `;
      toast.textContent = message;
      
      // 添加到页面
      document.body.appendChild(toast);
      
      // 自动移除
      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transition = 'opacity 0.3s';
        setTimeout(() => {
          document.body.removeChild(toast);
        }, 300);
      }, duration);
    },
    importScores() {
      // 创建文件输入元素
      const input = document.createElement('input');
      input.type = 'file';
      input.accept = '.csv';
      
      input.onchange = async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        
        try {
          const text = await file.text();
          const rows = text.split('\n').filter(row => row.trim());
          
          // 跳过表头
          const scoreData = rows.slice(1);
          
          if (scoreData.length === 0) {
            this.toast('CSV文件为空或格式错误');
            return;
          }
          
          // 解析并添加成绩
          let successCount = 0;
          let errorCount = 0;
          
          for (const row of scoreData) {
            const [student_id, score, semester] = row.split(',').map(item => item.trim());
            
            if (!student_id || !score || !semester) {
              errorCount++;
              continue;
            }
            
            try {
              const response = await fetch('http://127.0.0.1:5000/api/scores', {
                method: 'POST',
                headers: {
                  'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                  student_id: parseInt(student_id),
                  course_id: this.selectedCourseId,
                  score: parseFloat(score),
                  semester: semester
                })
              });
              
              const data = await response.json();
              if (data.success) {
                successCount++;
              } else {
                errorCount++;
              }
            } catch (error) {
              console.error('添加成绩失败:', error);
              errorCount++;
            }
          }
          
          // 刷新数据
          await this.fetchScores();
          this.toast(`导入完成：成功 ${successCount} 个，失败 ${errorCount} 个`);
        } catch (error) {
          console.error('导入成绩数据失败:', error);
          this.toast('导入失败，请检查CSV文件格式');
        }
      };
      
      input.click();
    },
    exportScores() {
      // 导出成绩数据为CSV文件
      try {
        // 准备CSV内容
        let csvContent = '学生ID,学生姓名,学生用户名,成绩,学期\n';
        
        this.scores.forEach(score => {
          const row = [
            score.student_id,
            score.student_name,
            score.username,
            score.score,
            score.semester
          ];
          csvContent += row.join(',') + '\n';
        });
        
        // 创建Blob对象
        const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        
        // 创建下载链接
        const link = document.createElement('a');
        link.setAttribute('href', url);
        link.setAttribute('download', `成绩数据_${new Date().toISOString().slice(0, 10)}.csv`);
        link.style.visibility = 'hidden';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        this.toast('成绩数据导出成功！');
      } catch (error) {
        console.error('导出成绩数据失败:', error);
        this.toast('导出失败，请重试');
      }
    }
  },
  watch: {
    selectedCourseId(newVal) {
      if (newVal) {
        this.newScore.course_id = newVal;
      }
    }
  }
};
</script>

<style scoped>
/* 加载状态 */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #64748b;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #e2e8f0;
  border-top: 4px solid #3b82f6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* 错误提示 */
.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #ef4444;
  text-align: center;
}

.error-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.error-container p {
  margin-bottom: 20px;
  font-size: 16px;
}

.retry-btn {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.retry-btn:hover {
  background: #2563eb;
}

/* 空数据提示 */
.empty-message {
  text-align: center;
  padding: 40px 0;
  color: #64748b;
  font-style: italic;
}

/* 提交中状态 */
.submit-btn:disabled {
  background: #93c5fd;
  cursor: not-allowed;
}

.cancel-btn:disabled {
  background: #e2e8f0;
  color: #64748b;
  cursor: not-allowed;
}
</style>

<style scoped>
.score-management {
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

.course-selector {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.course-selector label {
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.course-selector select {
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  min-width: 200px;
  background-color: var(--bg);
  color: var(--text);
}

.course-selector select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.add-btn {
  background: var(--accent);
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 20px;
  transition: all 0.3s ease;
}

.add-btn:hover {
  background: #2563eb;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.score-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.score-table th,
.score-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid var(--border);
}

.score-table th {
  background-color: var(--bg-secondary);
  font-weight: 600;
  color: var(--text);
}

.score-table tr:hover {
  background-color: var(--bg-secondary);
}

.edit-btn,
.delete-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 500;
  transition: all 0.3s ease;
  margin-right: 8px;
}

.edit-btn {
  background: var(--accent);
  color: white;
}

.edit-btn:hover {
  background: #2563eb;
}

.delete-btn {
  background: var(--error);
  color: white;
}

.delete-btn:hover {
  background: #dc2626;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: var(--bg);
  padding: 30px;
  border-radius: 8px;
  box-shadow: var(--shadow-lg);
  width: 100%;
  max-width: 500px;
  animation: fadeIn 0.3s ease;
  border: 1px solid var(--border);
}

.modal-content h2 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 20px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background-color: var(--bg);
  color: var(--text);
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 25px;
  justify-content: flex-end;
}

.submit-btn,
.cancel-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.submit-btn {
  background: #3b82f6;
  color: white;
}

.submit-btn:hover {
  background: #2563eb;
}

.cancel-btn {
  background: #64748b;
  color: white;
}

.cancel-btn:hover {
  background: #475569;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>

