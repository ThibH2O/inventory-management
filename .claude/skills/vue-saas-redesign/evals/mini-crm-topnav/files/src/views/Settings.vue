<template>
  <div>
    <h2>Settings</h2>
    <div class="box" style="max-width:480px">
      <label style="display:block;margin-bottom:6px;font-size:13px">Display name</label>
      <input v-model="name" style="padding:8px;width:100%;box-sizing:border-box;border:1px solid #d1d5db;margin-bottom:14px" />
      <label style="display:flex;gap:8px;align-items:center;margin-bottom:16px;font-size:14px"><input type="checkbox" v-model="emails" /> Email me weekly summaries</label>
      <button class="btn" @click="saved = true">Save</button>
      <span v-if="saved" style="margin-left:10px;color:#16a34a;font-size:13px">Saved</span>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const name = ref('Sam')
const emails = ref(true)
const saved = ref(false)
</script>
