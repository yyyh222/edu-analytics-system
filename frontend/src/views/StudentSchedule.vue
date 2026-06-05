<template>
  <div class="student-schedule">
    <div class="dashboard-header">
      <h1>课程表</h1>
      <p>查看您的课程安排</p>
    </div>

    <div class="schedule-container">
      <!-- 学期选择 -->
      <div class="semester-selector">
        <label for="semester">选择学期：</label>
        <select id="semester" v-model="selectedSemester" @change="fetchSchedule">
          <option value="2023-2024第一学期">2023-2024第一学期</option>
          <option value="2023-2024第二学期">2023-2024第二学期</option>
          <option value="2024-2025第一学期">2024-2025第一学期</option>
        </select>
      </div>

      <!-- 周课程表 -->
      <div class="timetable">
        <div class="timetable-header">
          <div class="time-slot">时间</div>
          <div class="day-header" v-for="day in weekdays" :key="day">
            {{ day }}
          </div>
        </div>
        <div class="timetable-body">
          <div class="time-row" v-for="(time, index) in timeSlots" :key="index">
            <div class="time-slot">{{ time }}</div>
            <div class="day-cell" v-for="(day, dayIndex) in weekdays" :key="dayIndex">
              <div 
                v-for="course in getCoursesForSlot(day, index)" 
                :key="course.id"
                class="course-card"
                :class="`course-${course.color}`"
                @click="showCourseDetail(course)"
              >
                <div class="course-name">{{ course.name }}</div>
                <div class="course-info">{{ course.teacher }} | {{ course.location }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 课程详情模态框 -->
      <div v-if="selectedCourse" class="modal">
        <div class="modal-content">
          <h2>课程详情</h2>
          <div class="course-detail">
            <div class="detail-item">
              <label>课程名称：</label>
              <span>{{ selectedCourse.name }}</span>
            </div>
            <div class="detail-item">
              <label>课程代码：</label>
              <span>{{ selectedCourse.code }}</span>
            </div>
            <div class="detail-item">
              <label>学分：</label>
              <span>{{ selectedCourse.credit }}</span>
            </div>
            <div class="detail-item">
              <label>教师：</label>
              <span>{{ selectedCourse.teacher }}</span>
            </div>
            <div class="detail-item">
              <label>上课时间：</label>
              <span>{{ selectedCourse.day }} {{ selectedCourse.time }}</span>
            </div>
            <div class="detail-item">
              <label>上课地点：</label>
              <span>{{ selectedCourse.location }}</span>
            </div>
            <div class="detail-item">
              <label>课程类型：</label>
              <span>{{ selectedCourse.type }}</span>
            </div>
            <div class="detail-item">
              <label>考核方式：</label>
              <span>{{ selectedCourse.assessment }}</span>
            </div>
          </div>
          <div class="modal-actions">
            <button class="btn-primary" @click="closeModal">关闭</button>
          </div>
        </div>
      </div>

      <!-- 今日课程 -->
      <div class="today-courses">
        <h2>今日课程</h2>
        <div class="today-courses-list">
          <div v-if="todayCourses.length === 0" class="no-courses">
            <div class="no-courses-icon">📅</div>
            <p>今天没有课程</p>
          </div>
          <div 
            v-for="course in todayCourses" 
            :key="course.id"
            class="today-course-card"
            :class="`course-${course.color}`"
            @click="showCourseDetail(course)"
          >
            <div class="course-time">{{ course.time }}</div>
            <div class="course-details">
              <div class="course-name">{{ course.name }}</div>
              <div class="course-info">{{ course.teacher }} | {{ course.location }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentSchedule',
  data() {
    return {
      selectedSemester: '2023-2024第一学期',
      weekdays: ['周一', '周二', '周三', '周四', '周五'],
      timeSlots: ['08:00-09:40', '10:00-11:40', '14:00-15:40', '16:00-17:40', '19:00-20:40'],
      courses: [],
      selectedCourse: null
    };
  },
  mounted() {
    this.fetchSchedule();
  },
  computed: {
    todayCourses() {
      const today = new Date().getDay();
      const dayIndex = today === 0 ? 6 : today - 1; // 转换为周一为0
      if (dayIndex >= 0 && dayIndex < 5) {
        const day = this.weekdays[dayIndex];
        return this.courses.filter(course => course.day === day);
      }
      return [];
    }
  },
  methods: {
    fetchSchedule() {
      // 模拟数据
      this.courses = [
        {
          id: 1,
          name: '高等数学',
          code: 'MATH101',
          credit: 4,
          teacher: '张老师',
          day: '周一',
          time: '08:00-09:40',
          location: '教学楼A101',
          type: '必修课',
          assessment: '考试',
          color: '1'
        },
        {
          id: 2,
          name: '大学英语',
          code: 'ENGL101',
          credit: 3,
          teacher: '李老师',
          day: '周一',
          time: '14:00-15:40',
          location: '教学楼B201',
          type: '必修课',
          assessment: '考试',
          color: '2'
        },
        {
          id: 3,
          name: '计算机基础',
          code: 'COMP101',
          credit: 3,
          teacher: '王老师',
          day: '周二',
          time: '10:00-11:40',
          location: '计算机楼C301',
          type: '必修课',
          assessment: '考试',
          color: '3'
        },
        {
          id: 4,
          name: '物理',
          code: 'PHYS101',
          credit: 4,
          teacher: '刘老师',
          day: '周三',
          time: '08:00-09:40',
          location: '实验楼D101',
          type: '必修课',
          assessment: '考试',
          color: '4'
        },
        {
          id: 5,
          name: '化学',
          code: 'CHEM101',
          credit: 3,
          teacher: '陈老师',
          day: '周三',
          time: '16:00-17:40',
          location: '实验楼D201',
          type: '必修课',
          assessment: '考试',
          color: '5'
        },
        {
          id: 6,
          name: '体育',
          code: 'PE101',
          credit: 2,
          teacher: '赵老师',
          day: '周四',
          time: '14:00-15:40',
          location: '体育馆',
          type: '必修课',
          assessment: '考查',
          color: '6'
        },
        {
          id: 7,
          name: '思想品德',
          code: 'MORAL101',
          credit: 2,
          teacher: '孙老师',
          day: '周五',
          time: '10:00-11:40',
          location: '教学楼A101',
          type: '必修课',
          assessment: '考查',
          color: '7'
        }
      ];
    },
    getCoursesForSlot(day, timeIndex) {
      const time = this.timeSlots[timeIndex];
      return this.courses.filter(course => course.day === day && course.time === time);
    },
    showCourseDetail(course) {
      this.selectedCourse = course;
    },
    closeModal() {
      this.selectedCourse = null;
    }
  }
};
</script>

<style scoped>
.student-schedule {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.dashboard-header {
  margin-bottom: 30px;
}

.dashboard-header h1 {
  color: #1e40af;
  margin-bottom: 8px;
  font-size: 24px;
}

.dashboard-header p {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.schedule-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 学期选择 */
.semester-selector {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
}

.semester-selector label {
  color: #1e40af;
  font-weight: 500;
  font-size: 14px;
}

.semester-selector select {
  padding: 8px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 14px;
  transition: all 0.3s ease;
  min-width: 200px;
}

.semester-selector select:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

/* 课程表 */
.timetable {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  overflow: auto;
}

.timetable-header {
  display: grid;
  grid-template-columns: 100px repeat(5, 1fr);
  border-bottom: 2px solid #e2e8f0;
  margin-bottom: 10px;
}

.time-slot {
  padding: 10px;
  text-align: center;
  font-weight: 600;
  color: #1e40af;
  background: #f8fafc;
  border-right: 1px solid #e2e8f0;
}

.day-header {
  padding: 10px;
  text-align: center;
  font-weight: 600;
  color: #1e40af;
  background: #f8fafc;
  border-right: 1px solid #e2e8f0;
}

.day-header:last-child {
  border-right: none;
}

.timetable-body {
  display: flex;
  flex-direction: column;
}

.time-row {
  display: grid;
  grid-template-columns: 100px repeat(5, 1fr);
  border-bottom: 1px solid #e2e8f0;
}

.time-row:last-child {
  border-bottom: none;
}

.day-cell {
  min-height: 80px;
  padding: 5px;
  border-right: 1px solid #e2e8f0;
  position: relative;
}

.day-cell:last-child {
  border-right: none;
}

.course-card {
  background: #eff6ff;
  border-radius: 6px;
  padding: 8px;
  margin-bottom: 5px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 12px;
}

.course-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.course-name {
  font-weight: 500;
  margin-bottom: 4px;
  color: #1e40af;
}

.course-info {
  font-size: 11px;
  color: #64748b;
}

/* 课程颜色 */
.course-1 {
  background: #eff6ff;
  border-left: 3px solid #3b82f6;
}

.course-2 {
  background: #f0fdf4;
  border-left: 3px solid #22c55e;
}

.course-3 {
  background: #fef3c7;
  border-left: 3px solid #f59e0b;
}

.course-4 {
  background: #fce7f3;
  border-left: 3px solid #ec4899;
}

.course-5 {
  background: #e0e7ff;
  border-left: 3px solid #6366f1;
}

.course-6 {
  background: #dbeafe;
  border-left: 3px solid #3b82f6;
}

.course-7 {
  background: #d1fae5;
  border-left: 3px solid #10b981;
}

/* 今日课程 */
.today-courses {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.today-courses h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 18px;
}

.today-courses-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.today-course-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.today-course-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.course-time {
  font-weight: 600;
  color: #1e40af;
  min-width: 100px;
}

.no-courses {
  text-align: center;
  padding: 40px;
  color: #64748b;
}

.no-courses-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.no-courses p {
  margin: 0;
  font-size: 16px;
}

/* 模态框 */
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
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  width: 100%;
  max-width: 500px;
  animation: fadeIn 0.3s ease;
}

.modal-content h2 {
  color: #1e40af;
  margin-bottom: 20px;
  font-size: 20px;
}

.course-detail {
  display: flex;
  flex-direction: column;
  gap: 15px;
  margin-bottom: 25px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #e2e8f0;
}

.detail-item label {
  font-weight: 500;
  color: #1e40af;
}

.detail-item span {
  color: #64748b;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.btn-primary {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #2563eb;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .student-schedule {
    padding: 10px;
  }
  
  .timetable {
    font-size: 12px;
  }
  
  .time-slot {
    width: 80px;
    font-size: 11px;
  }
  
  .day-cell {
    min-height: 60px;
  }
  
  .course-card {
    font-size: 10px;
    padding: 6px;
  }
}

@media (max-width: 480px) {
  .timetable-header {
    grid-template-columns: 70px repeat(5, 1fr);
  }
  
  .time-row {
    grid-template-columns: 70px repeat(5, 1fr);
  }
  
  .time-slot {
    width: 70px;
    font-size: 10px;
    padding: 5px;
  }
  
  .day-header {
    padding: 5px;
    font-size: 12px;
  }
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