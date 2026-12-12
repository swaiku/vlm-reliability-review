<script setup lang="ts">
// Le message de la slide, en petit, tout en bas : un coin d'autofocus et une phrase.
// Le titre reste simple ; la conclusion vient ici.
//   on  visible ou non (par défaut visible) : :on="$clicks >= 3" pour le dernier clic
//   <Takeaway :on="$clicks >= 2">YOLO-World reste devant.</Takeaway>
withDefaults(defineProps<{ on?: boolean }>(), { on: true })
</script>

<template>
  <div class="takeaway">
    <div class="in" :class="{ on }">
      <span class="mk" aria-hidden="true" />
      <span class="txt"><slot /></span>
    </div>
  </div>
</template>

<style scoped>
.takeaway {
  position: absolute;
  left: var(--mx);
  right: 260px;
  bottom: 70px;
}
.in {
  display: flex;
  align-items: center;
  gap: 14px;
  opacity: 0;
  filter: blur(5px);
  transition:
    opacity 0.35s var(--ease),
    filter 0.45s var(--ease-out);
}
.in.on {
  opacity: 1;
  filter: none;
}
.mk {
  flex: none;
  width: 16px;
  height: 16px;
  border-left: 2px solid var(--focus);
  border-top: 2px solid var(--focus);
}
.txt {
  font-family: var(--serif);
  font-style: italic;
  font-size: 22px;
  font-weight: 420;
  line-height: 1.3;
  color: var(--text);
}
</style>
