export class MLUtils {
  static kMeans(data, k, maxIterations = 100) {
    if (data.length === 0 || k <= 0) return { clusters: [], centroids: [] };
    
    let centroids = this.initializeCentroids(data, k);
    let clusters = [];
    let iterations = 0;
    let changed = true;
    
    while (changed && iterations < maxIterations) {
      changed = false;
      iterations++;
      
      clusters = Array(k).fill(null).map(() => []);
      
      for (let point of data) {
        const distances = centroids.map(c => this.euclideanDistance(point, c));
        const minIndex = distances.indexOf(Math.min(...distances));
        clusters[minIndex].push(point);
      }
      
      const newCentroids = clusters.map((cluster, index) => {
        if (cluster.length === 0) return centroids[index];
        return this.calculateCentroid(cluster);
      });
      
      for (let i = 0; i < centroids.length; i++) {
        if (this.euclideanDistance(centroids[i], newCentroids[i]) > 0.001) {
          changed = true;
          break;
        }
      }
      
      centroids = newCentroids;
    }
    
    return { clusters, centroids };
  }
  
  static initializeCentroids(data, k) {
    const centroids = [];
    const indices = new Set();
    
    while (indices.size < k) {
      const index = Math.floor(Math.random() * data.length);
      if (!indices.has(index)) {
        indices.add(index);
        centroids.push([...data[index]]);
      }
    }
    
    return centroids;
  }
  
  static euclideanDistance(point1, point2) {
    if (point1.length !== point2.length) return Infinity;
    return Math.sqrt(point1.reduce((sum, val, idx) => sum + Math.pow(val - point2[idx], 2), 0));
  }
  
  static calculateCentroid(points) {
    const dimensions = points[0].length;
    const centroid = Array(dimensions).fill(0);
    
    for (let point of points) {
      for (let i = 0; i < dimensions; i++) {
        centroid[i] += point[i];
      }
    }
    
    return centroid.map(val => val / points.length);
  }
  
  static linearRegression(x, y) {
    if (x.length !== y.length || x.length === 0) {
      return { coefficients: [], intercept: 0, r2: 0, mae: 0 };
    }
    
    const n = x.length;
    const numFeatures = x[0].length;
    
    const X = [];
    for (let i = 0; i < n; i++) {
      X.push([1, ...x[i]]);
    }
    
    const Xt = this.transpose(X);
    const XtX = this.multiplyMatrices(Xt, X);
    const XtY = this.multiplyVector(Xt, y);
    
    const beta = this.solveLinearSystem(XtX, XtY);
    
    const intercept = beta[0];
    const coefficients = beta.slice(1);
    
    let ssTot = 0, ssRes = 0;
    const yMean = y.reduce((a, b) => a + b, 0) / n;
    
    for (let i = 0; i < n; i++) {
      let yPred = intercept;
      for (let j = 0; j < numFeatures; j++) {
        yPred += coefficients[j] * x[i][j];
      }
      ssTot += Math.pow(y[i] - yMean, 2);
      ssRes += Math.pow(y[i] - yPred, 2);
    }
    
    const r2 = ssTot === 0 ? 1 : 1 - (ssRes / ssTot);
    
    let mae = 0;
    for (let i = 0; i < n; i++) {
      let yPred = intercept;
      for (let j = 0; j < numFeatures; j++) {
        yPred += coefficients[j] * x[i][j];
      }
      mae += Math.abs(y[i] - yPred);
    }
    mae /= n;
    
    return { coefficients, intercept, r2, mae };
  }
  
  static transpose(matrix) {
    const rows = matrix.length;
    const cols = matrix[0].length;
    const result = Array(cols).fill(null).map(() => Array(rows).fill(0));
    
    for (let i = 0; i < rows; i++) {
      for (let j = 0; j < cols; j++) {
        result[j][i] = matrix[i][j];
      }
    }
    
    return result;
  }
  
