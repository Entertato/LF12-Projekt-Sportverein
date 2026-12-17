<script setup lang="ts">
const { daten } = defineProps<{ daten: any }>()

const finde = (liste: any[], id: number) => liste.find((x) => x.id === id)
</script>

<template>
  <table>
    <tr>
      <th>Datum</th>
      <th>Person</th>
      <th>Disziplin</th>
      <th>Zeit</th>
    </tr>
    <tr v-for="l in daten.leistungen" :key="l.id">
      <td>{{ l.datum }}</td>
      <td>{{ finde(daten.personen, l.personId).vorname }}</td>
      <td>{{ finde(daten.disziplinen, l.disziplinId).name }}</td>
      <td>{{ l.zeitMs / 1000 }} s</td>
    </tr>
  </table>
</template>
