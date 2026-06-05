<template>
  <div style="padding: 24px;">
    <h1 style="color: #333; font-size: 28px;">教师管理</h1>
    <p style="color: #666; margin-bottom: 20px;">共 {{ teacherList.length }} 名教师</p>
    
    <table style="width: 100%; border-collapse: collapse;">
      <thead>
        <tr style="background: #f5f5f5;">
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">工号</th>
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">姓名</th>
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">性别</th>
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">科目</th>
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">职称</th>
          <th style="padding: 12px; text-align: left; border: 1px solid #ddd;">状态</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="teacher in teacherList" :key="teacher.id" style="border-bottom: 1px solid #ddd;">
          <td style="padding: 12px;">{{ teacher.teacher_id }}</td>
          <td style="padding: 12px;">{{ teacher.name }}</td>
          <td style="padding: 12px;">{{ teacher.gender }}</td>
          <td style="padding: 12px;">{{ teacher.subject }}</td>
          <td style="padding: 12px;">{{ teacher.title }}</td>
          <td style="padding: 12px;">{{ teacher.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';

export default {
  name: 'SimpleTeacherPage',
  setup() {
    const teacherList = ref([]);

    onMounted(() => {
      console.log('SimpleTeacherPage mounted');
      teacherList.value = [
        { id: 1, teacher_id: '1001', name: '王建国', gender: '男', subject: '语文', title: '高级教师', status: '在职' },
        { id: 2, teacher_id: '1002', name: '李明', gender: '男', subject: '数学', title: '一级教师', status: '在职' },
        { id: 3, teacher_id: '1003', name: '张丽', gender: '女', subject: '英语', title: '二级教师', status: '在职' },
        { id: 4, teacher_id: '1004', name: '刘强', gender: '男', subject: '物理', title: '高级教师', status: '在职' },
        { id: 5, teacher_id: '1005', name: '陈芳', gender: '女', subject: '化学', title: '一级教师', status: '在职' }
      ];
      console.log('教师数据:', teacherList.value);
    });

    return {
      teacherList
    };
  }
};
</script>