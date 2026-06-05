import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/user'

const routes = [
  {
    path: '/',
    name: 'Login',
    component: () => import('../views/Login.vue')
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('../components/MainLayout.vue'),
    children: [
      {
        path: '',
        name: 'DefaultDashboard',
        component: () => import('../views/StudentDashboard.vue')
      },
      {
        path: 'profile',
        name: 'UserProfile',
        component: () => import('../views/UserProfile.vue')
      },
      {
        path: 'settings',
        name: 'AccountSettings',
        component: () => import('../views/AccountSettings.vue')
      },
      {
        path: 'change-password',
        name: 'ChangePassword',
        component: () => import('../views/ChangePassword.vue')
      }
    ]
  },
  {
    path: '/student',
    name: 'Student',
    component: () => import('../components/MainLayout.vue'),
    children: [
      {
        path: '',
        name: 'StudentDashboard',
        component: () => import('../views/StudentDashboard.vue')
      },
      {
        path: 'scores',
        name: 'StudentScores',
        component: () => import('../views/StudentScores.vue')
      },
      {
        path: 'analysis',
        name: 'StudentAnalysis',
        component: () => import('../views/StudentAnalysis.vue')
      },
      {
        path: 'schedule',
        name: 'StudentSchedule',
        component: () => import('../views/StudentSchedule.vue')
      },
      {
        path: 'profile',
        name: 'StudentProfile',
        component: () => import('../views/StudentProfile.vue')
      },
      {
        path: 'plan',
        name: 'StudentPlan',
        component: () => import('../views/StudentPlan.vue')
      },
      {
        path: 'favorites',
        name: 'StudentFavorites',
        component: () => import('../views/StudentFavorites.vue')
      }
    ]
  },
  {
    path: '/teacher',
    name: 'Teacher',
    component: () => import('../components/MainLayout.vue'),
    children: [
      {
        path: '',
        name: 'TeacherDashboard',
        component: () => import('../views/TeacherDashboard.vue')
      },
      {
        path: 'scores',
        name: 'ScoreManagement',
        component: () => import('../views/ScoreManagement.vue')
      },
      {
        path: 'scores/analysis',
        name: 'TeacherScoreAnalysis',
        component: () => import('../views/TeacherScoreAnalysis.vue')
      },
      {
        path: 'scores/statistics',
        name: 'TeacherScoreStatistics',
        component: () => import('../views/TeacherScoreStatistics.vue')
      },
      {
        path: 'students',
        name: 'TeacherStudents',
        component: () => import('../views/TeacherStudents.vue')
      },
      {
        path: 'students/analysis',
        name: 'TeacherStudentAnalysis',
        component: () => import('../views/TeacherStudentAnalysis.vue')
      },
      {
        path: 'attendance',
        name: 'TeacherAttendance',
        component: () => import('../views/TeacherAttendance.vue')
      },
      {
        path: 'charts',
        name: 'TeacherCharts',
        component: () => import('../views/TeacherCharts.vue')
      },
      {
        path: 'dashboard',
        name: 'TeacherVisualization',
        component: () => import('../views/TeacherVisualization.vue')
      }
    ]
  },
  {
    path: '/admin',
    name: 'Admin',
    component: () => import('../components/MainLayout.vue'),
    children: [
      {
        path: '',
        name: 'AdminDashboard',
        component: () => import('../views/AdminDashboard.vue')
      },
      {
        path: 'semester',
        name: 'AdminStudentSemester',
        component: () => import('../views/AdminStudentSemester.vue')
      },
      {
        path: 'users/students',
        name: 'AdminStudentManagement',
        component: () => import('../views/AdminStudentManagement.vue')
      },
      {
        path: 'users/teachers',
        name: 'AdminTeacherManagement',
        component: () => import('../views/AdminTeacherManagement.vue')
      },
      {
        path: 'teachers/semester',
        name: 'AdminTeacherSemester',
        component: () => import('../views/AdminTeacherSemester.vue')
      },
      {
        path: 'users/admins',
        name: 'AdminAdminManagement',
        component: () => import('../views/AdminAdminManagement.vue')
      },
      {
        path: 'scores',
        name: 'AdminScoreData',
        component: () => import('../views/AdminScoreData.vue')
      },
      {
        path: 'test',
        name: 'TestPage',
        component: () => import('../views/TestPage.vue')
      },
      {
        path: 'statistics',
        name: 'AdminStatistics',
        component: () => import('../views/AdminStatistics.vue')
      },
      {
        path: 'settings/basic',
        name: 'AdminBasicSettings',
        component: () => import('../views/AdminBasicSettings.vue')
      },
      {
        path: 'settings/permissions',
        name: 'AdminPermissionSettings',
        component: () => import('../views/AdminPermissionSettings.vue')
      },
      {
        path: 'settings/backup',
        name: 'AdminBackupSettings',
        component: () => import('../views/AdminBackupSettings.vue')
      },
      {
        path: 'dashboard',
        name: 'AdminSystemDashboard',
        component: () => import('../views/AdminSystemDashboard.vue')
      },
      {
        path: 'charts',
        name: 'AdminEducationCharts',
        component: () => import('../views/AdminEducationCharts.vue')
      },
      {
        path: 'score-dashboard',
        name: 'AdminScoreDashboard',
        component: () => import('../views/AdminScoreDashboard.vue')
      },
      {
        path: 'big-screen',
        name: 'AdminBigScreen',
        component: () => import('../views/bigScreen/BigScreenOverview.vue')
      },
      {
        path: 'big-screen/class-compare',
        name: 'ClassCompareScreen',
        component: () => import('../views/bigScreen/ClassCompareScreen.vue')
      },
      {
        path: 'big-screen/student-trend',
        name: 'StudentTrendScreen',
        component: () => import('../views/bigScreen/StudentTrendScreen.vue')
      },
      {
        path: 'big-screen/bias-distribution',
        name: 'BiasDistributionScreen',
        component: () => import('../views/bigScreen/BiasDistributionScreen.vue')
      },
      {
        path: 'data-analysis',
        name: 'AdminDataAnalysis',
        component: () => import('../views/analysis/DataAnalysisOverview.vue')
      },
      {
        path: 'data-analysis/student-score',
        name: 'StudentScoreAnalysis',
        component: () => import('../views/analysis/StudentScoreAnalysis.vue')
      },
      {
        path: 'data-analysis/class',
        name: 'ClassAnalysis',
        component: () => import('../views/analysis/ClassAnalysis.vue')
      },
      {
        path: 'data-analysis/teacher-quality',
        name: 'TeacherQualityAnalysis',
        component: () => import('../views/analysis/TeacherQualityAnalysis.vue')
      },
      {
        path: 'data-analysis/bias',
        name: 'StudentBiasAnalysis',
        component: () => import('../views/analysis/StudentBiasAnalysis.vue')
      },
      {
        path: 'analysis',
        name: 'DataAnalysis',
        component: () => import('../views/admin/DataAnalysis.vue'),
        children: [
          {
            path: '',
            name: 'AnalysisDefault',
            redirect: 'course-chapter'
          },
          {
            path: 'course-chapter',
            name: 'CourseChapterAnalysis',
            component: () => import('../views/admin/charts/CourseChapterAnalysis.vue')
          },
          {
            path: 'course-task',
            name: 'CourseTaskAnalysis',
            component: () => import('../views/admin/charts/CourseTaskAnalysis.vue')
          },
          {
            path: 'class-member',
            name: 'ClassMemberAnalysis',
            component: () => import('../views/admin/charts/ClassMemberAnalysis.vue')
          },
          {
            path: 'class-course',
            name: 'ClassCourseAnalysis',
            component: () => import('../views/admin/charts/ClassCourseAnalysis.vue')
          },
          {
            path: 'study-statistics',
            name: 'StudyStatistics',
            component: () => import('../views/admin/charts/StudyStatistics.vue')
          },
          {
            path: 'ml-analysis',
            name: 'MLAnalysis',
            component: () => import('../views/admin/charts/MLAnalysis.vue')
          }
        ]
      }
    ]
  },
  {
    path: '/test-analysis',
    name: 'TestAnalysis',
    component: () => import('../views/TestAnalysis.vue')
  },
  {
    path: '/teacher-test',
    name: 'TeacherTest',
    component: () => import('../views/SimpleTeacherPage.vue')
  },
  {
    path: '/404',
    name: 'NotFound',
    component: () => import('../views/NotFound.vue')
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/404'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫（暂时禁用，用于测试）
router.beforeEach((to, from, next) => {
  // 临时禁用路由守卫，允许所有页面访问
  next()
})

export default router
