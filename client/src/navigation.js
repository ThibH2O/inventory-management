// Single source of truth for the app's navigation.
// The sidebar, the top-bar title and document.title all read from here.
export const navGroups = [
  { id: 'operations', labelKey: 'nav.groups.operations' },
  { id: 'insights', labelKey: 'nav.groups.insights' }
]

export const navItems = [
  { path: '/', labelKey: 'nav.overview', titleKey: 'dashboard.title', icon: 'home', group: 'operations', exact: true },
  { path: '/inventory', labelKey: 'nav.inventory', titleKey: 'inventory.title', icon: 'box', group: 'operations' },
  { path: '/orders', labelKey: 'nav.orders', titleKey: 'orders.title', icon: 'cart', group: 'operations' },
  { path: '/restocking', labelKey: 'nav.restocking', titleKey: 'restocking.title', icon: 'truck', group: 'operations' },
  { path: '/spending', labelKey: 'nav.finance', titleKey: 'finance.title', icon: 'wallet', group: 'insights' },
  { path: '/demand', labelKey: 'nav.demandForecast', titleKey: 'demand.title', icon: 'trend', group: 'insights' },
  { path: '/reports', labelKey: 'nav.reports', titleKey: 'reports.title', icon: 'chart', group: 'insights' }
]

export const navMetaFor = (path) => {
  const item = navItems.find((entry) => entry.path === path)
  return item ? { titleKey: item.titleKey, icon: item.icon, group: item.group } : {}
}
