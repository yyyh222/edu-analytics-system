<template>
  <div class="course-management">
    <h1>课程管理</h1>
    
    <!-- 添加课程按钮 -->
    <button class="add-btn" @click="showAddModal = true">添加课程</button>
    
    <!-- 课程列表 -->
    <table class="course-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>课程代码</th>
          <th>课程名称</th>
          <th>学分</th>
          <th>授课教师</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="course in courses" :key="course.id">
          <td>{{ course.id }}</td>
          <td>{{ course.course_code }}</td>
          <td>{{ course.course_name }}</td>
          <td>{{ course.credits }}</td>
          <td>{{ course.teacher_name }}</td>
          <td>
            <button class="edit-btn" @click="editCourse(course)">编辑</button>
            <button class="delete-btn" @click="deleteCourse(course.id)">删除</button>
          </td>
        </tr>
      </tbody>
    </table>
    
    <!-- 添加课程模态框 -->
    <div v-if="showAddModal" class="modal">
      <div class="modal-content">
        <h2>添加课程</h2>
        <form @submit.prevent="addCourse">
          <div class="form-group">
            <label>课程代码</label>
            <input type="text" v-model="newCourse.course_code" required>
          </div>
          <div class="form-group">
            <label>课程名称</label>
            <input type="text" v-model="newCourse.course_name" required>
          </div>
          <div class="form-group">
            <label>学分</label>
            <input type="number" v-model="newCourse.credits" required min="1" max="10">
          </div>
          <div class="form-group">
            <label>授课教师</label>
            <select v-model="newCourse.teacher_id" required>
              <option v-for="teacher in teachers" :key="teacher.id" :value="teacher.id">
                {{ teacher.name }}
              </option>
            </select>
          </div>
          <div class="form-actions">
            <button type="submit" class="submit-btn">保存</button>
            <button type="button" class="cancel-btn" @click="showAddModal = false">取消</button>
          </div>
        </form>
      </div>
    </div>
    
    <!-- 编辑课程模态框 -->
    <div v-if="showEditModal" class="modal">
      <div class="modal-content">
        <h2>编辑课程</h2>
        <form @submit.prevent="updateCourse">
          <div class="form-group">
            <label>课程代码</label>
            <input type="text" v-model="editCourseForm.course_code" disabled>
          </div>
          <div class="form-group">
            <label>课程名称</label>
            <input type="text" v-model="editCourseForm.course_name" required>
          </div>
          <div class="form-group">
            <label>学分</label>
            <input type="number" v-model="editCourseForm.credits" required min="1" max="10">
          </div>
          <div class="form-group">
            <label>授课教师</label>
            <select v-model="editCourseForm.teacher_id" required>
              <option v-for="teacher in teachers" :key="teacher.id" :value="teacher.id">
                {{ teacher.name }}
              </option>
            </select>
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
      teachers: [],
      showAddModal: false,
      showEditModal: false,
      newCourse: {
        course_code: '',
        course_name: '',
        credits: 3,
        teacher_id: ''
      },
      editCourseForm: {
        id: '',
        course_code: '',
        course_name: '',
        credits: 3,
        teacher_id: ''
      }
    };
  },
  mounted() {
    this.fetchCourses();
    this.fetchTeachers();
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
    async fetchTeachers() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/admin/users');
        if (response.data.success) {
          this.teachers = response.data.users.filter(user => user.role === 'teacher');
        }
      } catch (error) {
        console.error('获取教师列表失败:', error);
      }
    },
    async addCourse() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/courses', this.newCourse);
        if (response.data.success) {
          this.showAddModal = false;
          this.newCourse = {
            course_code: '',
            course_name: '',
            credits: 3,
            teacher_id: ''
          };
          this.fetchCourses();
          alert('课程添加成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('添加课程失败:', error);
        alert('添加课程失败');
      }
    },
    editCourse(course) {
      this.editCourseForm = {
        id: course.id,
        course_code: course.course_code,
        course_name: course.course_name,
        credits: course.credits,
        teacher_id: course.teacher_id
      };
      this.showEditModal = true;
    },
    async updateCourse() {
      try {
        const response = await axios.put(`http://127.0.0.1:5000/api/courses/${this.editCourseForm.id}`, {
          course_name: this.editCourseForm.course_name,
          credits: this.editCourseForm.credits,
          teacher_id: this.editCourseForm.teacher_id
        });
        if (response.data.success) {
          this.showEditModal = false;
          this.fetchCourses();
          alert('课程更新成功');
        } else {
          alert(response.data.message);
        }
      } catch (error) {
        console.error('更新课程失败:', error);
        alert('更新课程失败');
      }
    },
    async deleteCourse(courseId) {
      if (confirm('确定要删除这个课程吗？')) {
        try {
          const response = await axios.delete(`http://127.0.0.1:5000/api/courses/${courseId}`);
          if (response.data.success) {
            this.fetchCourses();
            alert('课程删除成功');
          } else {
            alert(response.data.message);
          }
        } catch (error) {
          console.error('删除课程失败:', error);
          alert('删除课程失败');
        }
      }
    }
  }
};
</script>

