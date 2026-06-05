<template>
  <div class="ml-analysis">
    <div class="dashboard-header">
      <h1>智能分析中心</h1>
      <p>基于机器学习的学生数据分析与预测</p>
    </div>

    <div class="tabs-container">
      <div class="tabs">
        <button 
          v-for="tab in tabs" 
          :key="tab.id"
          :class="['tab', { active: activeTab === tab.id }]"
          @click="activeTab = tab.id"
        >
          {{ tab.icon }} {{ tab.name }}
        </button>
      </div>
    </div>

    <div class="tab-content">
      <div v-show="activeTab === 'clustering'" class="tab-pane">
        <div class="section-header">
          <h2>📊 学生聚类分析</h2>
          <p>使用K-Means算法对学生进行智能分组，识别不同类型的学生群体</p>
        </div>

        <div class="analysis-controls">
          <div class="control-item">
            <label for="clusterCount">聚类数量：</label>
            <input 
              type="range" 
              id="clusterCount" 
              v-model="clusterCount" 
              min="2" 
              max="6"
              @change="performClustering"
            >
            <span>{{ clusterCount }} 个聚类</span>
          </div>
          <button class="btn-primary" @click="performClustering">开始聚类</button>
        </div>

        <div v-if="clusteringResult" class="clustering-result">
          <div class="stats-grid">
            <div 
              v-for="(cluster, index) in clusteringResult.clusters" 
              :key="index"
              class="cluster-card"
              :style="{ borderColor: clusterColors[index] }"
            >
              <div class="cluster-header" :style="{ backgroundColor: clusterColors[index] }">
                <span class="cluster-icon">{{ clusterIcons[index] }}</span>
                <span class="cluster-title">学生群体 {{ index + 1 }}</span>
              </div>
              <div class="cluster-stats">
                <div class="stat-item">
                  <span class="stat-value">{{ cluster.length }}</span>
                  <span class="stat-label">人数</span>
                </div>
                <div class="stat-item">
                  <span class="stat-value">{{ getClusterAverage(cluster, 'math').toFixed(1) }}</span>
                  <span class="stat-label">数学平均分</span>
                </div>
                <div class="stat-item">
                  <span class="stat-value">{{ getClusterAverage(cluster, 'chinese').toFixed(1) }}</span>
                  <span class="stat-label">语文平均分</span>
                </div>
                <div class="stat-item">
                  <span class="stat-value">{{ getClusterAverage(cluster, 'homework').toFixed(1) }}%</span>
                  <span class="stat-label">作业完成率</span>
                </div>
              </div>
              <div class="cluster-suggestion">
                <strong>教学建议：</strong>{{ getClusterSuggestion(index) }}
              </div>
            </div>
          </div>

          <div class="chart-section">
            <h3>📈 聚类可视化</h3>
            <div ref="clusteringChart" class="chart-container"></div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">🔍</div>
          <p>点击"开始聚类"按钮，使用K-Means算法对学生进行智能分组</p>
        </div>
      </div>

      <div v-show="activeTab === 'prediction'" class="tab-pane">
        <div class="section-header">
          <h2>🔮 成绩预测</h2>
          <p>使用线性回归算法预测学生成绩趋势</p>
        </div>

        <div class="prediction-controls">
          <div class="control-item">
            <label for="predictSubject">选择科目：</label>
            <select id="predictSubject" v-model="predictSubject" @change="performPrediction">
              <option value="math">数学</option>
              <option value="chinese">语文</option>
              <option value="english">英语</option>
              <option value="physics">物理</option>
              <option value="history">历史</option>
              <option value="chemistry">化学</option>
            </select>
          </div>
          <button class="btn-primary" @click="performPrediction">开始预测</button>
        </div>

        <div v-if="predictionResult" class="prediction-result">
          <div class="prediction-stats">
            <div class="stat-card">
              <span class="stat-icon">📊</span>
              <div class="stat-info">
                <span class="stat-value">{{ predictionResult.r2.toFixed(4) }}</span>
                <span class="stat-label">R² 拟合度</span>
              </div>
            </div>
            <div class="stat-card">
              <span class="stat-icon">📉</span>
              <div class="stat-info">
                <span class="stat-value">{{ predictionResult.mae.toFixed(2) }}</span>
                <span class="stat-label">平均绝对误差</span>
              </div>
            </div>
          </div>

          <div class="chart-section">
            <h3>📈 回归拟合曲线</h3>
            <div ref="regressionChart" class="chart-container"></div>
          </div>

          <div class="prediction-input">
            <h3>🎯 输入特征预测成绩</h3>
            <div class="input-grid">
              <div class="input-item">
                <label>作业完成率 (%)：</label>
                <input type="range" v-model="inputFeatures.homework" min="0" max="100">
                <span>{{ inputFeatures.homework }}%</span>
              </div>
              <div class="input-item">
                <label>出勤天数：</label>
                <input type="range" v-model="inputFeatures.attendance" min="0" max="30">
                <span>{{ inputFeatures.attendance }} 天</span>
              </div>
              <div class="input-item">
                <label>课堂表现评分：</label>
                <input type="range" v-model="inputFeatures.performance" min="0" max="100">
                <span>{{ inputFeatures.performance }} 分</span>
              </div>
            </div>
            <button class="btn-primary" @click="predictSingle">预测成绩</button>
            <div v-if="singlePrediction" class="prediction-output">
              <span class="prediction-label">预测 {{ getSubjectName(predictSubject) }} 成绩：</span>
              <span class="prediction-value">{{ singlePrediction.toFixed(1) }} 分</span>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">🔮</div>
          <p>选择科目并点击"开始预测"按钮，查看成绩预测模型</p>
        </div>
      </div>

      <div v-show="activeTab === 'preprocessing'" class="tab-pane">
        <div class="section-header">
          <h2>🧹 数据预处理</h2>
          <p>数据标准化、特征选择和异常值检测</p>
        </div>

        <div class="preprocessing-steps">
          <div class="step-card">
            <div class="step-icon">📊</div>
            <div class="step-content">
              <h3>数据概览</h3>
              <p>总样本数：{{ studentData.length }} 名学生</p>
              <p>特征维度：9 个（6门学科 + 3个行为特征）</p>
            </div>
          </div>

          <div class="step-card">
            <div class="step-icon">⚖️</div>
            <div class="step-content">
              <h3>数据标准化</h3>
              <p>采用Z-score标准化方法</p>
              <div class="normalization-info">
                <div class="norm-item">
                  <span>语文：</span>
                  <span>均值={{ stats.chinese.mean.toFixed(1) }}, 标准差={{ stats.chinese.std.toFixed(1) }}</span>
                </div>
                <div class="norm-item">
                  <span>数学：</span>
                  <span>均值={{ stats.math.mean.toFixed(1) }}, 标准差={{ stats.math.std.toFixed(1) }}</span>
                </div>
                <div class="norm-item">
                  <span>英语：</span>
                  <span>均值={{ stats.english.mean.toFixed(1) }}, 标准差={{ stats.english.std.toFixed(1) }}</span>
                </div>
              </div>
            </div>
          </div>

          <div class="step-card">
            <div class="step-icon">🎯</div>
            <div class="step-content">
              <h3>特征重要性</h3>
              <p>基于相关性分析的特征排序：</p>
              <ul class="feature-list">
                <li v-for="(feature, index) in featureImportance" :key="index">
                  {{ index + 1 }}. {{ feature.name }} (相关系数: {{ feature.value.toFixed(3) }})
                </li>
              </ul>
            </div>
          </div>

          <div class="step-card">
            <div class="step-icon">🔍</div>
            <div class="step-content">
              <h3>异常值检测</h3>
              <p>检测到 {{ outlierCount }} 个异常值样本</p>
              <p>占比：{{ ((outlierCount / studentData.length) * 100).toFixed(2) }}%</p>
            </div>
          </div>
        </div>
      </div>

      <div v-show="activeTab === 'alert'" class="tab-pane">
        <div class="section-header">
          <h2>🚨 智能预警系统</h2>
          <p>基于机器学习的学生学习状态预警与干预建议</p>
        </div>

        <div class="alert-summary">
          <div class="summary-card severe">
            <span class="summary-icon">🔴</span>
            <div class="summary-info">
              <span class="summary-value">{{ alertStats.severe }}</span>
              <span class="summary-label">严重预警</span>
            </div>
          </div>
          <div class="summary-card warning">
            <span class="summary-icon">🟡</span>
            <div class="summary-info">
              <span class="summary-value">{{ alertStats.warning }}</span>
              <span class="summary-label">预警关注</span>
            </div>
          </div>
          <div class="summary-card normal">
            <span class="summary-icon">🟢</span>
            <div class="summary-info">
              <span class="summary-value">{{ alertStats.normal }}</span>
              <span class="summary-label">正常状态</span>
            </div>
          </div>
        </div>

        <div class="alert-controls">
          <button class="btn-primary" @click="runAlertDetection">运行预警检测</button>
          <select v-model="alertFilter" @change="filterAlerts">
            <option value="all">全部预警</option>
            <option value="severe">严重预警</option>
            <option value="warning">预警关注</option>
          </select>
        </div>

        <div v-if="alertResults.length > 0" class="alert-list">
          <div 
            v-for="alert in filteredAlerts" 
            :key="alert.student.id" 
            class="alert-card"
            :class="alert.level"
          >
            <div class="alert-header">
              <span class="alert-icon">{{ alert.level === 'severe' ? '🔴' : '🟡' }}</span>
              <div class="alert-student">
                <span class="student-name">{{ alert.student.name }}</span>
                <span class="student-info">{{ alert.student.grade }} {{ alert.student.class }}</span>
              </div>
              <span class="alert-badge" :class="alert.level">
                {{ alert.level === 'severe' ? '严重' : '关注' }}
              </span>
            </div>
            <div class="alert-reasons">
              <h4>预警原因：</h4>
              <ul>
                <li v-for="(reason, index) in alert.reasons" :key="index">{{ reason }}</li>
              </ul>
            </div>
            <div class="alert-recommendations">
              <h4>干预建议：</h4>
              <ul>
                <li v-for="(rec, index) in alert.recommendations" :key="index">{{ rec }}</li>
              </ul>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">🚨</div>
          <p>点击"运行预警检测"按钮，系统将自动识别需要关注的学生</p>
        </div>
      </div>

      <div v-show="activeTab === 'personalized'" class="tab-pane">
        <div class="section-header">
          <h2>📋 个性化学习计划</h2>
          <p>基于学生数据的智能学习路径推荐</p>
        </div>

        <div class="plan-controls">
          <div class="control-item">
            <label for="planGrade">选择年级：</label>
            <select id="planGrade" v-model="planFilter.grade" @change="filterStudentsForPlan">
              <option value="">全部年级</option>
              <option value="高一">高一</option>
              <option value="高二">高二</option>
              <option value="高三">高三</option>
            </select>
          </div>
          <button class="btn-primary" @click="generatePlans">生成学习计划</button>
        </div>

        <div v-if="personalizedPlans.length > 0" class="plan-list">
          <div 
            v-for="plan in personalizedPlans" 
            :key="plan.student.id" 
            class="plan-card"
          >
            <div class="plan-header">
              <span class="plan-icon">👤</span>
              <div class="plan-student">
                <span class="student-name">{{ plan.student.name }}</span>
                <span class="student-info">{{ plan.student.grade }} {{ plan.student.class }} · {{ plan.student.track }}</span>
              </div>
            </div>
            
            <div class="plan-content">
              <div class="plan-section">
                <h4>🌟 优势科目</h4>
                <div class="tag-list">
                  <span 
                    v-for="subject in plan.data.strengths" 
                    :key="subject" 
                    class="tag positive"
                  >{{ subject }}</span>
                </div>
              </div>
              
              <div class="plan-section">
                <h4>⚠️ 待提升科目</h4>
                <div class="tag-list">
                  <span 
                    v-for="subject in plan.data.weaknesses" 
                    :key="subject" 
                    class="tag negative"
                  >{{ subject }}</span>
                </div>
              </div>
              
              <div class="plan-section">
                <h4>📈 目标分数</h4>
                <div class="target-scores">
                  <div v-for="(score, subject) in plan.data.targetScores" :key="subject" class="target-item">
                    <span class="target-subject">{{ this.getSubjectName(subject) }}</span>
                    <span class="target-score">{{ score.toFixed(1) }}分</span>
                  </div>
                </div>
              </div>
              
              <div class="plan-section">
                <h4>💡 学习建议</h4>
                <ul class="suggestion-list">
                  <li v-for="(suggestion, index) in plan.data.suggestions" :key="index">
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">📋</div>
          <p>选择年级并点击"生成学习计划"按钮，为学生生成个性化学习方案</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { MLUtils, StudentDataGenerator } from '@/utils/ml.js';

