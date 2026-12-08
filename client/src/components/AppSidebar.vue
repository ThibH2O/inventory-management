<template>
  <aside
    id="app-sidebar"
    class="sidebar"
    :aria-label="t('shell.sidebar')"
  >
    <div class="sidebar-brand">
      <div class="brand-mark" aria-hidden="true">CC</div>
      <div class="brand-text">
        <span class="brand-name">{{ t('nav.companyName') }}</span>
        <span class="brand-subtitle">{{ t('nav.subtitle') }}</span>
      </div>
    </div>

    <nav class="sidebar-nav" :aria-label="t('shell.mainNavigation')">
      <div v-for="group in groups" :key="group.id" class="nav-group">
        <div class="nav-group-label">{{ t(group.labelKey) }}</div>
        <ul class="nav-list">
          <li v-for="item in group.items" :key="item.path">
            <router-link
              :to="item.path"
              class="nav-item"
              :class="{ 'is-root': item.exact }"
            >
              <AppIcon :name="item.icon" />
              <span class="nav-label">{{ t(item.labelKey) }}</span>
            </router-link>
          </li>
        </ul>
      </div>
    </nav>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import { navGroups, navItems } from '../navigation'
import { useI18n } from '../composables/useI18n'

const { t } = useI18n()

const groups = computed(() =>
  navGroups.map((group) => ({
    ...group,
    items: navItems.filter((item) => item.group === group.id)
  }))
)
</script>

<style scoped>
.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  overflow-x: hidden;
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  padding: var(--space-4) var(--space-3);
  background: var(--sidebar-bg);
  border-right: 1px solid var(--sidebar-border);
  color: var(--sidebar-text);
  z-index: var(--z-sidebar);
}

/* Brand */
.sidebar-brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  min-height: 40px;
  padding: 0 var(--space-1);
}

.brand-mark {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: var(--radius-md);
  display: grid;
  place-items: center;
  background: var(--primary-solid);
  color: var(--on-accent);
  font-size: var(--text-sm);
  font-weight: var(--weight-semibold);
  letter-spacing: 0.02em;
}

.brand-text {
  display: flex;
  flex-direction: column;
  min-width: 0;
  line-height: var(--leading-tight);
}

.brand-name {
  color: var(--sidebar-text-active);
  font-size: var(--text-base);
  font-weight: var(--weight-semibold);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.brand-subtitle {
  color: var(--sidebar-muted);
  font-size: var(--text-xs);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* Nav */
.sidebar-nav {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
}

.nav-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.nav-group-label {
  padding: 0 var(--space-3);
  margin-bottom: var(--space-1);
  color: var(--sidebar-muted);
  font-size: var(--text-xs);
  font-weight: var(--weight-semibold);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  white-space: nowrap;
}

.nav-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  width: 100%;
  height: 40px;
  padding: 0 var(--space-3);
  border: none;
  border-radius: var(--radius-md);
  background: transparent;
  color: inherit;
  font-size: var(--text-base);
  font-weight: var(--weight-medium);
  text-decoration: none;
  text-align: left;
  white-space: nowrap;
  cursor: pointer;
  transition: background-color var(--duration) var(--ease), color var(--duration) var(--ease);
}

.nav-item:hover {
  background: var(--sidebar-item-hover);
  color: var(--sidebar-text-active);
}

/* "/" is a prefix of every path, so the root item only uses the exact match */
.nav-item.router-link-active:not(.is-root),
.nav-item.router-link-exact-active {
  background: var(--sidebar-item-active);
  color: var(--sidebar-text-active);
  box-shadow: inset 3px 0 0 var(--color-info);
}

.nav-item:focus-visible {
  box-shadow: var(--focus-ring);
}

.nav-label {
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
