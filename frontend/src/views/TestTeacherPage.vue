<template>
  <div style="padding: 24px; background: white; min-height: 100vh;">
    <h1 style="font-size: 28px; color: #1a1a2e; margin-bottom: 16px;">👨‍🏫 教师管理测试页面</h1>
    <p style="font-size: 14px; color: #666; margin-bottom: 24px;">这是一个测试页面，用于验证教师管理功能</p>
    
    <div style="display: flex; gap: 20px; margin-bottom: 24px;">
      <div style="background: #fff; padding: 20px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
        <span style="font-size: 32px; font-weight: bold; color: #667eea;">{{ teachers.length }}</span>
        <span style="display: block; font-size: 14px; color: #666; margin-top: 4px;">教师总数</span>
      </div>
    </div>
    
    <table style="width: 100%; border-collapse: collapse; background: #fff; border-radius: 12px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
      <thead>
        <tr>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">工号</th>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">姓名</th>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">性别</th>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">任教科目</th>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">职称</th>
          <th style="padding: 12px 16px; text-align: left; border-bottom: 1px solid #eee; background: #f8fafc; font-weight: 600; color: #374151;">状态</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="teacher in teachers" :key="teacher.id">
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.teacher_id }}</td>
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.name }}</td>
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.gender }}</td>
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.subject }}</td>
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.title }}</td>
          <td style="padding: 12px 16px; border-bottom: 1px solid #eee;">{{ teacher.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';

export default {
  name: 'TestTeacherPage',
  setup() {
    const teachers = ref([]);

    const loadMockData = () => {
      teachers.value = [
        { id: 1, teacher_id: '1001', name: '王建国', gender: '男', subject: '语文', title: '高级教师', status: '在职' },
        { id: 2, teacher_id: '1002', name: '李明', gender: '男', subject: '数学', title: '一级教师', status: '在职' },
        { id: 3, teacher_id: '1003', name: '张丽', gender: '女', subject: '英语', title: '二级教师', status: '在职' },
        { id: 4, teacher_id: '1004', name: '刘强', gender: '男', subject: '物理', title: '高级教师', status: '在职' },
        { id: 5, teacher_id: '1005', name: '陈芳', gender: '女', subject: '化学', title: '一级教师', status: '在职' }
      ];
      console.log('教师数据已加载:', teachers.value.length);
    };

    onMounted(() => {
      console.log('TestTeacherPage mounted');
      loadMockData();
    });

    return {
      teachers
    };
  }
};
</script>

<style scoped>
.test-page {
  padding: 24px;
}

h1 {
  font-size: 24px;
  margin-bottom: 16px;
}

.stats-row {
  display: flex;
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  background: #fff;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #667eea;
}

.stat-label {
  display: block;
  font-size: 14px;
  color: #666;
  margin-top: 4px;
}

.teacher-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.teacher-table th,
.teacher-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.teacher-table th {
  background: #f8fafc;
  font-weight: 600;
  color: #374151;
}
</style>