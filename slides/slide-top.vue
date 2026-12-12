<script setup lang="ts">
// Le cadre de chaque slide, lu dans son frontmatter :
//   les quatre coins du viseur, aux angles de la page
//   en haut   la partie à gauche (« 02 / Revue », depuis part: 2, plus un eyebrow: optionnel),
//             le titre de l'exposé à droite
//   en bas    une source (source:), l'échelle des parties et le numéro de la slide
// chrome: false cache tout. Les annexes (appendix: true) n'ont pas d'échelle.
import { computed, unref, watchEffect } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import FocusScale from './components/FocusScale.vue'
import { COURSE, MAIN_SLIDES, PARTS, TALK } from './components/parts'

const { $frontmatter, $page } = useSlideContext()
const { isPrintMode } = useNav()

watchEffect(() => {
  if (typeof document !== 'undefined') document.documentElement.classList.toggle('is-print', !!unref(isPrintMode))
})

const fm = computed(() => (unref($frontmatter) ?? {}) as Record<string, unknown>)
const layout = computed(() => String(fm.value.layout ?? 'doc'))
const show = computed(() => fm.value.chrome !== false)
const appendix = computed(() => !!fm.value.appendix)
const part = computed(() => {
  const n = Number(fm.value.part ?? 0)
  return n >= 1 && n <= PARTS.length ? n : 0
})
const pad = (n: number) => String(n).padStart(2, '0')

const left = computed(() => {
  if (fm.value.left) return String(fm.value.left)
  if (layout.value === 'cover') return COURSE
  if (appendix.value) return ['Annexe', fm.value.eyebrow].filter(Boolean).join(' / ')
  const extra = fm.value.eyebrow ? String(fm.value.eyebrow) : ''
  if (part.value) return [pad(part.value), PARTS[part.value - 1], extra].filter(Boolean).join(' / ')
  return extra
})
const right = computed(() => {
  if (fm.value.right) return String(fm.value.right)
  if (layout.value === 'cover') return 'Présentation / Décembre 2026'
  return TALK
})
const source = computed(() => (fm.value.source ? String(fm.value.source) : ''))
const page = computed(() => Number(unref($page)))
const num = computed(() => (appendix.value ? `A${page.value - MAIN_SLIDES}` : `${pad(page.value)} / ${MAIN_SLIDES}`))
</script>

<template>
  <div v-if="show" class="chrome" :class="layout">
    <i class="corner tl" /><i class="corner tr" /><i class="corner bl" /><i class="corner br" />
    <div class="top">
      <span class="eyebrow">{{ left }}</span>
      <span class="eyebrow">{{ right }}</span>
    </div>
    <div class="bottom">
      <span class="source">{{ source }}</span>
      <FocusScale v-if="!appendix && (layout === 'closing' || part)" :current="part" :all="layout === 'closing'" />
      <span v-if="layout !== 'cover'" class="pnum">{{ num }}</span>
    </div>
  </div>
</template>

<style scoped>
.chrome {
  position: absolute;
  inset: 0;
  z-index: 10;
  pointer-events: none;
}
.corner {
  position: absolute;
  width: 22px;
  height: 22px;
  border-color: var(--line-2);
  border-style: solid;
  border-width: 0;
}
.tl { left: 26px; top: 22px; border-left-width: 1.5px; border-top-width: 1.5px; }
.tr { right: 26px; top: 22px; border-right-width: 1.5px; border-top-width: 1.5px; }
.bl { left: 26px; bottom: 22px; border-left-width: 1.5px; border-bottom-width: 1.5px; }
.br { right: 26px; bottom: 22px; border-right-width: 1.5px; border-bottom-width: 1.5px; }

.top {
  position: absolute;
  left: var(--mx);
  right: var(--mx);
  top: 34px;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.bottom {
  position: absolute;
  left: var(--mx);
  right: var(--mx);
  bottom: 26px;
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
  min-width: 56px;
  text-align: right;
  font-family: var(--mono);
  font-size: 11.5px;
  color: var(--faint);
}
</style>
