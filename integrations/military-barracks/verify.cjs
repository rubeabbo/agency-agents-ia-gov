// Node >= 20. Public data only. User IDs stay local.
'use strict'
const assert = require('node:assert/strict')
const base='https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/'
const kev='https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'
function latest(index){
 const vs=index.collections.find(c=>c.name==='Enterprise ATT&CK').versions
 const v=vs.filter(x=>/^\d+\.\d+$/.test(x.version)).sort((a,b)=>b.version.localeCompare(a.version,'en',{numeric:true}))[0]
 if(!v || !v.modified) throw Error('Índice inválido')
 return v
}
function lookup(id,bundle){
 const t=bundle.objects.find(x=>x.type==='attack-pattern'&&x.external_references?.some(r=>r.source_name==='mitre-attack'&&r.external_id===id))
 if(!t) return 'sin coincidencia'
 if(t.revoked||t.x_mitre_deprecated) return 'retirada'
 return {nombre:t.name,plataformas:t.x_mitre_platforms,tacticas:t.kill_chain_phases?.map(x=>x.phase_name)}
}
async function get(url){
 const r=await fetch(url,{signal:AbortSignal.timeout(60000),redirect:'error'})
 if(!r.ok) throw Error('HTTP '+r.status)
 return r.json()
}
async function main(args){
 if(args[0]==='--test'){
 const obj={type:'attack-pattern',name:'demo',external_references:[{source_name:'mitre-attack',external_id:'T0000'}]}
 assert.equal(latest({collections:[{name:'Enterprise ATT&CK',versions:['19.9','20.1','20.10'].map(version=>({version,modified:'demo'}))}]}).version,'20.10')
 assert.equal(lookup('T0000',{objects:[obj]}).nombre,'demo')
 assert.equal(lookup('T0000',{objects:[{...obj,revoked:true}]}),'retirada')
 assert.equal(lookup('T0000',{objects:[{...obj,x_mitre_deprecated:true}]}),'retirada')
 assert.equal(lookup('T0001',{objects:[obj]}),'sin coincidencia')
 console.log('5 pruebas OK')
 return
 }
 if(args.some(x=>!/^(T\d{4}(\.\d{3})?|CVE-\d{4}-\d{4,})$/.test(x))) throw Error('ID inválido')
 const out={consultaUTC:new Date().toISOString(),attack:{fuente:base+'index.json'},kev:{fuente:kev}}
 try{
 const v=latest(await get(out.attack.fuente))
 Object.assign(out.attack,{version:v.version,fecha:v.modified})
 const ids=args.filter(x=>x.startsWith('T'))
 if(ids.length){
 const b=await get(base+'enterprise-attack/enterprise-attack-'+v.version+'.json')
 if(!b.objects?.some(x=>x.type==='attack-pattern')) throw Error('STIX inválido')
 out.attack.resultados=Object.fromEntries(ids.map(x=>[x,lookup(x,b)]))
 }
 }catch(e){out.attack.error='Vigencia sin verificar. '+e.message;process.exitCode=2}
 try{
 const k=await get(kev)
 if(!k.dateReleased||!k.catalogVersion||!k.vulnerabilities?.length||k.count!==k.vulnerabilities.length) throw Error('KEV inválido')
 const set=new Set(k.vulnerabilities.map(x=>x.cveID))
 Object.assign(out.kev,{version:k.catalogVersion,fecha:k.dateReleased,resultados:Object.fromEntries(args.filter(x=>x.startsWith('CVE-')).map(x=>[x,set.has(x)?'en KEV':'no figura en esta edición']))})
 }catch(e){out.kev.error='Vigencia sin verificar. '+e.message;process.exitCode=2}
 console.log(JSON.stringify(out,null,2))
}
main(process.argv.slice(2)).catch(e=>{console.error(e.message);process.exitCode=1})