export default {
  name: 'MLAnalysis',
  data() {
    return {
      activeTab: 'clustering',
      tabs: [
        { id: 'clustering', name: '学生聚类', icon: '📊' },
        { id: 'prediction', name: '成绩预测', icon: '🔮' },
        { id: 'preprocessing', name: '数据预处理', icon: '🧹' },
        { id: 'alert', name: '智能预警', icon: '🚨' },
        { id: 'personalized', name: '个性化计划', icon: '📋' }
      ],
      clusterCount: 4,
      clusteringResult: null,
      predictionResult: null,
      predictSubject: 'math',
      inputFeatures: {
        homework: 80,
        attendance: 25,
        performance: 85
      },
      singlePrediction: null,
      studentData: [],
      clusterColors: ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899'],
      clusterIcons: ['🌟', '📚', '⚡', '🎯', '💡', '🏆'],
      stats: {},
      featureImportance: [],
      outlierCount: 0,
      alertResults: [],
      alertStats: { severe: 0, warning: 0, normal: 0 },
      alertFilter: 'all',
      personalizedPlans: [],
      planFilter: { grade: '' },
      filteredStudents: []
    };
  },
  mounted() {
    this.initData();
  },
  methods: {
    initData() {
      this.studentData = StudentDataGenerator.generateMiddleSchoolData(135);
      this.calculateStats();
      this.calculateFeatureImportance();
      this.detectOutliers();
    },
    calculateStats() {
      const subjects = ['chinese', 'math', 'english', 'physics', 'history', 'chemistry'];
      this.stats = {};
      
      subjects.forEach(subject => {
        const values = this.studentData.map(s => s[subject]);
        const mean = values.reduce((a, b) => a + b, 0) / values.length;
        const variance = values.reduce((a, b) => a + Math.pow(b - mean, 2), 0) / values.length;
        const std = Math.sqrt(variance);
        
        this.stats[subject] = { mean, std, min: Math.min(...values), max: Math.max(...values) };
      });
    },
    calculateFeatureImportance() {
      const features = [
        { name: '作业完成率', key: 'homework' },
        { name: '出勤天数', key: 'attendance' },
        { name: '课堂表现评分', key: 'performance' },
        { name: '语文成绩', key: 'chinese' },
        { name: '英语成绩', key: 'english' },
        { name: '物理成绩', key: 'physics' },
        { name: '历史成绩', key: 'history' },
        { name: '化学成绩', key: 'chemistry' }
      ];
      
      const targetValues = this.studentData.map(s => s.math);
      
      this.featureImportance = features.map(feature => {
        const featureValues = this.studentData.map(s => s[feature.key]);
        const correlation = this.calculateCorrelation(featureValues, targetValues);
        return { name: feature.name, value: Math.abs(correlation) };
      }).sort((a, b) => b.value - a.value);
    },
    calculateCorrelation(x, y) {
      const n = x.length;
      const sumX = x.reduce((a, b) => a + b, 0);
      const sumY = y.reduce((a, b) => a + b, 0);
      const sumXY = x.reduce((sum, xi, i) => sum + xi * y[i], 0);
      const sumX2 = x.reduce((sum, xi) => sum + xi * xi, 0);
      const sumY2 = y.reduce((sum, yi) => sum + yi * yi, 0);
      
      const numerator = n * sumXY - sumX * sumY;
      const denominator = Math.sqrt((n * sumX2 - sumX * sumX) * (n * sumY2 - sumY * sumY));
      
      return denominator === 0 ? 0 : numerator / denominator;
    },
    detectOutliers() {
      let count = 0;
      const subjects = ['chinese', 'math', 'english', 'physics', 'history', 'chemistry'];
      
      this.studentData.forEach(student => {
        subjects.forEach(subject => {
          const zScore = (student[subject] - this.stats[subject].mean) / this.stats[subject].std;
          if (Math.abs(zScore) > 3) {
            count++;
          }
        });
      });
      
      this.outlierCount = count;
    },
    performClustering() {
      const features = this.studentData.map(s => [
        s.math, s.chinese, s.english, s.physics, s.history, s.chemistry,
        s.homework, s.attendance, s.performance
      ]);
      
      this.clusteringResult = MLUtils.kMeans(features, this.clusterCount);
      
      this.$nextTick(() => {
        this.drawClusteringChart();
      });
    },
    drawClusteringChart() {
      const container = this.$refs.clusteringChart;
      if (!container || !this.clusteringResult) return;
      
      let html = '<div class="scatter-plot">';
      this.clusteringResult.clusters.forEach((cluster, index) => {
        cluster.forEach(point => {
          const x = ((point[0] - 50) / 50) * 80 + 10;
          const y = 100 - ((point[6] - 50) / 50) * 80 - 10;
          html += `<div class="scatter-point" style="left: ${x}%; top: ${y}%; background-color: ${this.clusterColors[index]};"></div>`;
        });
      });
      html += '</div>';
      html += '<div class="chart-legend">';
      this.clusteringResult.clusters.forEach((_, index) => {
        html += `<div class="legend-item"><span style="background-color: ${this.clusterColors[index]};"></span>学生群体 ${index + 1}</div>`;
      });
      html += '</div>';
      
      container.innerHTML = html;
    },
    getClusterAverage(cluster, key) {
      if (cluster.length === 0) return 0;
      const indexMap = { math: 0, chinese: 1, english: 2, physics: 3, history: 4, chemistry: 5, homework: 6, attendance: 7, performance: 8 };
      const idx = indexMap[key];
      return cluster.reduce((sum, point) => sum + point[idx], 0) / cluster.length;
    },
    getClusterSuggestion(index) {
      const suggestions = [
        '这组学生成绩优秀，建议提供拓展性学习资源，挑战更高难度的题目。',
        '这组学生表现中等，建议加强基础知识巩固，定期进行学习辅导。',
        '这组学生需要关注，建议增加一对一辅导时间，帮助建立学习信心。',
        '这组学生学习习惯良好但成绩一般，建议优化学习方法和时间管理。',
        '这组学生偏科现象明显，建议针对薄弱科目进行专项训练。',
        '这组学生潜力较大，建议提供个性化学习方案激发学习动力。'
      ];
      return suggestions[index % suggestions.length];
    },
    performPrediction() {
      const xData = this.studentData.map(s => [s.homework, s.attendance, s.performance]);
      const yData = this.studentData.map(s => s[this.predictSubject]);
      
      this.predictionResult = MLUtils.linearRegression(xData, yData);
      
      this.$nextTick(() => {
        this.drawRegressionChart();
      });
    },
    drawRegressionChart() {
      const container = this.$refs.regressionChart;
      if (!container || !this.predictionResult) return;
      
      const xValues = this.studentData.map(s => s.homework);
      const yValues = this.studentData.map(s => s[this.predictSubject]);
      
      const minX = Math.min(...xValues);
      const maxX = Math.max(...xValues);
      const minY = Math.min(...yValues);
      const maxY = Math.max(...yValues);
      
      let html = '<div class="regression-plot">';
      
      xValues.forEach((x, i) => {
        const plotX = ((x - minX) / (maxX - minX)) * 85 + 5;
        const plotY = 100 - ((yValues[i] - minY) / (maxY - minY)) * 85 - 5;
        html += `<div class="data-point" style="left: ${plotX}%; top: ${plotY}%;"></div>`;
      });
      
      const linePoints = [];
      for (let x = minX; x <= maxX; x += 5) {
        const predictedY = this.predictionResult.coefficients[0] * x + 
                          this.predictionResult.coefficients[1] * 25 + 
                          this.predictionResult.coefficients[2] * 80 + 
                          this.predictionResult.intercept;
        const plotX = ((x - minX) / (maxX - minX)) * 85 + 5;
        const plotY = 100 - ((predictedY - minY) / (maxY - minY)) * 85 - 5;
        linePoints.push(`${plotX},${plotY}`);
      }
      
      html += `<svg class="regression-line" viewBox="0 0 100 100" preserveAspectRatio="none">`;
      html += `<polyline points="${linePoints.join(' ')}" fill="none" stroke="#3b82f6" stroke-width="0.5"/>`;
      html += '</svg>';
      
      html += '</div>';
      
      container.innerHTML = html;
    },
    predictSingle() {
      if (!this.predictionResult) return;
      
      const { coefficients, intercept } = this.predictionResult;
      this.singlePrediction = coefficients[0] * this.inputFeatures.homework +
                             coefficients[1] * this.inputFeatures.attendance +
                             coefficients[2] * this.inputFeatures.performance +
                             intercept;
    },
    getSubjectName(key) {
      const names = {
        math: '数学',
        chinese: '语文',
        english: '英语',
        physics: '物理',
        history: '历史',
        chemistry: '化学',
        biology: '生物',
        geography: '地理',
        politics: '政治'
      };
      return names[key] || key;
    },
    runAlertDetection() {
      this.alertResults = [];
      this.alertStats = { severe: 0, warning: 0, normal: 0 };
      
      this.studentData.forEach(student => {
        const reasons = [];
        const declineInfo = MLUtils.detectDeclineTrend([student], 'math');
        
        if (student.homework < 50) reasons.push('作业完成率低于50%');
        if (student.homework >= 50 && student.homework < 70) reasons.push('作业完成率较低');
        
        if (student.attendance < 20) reasons.push('出勤天数不足20天');
        if (student.attendance >= 20 && student.attendance < 25) reasons.push('出勤天数较少');
        
        if (student.performance < 50) reasons.push('课堂表现评分低于50分');
        if (student.performance >= 50 && student.performance < 70) reasons.push('课堂表现评分较低');
        
        const subjects = ['chinese', 'math', 'english', 'physics', 'history', 'chemistry'];
        subjects.forEach(subject => {
          if (student[subject] !== null && student[subject] < 50) {
            reasons.push(`${this.getSubjectName(subject)}成绩低于50分`);
          }
        });
        
        if (declineInfo.isDeclining && declineInfo.severity === 'severe') {
          reasons.push('成绩呈严重下降趋势');
        } else if (declineInfo.isDeclining && declineInfo.severity === 'warning') {
          reasons.push('成绩呈下降趋势');
        }
        
        if (reasons.length > 0) {
          const level = reasons.some(r => r.includes('低于50') || r.includes('严重')) ? 'severe' : 'warning';
          const recommendations = MLUtils.generateAlertRecommendations(student, declineInfo);
          
          this.alertResults.push({
            student,
            reasons,
            level,
            recommendations
          });
          
          if (level === 'severe') {
            this.alertStats.severe++;
          } else {
            this.alertStats.warning++;
          }
        } else {
          this.alertStats.normal++;
        }
      });
    },
    filterAlerts() {
      return this.alertFilter === 'all' 
        ? this.alertResults 
        : this.alertResults.filter(a => a.level === this.alertFilter);
    },
    filterStudentsForPlan() {
      if (this.planFilter.grade) {
        this.filteredStudents = this.studentData.filter(s => s.grade === this.planFilter.grade);
      } else {
        this.filteredStudents = [...this.studentData];
      }
    },
    generatePlans() {
      this.filterStudentsForPlan();
      const sampleStudents = this.filteredStudents.slice(0, 10);
      
      this.personalizedPlans = sampleStudents.map(student => ({
        student,
        data: MLUtils.generatePersonalizedPlan(student)
      }));
    }
  },
  computed: {
    filteredAlerts() {
      return this.filterAlerts();
    }
  }
};
</script>

