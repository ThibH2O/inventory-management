<template>
  <div>
    <h2>Contacts</h2>
    <div class="box">
      <input v-model="q" placeholder="Search contacts" style="padding:7px;width:260px;border:1px solid #d1d5db;margin-bottom:12px" />
      <table>
        <thead><tr><th>Name</th><th>Company</th><th>Email</th><th>Owner</th></tr></thead>
        <tbody>
          <tr v-for="c in filtered" :key="c.email">
            <td>{{ c.name }}</td><td>{{ c.company }}</td><td>{{ c.email }}</td><td>{{ c.owner }}</td>
          </tr>
        </tbody>
      </table>
      <p v-if="!filtered.length" style="color:#6b7280">No contacts match.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
const q = ref('')
const contacts = [
  { name: 'Ada Park', company: 'Northwind', email: 'ada@northwind.example', owner: 'Sam' },
  { name: 'Ben Ortiz', company: 'Globex', email: 'ben@globex.example', owner: 'Lee' },
  { name: 'Cara Nwosu', company: 'Initech', email: 'cara@initech.example', owner: 'Sam' }
]
const filtered = computed(() => contacts.filter(c => (c.name + c.company).toLowerCase().includes(q.value.toLowerCase())))
</script>