  static multiplyMatrices(A, B) {
    const rowsA = A.length;
    const colsA = A[0].length;
    const colsB = B[0].length;
    const result = Array(rowsA).fill(null).map(() => Array(colsB).fill(0));
    
    for (let i = 0; i < rowsA; i++) {
      for (let j = 0; j < colsB; j++) {
        for (let k = 0; k < colsA; k++) {
          result[i][j] += A[i][k] * B[k][j];
        }
      }
    }
    
    return result;
  }
  
  static multiplyVector(matrix, vector) {
    const rows = matrix.length;
    const cols = matrix[0].length;
    const result = Array(rows).fill(0);
    
    for (let i = 0; i < rows; i++) {
      for (let j = 0; j < cols; j++) {
        result[i] += matrix[i][j] * vector[j];
      }
    }
    
    return result;
  }
  
  static solveLinearSystem(A, b) {
    const n = A.length;
    const augmented = A.map((row, i) => [...row, b[i]]);
    
    for (let i = 0; i < n; i++) {
      let maxRow = i;
      for (let k = i + 1; k < n; k++) {
        if (Math.abs(augmented[k][i]) > Math.abs(augmented[maxRow][i])) {
          maxRow = k;
        }
      }
      
      [augmented[i], augmented[maxRow]] = [augmented[maxRow], augmented[i]];
      
      const pivot = augmented[i][i];
      if (Math.abs(pivot) < 1e-10) {
        return Array(n).fill(0);
      }
      
      for (let k = i; k < n + 1; k++) {
        augmented[i][k] /= pivot;
      }
      
      for (let k = 0; k < n; k++) {
        if (k !== i && Math.abs(augmented[k][i]) > 0) {
          const factor = augmented[k][i];
          for (let j = i; j < n + 1; j++) {
            augmented[k][j] -= factor * augmented[i][j];
          }
        }
      }
    }
    
    return augmented.map(row => row[n]);
  }
  
  static normalize(data) {
    if (data.length === 0) return { normalized: [], min: [], max: [] };
    
    const dimensions = data[0].length;
    const min = Array(dimensions).fill(Infinity);
    const max = Array(dimensions).fill(-Infinity);
    
    for (let point of data) {
      for (let i = 0; i < dimensions; i++) {
        if (point[i] < min[i]) min[i] = point[i];
        if (point[i] > max[i]) max[i] = point[i];
      }
    }
    
    const normalized = data.map(point => {
      return point.map((val, i) => {
        const range = max[i] - min[i];
        return range === 0 ? 0 : (val - min[i]) / range;
      });
    });
    
    return { normalized, min, max };
  }
  
  static standardize(data) {
    if (data.length === 0) return { standardized: [], mean: [], std: [] };
    
    const dimensions = data[0].length;
    const mean = Array(dimensions).fill(0);
    const std = Array(dimensions).fill(0);
    const n = data.length;
    
    for (let point of data) {
      for (let i = 0; i < dimensions; i++) {
        mean[i] += point[i];
      }
    }
    
    mean.forEach((_, i) => mean[i] /= n);
    
    for (let point of data) {
      for (let i = 0; i < dimensions; i++) {
        std[i] += Math.pow(point[i] - mean[i], 2);
      }
    }
    
    std.forEach((_, i) => std[i] = Math.sqrt(std[i] / n));
    
    const standardized = data.map(point => {
      return point.map((val, i) => {
        return std[i] === 0 ? 0 : (val - mean[i]) / std[i];
      });
    });
    
    return { standardized, mean, std };
  }
  
  static analyzeStudentType(clusterIndex) {
    const types = [
      { name: '学霸型', description: '成绩优秀，学习主动性强', color: '#ef4444', icon: '👑' },
      { name: '中等稳定型', description: '成绩稳定，表现均衡', color: '#3b82f6', icon: '📊' },
      { name: '潜力型', description: '有提升空间，需要关注', color: '#f59e0b', icon: '⭐' },
      { name: '待改进型', description: '需要重点关注和帮扶', color: '#6b7280', icon: '📚' }
    ];
    return types[clusterIndex] || types[types.length - 1];
  }
  
