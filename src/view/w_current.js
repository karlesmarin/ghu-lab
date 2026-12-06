/* Scoped current-response instrument, with existing bilingual card lifecycle. */
const WCR_SPANISH={
 'W-current angle':'Ángulo de la corriente W',
 'W-current wall mass':'Masa de pared de la corriente W',
 'Constant W-current source':'Fuente constante de la corriente W',
 'Choose a certified W-current query':'Elige una consulta certificada de corriente W',
 '7 · Can a constant current excite only the light mode?':'7 · ¿Puede una corriente constante excitar solo el modo ligero?',
 'Certified static response of the whole tower':'Respuesta estática certificada de toda la torre',
 'Unit interval, canonical bulk metric, uniform boundary mass and zero transverse momentum. These selectors belong only to this current-response instrument.':'Intervalo unidad, métrica de volumen canónica, masa de pared uniforme y momento transversal cero. Estos selectores pertenecen únicamente a este instrumento de corrientes.',
 'Selected unit source':'Fuente unitaria seleccionada',
 'Source response Cj(0)':'Respuesta a la fuente Cj(0)',
 'Source':'Fuente',
 'Higher modes contribute for every nonzero constant source in this block.':'Los modos superiores contribuyen para toda fuente constante no nula de este bloque.',
 'The displayed interval contains the full static response. The light-pole residue and the fraction due to higher modes have not been calculated here.':'El intervalo mostrado contiene la respuesta estática completa. Aquí no se han calculado el residuo del polo ligero ni la fracción debida a los modos superiores.',
 'Compare the three unit sources':'Compara las tres fuentes unitarias',
 'Change the source to compare responses at the same spectrum; change the wall mass or angle to change the operator. The source is constant in the original connection gauge and must rotate with a change of gauge.':'Cambia la fuente para comparar respuestas con el mismo espectro; cambia la masa de pared o el ángulo para cambiar el operador. La fuente es constante en el gauge con conexión y debe rotarse al cambiar de gauge.',
 'These are mathematical volume sources. Physical fermion profiles, couplings and a viable vacuum remain to be matched.':'Estas son fuentes matemáticas de volumen. Queda por establecer su correspondencia con perfiles fermiónicos físicos, acoplamientos y un vacío viable.',
 'Response matrix and spectral check':'Matriz de respuesta y control espectral',
 'For L = (e1 + e2)/sqrt(2), the variance of squared masses is strictly positive:':'Para L = (e1 + e2)/sqrt(2), la varianza de masas al cuadrado es estrictamente positiva:',
 'A single mass cannot reproduce this spectral measure. This variance does not determine a heavy-mode fraction.':'Una única masa no puede reproducir esta medida espectral. Esta varianza no determina una fracción de modos pesados.',
 'Save W-current response':'Guardar respuesta de corriente W',
 'Download current proof and verifier (ZIP)':'Descargar prueba de corrientes y verificador (ZIP)',
 'Current proof, assumptions and replay':'Prueba de corrientes, hipótesis y repetición',
 'The continuous proof is supplied in English. Replay with Python and SymPy:':'La demostración continua se facilita en inglés. Verifica con Python y SymPy:',
 'Source alignment and orthogonality:':'Alineamiento de fuentes y ortogonalidad:'
};
function wcrPresent(r){
 const range=r.selectedResponse.display;
 return '<section id="wcr_panel" style="scroll-margin-top:300px"><h3>7 · Can a constant current excite only the light mode?</h3>'+
 '<p><b>Certified static response of the whole tower</b> · θ = '+rxEscape(r.theta)+' · μΩ = '+rxEscape(r.mu)+'</p>'+
 '<p>Unit interval, canonical bulk metric, uniform boundary mass and zero transverse momentum. These selectors belong only to this current-response instrument.</p>'+
 '<p><b>Selected unit source</b>: <code>'+rxEscape(r.sourceLabel)+'</code></p>'+
 rxTable(['Quantity','Lower bound','Upper bound'],[['Source response Cj(0)',...range]])+
 '<p><b>Higher modes contribute for every nonzero constant source in this block.</b></p>'+
 '<p>The displayed interval contains the full static response. The light-pole residue and the fraction due to higher modes have not been calculated here.</p>'+
 '<h4>Compare the three unit sources</h4>'+
 rxTable(['Source','Lower bound','Upper bound'],r.model.sources.map((name,i)=>[name,...r.responses[i].display]))+
 '<p>Change the source to compare responses at the same spectrum; change the wall mass or angle to change the operator. The source is constant in the original connection gauge and must rotate with a change of gauge.</p>'+
 '<p class="note">These are mathematical volume sources. Physical fermion profiles, couplings and a viable vacuum remain to be matched.</p>'+
 '<details><summary>Response matrix and spectral check</summary>'+
 '<p><code>C11 = C12 = 1/θ²; C22 = csc²θ + 4/μΩ + 1/3</code></p>'+
 rxTable(['Quantity','Lower bound','Upper bound'],['C11','C12 = C21','C22'].map((name,i)=>[name,...r.matrix[i].display]))+
 '<p>For L = (e1 + e2)/sqrt(2), the variance of squared masses is strictly positive: <code>θ⁴/4 = '+rxEscape(r.moments_L[3])+'</code>.</p>'+
 '<p>A single mass cannot reproduce this spectral measure. This variance does not determine a heavy-mode fraction.</p></details>'+
 '<p style="display:flex;gap:8px;flex-wrap:wrap"><button data-wcr-export class="ghost">Save W-current response</button><button data-wcr-certificate class="primary">Download current proof and verifier (ZIP)</button></p>'+
 '<details><summary>Current proof, assumptions and replay</summary><p>The continuous proof is supplied in English. Replay with Python and SymPy: <code>python -B verify.py certificate.json --self-test</code></p>'+
 '<p>Source alignment and orthogonality: <a href="https://arxiv.org/abs/hep-ph/0509110v2">Chivukula et al., sections 3.2.4, 3.3, 5</a>.</p>'+
 '<pre lang="en" style="white-space:pre-wrap;overflow-wrap:anywhere">'+rxEscape(WCR_REFERENCE.proof)+'</pre></details></section>';
}
function wcrBind(container,r){
 const panel=container.querySelector('#wcr_panel');if(!panel)return;
 // The response tables are the primary result, so expose them on first render.
 for(const table of [...panel.querySelectorAll('table')].slice(0,2)){
  const detail=table.closest('details');if(detail)detail.open=true;
 }
 panel.querySelector('[data-wcr-export]').onclick=()=>rxDownload('w-current-response.json',JSON.stringify(r,null,2));
 panel.querySelector('[data-wcr-certificate]').onclick=()=>rxDownload('w-current-certificate.zip',Uint8Array.from(atob(WCR_REFERENCE.base64),x=>x.charCodeAt(0)),'application/zip');
}
