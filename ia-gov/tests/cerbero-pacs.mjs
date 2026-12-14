// Node.js >=18. Datos sintéticos en centavos. No abre la planilla real.
import assert from 'node:assert/strict';
export function revisar(x) {
  const errores = new Set();
  const exigir = (ok,id) => { if(!ok) errores.add(id) };
  exigir(x.permisos === 'calculo','C01');
  exigir(x.ocultaciones === 0 && x.visible === true,'C02');
  exigir(x.texto === 'Supuesto original','C03');
  exigir(x.junio === null && x.septiembre === null && x.realSept === 92000,'C04');
  const claves = new Set();
  const totales = Array(15).fill(0);
  for (const r of x.filas) {
    const k = r.id + '/' + r.m;
    const valido = Number.isInteger(r.id) && r.id>=0 && r.id<40 && Number.isInteger(r.m) && r.m>=0 && r.m<15;
    exigir(valido && !claves.has(k),'C07');
    if (!valido) continue;
    claves.add(k);
    // Oráculo independiente de la construcción de la serie.
    const inicio = [0,0,4,15,3][r.id%5];
    const esperado = r.m >= inicio ? 20000 : 0;
    exigir(r.ahorro === esperado && r.gasto === 100000-esperado,'C05');
    exigir(r.gasto+r.ahorro === 100000,'C07');
    totales[r.m]+=r.gasto;
  }
  exigir(claves.size===600,'C07');
  exigir(x.serie.length===15 && totales.every((v,m)=>{
    const p=x.serie[m];
    return p && p.origen==='tabla' && p.m===m && p.gasto===v && p.base===4000000 && p.brecha===p.base-v;
  }),'C06');
  exigir(x.cierre===totales.slice(0,3).reduce((a,b)=>a+b,0) && x.tipo==='sustitución estimada','C08');
  exigir(x.cronogramaVigente===true,'C09');
  exigir(!!x.version && x.version===x.revisada && x.independiente===true && x.visual===true,'C10');
  return [...errores];
}
function ejemplo() {
  const filas=[],serie=[];
  for(let m=0;m<15;m++){
    let gasto=0;
    for(let id=0;id<40;id++){
      const alta=[-2,-1,3,null,2][id%5];
      const ahorro=alta!==null && m>alta ? 20000 : 0;
      filas.push({id,m,ahorro,gasto:100000-ahorro});
      gasto+=100000-ahorro;
    }
    serie.push({m,gasto,base:4000000,brecha:4000000-gasto,origen:'tabla'});
  }
  return {filas,serie,permisos:'calculo',ocultaciones:0,visible:true,texto:'Supuesto original',
    junio:null,septiembre:null,realSept:92000,cierre:11040000,tipo:'sustitución estimada',
    cronogramaVigente:true,version:'v1',revisada:'v1',independiente:true,visual:true};
}
const casos=[
 ['C01',x=>x.permisos='calculo y diseño'],['C02',x=>x.ocultaciones++],
 ['C02',x=>x.visible=false],['C03',x=>x.texto+=' extra'],
 ['C04',x=>x.junio=92000],['C04',x=>x.septiembre=0],['C04',x=>x.junio='=""'],
 ['C05',x=>x.filas[0].gasto=100000],['C05',x=>x.filas[122].ahorro=20000],
 ['C05',x=>x.filas[162].ahorro=0],['C05',x=>x.filas[3].ahorro=20000],
 ['C06',x=>x.serie[0].gasto++],['C06',x=>x.serie[0].origen='auxiliar'],
 ['C06',x=>x.serie[0].m=1],['C06',x=>x.serie[1].brecha++],
 ['C07',x=>x.filas.splice(0,120)],['C07',x=>x.filas[0]=x.filas[1]],
 ['C08',x=>x.cierre++],['C08',x=>x.tipo='ahorro realizado'],
 ['C09',x=>delete x.cronogramaVigente],['C10',x=>x.version='v2'],
 ['C10',x=>x.independiente=false],['C10',x=>x.visual=false]
];
assert.deepEqual(revisar(ejemplo()),[]);
for(const [id,cambiar] of casos){
  const x=ejemplo(); cambiar(x); assert.ok(revisar(x).includes(id),id);
}
console.log('1 control válido y '+casos.length+' anomalías detectadas. C01–C10.');
