<script setup>
import EducationSection from './EducationSection.vue'

defineProps({ m: Object })
</script>

<template>
  <section id="achievements" class="section-block" aria-labelledby="work-heading">
    <h2 id="work-heading">{{ m.t.achievements }}</h2>
    <h3 class="career-organization">{{ m.org }}</h3>
    <ol class="career-timeline" role="list">
      <li v-for="role in m.roles" :key="role.id">
        <h4 lang="en">{{ role.title }}</h4>
        <span class="career-dates">{{ role.dates }}</span>
        <p>{{ role.summary }}</p>
      </li>
    </ol>

    <section class="training career-training" aria-labelledby="training-heading">
      <h3 id="training-heading">{{ m.training.org }} <span>· {{ m.workLabels.training }}</span></h3>
      <div class="training-role">
        <h4 lang="en">{{ m.training.title }}</h4>
        <span class="career-dates">{{ m.training.dates }}</span>
      </div>
      <p>{{ m.training.text }}</p>
      <details class="disclosure">
        <summary>{{ m.workLabels.projects }}</summary>
        <div class="disclosure-body">
          <p>{{ m.training.note }}</p>
          <ul class="facts"><li v-for="project in m.training.projects" :key="project">{{ project }}</li></ul>
          <h4>{{ m.workLabels.coursework }}</h4>
          <p>{{ m.training.courses.join(' · ') }}</p>
        </div>
      </details>
    </section>
  </section>

  <EducationSection :model="m" />

  <section id="interests" class="section-block" aria-labelledby="interests-heading">
    <h2 id="interests-heading">{{ m.info.interests.title }}</h2>
    <div class="sports-grid">
      <article v-for="sport in m.sports" :key="sport.id" class="sport-card">
        <div :class="['sport-illustration', sport.id]" aria-hidden="true">
          <div class="sport-lanes"></div>
        </div>
        <div class="sport-caption">
          <h3>{{ sport.label }}</h3>
          <p v-if="sport.stat">{{ sport.stat }}</p>
        </div>
      </article>
    </div>
  </section>
</template>
