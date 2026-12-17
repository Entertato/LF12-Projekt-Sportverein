<script setup lang="ts">
const { daten } = defineProps<{ daten: any }>()

const findePerson = (id: number) => daten.personen.find((x: any) => x.id === id)
const findeDisziplin = (id: number) => daten.disziplinen.find((x: any) => x.id === id)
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
      <td>{{ findePerson(l.personId).vorname }}</td>
      <td>{{ findeDisziplin(l.disziplinId).name }}</td>
      <td>{{ l.zeitMs / 1000 }} s</td>
    </tr>
  </table>
</template>
