<script setup lang="ts">
import { ref } from 'vue'
import url from '../../../testdaten/testdaten.json?url'
import LeistungsTabelle from './components/LeistungsTabelle.vue'

const daten = ref()

fetch(url)
  .then((antwort) => antwort.json())
  .then((json) => (daten.value = json))
</script>

<template>
  <h1>Leistungen</h1>
  <LeistungsTabelle v-if="daten" :daten="daten" />
</template>
