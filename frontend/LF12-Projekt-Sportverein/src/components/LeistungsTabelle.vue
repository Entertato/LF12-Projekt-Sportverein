<script setup lang="ts">
import { ref } from 'vue'

import maxUrl from '../../../../testdaten/testDatenMax.json?url'

const { sportlerId } = defineProps<{ sportlerId: number }>()

const detailUrls: Record<number, string> = { 1: maxUrl }
const url = detailUrls[sportlerId]

const details = ref()

if (url) {
  fetch(url)
    .then((antwort) => antwort.json())
    .then((json) => (details.value = json))
}
</script>

<template>
  <p v-if="!url">Für diese Person gibt es noch keine Testdaten.</p>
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
  </template>
</template>
