<script setup lang="ts">
import { ref } from 'vue'
import LeistungsTabelle from './components/LeistungsTabelle.vue'
import PersonenListe from './components/PersonenListe.vue'

const personen = ref()
const person = ref()
const fehler = ref('')

fetch('/api/sportler')
  .then((antwort) => {
    if (!antwort.ok) throw new Error(`HTTP ${antwort.status}`)
    return antwort.json()
  })
  .then((json) => (personen.value = json))
  .catch(() => (fehler.value = 'Das Backend ist nicht erreichbar.'))
</script>

<template>
  <template v-if="person">
    <button @click="person = undefined">Zurück</button>
    <h1>Leistungen von {{ person.vorname }} {{ person.nachname }}</h1>
    <LeistungsTabelle :sportler-id="person.sportler_id" />
  </template>
  <p v-else-if="fehler">{{ fehler }}</p>
  <template v-else-if="personen">
    <h1>Personen</h1>
    <PersonenListe :personen="personen" @auswahl="person = $event" />
  </template>
</template>