  static predictScore(model, features) {
    const { coefficients, intercept } = model;
    let prediction = intercept;
    
    for (let i = 0; i < features.length && i < coefficients.length; i++) {
      prediction += coefficients[i] * features[i];
    }
    
    return Math.max(0, Math.min(100, prediction));
  }
  
  static buildDecisionTree(data, labels, maxDepth = 5, minSamples = 5) {
    if (data.length === 0 || maxDepth === 0 || minSamples > data.length) {
      return { type: 'leaf', prediction: this.majorityVote(labels) };
    }
    
    const { featureIndex, threshold, leftIndices, rightIndices } = this.findBestSplit(data, labels);
    
    if (leftIndices.length === 0 || rightIndices.length === 0) {
      return { type: 'leaf', prediction: this.majorityVote(labels) };
    }
    
    const leftData = leftIndices.map(i => data[i]);
    const leftLabels = leftIndices.map(i => labels[i]);
    const rightData = rightIndices.map(i => data[i]);
    const rightLabels = rightIndices.map(i => labels[i]);
    
    return {
      type: 'node',
      featureIndex,
      threshold,
      left: this.buildDecisionTree(leftData, leftLabels, maxDepth - 1, minSamples),
      right: this.buildDecisionTree(rightData, rightLabels, maxDepth - 1, minSamples)
    };
  }
  
  static findBestSplit(data, labels) {
    let bestGain = 0;
    let bestFeature = 0;
    let bestThreshold = 0;
    let bestLeft = [];
    let bestRight = [];
    
    const numFeatures = data[0].length;
    
    for (let featureIdx = 0; featureIdx < numFeatures; featureIdx++) {
      const values = [...new Set(data.map(row => row[featureIdx]))].sort((a, b) => a - b);
      
      for (let i = 0; i < values.length - 1; i++) {
        const threshold = (values[i] + values[i + 1]) / 2;
        const leftIndices = [];
        const rightIndices = [];
        
        for (let j = 0; j < data.length; j++) {
          if (data[j][featureIdx] <= threshold) {
            leftIndices.push(j);
          } else {
            rightIndices.push(j);
          }
        }
        
        if (leftIndices.length > 0 && rightIndices.length > 0) {
          const gain = this.calculateGain(labels, leftIndices, rightIndices);
          if (gain > bestGain) {
            bestGain = gain;
            bestFeature = featureIdx;
            bestThreshold = threshold;
            bestLeft = leftIndices;
            bestRight = rightIndices;
          }
        }
      }
    }
    
    return { featureIndex: bestFeature, threshold: bestThreshold, leftIndices: bestLeft, rightIndices: bestRight };
  }
  
  static calculateGain(labels, leftIndices, rightIndices) {
    const totalEntropy = this.calculateEntropy(labels);
    const leftLabels = leftIndices.map(i => labels[i]);
    const rightLabels = rightIndices.map(i => labels[i]);
    const leftWeight = leftLabels.length / labels.length;
    const rightWeight = rightLabels.length / labels.length;
    
    return totalEntropy - leftWeight * this.calculateEntropy(leftLabels) - rightWeight * this.calculateEntropy(rightLabels);
  }
  
  static calculateEntropy(labels) {
    const counts = {};
    for (const label of labels) {
      counts[label] = (counts[label] || 0) + 1;
    }
    
    let entropy = 0;
    const total = labels.length;
    for (const key in counts) {
      const p = counts[key] / total;
      entropy -= p * Math.log2(p);
    }
    
    return entropy;
  }
  
  static majorityVote(labels) {
    const counts = {};
    for (const label of labels) {
      counts[label] = (counts[label] || 0) + 1;
    }
    
    let maxCount = 0;
    let result = labels[0];
    for (const key in counts) {
      if (counts[key] > maxCount) {
        maxCount = counts[key];
        result = key;
      }
    }
    
    return result;
  }
  
