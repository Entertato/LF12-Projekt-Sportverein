<script setup lang="ts">
import { ref } from 'vue'
import sportlerUrl from '../../../testdaten/testDatenSportler.json?url'
import LeistungsTabelle from './components/LeistungsTabelle.vue'
import PersonenListe from './components/PersonenListe.vue'

const personen = ref()
const person = ref()

fetch(sportlerUrl)
  .then((antwort) => antwort.json())
  .then((json) => (personen.value = json))
</script>

<template>
  <template v-if="person">
    <button @click="person = undefined">Zurück</button>
    <h1>Leistungen von {{ person.vorname }} {{ person.nachname }}</h1>
    <LeistungsTabelle :sportler-id="person.sportler_id" />
  </template>
  <template v-else-if="personen">
    <h1>Personen</h1>
    <PersonenListe :personen="personen" @auswahl="person = $event" />
  </template>
</template>
