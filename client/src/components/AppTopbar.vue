<template>
  <header class="topbar">
    <h1 class="topbar-title">{{ title }}</h1>

    <div class="topbar-actions">
      <LanguageSwitcher />
      <button
        type="button"
        class="icon-btn"
        :aria-label="theme === 'dark' ? t('shell.switchToLight') : t('shell.switchToDark')"
        :title="theme === 'dark' ? t('shell.switchToLight') : t('shell.switchToDark')"
        @click="toggleTheme"
      >
        <AppIcon :name="theme === 'dark' ? 'sun' : 'moon'" />
      </button>
      <span class="topbar-divider" aria-hidden="true"></span>
      <ProfileMenu
        @show-profile-details="$emit('show-profile-details')"
        @show-tasks="$emit('show-tasks')"
      />
    </div>
  </header>
</template>

<script setup>
import AppIcon from './AppIcon.vue'
import LanguageSwitcher from './LanguageSwitcher.vue'
import ProfileMenu from './ProfileMenu.vue'
import { useI18n } from '../composables/useI18n'
import { useTheme } from '../composables/useTheme'

defineProps({
  title: { type: String, default: '' }
})
defineEmits(['show-profile-details', 'show-tasks'])

const { t } = useI18n()
const { theme, toggleTheme } = useTheme()
</script>

<style scoped>
.topbar {
  position: sticky;
  top: 0;
  z-index: var(--z-topbar);
  height: var(--topbar-height);
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: 0 var(--space-8);
  background: color-mix(in srgb, var(--surface) 88%, transparent);
  backdrop-filter: saturate(180%) blur(8px);
  -webkit-backdrop-filter: saturate(180%) blur(8px);
  border-bottom: 1px solid var(--border);
}

.topbar-title {
  margin: 0;
  min-width: 0;
  font-size: var(--text-lg);
  font-weight: var(--weight-semibold);
  color: var(--text);
  letter-spacing: -0.01em;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.topbar-actions {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.topbar-divider {
  width: 1px;
  height: 24px;
  background: var(--border);
  margin: 0 var(--space-1);
}

@media (max-width: 1023px) {
  .topbar {
    padding: 0 var(--space-4);
  }

}

@media (max-width: 640px) {
  .topbar-divider {
    display: none;
  }
}
</style>
