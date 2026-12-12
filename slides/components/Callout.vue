<script setup lang="ts">
// La chose à retenir : une petite étiquette mono, puis une phrase, dans un coin de viseur.
//   tone  "focus" (jaune, par défaut), "vlm" (orange) ou "spec" (bleu)
//   <Callout tag="À retenir">Une phrase.</Callout>
withDefaults(defineProps<{ tag?: string; tone?: 'focus' | 'vlm' | 'spec' }>(), { tag: '', tone: 'focus' })
</script>

<template>
  <div class="callout" :class="tone">
    <div v-if="tag" class="tag">{{ tag }}</div>
    <div class="text"><slot /></div>
  </div>
</template>

<style scoped>
.callout {
  --c: var(--focus);
  position: relative;
  padding: 14px 22px 16px;
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.035), transparent 80%);
  border-left: 2px solid var(--c);
}
.callout::before {
  content: '';
  position: absolute;
  left: -2px;
  top: 0;
  width: 14px;
  height: 2px;
  background: var(--c);
}
.callout::after {
  content: '';
  position: absolute;
  left: -2px;
  bottom: 0;
  width: 14px;
  height: 2px;
  background: var(--c);
}
.vlm { --c: var(--vlm); }
.spec { --c: var(--spec); }
.tag {
  font-family: var(--mono);
  font-size: 11.5px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--c);
  margin-bottom: 6px;
}
.text {
  font-family: var(--serif);
  font-size: 25px;
  font-weight: 430;
  font-variation-settings: 'opsz' 36;
  line-height: 1.3;
  color: var(--text);
}
.text :deep(em) {
  font-style: italic;
  color: var(--focus);
}
.text :deep(.small-print) {
  display: block;
  margin-top: 6px;
  font-family: var(--sans);
  font-size: 16px;
  color: var(--dim);
}
</style>
