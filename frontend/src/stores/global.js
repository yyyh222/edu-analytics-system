import { defineStore } from 'pinia'

export const useGlobalStore = defineStore('global', {
  state: () => ({
    loading: false,
    notifications: [],
    sidebarCollapsed: false
  }),
  
  getters: {
    getLoading: (state) => state.loading,
    getNotifications: (state) => state.notifications,
    getSidebarCollapsed: (state) => state.sidebarCollapsed
  },
  
  actions: {
    setLoading(status) {
      this.loading = status
    },
    addNotification(notification) {
      this.notifications.push({
        id: Date.now(),
        ...notification
      })
      
      // 3秒后自动移除通知
      setTimeout(() => {
        this.removeNotification(notification.id)
      }, 3000)
    },
    removeNotification(id) {
      this.notifications = this.notifications.filter(notification => notification.id !== id)
    },
    toggleSidebar() {
      this.sidebarCollapsed = !this.sidebarCollapsed
    },
    setSidebarCollapsed(status) {
      this.sidebarCollapsed = status
    }
  }
})