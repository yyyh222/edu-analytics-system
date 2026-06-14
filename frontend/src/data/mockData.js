const surnames = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴', '徐', '孙', '马', '朱', '胡'];
const maleTeacherNames = ['伟', '强', '军', '磊', '勇', '杰', '鹏', '涛', '浩', '宇', '明', '辉', '亮', '峰', '超', '凯', '翔', '俊', '毅', '恒'];
const femaleTeacherNames = ['娜', '婷', '敏', '丽', '芳', '燕', '霞', '静', '雯', '琳', '雪', '梅', '红', '萍', '艳', '欣', '琪', '瑶', '颖', '菲'];
const maleStudentNames = ['轩', '涵', '博', '睿', '宸', '泽', '航', '宇', '凡', '诺', '墨', '辰', '熙', '然', '皓', '谦', '峻', '晟', '旭', '阳'];
const femaleStudentNames = ['萱', '怡', '涵', '玥', '琪', '瑶', '妍', '诺', '欣', '萌', '诗', '语', '汐', '然', '芮', '婷', '悦', '琪', '雯', '雅'];
const subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
const titles = ['高级教师', '一级教师', '二级教师', '三级教师'];

let teachers = null;
let students = null;

export function generateTeachers() {
  if (teachers !== null) return teachers;
  
  teachers = [];
  const teachersPerSubject = 5;
  
  subjects.forEach((subject, subjectIndex) => {
    for (let i = 0; i < teachersPerSubject; i++) {
      const isMale = (subjectIndex * teachersPerSubject + i) % 2 === 0;
      const surnameIndex = (subjectIndex * teachersPerSubject + i) % surnames.length;
      const nameIndex = (subjectIndex * teachersPerSubject + i) % (isMale ? maleTeacherNames.length : femaleTeacherNames.length);
      
      const surname = surnames[surnameIndex];
      const names = isMale ? maleTeacherNames : femaleTeacherNames;
      const name = surname + names[nameIndex];
      
      teachers.push({
        id: subjectIndex * teachersPerSubject + i + 1,
        teacher_id: String(1001 + subjectIndex * teachersPerSubject + i),
        name: name,
        gender: isMale ? '男' : '女',
        subject: subject,
        title: titles[(subjectIndex + i) % titles.length],
        phone: `13900139${String(1001 + subjectIndex * teachersPerSubject + i).slice(-4)}`,
        email: `teacher${1001 + subjectIndex * teachersPerSubject + i}@school.com`,
        status: '在职'
      });
    }
  });
  
  return teachers;
}

export function generateStudents(count = 1000) {
  if (students !== null) return students;
  
  students = [];
  const statuses = ['在读', '休学', '退学'];
  const grades = ['高一', '高二', '高三'];
  const enrollYears = ['2024', '2023', '2022'];
  
  for (let i = 0; i < count; i++) {
    const isMale = i % 2 === 0;
    const surname = surnames[i % surnames.length];
    const names = isMale ? maleStudentNames : femaleStudentNames;
    const name = surname + names[i % names.length];
    
    const year = 2006 + Math.floor(i / 333);
    const month = String(1 + (i % 12)).padStart(2, '0');
    const day = String(1 + ((i * 7) % 28)).padStart(2, '0');
    const birthDate = `${year}-${month}-${day}`;
    
    const gradeIndex = Math.floor(i / (count / 3)) % 3;
    const grade = grades[gradeIndex];
    const enrollYear = enrollYears[gradeIndex];
    
    students.push({
      id: i + 1,
      student_id: String(2024001 + i),
      name: name,
      gender: isMale ? '男' : '女',
      birth_date: birthDate,
      enroll_year: enrollYear,
      grade: grade,
      phone: `13800138${String(i + 1).padStart(3, '0')}`,
      email: `student${2024001 + i}@school.com`,
      address: `某市某区某街道${i + 1}号`,
      status: grade === '高三' && i % 10 === 0 ? '毕业' : statuses[i % 100 === 0 ? Math.floor(Math.random() * 2) + 1 : 0]
    });
  }
  
  return students;
}