  static predictDecisionTree(tree, features) {
    if (tree.type === 'leaf') {
      return tree.prediction;
    }
    
    if (features[tree.featureIndex] <= tree.threshold) {
      return this.predictDecisionTree(tree.left, features);
    } else {
      return this.predictDecisionTree(tree.right, features);
    }
  }
  
  static randomForest(data, labels, numTrees = 10, maxDepth = 5, minSamples = 5) {
    const trees = [];
    const n = data.length;
    const numFeatures = data[0].length;
    
    for (let t = 0; t < numTrees; t++) {
      const bootstrapIndices = [];
      for (let i = 0; i < n; i++) {
        bootstrapIndices.push(Math.floor(Math.random() * n));
      }
      
      const bootstrapData = bootstrapIndices.map(i => data[i]);
      const bootstrapLabels = bootstrapIndices.map(i => labels[i]);
      
      trees.push(this.buildDecisionTree(bootstrapData, bootstrapLabels, maxDepth, minSamples));
    }
    
    return trees;
  }
  
  static predictRandomForest(trees, features) {
    const predictions = trees.map(tree => this.predictDecisionTree(tree, features));
    return this.majorityVote(predictions);
  }
  
  static detectAnomalies(data, threshold = 3) {
    if (data.length === 0) return [];
    
    const { standardized, mean, std } = this.standardize(data);
    const anomalies = [];
    
    for (let i = 0; i < data.length; i++) {
      let maxZScore = 0;
      for (let j = 0; j < data[i].length; j++) {
        const zScore = Math.abs(standardized[i][j]);
        if (zScore > maxZScore) {
          maxZScore = zScore;
        }
      }
      
      if (maxZScore > threshold) {
        anomalies.push(i);
      }
    }
    
    return anomalies;
  }
  
  static detectDeclineTrend(studentData, subject, recentCount = 3) {
    const scores = studentData.filter(s => s[subject] !== null && s[subject] !== undefined)
                             .map(s => s[subject]);
    
    if (scores.length < recentCount) return { isDeclining: false, trend: 0, severity: 'normal' };
    
    const recentScores = scores.slice(-recentCount);
    const earlierScores = scores.slice(0, scores.length - recentCount);
    
    if (earlierScores.length === 0) return { isDeclining: false, trend: 0, severity: 'normal' };
    
    const recentAvg = recentScores.reduce((a, b) => a + b, 0) / recentCount;
    const earlierAvg = earlierScores.reduce((a, b) => a + b, 0) / earlierScores.length;
    
    const decline = earlierAvg - recentAvg;
    
    let severity = 'normal';
    if (decline > 15) severity = 'severe';
    else if (decline > 8) severity = 'warning';
    
    return {
      isDeclining: decline > 5,
      trend: decline,
      severity: severity
    };
  }
  
  static generateAlertRecommendations(student, declineInfo) {
    const recommendations = [];
    
    if (student.homework < 70) {
      recommendations.push('建议加强作业完成监督，提高作业完成率');
    }
    
    if (student.attendance < 25) {
      recommendations.push('关注出勤情况，及时与家长沟通');
    }
    
    if (student.performance < 60) {
      recommendations.push('课堂表现较差，建议增加互动提问');
    }
    
    if (declineInfo.isDeclining) {
      recommendations.push(`成绩呈${declineInfo.severity === 'severe' ? '严重' : '轻微'}下降趋势，建议进行针对性辅导`);
    }
    
    if (student.math < 60 && student.physics < 60) {
      recommendations.push('理科成绩较弱，建议加强逻辑思维训练');
    }
    
    if (student.chinese < 60 && student.english < 60) {
      recommendations.push('文科成绩较弱，建议增加阅读量');
    }
    
    return recommendations.length > 0 ? recommendations : ['当前学习状态良好，继续保持'];
  }
  
