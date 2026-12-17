<script setup lang="ts">
import { ref, onMounted } from 'vue'
import Chart from 'chart.js/auto'

const { disziplinen } = defineProps<{ disziplinen: any[] }>()

const canvas = ref<HTMLCanvasElement | null>(null)

onMounted(() => {
  const daten = new Set<string>()
  const datasets = []

  for (const disziplin of disziplinen) {
    if (disziplin.zeiten.length > 0) {
      const punkte = []
      
      for (const zeit of disziplin.zeiten) {
        daten.add(zeit.datum)
        punkte.push({ x: zeit.datum, y: zeit.zeit_ms })
      }
      datasets.push({ label: disziplin.bezeichnung, data: punkte })
    }
  }

  const labels = [...daten].sort()

  new Chart(canvas.value!, {
    type: 'line',
    data: { labels, datasets },
    options: { scales: { y: { title: { display: true, text: 'Zeit (ms)' } } } },
  })
})
</script>

<template>
  <div>
    <canvas ref="canvas"></canvas>
  </div>
</template>
