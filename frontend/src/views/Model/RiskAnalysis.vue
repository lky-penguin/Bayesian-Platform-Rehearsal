<script setup lang="ts">
import {onMounted,ref} from 'vue';
import {getDatasets,getAlgorithms,type DatasetRow,type AlgorithmRow} from '@/api/trainingApi';
const data=ref<DatasetRow[]>([]),alg=ref<AlgorithmRow[]>([]),ds=ref<number>(),id=ref<number>();
const msg=ref('');
onMounted(async()=>{try{data.value=await getDatasets();alg.value=await getAlgorithms()}catch(e){msg.value=String(e)}});
import {watch} from 'vue';
const params=ref('{}');watch(id,()=>{params.value='{}'});
import {trainModelAsync} from '@/api/trainingApi';
const pending=ref(false);
async function submit(){
 if(!ds.value||!id.value||pending.value)return;
 pending.value=true;
 try{
  const job=await trainModelAsync({dataset_id:ds.value,algorithm_id:id.value,training_parameters:JSON.parse(params.value)});
  store.track(job.id,'训练任务'); msg.value='任务 '+job.id;
 }catch(e){msg.value=String(e)}finally{pending.value=false}
}
import {useTrainingJobStore} from '@/stores/trainingJobStore';
const store=useTrainingJobStore();
</script><template><section><select v-model="ds"><option v-for="d in data" :key="d.id" :value="d.id">{{d.name}} v{{d.version}}</option></select><select v-model="id"><option v-for="a in alg" :key="a.id" :value="a.id">{{a.display_name}}</option></select><pre>{{alg.find(a=>a.id===id)?.param_schema}}</pre><textarea v-model="params" aria-label="训练参数 JSON"></textarea><p>{{store.activeJob?.status}}</p><button :disabled="pending || !ds || !id" @click="submit">训练</button><p>{{msg}}</p></section></template>