  static generatePersonalizedPlan(student) {
    const plan = {
      strengths: [],
      weaknesses: [],
      suggestions: [],
      targetScores: {}
    };
    
    const subjects = ['chinese', 'math', 'english', 'physics', 'history', 'chemistry'];
    const subjectNames = {
      chinese: '语文', math: '数学', english: '英语',
      physics: '物理', history: '历史', chemistry: '化学'
    };
    
    subjects.forEach(subject => {
      const score = student[subject];
      if (score !== null && score !== undefined) {
        if (score >= 85) {
          plan.strengths.push(subjectNames[subject]);
        } else if (score < 60) {
          plan.weaknesses.push(subjectNames[subject]);
          plan.targetScores[subject] = Math.min(75, score + 15);
        } else {
          plan.targetScores[subject] = Math.min(90, score + 10);
        }
      }
    });
    
    if (student.homework < 80) {
      plan.suggestions.push('每天定时完成作业，建立学习规律');
    }
    
    if (student.attendance < 28) {
      plan.suggestions.push('保持良好出勤，避免无故缺勤');
    }
    
    if (student.performance < 75) {
      plan.suggestions.push('积极参与课堂互动，提高课堂专注度');
    }
    
    if (plan.weaknesses.length > 0) {
      plan.suggestions.push(`重点提升${plan.weaknesses.join('、')}等科目，可以通过课后辅导或在线学习资源进行补充`);
    }
    
    if (plan.strengths.length > 0) {
      plan.suggestions.push(`${plan.strengths.join('、')}等科目表现优秀，可以尝试更高难度的挑战`);
    }
    
    return plan;
  }
}

