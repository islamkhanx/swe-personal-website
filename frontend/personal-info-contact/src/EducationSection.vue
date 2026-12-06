<script setup>
import SemesterGpa from './SemesterGpa.vue'
import { educationCopy } from './education-copy.js'

const props = defineProps({ model: { type: Object, required: true } })
const { edu, info, locale } = props.model
const copy = educationCopy[locale]
</script>

<template>
  <section id="background" class="section-block education-section" aria-labelledby="education-heading">
    <h2 id="education-heading">{{ edu.labels.education }}</h2>
    <div class="education-intro">
      <h3>{{ edu.name }}</h3>
      <p>{{ edu.summary }}</p>
    </div>
    <SemesterGpa :model="model" />
    <div id="pp2-story" class="education-note">
      <h3>{{ edu.labels.anecdote }}</h3>
      <p>{{ copy.pp2 }}</p>
    </div>
    <div id="completed-subjects" class="education-detail">
      <h3>{{ copy.courses }}</h3>
      <ul class="education-subjects">
        <li v-for="subject in edu.subjects" :key="subject.name">{{ subject.name }}</li>
      </ul>
      <p>{{ edu.broader }}</p>
    </div>
    <div id="school-background" class="education-detail">
      <h3>{{ info.school_background.title }}</h3>
      <p>{{ info.school_background.text }} {{ info.extracurricular_activities.text }}</p>
      <dl class="school-milestones">
        <div v-for="item in info.school_background.milestones" :key="item.grade">
          <dt>{{ item.grade }}</dt>
          <dd>{{ item.text }}</dd>
        </div>
      </dl>
    </div>
  </section>
</template>