<style scoped>
.ml-analysis {
  padding: 20px;
  max-width: 1400px;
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

.tabs-container {
  background: var(--bg);
  border-radius: 8px;
  padding: 10px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
  margin-bottom: 20px;
}

.tabs {
  display: flex;
  gap: 10px;
}

.tab {
  padding: 12px 24px;
  border: none;
  border-radius: 6px;
  background: var(--bg-secondary);
  color: var(--text-secondary);
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.tab:hover {
  background: var(--accent-bg);
  color: var(--text);
}

.tab.active {
  background: var(--accent);
  color: white;
}

.tab-content {
  background: var(--bg);
  border-radius: 8px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.section-header {
  margin-bottom: 20px;
}

.section-header h2 {
  color: var(--text);
  margin-bottom: 8px;
  font-size: 20px;
}

.section-header p {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 0;
}

.analysis-controls,
.prediction-controls {
  display: flex;
  gap: 20px;
  align-items: center;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.control-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.control-item label {
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.control-item input[type="range"] {
  width: 150px;
}

.control-item select {
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 14px;
  background: var(--bg);
  color: var(--text);
}

.btn-primary {
  background: var(--accent);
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

.empty-state {
  text-align: center;
  padding: 60px;
  color: var(--text-secondary);
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.empty-state p {
  margin: 0;
  font-size: 16px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.cluster-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  border-left: 4px solid;
  padding: 20px;
}

.cluster-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 15px;
  border-radius: 6px;
  margin-bottom: 15px;
}

.cluster-icon {
  font-size: 20px;
}

.cluster-title {
  color: white;
  font-weight: 600;
}

.cluster-stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  margin-bottom: 15px;
}

.stat-item {
  text-align: center;
  padding: 10px;
  background: var(--bg);
  border-radius: 6px;
}

.stat-value {
  display: block;
  font-size: 20px;
  font-weight: 600;
  color: var(--text);
}

.stat-label {
  font-size: 12px;
  color: var(--text-secondary);
}

.cluster-suggestion {
  font-size: 13px;
  color: var(--text-secondary);
  padding: 10px;
  background: var(--accent-bg);
  border-radius: 6px;
}

.chart-section {
  margin-bottom: 30px;
}

.chart-section h3 {
  color: var(--text);
  margin-bottom: 15px;
  font-size: 16px;
}

.chart-container {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
  height: 300px;
  position: relative;
}

.scatter-plot {
  position: relative;
  width: 100%;
  height: 100%;
}

.scatter-point {
  position: absolute;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

.chart-legend {
  display: flex;
  gap: 20px;
  justify-content: center;
  margin-top: 15px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.legend-item span:first-child {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.regression-plot {
  position: relative;
  width: 100%;
  height: 100%;
}

.data-point {
  position: absolute;
  width: 8px;
  height: 8px;
  background-color: #ef4444;
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

.regression-line {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.prediction-stats {
  display: flex;
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 15px;
  background: var(--bg-secondary);
  padding: 20px;
  border-radius: 8px;
}

.stat-icon {
  font-size: 32px;
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-info .stat-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
}

.stat-info .stat-label {
  font-size: 12px;
  color: var(--text-secondary);
}

.prediction-input {
  background: var(--bg-secondary);
  padding: 20px;
  border-radius: 8px;
}

.prediction-input h3 {
  color: var(--text);
  margin-bottom: 20px;
  font-size: 16px;
}

.input-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.input-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.input-item label {
  color: var(--text);
  font-weight: 500;
  font-size: 14px;
}

.input-item input[type="range"] {
  width: 100%;
}

.input-item span {
  text-align: center;
  color: var(--accent);
  font-weight: 600;
}

.prediction-output {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
  margin-top: 20px;
  padding: 15px;
  background: var(--bg);
  border-radius: 8px;
}

.prediction-label {
  color: var(--text-secondary);
  font-size: 16px;
}

.prediction-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--accent);
}

.preprocessing-steps {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.step-card {
  display: flex;
  gap: 15px;
  background: var(--bg-secondary);
  padding: 20px;
  border-radius: 8px;
}

.step-icon {
  font-size: 32px;
  flex-shrink: 0;
}

.step-content {
  flex: 1;
}

.step-content h3 {
  color: var(--text);
  margin-bottom: 10px;
  font-size: 16px;
}

.step-content p {
  color: var(--text-secondary);
  font-size: 14px;
  margin: 5px 0;
}

.normalization-info {
  margin-top: 10px;
}

.norm-item {
  font-size: 13px;
  color: var(--text-secondary);
  margin-bottom: 5px;
}

.feature-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.feature-list li {
  font-size: 13px;
  color: var(--text-secondary);
  padding: 5px 0;
  border-bottom: 1px solid var(--border);
}

.feature-list li:last-child {
  border-bottom: none;
}

@media (max-width: 768px) {
  .ml-analysis {
    padding: 10px;
  }
  
  .tabs {
    flex-wrap: wrap;
  }
  
  .tab {
    flex: 1;
    min-width: 120px;
  }
  
  .analysis-controls,
  .prediction-controls {
    flex-direction: column;
    align-items: stretch;
  }
  
  .control-item {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
  
  .prediction-stats {
    flex-direction: column;
  }
  
  .input-grid {
    grid-template-columns: 1fr;
  }
  
  .preprocessing-steps {
    grid-template-columns: 1fr;
  }
}

.alert-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.summary-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  border-radius: 8px;
  background: var(--bg-secondary);
  border-left: 4px solid;
}

.summary-card.severe {
  border-color: #ef4444;
}

.summary-card.warning {
  border-color: #f59e0b;
}

.summary-card.normal {
  border-color: #10b981;
}

.summary-icon {
  font-size: 32px;
}

.summary-info {
  display: flex;
  flex-direction: column;
}

.summary-info .summary-value {
  font-size: 24px;
  font-weight: 600;
  color: var(--text);
}

.summary-info .summary-label {
  font-size: 12px;
  color: var(--text-secondary);
}

.alert-controls {
  display: flex;
  gap: 15px;
  align-items: center;
  margin-bottom: 20px;
}

.alert-controls select {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background: var(--bg);
  color: var(--text);
}

.alert-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
}

.alert-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
  border-left: 4px solid;
}

.alert-card.severe {
  border-color: #ef4444;
}

.alert-card.warning {
  border-color: #f59e0b;
}

.alert-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 15px;
}

.alert-icon {
  font-size: 20px;
}

.alert-student {
  flex: 1;
}

.alert-student .student-name {
  font-weight: 600;
  color: var(--text);
  font-size: 16px;
}

.alert-student .student-info {
  font-size: 12px;
  color: var(--text-secondary);
  margin-left: 5px;
}

.alert-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.alert-badge.severe {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
}

.alert-badge.warning {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.alert-reasons,
.alert-recommendations {
  margin-bottom: 15px;
}

.alert-reasons h4,
.alert-recommendations h4 {
  font-size: 14px;
  color: var(--text);
  margin-bottom: 8px;
}

.alert-reasons ul,
.alert-recommendations ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.alert-reasons li,
.alert-recommendations li {
  font-size: 13px;
  color: var(--text-secondary);
  padding: 5px 0;
  padding-left: 15px;
  position: relative;
}

.alert-reasons li::before {
  content: '•';
  position: absolute;
  left: 0;
  color: #ef4444;
}

.alert-recommendations li::before {
  content: '✓';
  position: absolute;
  left: 0;
  color: #10b981;
}

.plan-controls {
  display: flex;
  gap: 20px;
  align-items: center;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.plan-controls select {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background: var(--bg);
  color: var(--text);
}

.plan-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
}

.plan-card {
  background: var(--bg-secondary);
  border-radius: 8px;
  padding: 20px;
}

.plan-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid var(--border);
}

.plan-icon {
  font-size: 24px;
}

.plan-student {
  flex: 1;
}

.plan-student .student-name {
  font-weight: 600;
  color: var(--text);
  font-size: 16px;
}

.plan-student .student-info {
  font-size: 12px;
  color: var(--text-secondary);
  margin-left: 5px;
}

.plan-content {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.plan-section h4 {
  font-size: 14px;
  color: var(--text);
  margin-bottom: 10px;
}

.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tag {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.tag.positive {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.tag.negative {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
}

.target-scores {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
}

.target-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 10px 15px;
  background: var(--bg);
  border-radius: 6px;
}

.target-subject {
  font-size: 12px;
  color: var(--text-secondary);
}

.target-score {
  font-size: 18px;
  font-weight: 600;
  color: var(--accent);
}

.suggestion-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.suggestion-list li {
  font-size: 13px;
  color: var(--text-secondary);
  padding: 8px 0;
  padding-left: 20px;
  position: relative;
  border-bottom: 1px solid var(--border);
}

.suggestion-list li:last-child {
  border-bottom: none;
}

.suggestion-list li::before {
  content: '💡';
  position: absolute;
  left: 0;
}

@media (max-width: 768px) {
  .alert-list,
  .plan-list {
    grid-template-columns: 1fr;
  }
  
  .alert-controls,
  .plan-controls {
    flex-direction: column;
    align-items: stretch;
  }
}
</style>