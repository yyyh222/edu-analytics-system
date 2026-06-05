<template>
  <div style="padding: 24px; background: #f5f7fa; min-height: 100vh;">
    <h1>📚 测试页面 - 学科章节分析</h1>
    <p style="color: #666;">这是一个测试页面，用于验证组件是否正常渲染</p>
    
    <!-- 学科选择 -->
    <div style="display: flex; gap: 12px; margin: 24px 0; flex-wrap: wrap;">
      <button 
        v-for="subject in subjects" 
        :key="subject.id"
        :style="{
          padding: '10px 20px',
          border: 'none',
          borderRadius: '8px',
          background: activeSubject === subject.id ? 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' : '#fff',
          color: activeSubject === subject.id ? '#fff' : '#333',
          fontSize: '14px',
          cursor: 'pointer',
          boxShadow: '0 2px 8px rgba(0,0,0,0.08)'
        }"
        @click="activeSubject = subject.id"
      >
        {{ subject.icon }} {{ subject.name }}
      </button>
    </div>

    <!-- 统计卡片 -->
    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 24px;">
      <div style="background: #fff; border-radius: 12px; padding: 16px; display: flex; align-items: center; gap: 12px;">
        <span style="font-size: 28px;">📖</span>
        <div>
          <div style="font-size: 12px; color: #888;">总章节数</div>
          <div style="font-size: 20px; font-weight: 600; color: #333;">{{ chapterData.length }}</div>
        </div>
      </div>
      <div style="background: #fff; border-radius: 12px; padding: 16px; display: flex; align-items: center; gap: 12px;">
        <span style="font-size: 28px;">✅</span>
        <div>
          <div style="font-size: 12px; color: #888;">平均完成率</div>
          <div style="font-size: 20px; font-weight: 600; color: #333;">{{ avgCompletionRate }}%</div>
        </div>
      </div>
      <div style="background: #fff; border-radius: 12px; padding: 16px; display: flex; align-items: center; gap: 12px;">
        <span style="font-size: 28px;">📊</span>
        <div>
          <div style="font-size: 12px; color: #888;">平均成绩</div>
          <div style="font-size: 20px; font-weight: 600; color: #333;">{{ avgScore }}</div>
        </div>
      </div>
      <div style="background: #fff; border-radius: 12px; padding: 16px; display: flex; align-items: center; gap: 12px;">
        <span style="font-size: 28px;">👥</span>
        <div>
          <div style="font-size: 12px; color: #888;">参与学生</div>
          <div style="font-size: 20px; font-weight: 600; color: #333;">{{ totalStudents }}</div>
        </div>
      </div>
    </div>

    <!-- 章节列表 -->
    <div style="display: flex; flex-direction: column; gap: 16px;">
      <div 
        v-for="chapter in chapterData" 
        :key="chapter.chapter_name"
        style="background: #fff; border-radius: 12px; padding: 20px;"
      >
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
          <span style="font-size: 15px; font-weight: 600; color: #333;">{{ chapter.chapter_name }}</span>
          <span style="font-size: 13px; color: #666;">完成率: {{ chapter.completion_rate }}%</span>
        </div>
        <div style="height: 8px; background: #f0f0f0; border-radius: 4px; overflow: hidden; margin-bottom: 12px;">
          <div 
            :style="{ 
              height: '100%', 
              borderRadius: '4px',
              width: chapter.completion_rate + '%',
              background: chapter.completion_rate >= 80 ? 'linear-gradient(90deg, #10b981, #34d399)' : chapter.completion_rate >= 60 ? 'linear-gradient(90deg, #f59e0b, #fbbf24)' : 'linear-gradient(90deg, #ef4444, #f87171)'
            }"
          ></div>
        </div>
        <div style="display: flex; gap: 32px;">
          <div>
            <div style="font-size: 12px; color: #888;">平均成绩</div>
            <div style="font-size: 14px; font-weight: 500; color: #333;">{{ chapter.avg_score }}分</div>
          </div>
          <div>
            <div style="font-size: 12px; color: #888;">参与人数</div>
            <div style="font-size: 14px; font-weight: 500; color: #333;">{{ chapter.total_students }}人</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const activeSubject = ref('math');

const subjects = [
  { id: 'math', name: '数学', icon: '📐' },
  { id: 'chinese', name: '语文', icon: '📝' },
  { id: 'english', name: '英语', icon: '🔤' },
  { id: 'physics', name: '物理', icon: '⚡' },
  { id: 'chemistry', name: '化学', icon: '🧪' },
  { id: 'history', name: '历史', icon: '📜' }
];

