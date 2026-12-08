<template>
  <div>
    <div class="topbar">
      <span class="brand">Acme CRM</span>
      <router-link to="/" class="link" :class="{ on: $route.path === '/' }">Contacts</router-link>
      <router-link to="/deals" class="link" :class="{ on: $route.path === '/deals' }">Deals</router-link>
      <router-link to="/settings" class="link" :class="{ on: $route.path === '/settings' }">Settings</router-link>
      <span class="user">Signed in as Sam</span>
    </div>
    <div class="page"><router-view /></div>
  </div>
</template>

<style>
body { margin: 0; font-family: Arial, sans-serif; background: #f3f4f6; color: #111827; }
.topbar { background: #4f46e5; color: white; padding: 14px 22px; display: flex; gap: 18px; align-items: center; }
.brand { font-weight: bold; font-size: 19px; margin-right: 30px; }
.link { color: #c7d2fe; text-decoration: none; padding: 6px 10px; }
.link.on { color: white; border-bottom: 2px solid white; }
.user { margin-left: auto; font-size: 13px; color: #e0e7ff; }
.page { padding: 25px 30px; }
h2 { margin-top: 5px; font-size: 22px; }
.box { background: white; border-radius: 4px; padding: 15px; margin-bottom: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.15); }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; background: #eef2ff; padding: 9px; font-size: 13px; color: #3730a3; }
td { padding: 11px 9px; border-top: 1px solid #e5e7eb; font-size: 14px; }
.btn { background: #4f46e5; color: white; border: none; padding: 8px 14px; border-radius: 3px; cursor: pointer; }
.tag { padding: 2px 8px; border-radius: 10px; font-size: 12px; }
.tag.won { background: #dcfce7; color: #166534; }
.tag.lost { background: #fee2e2; color: #991b1b; }
.tag.open { background: #fef9c3; color: #854d0e; }
</style>
