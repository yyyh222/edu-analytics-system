<template>
  <div class="dashboard">
    <!-- 页面标题 -->
    <div class="dashboard-header">
      <div class="header-content">
        <div class="logo-section">
          <div class="logo-icon">📊</div>
          <div class="title-group">
            <h1>教育数据分析系统</h1>
            <p>全面洞察教育数据，助力教学决策</p>
          </div>
        </div>
      </div>
      <div class="header-info">
        <span class="update-time">📡 数据更新于 {{ lastUpdateTime }}</span>
        <span class="date">{{ currentDate }}</span>
        <span class="school-info">XX高级中学</span>
      </div>
    </div>

    <!-- 快捷操作区 -->
    <div class="quick-actions">
      <button class="action-btn primary" @click="handleQuickAdd">
        <span class="action-icon">➕</span>
        <span class="action-text">快速录入成绩</span>
      </button>
      <button class="action-btn secondary" @click="handleExport">
        <span class="action-icon">📥</span>
        <span class="action-text">导出报表</span>
      </button>
      <button class="action-btn secondary" @click="handleNotification">
        <span class="action-icon">🔔</span>
        <span class="action-text">发送通知</span>
        <span class="badge" v-if="notificationCount > 0">{{ notificationCount }}</span>
      </button>
    </div>

    <!-- 核心指标卡片 -->
    <div class="stats-row">
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper blue">
          <span class="stat-icon">👨‍🎓</span>
        </div>
        <div class="stat-info">
          <h3>在校学生</h3>
          <p class="stat-value">{{ studentCount.toLocaleString() }}</p>
          <div class="stat-meta">
            <span class="stat-trend positive">↑ 12%</span>
            <span class="stat-label">较上学期</span>
          </div>
        </div>
      </div>
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper green">
          <span class="stat-icon">👩‍🏫</span>
        </div>
        <div class="stat-info">
          <h3>在职教师</h3>
          <p class="stat-value">{{ teacherCount }}</p>
          <div class="stat-meta">
            <span class="stat-trend positive">↑ 5%</span>
            <span class="stat-label">较上学期</span>
          </div>
        </div>
      </div>
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper purple">
          <span class="stat-icon">🏫</span>
        </div>
        <div class="stat-info">
          <h3>教学班级</h3>
          <p class="stat-value">{{ classCount }}</p>
          <div class="stat-meta">
            <span class="stat-trend neutral">—</span>
            <span class="stat-label">本期不变</span>
          </div>
        </div>
      </div>
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper orange">
          <span class="stat-icon">📊</span>
        </div>
        <div class="stat-info">
          <h3>平均成绩</h3>
          <p class="stat-value">{{ avgScore }}</p>
          <div class="stat-meta">
            <span class="stat-trend negative">↓ 2%</span>
            <span class="stat-label">较上学期</span>
          </div>
        </div>
      </div>
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper cyan">
          <span class="stat-icon">✅</span>
        </div>
        <div class="stat-info">
          <h3>及格率</h3>
          <p class="stat-value">{{ passRate }}%</p>
          <div class="stat-meta">
            <span class="stat-trend positive">↑ 3%</span>
            <span class="stat-label">较上学期</span>
          </div>
        </div>
      </div>
      <div class="stat-card main-stat">
        <div class="stat-icon-wrapper pink">
          <span class="stat-icon">🏆</span>
        </div>
        <div class="stat-info">
          <h3>优秀率</h3>
          <p class="stat-value">{{ excellentRate }}%</p>
          <div class="stat-meta">
            <span class="stat-trend positive">↑ 5%</span>
            <span class="stat-label">较上学期</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 核心分析模块入口 -->
    <div class="analysis-section">
      <h2 class="section-title">📋 核心分析模块</h2>
      <div class="analysis-grid">
        <router-link to="/admin/analysis/student-analysis" class="analysis-card">
          <div class="analysis-icon bg-blue">
            <span>📈</span>
          </div>
          <div class="analysis-content">
            <h3>学生成绩分析</h3>
            <p>分析学生成绩分布、排名变化、偏科情况</p>
            <div class="analysis-stats">
              <span class="mini-stat">及格率: {{ passRate }}%</span>
              <span class="mini-stat">优秀率: {{ excellentRate }}%</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>

        <router-link to="/admin/analysis/class-analysis" class="analysis-card">
          <div class="analysis-icon bg-green">
            <span>👥</span>
          </div>
          <div class="analysis-content">
            <h3>班级对比分析</h3>
            <p>分析班级整体表现、成绩对比、学生分布</p>
            <div class="analysis-stats">
              <span class="mini-stat">班级数: {{ classCount }}</span>
              <span class="mini-stat">平均人数: {{ avgClassSize }}</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>

        <router-link to="/admin/analysis/teacher-analysis" class="analysis-card">
          <div class="analysis-icon bg-purple">
            <span>👩‍🏫</span>
          </div>
          <div class="analysis-content">
            <h3>教师质量分析</h3>
            <p>分析教师教学效果、班级成绩、教学评价</p>
            <div class="analysis-stats">
              <span class="mini-stat">教师数: {{ teacherCount }}</span>
              <span class="mini-stat">班主任: {{ headteacherCount }}</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>

        <router-link to="/admin/analysis/subject-analysis" class="analysis-card">
          <div class="analysis-icon bg-orange">
            <span>📚</span>
          </div>
          <div class="analysis-content">
            <h3>学科成绩分析</h3>
            <p>分析各科成绩对比、难度系数、提升空间</p>
            <div class="analysis-stats">
              <span class="mini-stat">科目数: 9</span>
              <span class="mini-stat">总分: 1050</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>

        <router-link to="/admin/analysis/bias-analysis" class="analysis-card">
          <div class="analysis-icon bg-red">
            <span>⚖️</span>
          </div>
          <div class="analysis-content">
            <h3>偏科诊断分析</h3>
            <p>识别学生偏科情况，提供个性化提升建议</p>
            <div class="analysis-stats">
              <span class="mini-stat">偏科学生: {{ biasStudentCount }}</span>
              <span class="mini-stat">诊断率: 100%</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>

        <router-link to="/admin/analysis/trend-analysis" class="analysis-card">
          <div class="analysis-icon bg-cyan">
            <span>📅</span>
          </div>
          <div class="analysis-content">
            <h3>成绩趋势分析</h3>
            <p>追踪学生三年成绩变化趋势，预测发展方向</p>
            <div class="analysis-stats">
              <span class="mini-stat">学期数: 6</span>
              <span class="mini-stat">追踪率: 100%</span>
            </div>
          </div>
          <div class="analysis-arrow">→</div>
        </router-link>
      </div>
    </div>

    <!-- 数据可视化区域 -->
    <div class="visualization-section">
      <div class="chart-card large">
        <div class="card-header">
          <h3>📈 近6学期平均成绩趋势</h3>
          <div class="card-tabs">
            <button 
              v-for="tab in trendTabs" 
              :key="tab.value"
              :class="['tab-btn', { active: activeTrendTab === tab.value }]"
              @click="activeTrendTab = tab.value"
            >
              {{ tab.label }}
            </button>
          </div>
        </div>
        <div class="chart-container">
          <div class="line-chart">
            <svg viewBox="0 0 800 200" preserveAspectRatio="none">
              <!-- 网格线 -->
              <line v-for="i in 5" :key="'h'+i" x1="0" :y1="i*40" x2="800" :y2="i*40" stroke="#e5e7eb" stroke-width="1" />
              <!-- 数据线 -->
              <path :d="linePath" fill="none" stroke="#667eea" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
              <!-- 数据点 -->
              <circle 
                v-for="(point, index) in chartPoints" 
                :key="index"
                :cx="point.x" 
                :cy="point.y" 
                r="6" 
                fill="#667eea"
                class="data-point"
              />
              <circle 
                v-for="(point, index) in chartPoints" 
                :key="'inner'+index"
                :cx="point.x" 
                :cy="point.y" 
                r="3" 
                fill="white"
              />
            </svg>
            <!-- X轴标签 -->
            <div class="x-axis-labels">
              <span v-for="(semester, index) in semesters" :key="index">{{ semester }}</span>
            </div>
            <!-- Y轴标签 -->
            <div class="y-axis-labels">
              <span>100</span>
              <span>80</span>
              <span>60</span>
              <span>40</span>
              <span>20</span>
            </div>
          </div>
        </div>
      </div>

      <div class="chart-card">
        <h3>📊 分科分布</h3>
        <div class="pie-chart-container">
          <div class="pie-chart">
            <div class="pie-slice physics" :style="{ '--percent': physicsPercent }"></div>
            <div class="pie-slice history" :style="{ '--percent': 100 - physicsPercent }"></div>
            <div class="pie-center">
              <span class="center-value">{{ studentCount.toLocaleString() }}</span>
              <span class="center-label">总人数</span>
            </div>
          </div>
          <div class="pie-legend">
            <div class="legend-item">
              <span class="legend-color physics"></span>
              <span>物理类</span>
              <span class="legend-value">{{ physicsCount }}</span>
            </div>
            <div class="legend-item">
              <span class="legend-color history"></span>
              <span>历史类</span>
              <span class="legend-value">{{ historyCount }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 快速数据预览 -->
    <div class="quick-preview-section">
      <div class="preview-card">
        <div class="card-header small">
          <h3>📊 成绩分布</h3>
          <span class="card-subtitle">高三下学期</span>
        </div>
        <div class="score-distribution">
          <div class="score-item">
            <div class="score-bar-wrapper">
              <div class="score-fill" style="width: 12%" title="0-60分: 12%"></div>
            </div>
            <span class="score-label">不及格</span>
            <span class="score-percent">12%</span>
          </div>
          <div class="score-item">
            <div class="score-bar-wrapper">
              <div class="score-fill pass" style="width: 28%" title="60-70分: 28%"></div>
            </div>
            <span class="score-label">及格</span>
            <span class="score-percent">28%</span>
          </div>
          <div class="score-item">
            <div class="score-bar-wrapper">
              <div class="score-fill good" style="width: 35%" title="70-85分: 35%"></div>
            </div>
            <span class="score-label">良好</span>
            <span class="score-percent">35%</span>
          </div>
          <div class="score-item">
            <div class="score-bar-wrapper">
              <div class="score-fill excellent" style="width: 25%" title="85-100分: 25%"></div>
            </div>
            <span class="score-label">优秀</span>
            <span class="score-percent">25%</span>
          </div>
        </div>
      </div>

      <div class="preview-card">
        <div class="card-header small">
          <h3>🏆 班级排名</h3>
          <span class="card-subtitle">按平均分</span>
        </div>
        <div class="ranking-list">
          <div 
            v-for="(item, index) in classRanking" 
            :key="index"
            class="ranking-item"
            :class="{ top: index < 3 }"
          >
            <span class="rank-badge">{{ index + 1 }}</span>
            <div class="ranking-info">
              <span class="class-name">{{ item.className }}</span>
              <div class="progress-bar">
                <div class="progress-fill" :style="{ width: (item.score / 100 * 100) + '%' }"></div>
              </div>
            </div>
            <span class="class-score">{{ item.score }}</span>
          </div>
        </div>
      </div>

      <div class="preview-card">
        <div class="card-header small">
          <h3>📚 学科平均分</h3>
          <span class="card-subtitle">高三下学期</span>
        </div>
        <div class="subject-list">
          <div 
            v-for="(subject, index) in subjectScores" 
            :key="index"
            class="subject-item"
          >
            <span class="subject-name">{{ subject.name }}</span>
            <div class="subject-bar-wrapper">
              <div 
                class="subject-bar" 
                :style="{ width: (subject.score / subject.fullScore * 100) + '%' }"
                :class="getSubjectClass(subject.score / subject.fullScore)"
              ></div>
            </div>
            <span class="subject-score">{{ subject.score }}/{{ subject.fullScore }}</span>
          </div>
        </div>
      </div>

      <div class="preview-card">
        <div class="card-header small">
          <h3>📝 近期动态</h3>
          <span class="card-subtitle">最近7天</span>
        </div>
        <div class="activity-list">
          <div 
            v-for="(activity, index) in recentActivities" 
            :key="index"
            class="activity-item"
          >
            <span class="activity-icon">{{ activity.icon }}</span>
            <div class="activity-content">
              <p class="activity-text">{{ activity.text }}</p>
              <span class="activity-time">{{ activity.time }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
/**
 * ============================================================================
 *                    管理员仪表盘组件 - AdminDashboard.vue
 * ============================================================================
 * 
 * 组件名称：AdminDashboard
 * 功能定位：系统管理员数据可视化主界面
 * 所属模块：管理后台
 * 
 * 设计说明：
 *   本组件作为教育数据分析系统的核心仪表盘，展示学校核心运营数据和分析入口。
 *   采用卡片式布局，包含核心指标展示、分析模块入口、数据可视化图表等功能。
 * 
 * 技术实现：
 *   - Vue 3 Composition API
 *   - 响应式数据管理（ref/computed）
 *   - SVG自定义图表绑制
 *   - Element Plus组件集成
 * 
 * 业务模块：
 *   1. 核心指标展示（学生数、教师数、班级数、平均分、及格率、优秀率）
 *   2. 分析模块入口（学生成绩分析、班级对比分析、教师质量分析等）
 *   3. 数据可视化（成绩趋势折线图）
 *   4. 快速预览（班级排名、学科成绩、近期动态）
 * ============================================================================
 */
import { ref, onMounted, computed } from 'vue';

export default {
  name: 'AdminDashboard',
  setup() {
    /**
     * 核心统计数据 - 响应式状态管理
     * 
     * 设计说明：
     *   使用Vue 3 Composition API的ref创建响应式数据，
     *   存储学校运营的核心指标数据。
     * 
     * 数据说明：
     *   - studentCount: 在校学生总数（1000人）
     *   - teacherCount: 在职教师数（50人）
     *   - classCount: 教学班级数（75个，每年级25个）
     *   - avgScore: 全校平均成绩
     *   - passRate: 及格率（60分以上）
     *   - excellentRate: 优秀率（90分以上）
     *   - avgClassSize: 平均班级人数
     *   - headteacherCount: 班主任人数
     *   - biasStudentCount: 偏科学生数
     */
    const studentCount = ref(1000);
    const teacherCount = ref(50);
    const classCount = ref(75);
    const avgScore = ref(78.5);
    const passRate = ref(92);
    const excellentRate = ref(28);
    const avgClassSize = ref(40);
    const headteacherCount = ref(25);
    const biasStudentCount = ref(186);
    
    /**
     * 文理分科统计数据
     * 
     * 业务背景：
     *   高一下学期开始文理分科，学生选择理科或文科方向。
     *   本系统追踪每个学生的分科情况，便于针对性教学分析。
     * 
     * 计算属性：
     *   - historyCount: 文科学生数（总数 - 理科人数）
     *   - physicsPercent: 理科学生占比
     */
    const physicsCount = ref(520);
    const historyCount = computed(() => studentCount.value - physicsCount.value);
    const physicsPercent = computed(() => (physicsCount.value / studentCount.value) * 100);
    
    /**
     * 趋势图表控制
     * 
     * 功能说明：
     *   支持切换查看不同维度的数据趋势：
     *   - 平均分趋势
     *   - 及格率趋势
     *   - 优秀率趋势
     */
    const activeTrendTab = ref('score');
    const trendTabs = [
      { label: '平均分', value: 'score' },
      { label: '及格率', value: 'passRate' },
      { label: '优秀率', value: 'excellentRate' }
    ];
    
    /**
     * 学期列表（高中三年共6个学期）
     */
    const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
    
    /**
     * 趋势数据 - 模拟三年成绩变化
     * 
     * 数据说明：
     *   展示学生从高一到高三的成绩变化趋势，体现学习进步情况。
     *   数据设计符合真实教学场景：成绩逐步提升，增幅逐渐放缓。
     */
    const scoreData = ref([72.3, 74.8, 76.2, 77.5, 78.2, 78.5]);
    const passRateData = ref([85, 87, 89, 90, 91, 92]);
    const excellentRateData = ref([20, 22, 24, 26, 27, 28]);
    
    /**
     * 当前选中维度的数据
     * 
     * 计算属性：根据选中的标签页返回对应的数据数组
     */
    const currentData = computed(() => {
      switch(activeTrendTab.value) {
        case 'passRate': return passRateData.value;
        case 'excellentRate': return excellentRateData.value;
        default: return scoreData.value;
      }
    });
    
    /**
     * 图表数据点计算
     * 
     * SVG坐标转换说明：
     *   - X轴：从60到680，均匀分布6个数据点
     *   - Y轴：从20到180，数值越高越靠上
     *   - 最大值归一化处理，确保图表自适应显示
     */
    const chartPoints = computed(() => {
      const maxVal = 100; // 百分比或分数最大值
      return currentData.value.map((val, i) => ({
        x: 60 + (i * (800 - 120) / 5),
        y: 200 - (val / maxVal * 160) - 20
      }));
    });
    
    /**
     * SVG路径生成
     * 
     * 将数据点转换为SVG路径字符串，用于绘制折线
     * 使用M(ove)和L(ine)命令绑制连续折线
     */
    const linePath = computed(() => {
      if (chartPoints.value.length < 2) return '';
      return chartPoints.value.map((p, i) => 
        `${i === 0 ? 'M' : 'L'} ${p.x} ${p.y}`
      ).join(' ');
    });
    
    /**
     * 班级排名数据
     * 
     * 展示高三年级班级成绩排名前5名，包含班级名称和平均分
     */
    const classRanking = ref([
      { className: '高三(1)班', score: 92.5 },
      { className: '高三(3)班', score: 91.2 },
      { className: '高三(2)班', score: 89.8 },
      { className: '高三(5)班', score: 88.5 },
      { className: '高三(4)班', score: 87.3 }
    ]);
    
    /**
     * 学科成绩数据
     * 
     * 展示理科六门科目的平均成绩：
     *   - 语文、数学、英语：150分制
     *   - 物理、化学、生物：100分制
     */
    const subjectScores = ref([
      { name: '语文', score: 112, fullScore: 150 },
      { name: '数学', score: 128, fullScore: 150 },
      { name: '英语', score: 118, fullScore: 150 },
      { name: '物理', score: 85, fullScore: 100 },
      { name: '化学', score: 78, fullScore: 100 },
      { name: '生物', score: 82, fullScore: 100 }
    ]);
    
    /**
     * 近期动态列表
     * 
     * 展示系统最近的操作记录和通知信息，支持实时更新
     */
    const recentActivities = ref([
      { icon: '📝', text: '高三(1)班完成月考成绩录入', time: '5分钟前' },
      { icon: '✅', text: '教务处发布新学期教学计划', time: '12分钟前' },
      { icon: '📊', text: '系统生成高三成绩分析报告', time: '25分钟前' },
      { icon: '🏆', text: '高二(5)班获得月度优秀班级', time: '1小时前' }
    ]);
    
    /**
     * 当前日期格式化
     * 
     * 显示格式：YYYY年MM月DD日 星期X
     */
    const currentDate = ref(new Date().toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      weekday: 'long'
    }));

    /**
     * 数据更新时间
     */
    const lastUpdateTime = ref(new Date().toLocaleTimeString('zh-CN', {
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    }));

    /**
     * 未读通知数量
     */
    const notificationCount = ref(3);

    /**
     * 获取学科成绩等级样式
     * 
     * 根据得分率返回对应的CSS类名，用于进度条颜色区分：
     *   - excellent: 90%以上（优秀）
     *   - good: 80%-90%（良好）
     *   - pass: 60%-80%（及格）
     *   - fail: 60%以下（不及格）
     */
    const getSubjectClass = (ratio) => {
      if (ratio >= 0.9) return 'excellent';
      if (ratio >= 0.8) return 'good';
      if (ratio >= 0.6) return 'pass';
      return 'fail';
    };

    /**
     * 快捷操作方法
     */
    const handleQuickAdd = () => {
      console.log('快速录入成绩');
      // 导航到成绩录入页面
      window.location.href = '/admin/scores/add';
    };

    const handleExport = () => {
      console.log('导出报表');
      // 模拟导出操作
      alert('报表导出功能即将实现！');
    };

    const handleNotification = () => {
      console.log('发送通知');
      // 导航到通知页面
      window.location.href = '/admin/notifications';
    };

    /**
     * 组件挂载钩子
     * 
     * 组件初始化时执行，可用于加载异步数据
     */
    onMounted(() => {
      console.log('AdminDashboard mounted');
      // TODO: 后续可在此处调用API加载真实数据
      
      // 模拟实时更新时间
      setInterval(() => {
        lastUpdateTime.value = new Date().toLocaleTimeString('zh-CN', {
          hour: '2-digit',
          minute: '2-digit',
          second: '2-digit'
        });
      }, 1000);
    });

    /**
     * 返回响应式状态和方法供模板使用
     */
    return {
      studentCount,
      teacherCount,
      classCount,
      avgScore,
      passRate,
      excellentRate,
      avgClassSize,
      headteacherCount,
      biasStudentCount,
      physicsCount,
      historyCount,
      physicsPercent,
      activeTrendTab,
      trendTabs,
      semesters,
      chartPoints,
      linePath,
      classRanking,
      subjectScores,
      recentActivities,
      currentDate,
      lastUpdateTime,
      notificationCount,
      getSubjectClass,
      handleQuickAdd,
      handleExport,
      handleNotification
    };
  }
};
</script>

