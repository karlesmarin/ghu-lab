// encaje: lab test only; the certificate is produced externally and replayed here.
import assert from 'node:assert/strict';
import {brxModel} from './src/modules/boundary_research.mjs';
import {wcrModel} from './src/modules/w_current.mjs';
let passed=0;const check=(ok)=>{assert.ok(ok);passed++;};
const angles=['1/10','1/5','1/4'],walls=['1/2','1','2'];
for(const [a,theta] of angles.entries())for(const [w,mu] of walls.entries())for(const source of [0,1,2]){
 const r=brxModel({wCurrentAngle:a,wCurrentWall:w,wCurrentSource:source}).wCurrent;
 check(r.theta===theta&&r.mu===mu&&r.source===source);
 check(r.tower_status==='nonzero_for_each_nonzero_constant_source'&&r.heavy_fraction==='not_computed');
 check(JSON.stringify(r.selectedResponse)===JSON.stringify(r.responses[source]));
 check(/^[0-9a-f]{64}$/.test(r.certificateSha256));
}
const d=wcrModel();
check(d.theta==='1/5'&&d.mu==='1'&&d.sourceLabel==='(e1+e2)/sqrt(2)');
check(d.selectedResponse.display[0]==='52.334675'&&d.selectedResponse.display[1]==='52.334676');
check(d.moments_L[3]==='1/2500');
check(JSON.stringify(brxModel({theta:0,strength:100,neutralPoint:2}).wCurrent)===JSON.stringify(brxModel().wCurrent));
for(const key of ['wCurrentAngle','wCurrentWall','wCurrentSource'])for(const bad of [-1,3,.5,'1',null,NaN,Infinity]){
 assert.throws(()=>brxModel({[key]:bad}));passed++;
}
const modified=wcrModel();modified.model.L5='9';modified.selectedResponse.display[0]='0';
check(wcrModel().model.L5==='1'&&wcrModel().selectedResponse.display[0]==='52.334675');
console.log(`${passed} passed, 0 failed (W-current query selection, isolation from unrelated controls, invalid inputs)`);
