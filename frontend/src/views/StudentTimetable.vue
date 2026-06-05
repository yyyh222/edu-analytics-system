<template>
  <div class="student-timetable">
    <div class="dashboard-header">
      <h1>我的课表</h1>
      <p>查看您的课程安排</p>
    </div>

    <div class="timetable-container">
      <!-- 学期选择 -->
      <div class="semester-selector">
        <select v-model="selectedSemester" class="semester-select">
          <option value="2023-2024第一学期">2023-2024第一学期</option>
          <option value="2023-2024第二学期">2023-2024第二学期</option>
          <option value="2024-2025第一学期">2024-2025第一学期</option>
        </select>
        <button class="refresh-button" @click="fetchTimetable">
          🔄 刷新
        </button>
      </div>

      <!-- 课表网格 -->
      <div class="timetable-grid">
        <!-- 时间表头 -->
        <div class="time-header">
          <div class="time-cell">时间</div>
          <div v-for="day in weekDays" :key="day" class="day-cell">
            {{ day }}
          </div>
        </div>

        <!-- 课程时间行 -->
        <div v-for="(timeSlot, index) in timeSlots" :key="index" class="time-row">
          <div class="time-cell">
            <span class="time-range">{{ timeSlot }}</span>
          </div>
          <!-- 每天的课程单元格 -->
          <div v-for="day in weekDays" :key="day" class="course-cell">
            <div 
              v-for="course in getCoursesForSlot(day, index)" 
              :key="course.id" 
              class="course-item"
              :style="{ backgroundColor: course.color }"
            >
              <div class="course-name">{{ course.course_name }}</div>
              <div class="course-info">
                <span class="course-code">{{ course.course_code }}</span>
                <span class="course-location">{{ course.location }}</span>
              </div>
              <div class="course-teacher">{{ course.teacher_name }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 课程图例 -->
      <div class="course-legend">
        <h3>课程图例</h3>
        <div class="legend-items">
          <div 
            v-for="course in uniqueCourses" 
            :key="course.id" 
            class="legend-item"
          >
            <div class="legend-color" :style="{ backgroundColor: course.color }"></div>
            <div class="legend-info">
              <div class="legend-course">{{ course.course_name }}</div>
              <div class="legend-code">{{ course.course_code }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentTimetable',
  data() {
    return {
      selectedSemester: '2023-2024第一学期',
      weekDays: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
      timeSlots: [
        '08:00-09:40',
        '10:00-11:40',
        '14:00-15:40',
        '16:00-17:40',
        '19:00-20:40'
      ],
      courses: []
    };
  },
  mounted() {
    this.fetchTimetable();
  },
  computed: {
    uniqueCourses() {
      const seen = new Set();
      return this.courses.filter(course => {
        const key = course.course_code;
        if (seen.has(key)) {
          return false;
        }
        seen.add(key);
        return true;
      });
    }
  },
  methods: {
    fetchTimetable() {
      // 模拟数据
      this.courses = [
        {
          id: 1,
          course_code: 'MATH101',
          course_name: '高等数学',
          teacher_name: '王教授',
          location: 'A101',
          day: '周一',
          time_slot: 0,
          color: '#3b82f6'
        },
        {
          id: 2,
          course_code: 'ENGL101',
          course_name: '大学英语',
          teacher_name: '李老师',
          location: 'B202',
          day: '周三',
          time_slot: 1,
          color: '#10b981'
        },
        {
          id: 3,
          course_code: 'COMP101',
          course_name: '计算机基础',
          teacher_name: '张老师',
          location: 'C303',
          day: '周五',
          time_slot: 2,
          color: '#f59e0b'
        },
        {
          id: 4,
          course_code: 'PHYS101',
          course_name: '大学物理',
          teacher_name: '刘老师',
          location: 'D404',
          day: '周二',
          time_slot: 0,
          color: '#6366f1'
        },
        {
          id: 5,
          course_code: 'CHEM101',
          course_name: '大学化学',
          teacher_name: '陈老师',
          location: 'E505',
          day: '周四',
          time_slot: 1,
          color: '#ec4899'
        },
        {
          id: 6,
          course_code: 'COMP201',
          course_name: '数据结构',
          teacher_name: '张老师',
          location: 'C303',
          day: '周一',
          time_slot: 2,
          color: '#8b5cf6'
        }
      ];
    },
    getCoursesForSlot(day, timeSlot) {
      return this.courses.filter(course => 
        course.day === day && course.time_slot === timeSlot
      );
    }
  }
};
</script>

<style scoped>
.student-timetable {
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

.timetable-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 学期选择器 */
.semester-selector {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-bottom: 10px;
}

.semester-select {
  padding: 10px 15px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
}

.semester-select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-bg);
}

.refresh-button {
  padding: 10px 20px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.refresh-button:hover {
  background-color: var(--bg-secondary);
  border-color: var(--accent);
  color: var(--accent);
}

/* 课表网格 */
.timetable-grid {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  overflow-x: auto;
}

.time-header {
  display: flex;
  border-bottom: 2px solid var(--border);
  margin-bottom: 10px;
}

.time-cell {
  width: 120px;
  padding: 10px;
  font-weight: 600;
  color: var(--text);
  border-right: 1px solid var(--border);
  text-align: center;
}

.day-cell {
  flex: 1;
  min-width: 120px;
  padding: 10px;
  font-weight: 600;
  color: var(--text);
  border-right: 1px solid var(--border);
  text-align: center;
}

.time-row {
  display: flex;
  border-bottom: 1px solid var(--border);
}

.course-cell {
  flex: 1;
  min-width: 120px;
  height: 100px;
  padding: 5px;
  border-right: 1px solid var(--border);
  position: relative;
}

.course-item {
  height: 100%;
  border-radius: 6px;
  padding: 8px;
  color: white;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.course-name {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 4px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.course-info {
  font-size: 12px;
  margin-bottom: 4px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.course-code {
  opacity: 0.9;
}

.course-location {
  opacity: 0.8;
}

.course-teacher {
  font-size: 11px;
  opacity: 0.8;
  text-align: right;
}

/* 课程图例 */
.course-legend {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.course-legend h3 {
  color: var(--text);
  margin-bottom: 15px;
  font-size: 16px;
}

.legend-items {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.legend-color {
  width: 20px;
  height: 20px;
  border-radius: 4px;
}

.legend-info {
  display: flex;
  flex-direction: column;
}

.legend-course {
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.legend-code {
  color: var(--text-secondary);
  font-size: 12px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .student-timetable {
    padding: 10px;
  }
  
  .time-cell {
    width: 100px;
  }
  
  .day-cell {
    min-width: 100px;
  }
  
  .course-cell {
    min-width: 100px;
    height: 80px;
  }
  
  .course-name {
    font-size: 12px;
  }
  
  .course-info {
    font-size: 10px;
  }
  
  .course-teacher {
    font-size: 9px;
  }
}
</style>