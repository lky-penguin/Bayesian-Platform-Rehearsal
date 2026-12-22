<script setup lang="ts">
import {ref,onMounted} from 'vue';
import {getModelVersionPage, deleteModelVersion, type BackendModelVersion} from '@/api/modelVersionApi';
const items=ref<BackendModelVersion[]>([]), query=ref(''), error=ref('');
async function run(action:()=>Promise<unknown>){
 error.value='';
 try{await action()}catch(e){error.value=String(e)}
}
function load(){return run(async()=>{items.value=(await getModelVersionPage()).items})}
async function remove(id:number){if(confirm('确认删除此模型？'))await run(async()=>{await deleteModelVersion(id);await load()})}
onMounted(load);
</script><template><section><p v-if="error">{{error}}</p><button @click="load">刷新</button><input placeholder="按状态筛选" v-model="query"><p v-if="!items.length">暂无模型</p><article v-for="m in items" :key="m.id" v-show="m.status.includes(query)">#{{m.id}} {{m.status}} {{m.dataset_name}}<details><summary>详情</summary><pre>{{m.evaluation_metrics}}</pre></details><button @click="remove(m.id)">删除</button></article></section></template>