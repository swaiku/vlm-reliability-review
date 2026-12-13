<script setup lang="ts">
// Le message de la slide, tout en bas : une phrase.
// Le titre reste simple ; la conclusion vient ici.
//   on  visible ou non (par défaut visible) : :on="$clicks >= 3" pour le dernier clic
//   <Takeaway :on="$clicks >= 2">YOLO-World reste devant.</Takeaway>
withDefaults(defineProps<{ on?: boolean }>(), { on: true })
</script>

<template>
  <div class="takeaway">
    <div class="in" :class="{ on }">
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
  transition: opacity 0.35s var(--ease);
}
.in.on {
  opacity: 1;
}
.txt {
  font-family: var(--serif);
  font-style: italic;
  font-size: 24px;
  font-weight: 420;
  line-height: 1.3;
  color: var(--text);
}
</style>
