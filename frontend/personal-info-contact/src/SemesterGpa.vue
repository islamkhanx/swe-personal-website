<script setup>
import { educationCopy } from './education-copy.js'

const props = defineProps({ model: { type: Object, required: true } })
const { edu, locale, t } = props.model
const copy = educationCopy[locale]
const number = new Intl.NumberFormat(locale, { minimumFractionDigits: 2, maximumFractionDigits: 2 })

// Preserve gaps inside the series; trailing unreported terms stay in the data table.
const lastReported = edu.terms.findLastIndex(term => term.gpa !== null)
const chartTerms = edu.terms.slice(0, lastReported + 1)
const points = chartTerms.map((term, index) => ({
  ...term,
  x: chartTerms.length === 1 ? '50%' : (100 * index / (chartTerms.length - 1)) + '%',
  y: (100 - 25 * term.gpa) + '%'
}))
const segments = points.slice(1).flatMap((end, index) =>
  end.gpa !== null && points[index].gpa !== null ? [{ start: points[index], end }] : []
)
const joining = points.findIndex(point => point.id === edu.joiningTermId)
const reported = points.filter(point => point.gpa !== null)
const mean = group => group.length ? group.reduce((sum, point) => sum + point.gpa, 0) / group.length : null
const before = joining >= 0 ? mean(points.slice(0, joining).filter(point => point.gpa !== null)) : null
const after = joining >= 0 ? mean(points.slice(joining).filter(point => point.gpa !== null)) : null
</script>

<template>
  <figure id="academic-record" class="gpa-figure">
    <figcaption>
      <h3 id="gpa-chart-title">{{ edu.labels.semesterGpa }}</h3>
      <span v-if="joining >= 0" class="gpa-milestone"><i aria-hidden="true"></i>{{ copy.joined }}</span>
    </figcaption>
    <div v-if="reported.length" class="gpa-graph">
      <div class="gpa-y-labels" aria-hidden="true"><span>4</span><span>2</span><span>0</span></div>
      <svg class="gpa-line-chart" role="img" aria-labelledby="gpa-chart-title" aria-describedby="gpa-chart-description">
        <desc id="gpa-chart-description">{{ edu.trend }}</desc>
        <line v-for="y in ['0%', '50%', '100%']" :key="y" x1="0%" x2="100%" :y1="y" :y2="y" class="gpa-grid-line" />
        <line v-if="joining >= 0" :x1="points[joining].x" :x2="points[joining].x" y1="0%" y2="100%" class="gpa-reference-line" />
        <line v-for="{ start, end } in segments" :key="end.id" :x1="start.x" :x2="end.x" :y1="start.y" :y2="end.y" class="gpa-series-line" />
        <circle v-for="point in reported" :key="point.id" :cx="point.x" :cy="point.y" r="3.6" class="gpa-point">
          <title>{{ point.label }} · {{ point.value }}</title>
        </circle>
      </svg>
      <div class="gpa-x-labels" aria-hidden="true">
        <span>{{ chartTerms[0].label }}</span>
        <span v-if="joining > 0 && joining < points.length - 1" class="gpa-joining-term" :style="{ left: points[joining].x }">{{ points[joining].label }}</span>
        <span v-if="chartTerms.length > 1">{{ chartTerms[chartTerms.length - 1].label }}</span>
      </div>
    </div>
    <dl v-if="before !== null && after !== null" class="gpa-means">
      <div><dt>{{ copy.before }}</dt><dd>{{ number.format(before) }}</dd></div>
      <div><dt>{{ copy.after }}</dt><dd>{{ number.format(after) }}</dd></div>
      <div><dt>{{ copy.change }}</dt><dd>{{ number.format(after - before) }}</dd></div>
    </dl>
    <p class="gpa-method">{{ copy.method }}</p>
    <details id="semester-data" class="gpa-data">
      <summary>{{ copy.termData }}</summary>
      <table>
        <caption>{{ edu.labels.semesterGpa }}</caption>
        <thead><tr><th scope="col">{{ t.periods }}</th><th scope="col">GPA</th></tr></thead>
        <tbody>
          <tr v-for="term in edu.terms" :key="term.id"><th scope="row">{{ term.label }}</th><td>{{ term.value }}</td></tr>
        </tbody>
      </table>
      <p><strong>{{ edu.labels.cumulativeGpa }}</strong> · {{ number.format(edu.cumulativeValue) }}</p>
    </details>
  </figure>
</template>
