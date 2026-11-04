import { useState } from 'react';
import type { KeyboardEvent } from 'react';
import { ArrowRight, Copy } from 'lucide-react';
import { hypothesisAreas } from './hypotheses.ts';

export function HypothesisPanel({ callUrl, diagramsUrl, explore }: {
  callUrl: string; diagramsUrl: string; explore: (organization: string, role?: string) => void;
}) {
  const [index,setIndex] = useState(0);
  const [copied,setCopied] = useState(false);
  const [copyError,setCopyError] = useState('');
  const area = hypothesisAreas[index];
  function navigate(event: KeyboardEvent<HTMLButtonElement>, position: number) {
    let next = position;
    if (event.key === 'ArrowRight') next = (position+1)%hypothesisAreas.length;
    else if (event.key === 'ArrowLeft') next = (position+hypothesisAreas.length-1)%hypothesisAreas.length;
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = hypothesisAreas.length-1;
    else return;
    event.preventDefault(); setIndex(next); setCopied(false);
    document.getElementById(`hypothesis-tab-${hypothesisAreas[next].id}`)?.focus();
  }
  async function copyBrief() {
    const text = `${area.name} — discovery hypotheses\n\nProblem statements to validate\n${area.problems.map(p=>`${p.persona}: ${p.statement}`).join('\n')}\n\n${area.hypotheses.map((h,i)=>`${i+1}. ${h.title}\nPossible problem: ${h.problem}\nHow Reducto could help: ${h.help}\nAsk: ${h.question}\nMeasure: ${h.measure}`).join('\n\n')}\n\nThese are hypotheses, not confirmed DHL problems or promised outcomes.\nCall evidence: ${callUrl}\nDiagram context: ${diagramsUrl}`;
    try { await navigator.clipboard.writeText(text); setCopied(true); setCopyError(''); }
    catch { setCopied(false); setCopyError('Clipboard unavailable. Select and copy the text directly.'); }
  }
  return <section className="hypothesis-panel" aria-labelledby="hypothesis-heading">
    <div className="hypothesis-heading"><div><div className="eyebrow">Conversation starting points</div><h2 id="hypothesis-heading">Where Reducto could help</h2>
      <p>Problem statements and hypotheses to validate with each leader. These are not confirmed DHL pains or promised results.</p></div>
      <button className="secondary" onClick={()=>{void copyBrief();}}><Copy size={13}/>{copied ? 'Brief copied' : 'Copy this brief'}</button>
    </div>
    <div role="tablist" aria-label="Hypothesis organization" className="hypothesis-tabs">{hypothesisAreas.map((item,position)=><button key={item.id}
      role="tab" id={`hypothesis-tab-${item.id}`} aria-controls={`hypothesis-content-${item.id}`} aria-selected={index===position}
      tabIndex={index===position?0:-1} onKeyDown={event=>navigate(event,position)}
      onClick={()=>{setIndex(position);setCopied(false);}}>{item.name}</button>)}</div>
    <div role="tabpanel" id={`hypothesis-content-${area.id}`} aria-labelledby={`hypothesis-tab-${area.id}`} tabIndex={0}>
      <div className="hypothesis-scope"><strong>{area.scope}</strong><p>{area.context}</p>
        {area.id!=='forwarding' && <small>The personas below are leadership lenses on this workflow, not a claim that this group has separate CEO, CIO or country-manager posts.</small>}</div>
      <div className="persona-problems" aria-label={`${area.name} problem statements`}>{area.problems.map(problem=><article key={problem.persona}>
        <h3>{problem.persona}</h3><span>Problem hypothesis</span><p>{problem.statement}</p></article>)}</div>
      <div className="account-hypotheses" aria-label={`${area.name} Reducto hypotheses`}>{area.hypotheses.map((item,position)=><article key={item.title}>
        <div className="hypothesis-card-title"><span>{String(position+1).padStart(2,'0')}</span><h3>{item.title}</h3></div>
        <p className="hypothesis-problem"><strong>Possible problem:</strong> {item.problem}</p>
        <p><strong>How Reducto could help:</strong> {item.help}</p>
        <details><summary>Discovery question and success measure</summary><p><strong>Ask:</strong> {item.question}</p><p><strong>Measure:</strong> {item.measure}</p></details>
      </article>)}</div>
      <div className="hypothesis-evidence"><div><a href={callUrl} target="_blank" rel="noopener noreferrer">Emon call: organization and adoption</a><a href={diagramsUrl} target="_blank" rel="noopener noreferrer">Diagram and transcript map</a></div>
        <button className="text-button" onClick={()=>explore(area.id==='gpam'?'gpam':'all',area.id==='customs'?'customs':'all')}>Find people for this conversation<ArrowRight size={13}/></button></div>
    </div>
    {copyError && <p className="hypothesis-copy-error">{copyError}</p>}
    <span className="sr-only" aria-live="polite">{copied?'Hypothesis brief copied':copyError}</span>
  </section>;
}
