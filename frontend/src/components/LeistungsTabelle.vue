<script setup lang="ts">
import { ref } from 'vue'
import Chart from './Chart.vue'

const { sportlerId } = defineProps<{ sportlerId: number }>()

const details = ref()
const fehler = ref('')

fetch(`/api/sportler/${sportlerId}`)
  .then((antwort) => {
    if (!antwort.ok) throw new Error(`HTTP ${antwort.status}`)
    return antwort.json()
  })
  .then((json) => (details.value = json))
  .catch(() => (fehler.value = 'Die Leistungen konnten nicht geladen werden.'))
</script>

<template>
  <p v-if="fehler">{{ fehler }}</p>
  <template v-else-if="details">
    <p v-if="details.disziplinen.every((d: any) => d.zeiten.length === 0)">Keine Leistungen vorhanden.</p>
    <table v-else>
      <thead>
        <tr>
          <th>Datum</th>
          <th>Disziplin</th>
          <th>Zeit</th>
        </tr>
      </thead>
      <tbody>
        <template v-for="d in details.disziplinen" :key="d.disziplin_id">
          <tr v-for="z in d.zeiten" :key="z.trainingszeit_id">
            <td>{{ z.datum }}</td>
            <td>{{ d.bezeichnung }}</td>
            <td>{{ z.zeit_formatiert }}</td>
          </tr>
        </template>
      </tbody>
    </table>
    <Chart v-if="!details.disziplinen.every((d: any) => d.zeiten.length === 0)" :disziplinen="details.disziplinen" />
  </template>
</template>
