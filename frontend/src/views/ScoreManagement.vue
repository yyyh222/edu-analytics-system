<template>
  <div class="score-management">
    <h1>成绩管理</h1>
    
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
    <button v-if="selectedCourseId" class="add-btn" @click="showAddModal = true">添加成绩</button>
    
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
      </tbody>
    </table>
    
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
            <button type="submit" class="submit-btn">保存</button>
            <button type="button" class="cancel-btn" @click="showAddModal = false">取消</button>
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
            <button type="submit" class="submit-btn">保存</button>
            <button type="button" class="cancel-btn" @click="showEditModal = false">取消</button>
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
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/courses');
        if (response.data.success) {
          this.courses = response.data.courses;
        }
      } catch (error) {
        console.error('获取课程列表失败:', error);
      }
    },
    async fetchStudents() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/admin/users');
        if (response.data.success) {
          this.students = response.data.users.filter(user => user.role === 'student');
        }
      } catch (error) {
        console.error('获取学生列表失败:', error);
      }
    },
    async fetchScores() {
      if (!this.selectedCourseId) {
        this.scores = [];
        return;
      }
      
      try {
        const response = await axios.get(`http://127.0.0.1:5000/api/courses/${this.selectedCourseId}/scores`);
        if (response.data.success) {
          this.scores = response.data.scores;
        }
      } catch (error) {
        console.error('获取成绩列表失败:', error);
      }
    },
    async addScore() {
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
        alert('添加成绩失败');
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
        alert('更新成绩失败');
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
          alert('删除成绩失败');
        }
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

