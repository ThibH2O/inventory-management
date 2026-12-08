<template>
  <div>
    <h2>Deals</h2>
    <div style="display:flex;gap:14px;margin-bottom:18px">
      <div class="box" style="flex:1"><div style="color:#6b7280;font-size:12px">Pipeline</div><div style="font-size:26px;font-weight:bold">${{ total.toLocaleString() }}</div></div>
      <div class="box" style="flex:1"><div style="color:#6b7280;font-size:12px">Won</div><div style="font-size:26px;font-weight:bold;color:#16a34a">{{ won }}</div></div>
      <div class="box" style="flex:1"><div style="color:#6b7280;font-size:12px">Open</div><div style="font-size:26px;font-weight:bold">{{ open }}</div></div>
    </div>
    <div class="box">
      <table>
        <thead><tr><th>Deal</th><th>Value</th><th>Stage</th></tr></thead>
        <tbody>
          <tr v-for="d in deals" :key="d.id">
            <td>{{ d.name }}</td><td>${{ d.value.toLocaleString() }}</td>
            <td><span class="tag" :class="d.stage">{{ d.stage }}</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
const deals = [
  { id: 1, name: 'Northwind renewal', value: 42000, stage: 'won' },
  { id: 2, name: 'Globex expansion', value: 18500, stage: 'open' },
  { id: 3, name: 'Initech pilot', value: 7200, stage: 'lost' },
  { id: 4, name: 'Umbrella onboarding', value: 26000, stage: 'open' }
]
const total = computed(() => deals.reduce((s, d) => s + d.value, 0))
const won = computed(() => deals.filter(d => d.stage === 'won').length)
const open = computed(() => deals.filter(d => d.stage === 'open').length)
</script>
