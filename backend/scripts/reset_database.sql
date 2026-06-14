-- =============================================
-- 高中教育数据分析系统 - 数据库重构脚本
-- =============================================

USE edu_analytics;

-- ----------------------------
-- 1. 更新学生表 - 添加年级和状态字段
-- ----------------------------
ALTER TABLE students 
ADD COLUMN grade VARCHAR(20) AFTER student_no,
ADD COLUMN status VARCHAR(20) DEFAULT '在读' AFTER grade,
ADD COLUMN enrollment_date DATE AFTER status,
ADD COLUMN graduation_date DATE AFTER enrollment_date;

-- ----------------------------
-- 2. 创建考试表
-- ----------------------------
CREATE TABLE IF NOT EXISTS exams (
    id INT PRIMARY KEY AUTO_INCREMENT,
    exam_name VARCHAR(100) NOT NULL COMMENT '考试名称',
    exam_type VARCHAR(20) NOT NULL COMMENT '考试类型：月考/期中/期末/模拟',
    semester VARCHAR(20) NOT NULL COMMENT '学期：2024上/2024下',
    exam_date DATE NOT NULL COMMENT '考试日期',
    grade VARCHAR(20) NOT NULL COMMENT '适用年级',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ----------------------------
-- 3. 创建科目表
-- ----------------------------
CREATE TABLE IF NOT EXISTS subjects (
    id INT PRIMARY KEY AUTO_INCREMENT,
    subject_name VARCHAR(50) NOT NULL COMMENT '科目名称',
    subject_code VARCHAR(20) UNIQUE NOT NULL COMMENT '科目代码',
    full_score INT DEFAULT 100 COMMENT '满分'
);

-- ----------------------------
-- 4. 更新成绩表 - 关联考试表和科目表
-- ----------------------------
ALTER TABLE scores 
ADD COLUMN exam_id INT AFTER score_id,
ADD COLUMN subject_id INT AFTER exam_id,
DROP COLUMN subject,
DROP COLUMN full_score;

-- 添加外键约束
ALTER TABLE scores 
ADD CONSTRAINT fk_scores_exam FOREIGN KEY (exam_id) REFERENCES exams(id),
ADD CONSTRAINT fk_scores_subject FOREIGN KEY (subject_id) REFERENCES subjects(id);

-- ----------------------------
-- 5. 插入科目数据
-- ----------------------------
INSERT INTO subjects (subject_name, subject_code, full_score) VALUES
('语文', 'CHN', 150),
('数学', 'MATH', 150),
('英语', 'ENG', 150),
('物理', 'PHY', 100),
('化学', 'CHEM', 100),
('生物', 'BIO', 100),
('历史', 'HIST', 100),
('地理', 'GEO', 100),
('政治', 'POL', 100);

-- ----------------------------
-- 6. 插入考试数据（模拟高中三年考试）
-- ----------------------------
-- 高一上学期
INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES
('高一上第一次月考', '月考', '2024上', '2024-10-15', '高一'),
('高一上期中考试', '期中', '2024上', '2024-11-20', '高一'),
('高一上第二次月考', '月考', '2024上', '2024-12-10', '高一'),
('高一上期末考试', '期末', '2024上', '2025-01-15', '高一');

-- 高一下学期
INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES
('高一下第一次月考', '月考', '2025下', '2025-03-20', '高一'),
('高一下期中考试', '期中', '2025下', '2025-04-25', '高一'),
('高一下第二次月考', '月考', '2025下', '2025-05-20', '高一'),
('高一下期末考试', '期末', '2025下', '2025-06-25', '高一');

-- 高二上学期
INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES
('高二上第一次月考', '月考', '2025上', '2025-10-15', '高二'),
('高二上期中考试', '期中', '2025上', '2025-11-20', '高二'),
('高二上第二次月考', '月考', '2025上', '2025-12-10', '高二'),
('高二上期末考试', '期末', '2025上', '2026-01-15', '高二');

-- 高二下学期
INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES
('高二下第一次月考', '月考', '2026下', '2026-03-20', '高二'),
('高二下期中考试', '期中', '2026下', '2026-04-25', '高二'),
('高二下第二次月考', '月考', '2026下', '2026-05-20', '高二'),
('高二下期末考试', '期末', '2026下', '2026-06-25', '高二');

-- 高三
INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES
('高三一模', '模拟', '2026上', '2026-11-15', '高三'),
('高三二模', '模拟', '2026上', '2026-12-20', '高三'),
('高三三模', '模拟', '2027下', '2027-03-15', '高三'),
('高考', '高考', '2027下', '2027-06-07', '高三');

-- ----------------------------
-- 7. 更新学生数据 - 添加年级和状态
-- ----------------------------
-- 更新现有学生为2024级在读学生
UPDATE students 
SET 
    grade = '2024级',
    status = '在读',
    enrollment_date = '2024-09-01';

-- 插入一些毕业学生（用于历史数据分析）
INSERT INTO students (name, student_no, grade, status, enrollment_date, graduation_date) VALUES
('李明', '20210001', '2021级', '毕业', '2021-09-01', '2024-06-30'),
('王芳', '20210002', '2021级', '毕业', '2021-09-01', '2024-06-30'),
('张伟', '20210003', '2021级', '毕业', '2021-09-01', '2024-06-30'),
('刘洋', '20210004', '2021级', '毕业', '2021-09-01', '2024-06-30'),
('陈静', '20210005', '2021级', '毕业', '2021-09-01', '2024-06-30');

-- ----------------------------
-- 8. 更新成绩数据 - 关联考试和科目
-- ----------------------------
-- 创建存储过程来更新成绩数据
DELIMITER $$
CREATE PROCEDURE UpdateScoresWithExamSubject()
BEGIN
    -- 变量声明
    DECLARE done INT DEFAULT FALSE;
    DECLARE score_id INT;
    DECLARE old_subject VARCHAR(20);
    DECLARE old_semester VARCHAR(20);
    DECLARE subject_id INT;
    DECLARE exam_id INT;
    
    -- 游标声明
    DECLARE score_cursor CURSOR FOR 
        SELECT score_id, subject, semester FROM scores;
    
    -- 异常处理
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
    
    -- 打开游标
    OPEN score_cursor;
    
    -- 循环处理
    read_loop: LOOP
        FETCH score_cursor INTO score_id, old_subject, old_semester;
        IF done THEN
            LEAVE read_loop;
        END IF;
        
        -- 获取科目ID
        SELECT id INTO subject_id FROM subjects WHERE subject_name = old_subject;
        
        -- 获取考试ID（根据学期和类型随机分配）
        IF old_semester = '2024上' THEN
            SET exam_id = FLOOR(RAND() * 4) + 1;  -- 高一上的4次考试
        ELSEIF old_semester = '2024下' THEN
            SET exam_id = FLOOR(RAND() * 4) + 5;  -- 高一下的4次考试
        ELSEIF old_semester = '2025上' THEN
            SET exam_id = FLOOR(RAND() * 4) + 9;  -- 高二上的4次考试
        ELSE
            SET exam_id = FLOOR(RAND() * 4) + 13; -- 高二下的4次考试
        END IF;
        
        -- 更新成绩记录
        UPDATE scores SET subject_id = subject_id, exam_id = exam_id WHERE score_id = score_id;
    END LOOP;
    
    -- 关闭游标
    CLOSE score_cursor;
END$$
DELIMITER ;

-- 执行存储过程
CALL UpdateScoresWithExamSubject();

-- 删除存储过程
DROP PROCEDURE UpdateScoresWithExamSubject;

-- ----------------------------
-- 9. 插入毕业学生的完整三年成绩数据
-- ----------------------------
-- 为2021级毕业学生插入完整成绩
INSERT INTO scores (student_id, exam_id, subject_id, score, class_id) VALUES
-- 李明的成绩
(1001, 1, 1, 110, 1), (1001, 1, 2, 120, 1), (1001, 1, 3, 115, 1),
(1001, 2, 1, 115, 1), (1001, 2, 2, 125, 1), (1001, 2, 3, 120, 1),
(1001, 3, 1, 120, 1), (1001, 3, 2, 130, 1), (1001, 3, 3, 125, 1),
(1001, 4, 1, 125, 1), (1001, 4, 2, 135, 1), (1001, 4, 3, 130, 1),
-- 王芳的成绩
(1002, 1, 1, 105, 1), (1002, 1, 2, 110, 1), (1002, 1, 3, 108, 1),
(1002, 2, 1, 110, 1), (1002, 2, 2, 115, 1), (1002, 2, 3, 112, 1),
(1002, 3, 1, 115, 1), (1002, 3, 2, 120, 1), (1002, 3, 3, 118, 1),
(1002, 4, 1, 120, 1), (1002, 4, 2, 125, 1), (1002, 4, 3, 122, 1);

-- ----------------------------
-- 完成
-- ----------------------------
SELECT '数据库重构完成！' AS result;
