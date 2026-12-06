/* Presentation only: exact admitted intervals come from the standalone replay. */
import {WCR_REFERENCE} from './w_current_reference.mjs';
export function wcrModel(angle=1,wall=1,source=2){
 for(const value of [angle,wall,source])if(!Number.isInteger(value)||value<0||value>2)throw new RangeError('Choose a certified W-current query');
 const ref=WCR_REFERENCE;
 if(ref.certificate.schema!=='ghu-w-current-v1'||ref.receipt.status!=='VERIFIED'||ref.receipt.negative_checks!==20)throw Error('W-current certificate is not admitted');
 const row=structuredClone(ref.certificate.cases[angle*3+wall]);
 return {schema:'ghu-w-current-selection-v1',angle,wall,source,...row,
  selectedResponse:structuredClone(row.responses[source]),sourceLabel:ref.certificate.model.sources[source],
  model:structuredClone(ref.certificate.model),certificateSha256:ref.sha256};
}
