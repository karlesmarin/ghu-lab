/* Exercise the integrated model through real controls and downloads, offline. */
import {spawn} from 'node:child_process';
import {existsSync,mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {pathToFileURL,fileURLToPath} from 'node:url';
import {findChrome} from './_chrome.mjs';
import {createHash} from 'node:crypto';
const root=resolve(fileURLToPath(new URL('..',import.meta.url))),out=process.env.DG_TEST_OUTPUT?resolve(process.env.DG_TEST_OUTPUT):resolve(root,'.tmp/diagnostics-browser');
mkdirSync(out,{recursive:true});
const app=resolve(root,'app/index.html'),url=pathToFileURL(app).href;
const executable=findChrome();
const port=9489,profile=resolve(root,'.tmp',`ghu-diagnostics-${Date.now()}`);
mkdirSync(profile,{recursive:true});
const child=spawn(executable,['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${profile}`,'--no-first-run','--no-default-browser-check','--disable-gpu','about:blank'],{stdio:'ignore',windowsHide:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const checks=[],events=[];let ws;
function check(name,passed){checks.push({name,passed:!!passed});if(!passed)throw Error(name);}
try {
  let target;
  for(let i=0;i<100;i++){try{target=(await(await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t=>t.type==='page');if(target)break;}catch{}await sleep(100);}
  if(!target)throw Error('No isolated browser');
  ws=new WebSocket(target.webSocketDebuggerUrl);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j;});
  let seq=0;const pending=new Map();
  ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)?.(m);pending.delete(m.id);}else events.push(m);};
  const send=(method,params={})=>new Promise((r,j)=>{const id=++seq,timer=setTimeout(()=>{pending.delete(id);j(Error(`Timeout ${method}`));},20000);
    pending.set(id,m=>{clearTimeout(timer);m.error?j(Error(JSON.stringify(m.error))):r(m.result);});ws.send(JSON.stringify({id,method,params}));});
  const ev=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||JSON.stringify(r.exceptionDetails));return r.result?.value;};
  const ready=async id=>{for(let i=0;i<100;i++){if(await ev(`!!document.getElementById('${id}')`))return true;await sleep(100);}return false;};
  const input=async(id,value,type='change')=>ev(`(()=>{const e=document.getElementById(${JSON.stringify(id)});e.value=${JSON.stringify(String(value))};e.dispatchEvent(new Event(${JSON.stringify(type)},{bubbles:true}));})()`);
  const choose=variant=>input('prModel',variant);
  const downloads=async()=>{
    await ev(`(()=>{window.__dgDownloads=[];if(!window.__dgHook){window.__dgHook=true;const real=URL.createObjectURL;URL.createObjectURL=function(b){b.text().then(text=>window.__dgDownloads.push({type:b.type,text}));return real.call(this,b);};const click=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(!this.download)click.call(this);};}document.getElementById('btnCard').click();document.getElementById('btnTex').click();})()`);
    await sleep(150);return ev('window.__dgDownloads');
  };
  await send('Runtime.enable');await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride',{width:1380,height:1000,deviceScaleFactor:1,mobile:false});
  await send('Page.navigate',{url:url+'#s=predict'});check('offline_simulator_loaded',await ready('prModel'));
  check('31_sections_and_builder_default',await ev(`SECTIONS.filter(s=>s.ready!==false).length===31&&PRED_S.variant==='builder'`));
  await choose('higgsrate');
  check('higgs_view_and_correct_scope',await ev(`!document.getElementById('prHiggsView').hidden&&document.getElementById('prBuilderView').hidden&&PRED_SECTION.holds().includes('top KK')`));
  const initial=await ev(`({r:hdModel(HD_S),summary:document.getElementById('hdSummary').textContent})`);
  check('independent_reference_visible',Math.abs(initial.r.rgg-Number(JSON.parse(readFileSync(resolve(root,'data/higgs_diagnostics_reference.json'))).rows[0].rgg))<1e-12);
  await input('hdScale',1000,'input');
  check('real_slider_changes_rate_and_summary',await ev(`hdModel(HD_S).comparison==='below-window'&&document.getElementById('hdSummary').textContent.includes('below window')`));
  await input('hd_mKK',500);
  check('outside_domain_withholds_rate',await ev(`document.getElementById('hdRate').textContent==='—'&&document.getElementById('hdSummary').textContent.includes('Outside')`));
  await input('hd_mKK',2000);await input('hd_modes',100);
  check('cutoff_changes_tail_not_physics',await ev(`hdModel(HD_S).rateTail<${initial.r.rateTail}&&hdModel(HD_S).rgg===${initial.r.rgg}`));
  await input('hd_mTop',180);
  check('top_mass_reaches_rate',await ev(`hdModel(HD_S).rgg<${initial.r.rgg}`));
  await ev(`document.getElementById('hdCustom').click()`);await input('hd_upper',.95);
  check('custom_upper_edge_produces_finite_interval',await ev(`!hdModel(HD_S).interval.upperUnbounded&&document.getElementById('hdWindowSource').textContent.includes('User-defined')`));
  await ev(`document.querySelector('[data-guide-set-language="es"]').click()`);await sleep(80);
  check('custom_summary_spanish_and_correct_provenance',await ev(`document.getElementById('hdSummary').textContent.includes('escenario definido por el usuario')&&!document.getElementById('hdSummary').textContent.includes('The point')`));
  await ev(`document.querySelector('[data-guide-set-language="en"]').click()`);await sleep(80);
  await input('hd_lower',1.02);
  check('inverted_window_rejected',await ev(`HD_S.lower===.89&&document.getElementById('hdInputNote').textContent.includes('last valid')`));
  await input('hd_mTop','');
  check('empty_number_rejected',await ev(`HD_S.mTop===180`));
  await ev(`document.getElementById('btnLink').click()`);const link=await ev('location.href');
  await send('Page.navigate',{url:link});check('higgs_permalink_reloads',await ready('prModel'));
  check('higgs_inputs_and_variant_restored',await ev(`PRED_S.variant==='higgsrate'&&HD_S.mTop===180&&HD_S.modes===100&&HD_S.custom&&HD_S.upper===.95`));
  const hDownloads=await downloads(),hJSON=hDownloads.find(d=>d.type==='application/json'),hTex=hDownloads.find(d=>d.type==='text/x-tex');
  check('higgs_real_exports',!!hJSON&&!!hTex);const hCard=JSON.parse(hJSON.text);
  check('higgs_export_is_own_model',hCard.input.model.group==='ghu-top-kk-reference'&&hCard.input.model.conventions.m_W===null);
  check('higgs_export_provenance_and_unknowns',hCard.results.builder_matching.status==='unknown'&&hCard.results.current_global_fit.status==='unknown'&&hCard.results.higgs_diagnostics.value.provenance.includes('User-defined'));
  check('higgs_structured_tex',hTex.text.includes('finiteRgg')&&!hTex.text.includes('[object Object]'));
  for(const [name,width,height,mobile] of [['desktop',1380,1000,false],['mobile',390,844,true]]){
    await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});await sleep(150);
    check(name+'_higgs_no_overflow',await ev('document.documentElement.scrollWidth<=window.innerWidth+2'));
    check(name+'_higgs_graphs_render',await ev(`['hdCurve','hdConvergence'].every(id=>{const c=document.getElementById(id);return c.width>150&&c.getContext('2d').getImageData(0,0,c.width,c.height).data.some((v,i)=>i%4===3&&v>0);})`));
    await ev('window.scrollTo(0,0)');const metrics=await send('Page.getLayoutMetrics'),shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:metrics.cssContentSize.width,height:metrics.cssContentSize.height,scale:1}});
    writeFileSync(resolve(out,`higgs_${name}.png`),Buffer.from(shot.data,'base64'));
  }
  await choose('neutrino');check('neutrino_still_works',await ev(`!document.getElementById('prNeutrinoView').hidden&&neutrinoPanelExport(NR_S).card.input.model.group==='tme-u1-ring'`));
  await choose('builder');check('builder_still_works',await ev(`!document.getElementById('prBuilderView').hidden&&PRED_SECTION.texExport().card.input.model.group==='su3_hy'`));
  await choose('higgsrate');check('higgs_state_survives_model_switch',await ev(`HD_S.mTop===180&&HD_S.upper===.95`));
  await send('Page.navigate',{url:url+'#s=hierarchy'});check('hierarchy_loaded',await ready('hrG4'));
  await ev(`document.getElementById('tour').click()`);
  const hr0=await ev(`({mass:document.getElementById('hrMass').textContent,scale:document.getElementById('hrScale').textContent,summary:document.getElementById('hrSummary').textContent})`);
  check('hierarchy_valid_numbers',!hr0.mass.includes('—')&&!hr0.scale.includes('—'));
  check('three_response_figures_mount',await ev(`['g4','mW','windings'].every(k=>document.querySelectorAll('#hrPlot_'+k+' circle').length===(k==='windings'?8:6))`));
  check('model_response_has_mass_slope_and_fixed_scale',await ev(`Array.from(document.querySelectorAll('#hrPlot_g4 circle[data-kind="ir"]')).every(p=>Number(p.dataset.change)===0)&&Math.abs(Number(document.querySelector('#hrPlot_g4 circle[data-kind="mh"][data-index="2"]').dataset.change)-10)<1e-10`));
  check('measured_relative_responses_overlap',await ev(`Array.from(document.querySelectorAll('#hrPlot_mW circle[data-kind="mh"]')).every((p,i)=>Math.abs(Number(p.dataset.change)-Number(document.querySelectorAll('#hrPlot_mW circle[data-kind="ir"]')[i].dataset.change))<1e-10)`));
  check('winding_plot_has_four_actual_samples',await ev(`document.querySelectorAll('#hrPlot_windings circle[data-kind="mh"]').length===4`));
  await ev(`document.getElementById('hrPlot_g4').scrollIntoView({block:'center'})`);
  const hover=await ev(`(()=>{const b=document.querySelector('#hrPlot_g4 circle[data-kind="mh"][data-index="0"]').getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2};})()`);
  await send('Input.dispatchMouseEvent',{type:'mouseMoved',x:hover.x,y:hover.y});
  check('real_pointer_inspects_sample',await ev(`document.getElementById('hrPlot_g4').dataset.selectedIndex==='0'&&document.getElementById('hrPoint_g4').textContent.includes('mₕ =')&&document.getElementById('hrPoint_g4').textContent.includes('1/R₅ =')`));
  await ev(`document.getElementById('hrPlot_g4').focus()`);
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'End',code:'End',windowsVirtualKeyCode:35});
  await send('Input.dispatchKeyEvent',{type:'keyUp',key:'End',code:'End',windowsVirtualKeyCode:35});
  check('keyboard_inspects_last_sample',await ev(`document.getElementById('hrPlot_g4').dataset.selectedIndex==='2'`));
  await input('hrSpan',0);
  check('zero_span_has_finite_flat_plot',await ev(`!document.getElementById('hrPlot_g4').outerHTML.includes('NaN')&&Array.from(document.querySelectorAll('#hrPlot_g4 circle')).every(p=>Number(p.dataset.change)===0)`));
  const zeroSummary=await ev(`document.getElementById('hrSummary').textContent`);
  await ev(`document.querySelector('[data-guide-set-language="es"]').click()`);await sleep(80);
  check('zero_span_summary_spanish',await ev(`document.getElementById('hrSummary').textContent.includes('propagado desde las entradas medidas')&&!document.getElementById('hrSummary').textContent.includes('from measured')`));
  await input('hrSpan',20);await sleep(80);
  check('changed_calculation_summary_spanish',await ev(`document.getElementById('hrSummary').textContent.includes('rango de predicciones')&&document.getElementById('hrSummary').textContent.includes('dentro del objetivo')`));
  await ev(`window.__languageProbe=document.createElement('p');__languageProbe.textContent='Summary';document.getElementById('section').append(__languageProbe)`);await sleep(80);
  await ev(`__languageProbe.firstChild.nodeValue='Saved reference is a calculation snapshot. Its inputs and results are included in the JSON export.';__languageProbe.setAttribute('aria-label','Load an example with valid curves')`);await sleep(80);
  check('async_text_and_accessibility_language',await ev(`__languageProbe.textContent.startsWith('La referencia guardada')&&__languageProbe.getAttribute('aria-label').startsWith('Cargar un ejemplo')`));
  await ev(`document.querySelector('[data-guide-set-language="en"]').click()`);await sleep(80);
  check('async_language_reversible',await ev(`__languageProbe.textContent.startsWith('Saved reference')&&__languageProbe.getAttribute('aria-label').startsWith('Load an example')`));
  await ev(`__languageProbe.remove()`);await input('hrSpan',0);
  check('summary_roundtrip_preserves_exact_numbers',await ev(`document.getElementById('hrSummary').textContent===${JSON.stringify(zeroSummary)}`));
  await input('hrSpan',10);
  await input('hrG4',.7);
  check('g4_changes_Higgs_but_not_scale',await ev(`document.getElementById('hrMass').textContent!==${JSON.stringify(hr0.mass)}&&document.getElementById('hrScale').textContent===${JSON.stringify(hr0.scale)}`));
  const oldSummary=await ev(`document.getElementById('hrSummary').textContent`);await input('hrSpan',20);
  check('span_changes_summary_and_ranges',await ev(`document.getElementById('hrSummary').textContent!==${JSON.stringify(oldSummary)}`));
  check('span_updates_model_figure',await ev(`Math.abs(Number(document.querySelector('#hrPlot_g4 circle[data-kind="mh"][data-index="2"]').dataset.change)-20)<1e-10`));
  await input('hrWindings',1200);
  check('cutoff_changes_actual_vacuum_table',await ev(`document.getElementById('hrVacua').textContent.includes('2400')`));
  check('cutoff_updates_convergence_axis',await ev(`document.getElementById('hrPlot_windings').textContent.includes('2400')`));
  await ev(`document.getElementById('hSeedC').click()`);
  const candidate=await ev(`document.getElementById('hrMass').textContent`);
  await ev(`document.getElementById('hSeedP').click()`);
  check('seed_reaches_robustness_calculation',await ev(`document.getElementById('hrMass').textContent!==${JSON.stringify(candidate)}`));
  await input('hrG4','');check('invalid_g4_preserves_state',await ev(`HR_S.g4===.7&&document.getElementById('hrInputNote').textContent.includes('last valid')`));
  await ev(`document.getElementById('btnLink').click()`);const hrlink=await ev('location.href');
  await send('Page.navigate',{url:hrlink});check('hierarchy_permalink_reloads',await ready('hrG4'));
  check('hierarchy_controls_restored',await ev(`HR_S.g4===.7&&HR_S.span===20&&HR_S.windings===1200`));
  const hrDownloads=await downloads(),hrCard=JSON.parse(hrDownloads.find(d=>d.type==='application/json').text);
  check('hierarchy_export_keeps_model_and_old_results',hrCard.input.model.group==='SU(7)'&&hrCard.results.alpha_min&&hrCard.results.robustness_diagnostics);
  check('hierarchy_export_separates_anchor_and_diagnostic',hrCard.input.model.conventions.m_W===80.4&&hrCard.input.model.diagnostic_settings.mW===80.3692);
  check('hierarchy_export_contains_raw_scans',hrCard.results.robustness_diagnostics.value.m_h.raw.scans.length===3&&hrCard.input.model.diagnostic_settings.span===20);
  check('hierarchy_mobile_no_overflow',await ev('document.documentElement.scrollWidth<=window.innerWidth+2'));
  await ev(`window.__dgDownloads=[];document.getElementById('hrSVG_g4').click()`);await sleep(150);
  const svgExport=await ev(`window.__dgDownloads.find(d=>d.type==='image/svg+xml')?.text`);
  check('real_standalone_SVG_export',typeof svgExport==='string'&&svgExport.includes('<svg')&&svgExport.includes('<metadata>'));
  const svgMeta=await ev(`(()=>{const s=window.__dgDownloads.find(d=>d.type==='image/svg+xml').text,doc=new DOMParser().parseFromString(s,'image/svg+xml');if(doc.querySelector('parsererror'))return null;return JSON.parse(doc.querySelector('metadata').textContent);})()`);
  check('SVG_carries_actual_inputs_and_units',svgMeta?.settings.g4===.7&&svgMeta?.settings.span===20&&svgMeta?.measured_W.value===80.3692&&svgMeta?.units.masses==='GeV');
  check('SVG_points_equal_existing_raw_scan',svgMeta.scan.points.every((p,i)=>p.m_h===hrCard.results.robustness_diagnostics.value.m_h.raw.scans[1].values[i].y&&p.invR5===hrCard.results.robustness_diagnostics.value.invR5.raw.scans[1].values[i].y));
  writeFileSync(resolve(out,'robustness_g4.svg'),svgExport);
  for(const [name,width,height,mobile] of [['desktop',1380,1000,false],['mobile',390,844,true]]) {
    await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});await sleep(150);
    check(name+'_response_figures_fit',await ev(`['g4','mW','windings'].every(k=>{const b=document.getElementById('hrPlot_'+k).getBoundingClientRect();return b.width>150&&b.right<=window.innerWidth+1;})`));
    const clip=await ev(`(()=>{const b=document.getElementById('hrPlot_g4').closest('figure').parentElement.getBoundingClientRect();return {x:b.x+window.scrollX,y:b.y+window.scrollY,width:b.width,height:b.height,scale:1};})()`);
    const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip});
    writeFileSync(resolve(out,'robustness_figures_'+name+'.png'),Buffer.from(shot.data,'base64'));
  }

  for(const [name,width,height,mobile] of [['mobile',390,844,true],['desktop',1380,1000,false]]){
    await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});await sleep(150);
    check(name+'_hierarchy_no_overflow',await ev('document.documentElement.scrollWidth<=window.innerWidth+2'));
    await ev(`document.getElementById('hrG4').closest('.card').scrollIntoView()`);
    const shot=await send('Page.captureScreenshot',{format:'png'});
    writeFileSync(resolve(out,`hierarchy_${name}.png`),Buffer.from(shot.data,'base64'));
  }
  await ev(`document.getElementById('clr').click()`);
  check('empty_content_refuses_robustness',await ev(`document.getElementById('hrSummary').textContent.includes('No complete valid scan')`));
  check('invalid_scan_draws_no_fabricated_curve',await ev(`['g4','mW','windings'].every(k=>!document.querySelector('#hrPlot_'+k+' circle')&&document.getElementById('hrSVG_'+k).disabled&&document.getElementById('hrPlot_'+k).textContent.includes('No complete valid scan'))`));
  await ev(`document.querySelector('[data-guide-set-language="es"]').click()`);await sleep(80);
  check('empty_state_explains_missing_curves',await ev(`!document.getElementById('hrEmpty').hidden&&document.getElementById('hrEmpty').textContent.includes('No hay contenido')&&!document.getElementById('hrLoadExample').hidden`));
  await ev(`document.getElementById('hrLoadExample').click()`);await sleep(80);
  check('empty_state_action_loads_real_curves',await ev(`document.getElementById('hrEmpty').hidden&&['g4','mW','windings'].every(k=>document.querySelectorAll('#hrPlot_'+k+' circle').length===(k==='windings'?8:6))`));
  await ev(`document.querySelector('[data-guide-set-language="en"]').click()`);await sleep(80);
  await send('Page.navigate',{url:url+'#s=predict&predict.s=v:2,hd_mTop:999,hd_modes:1.5,hc:1,hd_lower:1.01,hd_upper:.6'});check('malformed_link_loaded',await ready('prModel'));
  check('malformed_higgs_state_reset',await ev(`HD_S.mTop===173.34&&HD_S.modes===30&&!HD_S.custom`));
  // The exhaustive sweep is an explicit user action, absent from the guided demo.
  // Wait for its real result instead of auditing only its initial placeholder.
  await send('Page.navigate',{url:url+'#s=hierarchy&lang=es'});check('sweep_panel_loaded',await ready('hSweepGo'));
  for(const seed of ['published','candidate']){
    await ev(`document.getElementById('${seed==='published'?'hSeedP':'hSeedC'}').click();document.getElementById('hSweepGo').click()`);
    let complete=false;
    for(let i=0;i<120;i++){await sleep(100);if(await ev(`HIER_SWEEP?.seed===${JSON.stringify(seed)}`)){complete=true;break;}}
    check(seed+'_real_sweep_finished',complete);
    const result=await ev(`JSON.stringify(HIER_SWEEP)`);
    console.log('Completed sweep',seed,await ev(`({contents:HIER_SWEEP.contents,tested:HIER_SWEEP.tested,worstInRegime:100*HIER_SWEEP.worstInRegime,worst:100*HIER_SWEEP.worst})`));
    if(seed==='candidate')check('user_reported_sweep_reproduced',await ev(`HIER_SWEEP.contents===1286&&HIER_SWEEP.tested===291&&(100*HIER_SWEEP.worstInRegime).toFixed(4)==='0.7064'&&(100*HIER_SWEEP.worst).toFixed(2)==='17.68'`));
    const spanish=await ev(`document.getElementById('hSweep').textContent+' '+document.getElementById('hSweepNote').textContent`);
    check(seed+'_completed_sweep_spanish',spanish.includes('contenidos con un vacío')&&spanish.includes('contenidos sintéticos')&&spanish.includes('mediana global')&&!/contents|closed form|their table|worst|Those are|On the/.test(spanish));
    check(seed+'_technical_note_spanish',spanish.includes(seed==='published'?'semilla gauge publicada':'semilla gauge candidata'));
    await ev(`document.querySelector('[data-guide-set-language="en"]').click()`);await sleep(80);
    const english=await ev(`document.getElementById('hSweep').textContent+' '+document.getElementById('hSweepNote').textContent`);
    check(seed+'_completed_sweep_english',english.includes('contents with a vacuum')&&english.includes('Those are synthetic contents'));
    const numbers=text=>text.match(/[+-]?\d+(?:[.,]\d+)*(?:[eE][+-]?\d+)?/g);
    check(seed+'_all_displayed_numbers_preserved',JSON.stringify(numbers(spanish))===JSON.stringify(numbers(english)));
    await ev(`document.querySelector('[data-guide-set-language="es"]').click()`);await sleep(80);
    check(seed+'_sweep_roundtrip_and_result_unchanged',await ev(`JSON.stringify(HIER_SWEEP)===${JSON.stringify(result)}&&(document.getElementById('hSweep').textContent+' '+document.getElementById('hSweepNote').textContent)===${JSON.stringify(spanish)}`));
    if(seed==='candidate'){
      await ev(`document.getElementById('hSweep').scrollIntoView({block:'center'})`);
      writeFileSync(resolve(out,'completed_sweep_es.png'),Buffer.from((await send('Page.captureScreenshot',{format:'png'})).data,'base64'));
    }
  }
  // Controlled failed-check fixture: verify the withholding message, then restore the actual result.
  await ev(`window.__actualSweep=HIER_SWEEP;HIER_SWEEP={...HIER_SWEEP,control:{...HIER_SWEEP.control,trustworthy:false}};HIERARCHY_SECTION._sweep()`);await sleep(80);
  check('failed_sweep_control_spanish',await ev(`document.getElementById('hSweep').textContent.includes('No se presentan resultados')&&!document.getElementById('hSweep').textContent.includes('contents with a vacuum')`));
  await ev(`HIER_SWEEP=window.__actualSweep;delete window.__actualSweep;HIERARCHY_SECTION._sweep()`);
  check('no_browser_exceptions',events.every(e=>e.method!=='Runtime.exceptionThrown'));
  writeFileSync(resolve(out,'exports_checked.json'),JSON.stringify({higgs:hDownloads,hierarchy:hrDownloads},null,2)+'\n');
  const report={date:new Date().toISOString(),app_sha256:createHash('sha256').update(readFileSync(app)).digest('hex'),checks,initial:initial.r,hCard,hrCard};
  writeFileSync(resolve(out,'browser_checks.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify({checks:checks.length,passed:true},null,2));
} finally {ws?.close();child.kill();}
