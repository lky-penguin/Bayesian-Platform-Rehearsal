<script setup lang="ts">
import {ref, onMounted} from 'vue';
import {getDatasetList, uploadDatasetFile} from '@/api/datasetApi';
import type {Dataset} from '@/types/security';
const items=ref<Dataset[]>([]), error=ref('');
async function load() {
  error.value='';
  try {items.value=await getDatasetList()} catch(e){error.value=String(e)}
}
onMounted(load);
async function add(event:Event){
 const file=(event.target as HTMLInputElement).files?.[0];
 if(file)try{await uploadDatasetFile({file,name:file.name});await load()}catch(e){error.value=String(e)}
}
</script>
<template><section><input type="file" accept=".csv,.arff" @change="add"><p v-if="error">{{error}}</p><button @click="load">刷新</button><p v-if="!items.length">暂无数据集</p><p v-for="item in items" :key="item.dataset_id"><RouterLink :to="'/datasets/'+item.dataset_id">{{ item.name }}</RouterLink></p></section></template>