const subjectData = {
  math: [
    { chapter_name: '第一章 一元二次方程', completion_rate: 92.5, avg_score: 85.3, total_students: 120 },
    { chapter_name: '第二章 二次函数', completion_rate: 85.2, avg_score: 78.6, total_students: 118 },
    { chapter_name: '第三章 圆', completion_rate: 78.8, avg_score: 82.1, total_students: 115 },
    { chapter_name: '第四章 相似三角形', completion_rate: 72.3, avg_score: 76.5, total_students: 112 },
    { chapter_name: '第五章 三角函数', completion_rate: 65.6, avg_score: 74.2, total_students: 108 },
    { chapter_name: '第六章 概率初步', completion_rate: 58.9, avg_score: 79.8, total_students: 105 }
  ],
  chinese: [
    { chapter_name: '第一单元 诗歌鉴赏', completion_rate: 88.5, avg_score: 82.3, total_students: 120 },
    { chapter_name: '第二单元 文言文阅读', completion_rate: 82.1, avg_score: 76.8, total_students: 118 },
    { chapter_name: '第三单元 现代文阅读', completion_rate: 76.5, avg_score: 79.2, total_students: 116 },
    { chapter_name: '第四单元 写作技巧', completion_rate: 70.3, avg_score: 74.5, total_students: 114 },
    { chapter_name: '第五单元 名著导读', completion_rate: 64.8, avg_score: 81.6, total_students: 110 }
  ],
  english: [
    { chapter_name: 'Unit 1 校园生活', completion_rate: 90.2, avg_score: 84.5, total_students: 120 },
    { chapter_name: 'Unit 2 健康生活', completion_rate: 86.7, avg_score: 81.2, total_students: 118 },
    { chapter_name: 'Unit 3 科技发展', completion_rate: 80.3, avg_score: 78.6, total_students: 115 },
    { chapter_name: 'Unit 4 环境保护', completion_rate: 74.5, avg_score: 76.3, total_students: 112 },
    { chapter_name: 'Unit 5 文化习俗', completion_rate: 68.9, avg_score: 79.1, total_students: 109 }
  ],
  physics: [
    { chapter_name: '第一章 运动的描述', completion_rate: 85.6, avg_score: 80.2, total_students: 118 },
    { chapter_name: '第二章 匀变速直线运动', completion_rate: 78.9, avg_score: 75.8, total_students: 115 },
    { chapter_name: '第三章 相互作用-力', completion_rate: 73.2, avg_score: 77.5, total_students: 112 },
    { chapter_name: '第四章 牛顿运动定律', completion_rate: 66.5, avg_score: 72.3, total_students: 108 },
    { chapter_name: '第五章 曲线运动', completion_rate: 59.8, avg_score: 70.1, total_students: 105 }
  ],
  chemistry: [
    { chapter_name: '第一章 物质及其变化', completion_rate: 87.3, avg_score: 82.5, total_students: 116 },
    { chapter_name: '第二章 海水中的重要元素', completion_rate: 81.2, avg_score: 78.6, total_students: 114 },
    { chapter_name: '第三章 铁 金属材料', completion_rate: 75.6, avg_score: 76.3, total_students: 110 },
    { chapter_name: '第四章 物质结构 元素周期律', completion_rate: 68.9, avg_score: 74.2, total_students: 106 },
    { chapter_name: '第五章 化工生产中的重要非金属元素', completion_rate: 62.3, avg_score: 72.8, total_students: 102 }
  ],
  history: [
    { chapter_name: '第一单元 中华文明的起源', completion_rate: 89.2, avg_score: 83.5, total_students: 118 },
    { chapter_name: '第二单元 夏商周时期', completion_rate: 84.6, avg_score: 79.8, total_students: 116 },
    { chapter_name: '第三单元 春秋战国时期', completion_rate: 78.3, avg_score: 81.2, total_students: 114 },
    { chapter_name: '第四单元 秦汉时期', completion_rate: 72.8, avg_score: 77.5, total_students: 110 },
    { chapter_name: '第五单元 三国两晋南北朝', completion_rate: 67.5, avg_score: 75.3, total_students: 106 }
  ]
};

const chapterData = computed(() => subjectData[activeSubject.value] || []);

const avgCompletionRate = computed(() => {
  if (chapterData.value.length === 0) return 0;
  return (chapterData.value.reduce((sum, c) => sum + c.completion_rate, 0) / chapterData.value.length).toFixed(1);
});

const avgScore = computed(() => {
  if (chapterData.value.length === 0) return 0;
  return (chapterData.value.reduce((sum, c) => sum + c.avg_score, 0) / chapterData.value.length).toFixed(1);
});

const totalStudents = computed(() => {
  if (chapterData.value.length === 0) return 0;
  return chapterData.value[0]?.total_students || 0;
});
</script>