<script setup lang="ts">
import {ref, onMounted} from 'vue';
import {getDatasetList, } from '@/api/datasetApi';
import type {Dataset} from '@/types/security';
const items=ref<Dataset[]>([]), error=ref('');
async function load() {
  error.value='';
  try {items.value=await getDatasetList()} catch(e){error.value=String(e)}
}
onMounted(load);
</script>
<template><section><p v-if="error">{{error}}</p><button @click="load">刷新</button><p v-if="!items.length">暂无数据集</p><p v-for="item in items" :key="item.dataset_id"><RouterLink :to="'/datasets/'+item.dataset_id">{{ item.name }}</RouterLink></p></section></template>