<style scoped>
.dashboard {
  padding: 24px;
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
}

.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.header-content {
  flex: 1;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 14px;
}

.logo-icon {
  width: 48px;
  height: 48px;
  background: linear-gradient(135deg, #667eea 0%, #8b5cf6 100%);
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.title-group h1 {
  font-size: 28px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 6px 0;
  letter-spacing: -0.5px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.title-group p {
  font-size: 14px;
  color: #64748b;
  margin: 0;
}

.header-info {
  display: flex;
  align-items: center;
  gap: 14px;
}

.update-time {
  font-size: 12px;
  color: #10b981;
  background: rgba(16, 185, 129, 0.1);
  padding: 6px 12px;
  border-radius: 16px;
  font-weight: 500;
}

.header-info .date {
  font-size: 13px;
  color: #64748b;
  background: rgba(255, 255, 255, 0.9);
  padding: 7px 14px;
  border-radius: 18px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.school-info {
  font-size: 13px;
  color: #667eea;
  background: rgba(102, 126, 234, 0.1);
  padding: 7px 14px;
  border-radius: 18px;
  font-weight: 500;
}

/* 快捷操作区 */
.quick-actions {
  display: flex;
  gap: 12px;
  margin-bottom: 28px;
}

.action-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  border-radius: 12px;
  border: none;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
}

.action-btn.primary {
  background: linear-gradient(135deg, #667eea 0%, #8b5cf6 100%);
  color: #fff;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

.action-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
}

.action-btn.secondary {
  background: #fff;
  color: #475569;
  border: 1px solid #e2e8f0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.action-btn.secondary:hover {
  background: #f8fafc;
  border-color: #cbd5e1;
  transform: translateY(-1px);
}

.action-icon {
  font-size: 18px;
}

.action-text {
  font-weight: 500;
}

.badge {
  position: absolute;
  top: -6px;
  right: -6px;
  min-width: 20px;
  height: 20px;
  background: #ef4444;
  color: #fff;
  border-radius: 10px;
  font-size: 11px;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0 6px;
}

/* 统计卡片 */
.stats-row {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 16px;
  margin-bottom: 32px;
}

.stat-card {
  background: #fff;
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  display: flex;
  align-items: center;
  gap: 14px;
  transition: all 0.3s ease;
  border: 1px solid #e2e8f0;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
  border-color: #cbd5e1;
}

.stat-icon-wrapper {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-icon-wrapper.blue {
  background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 100%);
}

.stat-icon-wrapper.green {
  background: linear-gradient(135deg, #10b981 0%, #34d399 100%);
}

.stat-icon-wrapper.purple {
  background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%);
}

.stat-icon-wrapper.orange {
  background: linear-gradient(135deg, #f59e0b 0%, #fbbf24 100%);
}

.stat-icon-wrapper.cyan {
  background: linear-gradient(135deg, #06b6d4 0%, #22d3ee 100%);
}

.stat-icon-wrapper.pink {
  background: linear-gradient(135deg, #ec4899 0%, #f472b6 100%);
}

.stat-icon {
  font-size: 24px;
}

.stat-info h3 {
  font-size: 12px;
  color: #94a3b8;
  margin: 0 0 4px 0;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 6px 0;
  line-height: 1.2;
}

.stat-meta {
  display: flex;
  align-items: center;
  gap: 6px;
}

.stat-trend {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 8px;
}

.stat-trend.positive {
  color: #10b981;
  background: rgba(16, 185, 129, 0.1);
}

.stat-trend.negative {
  color: #ef4444;
  background: rgba(239, 68, 68, 0.1);
}

.stat-trend.neutral {
  color: #64748b;
  background: rgba(100, 116, 139, 0.1);
}

.stat-label {
  font-size: 10px;
  color: #94a3b8;
}

/* 分析模块 */
.analysis-section {
  margin-bottom: 32px;
}

.section-title {
  font-size: 20px;
  font-weight: 600;
  color: #0f172a;
  margin: 0 0 20px 0;
  display: flex;
  align-items: center;
  gap: 8px;
}

.analysis-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.analysis-card {
  background: #fff;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  display: flex;
  flex-direction: column;
  gap: 14px;
  text-decoration: none;
  color: inherit;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
  border: 1px solid #e2e8f0;
}

.analysis-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
  border-color: #667eea;
}

.analysis-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
}

.analysis-icon.bg-blue {
  background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 100%);
}

.analysis-icon.bg-green {
  background: linear-gradient(135deg, #10b981 0%, #34d399 100%);
}

.analysis-icon.bg-purple {
  background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%);
}

.analysis-icon.bg-orange {
  background: linear-gradient(135deg, #f59e0b 0%, #fbbf24 100%);
}

.analysis-icon.bg-red {
  background: linear-gradient(135deg, #ef4444 0%, #f87171 100%);
}

.analysis-icon.bg-cyan {
  background: linear-gradient(135deg, #06b6d4 0%, #22d3ee 100%);
}

.analysis-content h3 {
  font-size: 17px;
  font-weight: 600;
  color: #0f172a;
  margin: 0 0 6px 0;
}

.analysis-content p {
  font-size: 13px;
  color: #64748b;
  margin: 0 0 10px 0;
  line-height: 1.5;
}

.analysis-stats {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.mini-stat {
  font-size: 11px;
  color: #64748b;
  background: #f1f5f9;
  padding: 4px 10px;
  border-radius: 10px;
}

.analysis-arrow {
  position: absolute;
  right: 20px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 18px;
  color: #cbd5e1;
  transition: all 0.3s ease;
}

.analysis-card:hover .analysis-arrow {
  color: #667eea;
  transform: translateY(-50%) translateX(4px);
}

/* 可视化区域 */
.visualization-section {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 16px;
  margin-bottom: 32px;
}

.chart-card {
  background: #fff;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid #e2e8f0;
}

.chart-card.large {
  grid-column: span 1;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.card-header.small {
  margin-bottom: 14px;
}

.card-header h3 {
  font-size: 16px;
  font-weight: 600;
  color: #0f172a;
  margin: 0;
}

.card-subtitle {
  font-size: 11px;
  color: #94a3b8;
  background: #f1f5f9;
  padding: 3px 8px;
  border-radius: 6px;
}

.card-tabs {
  display: flex;
  gap: 6px;
}

.tab-btn {
  padding: 5px 14px;
  border: none;
  border-radius: 14px;
  background: #f1f5f9;
  color: #64748b;
  font-size: 11px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
}

.tab-btn:hover {
  background: #e2e8f0;
}

.tab-btn.active {
  background: #667eea;
  color: #fff;
}

.chart-container {
  height: 220px;
  position: relative;
}

.line-chart {
  position: relative;
  width: 100%;
  height: 100%;
}

.line-chart svg {
  width: 100%;
  height: 180px;
}

.data-point {
  cursor: pointer;
  transition: r 0.2s ease;
}

.data-point:hover {
  r: 8;
}

.x-axis-labels {
  display: flex;
  justify-content: space-between;
  padding: 0 30px;
  margin-top: 8px;
}

.x-axis-labels span {
  font-size: 11px;
  color: #94a3b8;
}

.y-axis-labels {
  position: absolute;
  left: 0;
  top: 0;
  height: 180px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 0 8px;
}

.y-axis-labels span {
  font-size: 10px;
  color: #94a3b8;
}

/* 饼图 */
.pie-chart-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding-top: 20px;
}

.pie-chart {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: conic-gradient(
    #3b82f6 calc(var(--percent) * 1%),
    #f59e0b calc(var(--percent) * 1%)
  );
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.pie-center {
  width: 90px;
  height: 90px;
  border-radius: 50%;
  background: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.center-value {
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
}

.center-label {
  font-size: 10px;
  color: #94a3b8;
}

.pie-legend {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  color: #475569;
}

.legend-color {
  width: 12px;
  height: 12px;
  border-radius: 3px;
}

.legend-color.physics {
  background: #3b82f6;
}

.legend-color.history {
  background: #f59e0b;
}

.legend-value {
  font-weight: 600;
  color: #0f172a;
  margin-left: 8px;
}

/* 快速预览 */
.quick-preview-section {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.preview-card {
  background: #fff;
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid #e2e8f0;
}

.preview-card h3 {
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
  margin: 0 0 14px 0;
}

/* 成绩分布 */
.score-distribution {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.score-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.score-bar-wrapper {
  flex: 1;
  height: 16px;
  background: #f1f5f9;
  border-radius: 8px;
  overflow: hidden;
}

.score-fill {
  height: 100%;
  border-radius: 8px;
  background: linear-gradient(90deg, #ef4444 0%, #f97316 100%);
  transition: width 0.5s ease;
}

.score-fill.pass {
  background: linear-gradient(90deg, #f59e0b 0%, #eab308 100%);
}

.score-fill.good {
  background: linear-gradient(90deg, #10b981 0%, #34d399 100%);
}

.score-fill.excellent {
  background: linear-gradient(90deg, #3b82f6 0%, #60a5fa 100%);
}

.score-label {
  font-size: 11px;
  color: #64748b;
  width: 45px;
  text-align: right;
}

.score-percent {
  font-size: 11px;
  color: #94a3b8;
  width: 32px;
  text-align: right;
}

/* 排名列表 */
.ranking-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.ranking-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 0;
}

.ranking-item.top .rank-badge {
  background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
  color: #fff;
}

.rank-badge {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  background: #f1f5f9;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 600;
  color: #64748b;
  flex-shrink: 0;
}

.ranking-info {
  flex: 1;
  min-width: 0;
}

.class-name {
  font-size: 12px;
  color: #334155;
  display: block;
  margin-bottom: 4px;
}

.progress-bar {
  height: 4px;
  background: #f1f5f9;
  border-radius: 2px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea 0%, #8b5cf6 100%);
  border-radius: 2px;
}

.class-score {
  font-size: 12px;
  font-weight: 600;
  color: #667eea;
  flex-shrink: 0;
}

/* 学科列表 */
.subject-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.subject-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.subject-name {
  font-size: 11px;
  color: #475569;
  width: 36px;
}

.subject-bar-wrapper {
  flex: 1;
  height: 8px;
  background: #f1f5f9;
  border-radius: 4px;
  overflow: hidden;
}

.subject-bar {
  height: 100%;
  border-radius: 4px;
  background: linear-gradient(90deg, #f59e0b 0%, #eab308 100%);
}

.subject-bar.pass {
  background: linear-gradient(90deg, #f59e0b 0%, #eab308 100%);
}

.subject-bar.good {
  background: linear-gradient(90deg, #10b981 0%, #34d399 100%);
}

.subject-bar.excellent {
  background: linear-gradient(90deg, #3b82f6 0%, #60a5fa 100%);
}

.subject-bar.fail {
  background: linear-gradient(90deg, #ef4444 0%, #f87171 100%);
}

.subject-score {
  font-size: 11px;
  color: #64748b;
  width: 60px;
  text-align: right;
}

/* 活动列表 */
.activity-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.activity-item {
  display: flex;
  gap: 10px;
}

.activity-icon {
  font-size: 16px;
  flex-shrink: 0;
}

.activity-content {
  flex: 1;
  min-width: 0;
}

.activity-text {
  font-size: 12px;
  color: #334155;
  margin: 0 0 2px 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.activity-time {
  font-size: 10px;
  color: #94a3b8;
}

/* 响应式设计 */
@media (max-width: 1400px) {
  .stats-row {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 1200px) {
  .visualization-section {
    grid-template-columns: 1fr;
  }
  
  .quick-preview-section {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .analysis-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 1024px) {
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .dashboard-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  
  .stats-row {
    grid-template-columns: 1fr;
  }
  
  .analysis-grid {
    grid-template-columns: 1fr;
  }
  
  .quick-preview-section {
    grid-template-columns: 1fr;
  }
  
  .header-info {
    flex-wrap: wrap;
  }
}
</style>