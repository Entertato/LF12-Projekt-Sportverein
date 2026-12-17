<script setup lang="ts">
import { ref } from 'vue'
import url from '../../../testdaten/testdaten.json?url'
import LeistungsTabelle from './components/LeistungsTabelle.vue'
import PersonenListe from './components/PersonenListe.vue'

const daten = ref()
const person = ref()

fetch(url)
  .then((antwort) => antwort.json())
  .then((json) => (daten.value = json))
</script>

<template>
  <template v-if="daten">
    <template v-if="person">
      <button @click="person = undefined">Zurück</button>
      <h1>Leistungen von {{ person.vorname }} {{ person.nachname }}</h1>
      <LeistungsTabelle :daten="daten" :person="person" />
    </template>
    <template v-else>
      <h1>Personen</h1>
      <PersonenListe :personen="daten.personen" @auswahl="person = $event" />
    </template>
  </template>
</template>
