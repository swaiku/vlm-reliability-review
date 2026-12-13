<script setup lang="ts">
// Le pied de chaque slide : une source (source:) à gauche, le numéro à droite.
// chrome: false cache tout. Les annexes (appendix: true) sont numérotées A1, A2...
import { computed, unref, watchEffect } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import { MAIN_SLIDES } from './components/parts'

const { $frontmatter, $page } = useSlideContext()
const { isPrintMode } = useNav()

watchEffect(() => {
  if (typeof document !== 'undefined') document.documentElement.classList.toggle('is-print', !!unref(isPrintMode))
})

const fm = computed(() => (unref($frontmatter) ?? {}) as Record<string, unknown>)
const layout = computed(() => String(fm.value.layout ?? 'doc'))
const show = computed(() => fm.value.chrome !== false && layout.value !== 'cover')
const source = computed(() => (fm.value.source ? String(fm.value.source) : ''))
const page = computed(() => Number(unref($page)))
const num = computed(() => (fm.value.appendix ? `A${page.value - MAIN_SLIDES}` : `${page.value} / ${MAIN_SLIDES}`))
</script>

<template>
  <div v-if="show" class="chrome">
    <span class="source">{{ source }}</span>
    <span class="pnum">{{ num }}</span>
  </div>
</template>

<style scoped>
.chrome {
  position: absolute;
  left: var(--mx);
  right: var(--mx);
  bottom: 26px;
  z-index: 10;
  pointer-events: none;
  display: flex;
  align-items: flex-end;
  gap: 22px;
}
.source {
  flex: 1;
  min-width: 0;
  font-size: 13px;
  line-height: 1.4;
  color: var(--faint);
}
.pnum {
  text-align: right;
  font-size: 14px;
  font-variant-numeric: tabular-nums;
  color: var(--faint);
}
</style>
