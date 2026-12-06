<script setup>
defineProps({ m: Object })
</script>
<template>
  <section id="background" class="section-block">
    <h2>{{ m.edu.labels.education }}</h2>
    <div class="education-top"><div><h3>{{ m.edu.name }}</h3><p>{{ m.edu.summary }}</p></div>
      <div><h3>{{ m.info.school_background.title }}</h3><p>{{ m.info.school_background.text }}</p></div>
    </div>
    <h3>{{ m.edu.labels.completedSubjects }}</h3>
    <ul class="subject-list"><li v-for="s in m.edu.subjects" :key="s.name"><strong>{{ s.name }}</strong><span>{{ s.description }}</span></li></ul>
    <p>{{ m.edu.broader }}</p>
    <details id="academic-record" class="disclosure">
      <summary>{{ m.t.gradeRecord }}</summary>
      <div class="disclosure-body">
        <h3>{{ m.edu.labels.academicTrend }}</h3><p>{{ m.edu.trend }}</p>
        <figure><img :src="m.edu.chart" :alt="m.edu.chartAlt" loading="lazy" width="2550" height="1530"><figcaption>{{ m.edu.interpretation }}</figcaption></figure>
        <p>{{ m.edu.context }}</p><p>{{ m.edu.cumulative }}</p>
        <table><caption>{{ m.edu.labels.semesterGpa }}</caption><thead><tr><th scope="col">{{ m.t.periods }}</th><th scope="col">GPA</th></tr></thead>
          <tbody><tr v-for="term in m.edu.terms" :key="term.label"><th scope="row">{{ term.label }}</th><td>{{ term.value }}</td></tr></tbody></table>
        <h3>{{ m.edu.labels.anecdote }}</h3><p>{{ m.edu.anecdote }}</p>
      </div>
    </details>
  </section>
  <section id="achievements" class="section-block">
    <h2>{{ m.t.achievements }}</h2><h3 class="org-name">{{ m.org }}</h3>
    <details v-for="(role, index) in m.roles" :key="role.id" class="role" :open="index === 0">
      <summary><span lang="en">{{ role.title }}</span><small>{{ role.dates }}</small></summary>
      <ul class="facts"><li v-for="fact in role.facts" :key="fact">{{ fact }}</li></ul>
    </details>
    <div class="training"><h3>{{ m.training.org }} <span class="subtle">· {{ m.workLabels.training }}</span></h3>
      <div class="role-line"><strong lang="en">{{ m.training.title }}</strong><small>{{ m.training.dates }}</small></div>
      <p>{{ m.training.text }}</p><details class="disclosure"><summary>{{ m.workLabels.projects }}</summary><div class="disclosure-body">
        <p>{{ m.training.note }}</p><ul class="facts"><li v-for="project in m.training.projects" :key="project">{{ project }}</li></ul>
        <h4>{{ m.workLabels.coursework }}</h4><p>{{ m.training.courses.join(' · ') }}</p>
      </div></details>
    </div>
  </section>
  <section id="interests" class="section-block two-up">
    <div><h2>{{ m.info.interests.title }}</h2><p>{{ m.info.interests.text }}</p></div>
    <div><h3>{{ m.info.extracurricular_activities.title }}</h3><p>{{ m.info.extracurricular_activities.text }}</p></div>
  </section>
  <section id="future-plans" class="section-block">
    <h2>{{ m.info.future_plans.title }}</h2>
    <ul class="goal-list"><li v-for="goal in m.goals" :key="goal">{{ goal }}</li></ul>
  </section>
</template>
