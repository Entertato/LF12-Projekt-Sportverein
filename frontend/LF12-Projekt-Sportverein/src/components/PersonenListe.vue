<script setup lang="ts">
defineProps<{ personen: any[] }>()
defineEmits<{ auswahl: [person: any] }>()
</script>

<template>
  <ul>
    <li v-for="p in personen" :key="p.sportler_id">
      <button @click="$emit('auswahl', p)">{{ p.vorname }} {{ p.nachname }}</button>
    </li>
  </ul>
</template>
