import { ref } from 'vue'

const STORAGE_KEY = 'app-theme'

const readSaved = () => {
  try {
    const saved = localStorage.getItem(STORAGE_KEY)
    return saved === 'dark' || saved === 'light' ? saved : null
  } catch {
    return null
  }
}

const systemPrefersDark = () =>
  typeof window !== 'undefined' &&
  typeof window.matchMedia === 'function' &&
  window.matchMedia('(prefers-color-scheme: dark)').matches

const theme = ref('light')

const applyTheme = (value) => {
  theme.value = value
  document.documentElement.dataset.theme = value
}

/**
 * Apply the saved theme (or the OS preference) before the app mounts,
 * so the first paint already uses the right theme.
 */
export function initTheme() {
  applyTheme(readSaved() || (systemPrefersDark() ? 'dark' : 'light'))

  // Follow OS changes until the user picks a theme explicitly
  if (typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', (event) => {
      if (!readSaved()) applyTheme(event.matches ? 'dark' : 'light')
    })
  }
}

export function useTheme() {
  const toggleTheme = () => {
    const next = theme.value === 'dark' ? 'light' : 'dark'
    applyTheme(next)
    try {
      localStorage.setItem(STORAGE_KEY, next)
    } catch {
      // Storage unavailable (private mode); the theme still applies for this session
    }
  }

  return { theme, toggleTheme }
}