export function generateTeacherSemesterRecords() {
  const allTeachers = generateTeachers();
  const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
  const classCounts = {
    '高一': 25,
    '高二': 25,
    '高三': 25
  };
  const allSubjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
  
  const getGradeFromSemester = (semester) => {
    if (semester.includes('高一')) return '高一';
    if (semester.includes('高二')) return '高二';
    return '高三';
  };
  
  const getClassName = (grade, classNum) => `${grade}${classNum}班`;
  
  const records = [];
  let recordId = 1;
  
  const allClasses = [];
  Object.keys(classCounts).forEach(grade => {
    for (let i = 1; i <= classCounts[grade]; i++) {
      allClasses.push(getClassName(grade, i));
    }
  });
  
  const headTeacherAssignments = {};
  const assignedClasses = new Set();
  const headTeacherCandidates = allTeachers.filter(t => t.subject === '语文' || t.subject === '数学');
  
  headTeacherCandidates.forEach((teacher, index) => {
    const classIndex = index % allClasses.length;
    const className = allClasses[classIndex];
    if (!assignedClasses.has(className)) {
      assignedClasses.add(className);
      headTeacherAssignments[className] = teacher;
    }
  });
  
  semesters.forEach((semester) => {
    const grade = getGradeFromSemester(semester);
    const classCount = classCounts[grade];
    
    for (let classNum = 1; classNum <= classCount; classNum++) {
      const className = getClassName(grade, classNum);
      
      allSubjects.forEach((subject) => {
        const subjectTeachers = allTeachers.filter(t => t.subject === subject);
        const teacherIndex = (classNum - 1) % subjectTeachers.length;
        const teacher = subjectTeachers[teacherIndex];
        
        const isHeadTeacher = headTeacherAssignments[className] && 
                              headTeacherAssignments[className].teacher_id === teacher.teacher_id;
        
        records.push({
          id: recordId++,
          teacher_id: teacher.teacher_id,
          teacher_name: teacher.name,
          semester: semester,
          class_name: className,
          subject: subject,
          is_head_teacher: isHeadTeacher
        });
      });
    }
  });
  
  return records;
}

// 当前学期配置 - 可以根据实际情况修改
const CURRENT_SEMESTER = '高二上'; // 当前是高二上学期
const semesterOrder = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];

export function generateStudentSemesterRecords() {
  const allStudents = generateStudents();
  const allTeachers = generateTeachers();
  const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
  const grades = ['高一', '高二', '高三'];
  const tracks = ['物理类', '历史类'];
  
  const headTeacherCandidates = allTeachers.filter(t => t.subject === '语文' || t.subject === '数学');
  
  // 获取当前学期在学期序列中的索引
  const currentSemesterIndex = semesterOrder.indexOf(CURRENT_SEMESTER);
  
  const records = [];
  let recordId = 1;
  
  allStudents.forEach((student) => {
    const studentIdx = parseInt(student.student_id) - 2024001;
    const classNum = Math.floor(studentIdx / 40) + 1;
    const teacherIdx = (classNum - 1) % headTeacherCandidates.length;
    const teacherId = headTeacherCandidates[teacherIdx].teacher_id;
    const studentTrack = tracks[studentIdx % tracks.length];
    
    // 根据学生当前年级确定应该有多少个学期记录（不超过当前学期）
    // 高一学生：最多到高一结束（索引1）
    // 高二学生：最多到高二结束（索引3）
    // 高三学生：最多到高三结束（索引5）
    const gradeMaxIndex = student.grade === '高一' ? 1 : (student.grade === '高二' ? 3 : 5);
    // 实际最大索引 = min(年级最大索引, 当前学期索引)
    const maxSemesterIndex = Math.min(gradeMaxIndex, currentSemesterIndex) + 1; // +1因为是闭区间
    
    for (let semIdx = 0; semIdx < maxSemesterIndex; semIdx++) {
      const gradeIdx = Math.floor(semIdx / 2);
      let track = '不分科';
      
      // 高一下学期开始分科
      if (semIdx >= 1) {
        track = studentTrack;
      }
      
      records.push({
        id: recordId++,
        student_id: student.student_id,
        student_name: student.name,
        semester: semesters[semIdx],
        grade: grades[gradeIdx],
        class: `${classNum}班`,
        track: track,
        teacher_id: teacherId
      });
    }
  });
  
  return records;
}

export function getTeacherById(teacherId) {
  const allTeachers = generateTeachers();
  return allTeachers.find(t => t.teacher_id === teacherId);
}

export function getTeacherNameById(teacherId) {
  const teacher = getTeacherById(teacherId);
  return teacher ? teacher.name : '未知';
}

export function getStudentById(studentId) {
  const allStudents = generateStudents();
  return allStudents.find(s => s.student_id === studentId);
}

export function getStudentNameById(studentId) {
  const student = getStudentById(studentId);
  return student ? student.name : '未知';
}

let scores = null;