export class StudentDataGenerator {
  static generateMiddleSchoolData(count = 1000) {
    const students = [];
    const surnames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴', '徐', '孙', '马', '朱', '胡', '林', '何', '郭', '罗', '高'];
    const maleNames = ['伟', '强', '军', '磊', '勇', '杰', '鹏', '涛', '浩', '宇', '明', '辉', '亮', '峰', '超', '凯', '翔', '俊', '毅', '恒'];
    const femaleNames = ['娜', '婷', '敏', '丽', '芳', '燕', '霞', '静', '雯', '琳', '雪', '梅', '红', '萍', '艳', '欣', '琪', '瑶', '颖', '菲'];
    
    let studentId = 2024001;
    
    const gradeClasses = {
      '高一': ['1班', '2班', '3班'],
      '高二': ['物理1班', '物理2班', '物理3班', '物理4班', '历史1班', '历史2班'],
      '高三': ['物理1班', '物理2班', '物理3班', '物理4班', '历史1班', '历史2班']
    };
    
    const gradeSubjects = {
      '高一': ['chinese', 'math', 'english', 'physics', 'history', 'chemistry'],
      '高二物理': ['chinese', 'math', 'english', 'physics', 'chemistry', 'biology'],
      '高二历史': ['chinese', 'math', 'english', 'history', 'geography', 'politics'],
      '高三物理': ['chinese', 'math', 'english', 'physics', 'chemistry', 'biology'],
      '高三历史': ['chinese', 'math', 'english', 'history', 'geography', 'politics']
    };
    
    for (const [grade, classes] of Object.entries(gradeClasses)) {
      const classSize = Math.ceil(count / (gradeClasses['高一'].length + gradeClasses['高二'].length + gradeClasses['高三'].length));
      
      for (const className of classes) {
        for (let i = 0; i < classSize; i++) {
          if (students.length >= count) break;
          
          const isMale = Math.random() > 0.5;
          const surname = surnames[Math.floor(Math.random() * surnames.length)];
          const names = isMale ? maleNames : femaleNames;
          const name = names[Math.floor(Math.random() * names.length)];
          
          const baseScore = 55 + Math.random() * 40;
          const homeworkRate = 60 + Math.random() * 40;
          const attendanceDays = 22 + Math.floor(Math.random() * 8);
          const performanceScore = 60 + Math.random() * 40;
          
          let subjectKey = grade;
          if (grade === '高二' || grade === '高三') {
            subjectKey = className.includes('物理') ? grade + '物理' : grade + '历史';
          }
          
          const student = {
            id: studentId,
            student_id: String(studentId++),
            name: surname + name,
            gender: isMale ? '男' : '女',
            grade: grade,
            class: className,
            track: grade === '高一' ? '不分科' : (className.includes('物理') ? '物理类' : '历史类'),
            chinese: parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)),
            math: parseFloat((baseScore + (Math.random() - 0.5) * 20).toFixed(1)),
            english: parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)),
            physics: subjectKey.includes('物理') ? parseFloat((baseScore + (Math.random() - 0.5) * 20).toFixed(1)) : parseFloat((baseScore - 10 + (Math.random() - 0.5) * 20).toFixed(1)),
            history: subjectKey.includes('历史') ? parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)) : parseFloat((baseScore - 5 + (Math.random() - 0.5) * 15).toFixed(1)),
            chemistry: subjectKey.includes('物理') ? parseFloat((baseScore + (Math.random() - 0.5) * 25).toFixed(1)) : parseFloat((baseScore - 15 + (Math.random() - 0.5) * 15).toFixed(1)),
            biology: subjectKey.includes('物理') ? parseFloat((baseScore - 5 + (Math.random() - 0.5) * 20).toFixed(1)) : null,
            geography: subjectKey.includes('历史') ? parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)) : null,
            politics: subjectKey.includes('历史') ? parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)) : null,
            homework: parseFloat(homeworkRate.toFixed(1)),
            attendance: attendanceDays,
            performance: parseFloat(performanceScore.toFixed(1))
          };
          
          students.push(student);
        }
      }
    }
    
    return students;
  }
  
  static generateSmallScaleData() {
    return this.generateMiddleSchoolData(135);
  }
  
  static generateMediumScaleData() {
    return this.generateMiddleSchoolData(200);
  }
  
  static generateLargeScaleData() {
    return this.generateMiddleSchoolData(405);
  }
  
  static generateName() {
    const surnames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴'];
    const maleNames = ['伟', '强', '军', '磊', '勇', '杰', '鹏', '涛', '浩', '宇'];
    const femaleNames = ['娜', '婷', '敏', '丽', '芳', '燕', '霞', '静', '雯', '琳'];
    
    const surname = surnames[Math.floor(Math.random() * surnames.length)];
    const names = Math.random() > 0.5 ? maleNames : femaleNames;
    const name = names[Math.floor(Math.random() * names.length)];
    
    return surname + name;
  }
  
  static generateClassData(grade, className) {
    const students = [];
    const surnames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴'];
    const maleNames = ['伟', '强', '军', '磊', '勇', '杰', '鹏', '涛', '浩', '宇'];
    const femaleNames = ['娜', '婷', '敏', '丽', '芳', '燕', '霞', '静', '雯', '琳'];
    
    for (let i = 0; i < 45; i++) {
      const isMale = Math.random() > 0.5;
      const surname = surnames[Math.floor(Math.random() * surnames.length)];
      const name = isMale 
        ? maleNames[Math.floor(Math.random() * maleNames.length)]
        : femaleNames[Math.floor(Math.random() * femaleNames.length)];
      
      const baseScore = 55 + Math.random() * 40;
      
      students.push({
        id: `${grade}${className}${String(i + 1).padStart(2, '0')}`,
        name: surname + name,
        gender: isMale ? '男' : '女',
        grade: grade,
        class: className,
        chinese: parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)),
        math: parseFloat((baseScore + (Math.random() - 0.5) * 20).toFixed(1)),
        english: parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)),
        physics: parseFloat((baseScore - 5 + (Math.random() - 0.5) * 25).toFixed(1)),
        history: parseFloat((baseScore + (Math.random() - 0.5) * 15).toFixed(1)),
        chemistry: parseFloat((baseScore - 5 + (Math.random() - 0.5) * 25).toFixed(1)),
        homework: parseFloat((60 + Math.random() * 40).toFixed(1)),
        attendance: 22 + Math.floor(Math.random() * 8),
        performance: parseFloat((60 + Math.random() * 40).toFixed(1))
      });
    }
    
    return students;
  }
}