<script setup lang="ts">
const { daten, person } = defineProps<{ daten: any; person: any }>()

const leistungen = daten.leistungen.filter((l: any) => l.personId === person.id)
const findeDisziplin = (id: number) => daten.disziplinen.find((x: any) => x.id === id)
</script>

<template>
  <p v-if="leistungen.length === 0">Keine Leistungen vorhanden.</p>
  <table v-else>
    <thead>
      <tr>
        <th>Datum</th>
        <th>Disziplin</th>
        <th>Zeit</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="l in leistungen" :key="l.id">
        <td>{{ l.datum }}</td>
        <td>{{ findeDisziplin(l.disziplinId).name }}</td>
        <td>{{ l.zeitMs / 1000 }} s</td>
      </tr>
    </tbody>
  </table>
</template>