export function generateScores() {
  if (scores !== null) return scores;
  
  scores = [];
  const allStudents = generateStudents(1000);
  const allTeacherSemesterRecords = generateTeacherSemesterRecords();
  const semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下'];
  
  const subjectScores = {
    '语文': { fullScore: 150, weight: 1 },
    '数学': { fullScore: 150, weight: 1 },
    '英语': { fullScore: 150, weight: 1 },
    '物理': { fullScore: 100, weight: 1 },
    '化学': { fullScore: 100, weight: 1 },
    '生物': { fullScore: 100, weight: 1 },
    '历史': { fullScore: 100, weight: 1 },
    '地理': { fullScore: 100, weight: 1 },
    '政治': { fullScore: 100, weight: 1 }
  };
  
  const getSubjectsForSemester = (semester) => {
    if (semester.includes('高一')) {
      return ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
    } else if (semester.includes('高二')) {
      return ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
    } else {
      return ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'];
    }
  };
  
  allStudents.forEach((student) => {
    // 根据学生当前年级和当前学期确定应该生成哪些学期的成绩
    // 逻辑：学生只有已经结束的学期才有成绩
    // 例如：当前是高二上学期（索引2）
    // - 高一学生：正在读高一，有高一上成绩（索引0），高一下还没结束
    // - 高二学生：刚进入高二上，只有高一的成绩（索引0,1），高二上还没结束
    // - 高三学生：正在读高三，有高一和高二的成绩（索引0,1,2,3）
    
    // 获取学生当前年级对应的起始学期索引
    const gradeStartIndex = student.grade === '高一' ? 0 : (student.grade === '高二' ? 2 : 4);
    
    // 确定学生有成绩的学期范围（只包含已经结束的学期）
    const semesterIndices = [];
    
    // 当前学期的上一学期结束索引（已经结束的学期）
    const lastCompletedSemesterIndex = currentSemesterIndex - 1;
    
    // 学生能有的最大学期索引（不超过当前年级能达到的最大学期）
    const gradeMaxIndex = student.grade === '高一' ? 1 : (student.grade === '高二' ? 3 : 5);
    
    // 实际有成绩的最后学期索引
    const actualLastIndex = Math.min(lastCompletedSemesterIndex, gradeMaxIndex);
    
    // 如果实际最后索引 >= 0，则生成从0到该索引的所有学期成绩
    if (actualLastIndex >= 0) {
      for (let i = 0; i <= actualLastIndex; i++) {
        semesterIndices.push(i);
      }
    }
    
    semesterIndices.forEach((semIdx) => {
      const semester = semesters[semIdx];
      const subjects = getSubjectsForSemester(semester);
      const studentIdx = parseInt(student.student_id) - 2024001;
      const classNum = Math.floor(studentIdx / 40) + 1;
      const grade = semester.includes('高一') ? '高一' : semester.includes('高二') ? '高二' : '高三';
      const className = `${grade}${classNum}班`;
      
      subjects.forEach((subject) => {
        const subjectConfig = subjectScores[subject];
        const baseScore = 60 + Math.floor(Math.random() * 35);
        let score = Math.min(baseScore + (Math.random() > 0.7 ? Math.floor(Math.random() * 15) : Math.floor(Math.random() * -10)), subjectConfig.fullScore);
        score = Math.max(0, score);
        
        const teacherRecords = allTeacherSemesterRecords.filter(
          r => r.semester === semester && r.class_name === className && r.subject === subject
        );
        const teacherName = teacherRecords.length > 0 ? teacherRecords[0].teacher_name : '未知';
        const teacherId = teacherRecords.length > 0 ? teacherRecords[0].teacher_id : '';
        
        scores.push({
          id: scores.length + 1,
          student_id: student.student_id,
          student_name: student.name,
          semester: semester,
          grade: grade,
          class: `${classNum}班`,
          subject: subject,
          score: Math.round(score * 10) / 10,
          full_score: subjectConfig.fullScore,
          teacher_id: teacherId,
          teacher_name: teacherName,
          created_at: '2024-01-15 10:30:00',
          updated_at: '2024-01-15 10:30:00'
        });
      });
    });
  });
  
  return scores;
}

export function getScoresByStudentId(studentId) {
  const allScores = generateScores();
  return allScores.filter(s => s.student_id === studentId);
}

export function getScoresBySemester(semester) {
  const allScores = generateScores();
  return allScores.filter(s => s.semester === semester);
}

export function getScoresByClass(semester, className) {
  const allScores = generateScores();
  return allScores.filter(s => s.semester === semester && s.class === className);
}

export function calculateGrade(score, fullScore = 100) {
  const percentage = (score / fullScore) * 100;
  if (percentage >= 90) return '优秀';
  if (percentage >= 80) return '良好';
  if (percentage >= 70) return '中等';
  if (percentage >= 60) return '及格';
  return '不及格';
}

export function getClasses() {
  const classes = [];
  const grades = ['高一', '高二', '高三'];
  const classCounts = { '高一': 16, '高二': 10, '高三': 10 };
  
  grades.forEach(grade => {
    for (let i = 1; i <= classCounts[grade]; i++) {
      classes.push({
        id: `${grade}${i}班`,
        grade: grade,
        class_num: i,
        name: `${grade}${i}班`
      });
    }
  });
  
  return classes;
}