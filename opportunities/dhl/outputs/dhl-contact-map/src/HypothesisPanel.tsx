import { useState } from 'react';
import type { KeyboardEvent } from 'react';
import { ArrowRight, Copy } from 'lucide-react';
import { executiveBrief as brief, hypothesisAreas, hypothesesFor, renderExecutiveBrief } from './hypotheses.ts';
import type { BusinessHypothesis } from './hypotheses.ts';

function Sources({ ids }: { ids: string[] }) {
  return <span className="brief-citations">{ids.map(id => {
    const source = brief.sources.find(s => s.id === id)!;
    return <a key={id} href={source.url} target="_blank" rel="noopener noreferrer" title={source.title}>{id}<span className="sr-only">: {source.title}</span></a>;
  })}</span>;
}

function HypothesisCard({ item: h }: { item: BusinessHypothesis }) {
  return <article className="business-case">
    <div className="hypothesis-card-title"><span>{String(h.rank).padStart(2,'0')}</span><div><div className="eyebrow">{h.area}</div><h4>{h.title}</h4></div></div>
    <p><strong>Owner:</strong> {h.owner}</p><p><strong>KPI:</strong> {h.kpi}</p>
    <p className="executive-message">{h.message}</p>
    <ol className="causal-chain" aria-label="Document problem to executive KPI">{h.chain.map((step,i)=><li key={step}><span>{['Document constraint','Operational consequence','Business impact','Executive KPI'][i]}</span>{step}</li>)}</ol>
    <details className="case-detail"><summary>Business case, value model and validation</summary>
      <p><strong>Core hypothesis:</strong> {h.core}</p>
      <p><strong>Why this owner:</strong> {h.ownerWhy}</p>
      <p><strong>Workflow and documents:</strong> {h.workflow}</p>
      <p><strong>Supported evidence:</strong> {h.evidence} <Sources ids={h.refs}/></p>
      <p><strong>Assumptions to test:</strong> {h.assumptions}</p>
      <p><strong>Economic stakes:</strong> {h.impact}</p>
      <p><strong>What Reducto would do:</strong> {h.intervention}</p>
      <p><strong>Capabilities that matter:</strong> {h.capabilities}</p>
      <p><strong>What else must change:</strong> {h.dependencies}</p>
      <h5>Value model</h5><ul>{h.valueModel.map(value=><li key={value}>{value}</li>)}</ul>
      <h5>Validate before investing</h5><ul>{h.questions.map(question=><li key={question}>{question}</li>)}</ul>
      <p><strong>Required data:</strong> {h.data}</p><p><strong>Evaluation:</strong> {h.evaluation}</p>
      <p><strong>Disconfirm / stop:</strong> {h.disprove}</p>
      <p><strong>Why rank {h.rank}:</strong> {h.rankWhy}</p>
    </details>
  </article>;
}

export function HypothesisPanel({ callUrl, diagramsUrl, explore }: {
  callUrl: string; diagramsUrl: string; explore: (organization: string, role?: string) => void;
}) {
  const [index,setIndex] = useState(0);
  const [copied,setCopied] = useState(false);
  const [copyError,setCopyError] = useState('');
  const area = hypothesisAreas[index];
  function select(next: number) { setIndex(next); setCopied(false); setCopyError(''); }
  function navigate(event: KeyboardEvent<HTMLButtonElement>, position: number) {
    let next = position;
    if (event.key === 'ArrowRight') next = (position+1)%hypothesisAreas.length;
    else if (event.key === 'ArrowLeft') next = (position+hypothesisAreas.length-1)%hypothesisAreas.length;
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = hypothesisAreas.length-1;
    else return;
    event.preventDefault(); select(next);
    document.getElementById(`hypothesis-tab-${hypothesisAreas[next].id}`)?.focus();
  }
  async function copyBrief() {
    try { await navigator.clipboard.writeText(renderExecutiveBrief(area)); setCopied(true); setCopyError(''); }
    catch { setCopied(false); setCopyError('Clipboard unavailable. Select and copy the text directly.'); }
  }
  return <section className="hypothesis-panel" aria-labelledby="hypothesis-heading">
    <div className="hypothesis-heading"><div><div className="eyebrow">Executive point of view · {brief.asOf}</div><h2 id="hypothesis-heading">Profitable growth, grounded in the workflow</h2>
      <p className="brief-pov">{brief.pov}</p><p>{brief.evidence} <Sources ids={brief.evidenceRefs}/></p></div>
      <button className="secondary" onClick={()=>{void copyBrief();}}><Copy size={13}/>{copied ? 'Brief copied' : 'Copy this brief'}</button>
    </div>
    <div className="brief-overview">
      <details><summary>Business economics and evidence limits</summary><p>{brief.economics}</p><p>{brief.scopeNote}</p></details>
      <h3>Role-to-KPI map</h3>
      <p className="brief-note">Role ownership and local scorecards are inferred. Public division metrics and adviser context are identified below.</p>
      <table className="brief-table" aria-label="Executive priorities and KPIs"><thead><tr><th scope="col">Executive / outcome</th><th scope="col">KPIs and direction</th><th scope="col">Drivers and buying motivation</th></tr></thead><tbody>
        {brief.roles.map(role=><tr key={role.role}><th scope="row"><strong>{role.role}</strong><p>{role.outcome}</p></th>
          <td><span className="mobile-column-label">KPIs and direction</span>{role.kpis}<details><summary>Evidence status</summary><p>{role.status} <Sources ids={role.refs}/></p></details></td>
          <td><span className="mobile-column-label">Drivers and buying motivation</span>{role.motivation}<details><summary>Operational drivers and problem</summary><p>{role.drivers}</p><p>{role.problem}</p></details></td></tr>)}
      </tbody></table>
    </div>
    <div role="tablist" aria-label="Hypothesis organization" className="hypothesis-tabs">{hypothesisAreas.map((item,position)=><button key={item.id}
      role="tab" id={`hypothesis-tab-${item.id}`} aria-controls={`hypothesis-content-${item.id}`} aria-selected={index===position}
      tabIndex={index===position?0:-1} onKeyDown={event=>navigate(event,position)} onClick={()=>select(position)}>{item.name}</button>)}</div>
    <div role="tabpanel" id={`hypothesis-content-${area.id}`} aria-labelledby={`hypothesis-tab-${area.id}`} tabIndex={0}>
      <div className="hypothesis-scope"><h3>{area.scope}</h3><p>{area.pov}</p><p className="brief-note">{area.lens}</p></div>
      {area.id!=='forwarding' && <div className="persona-problems" aria-label={`${area.name} problem statements`}>{area.problems.map(problem=><article key={problem.persona}><h4>{problem.persona}</h4><p>{problem.statement}</p></article>)}</div>}
      <h3 className="ranked-heading">Ranked hypotheses · {hypothesesFor(area).length} of 4</h3><p className="brief-note">{brief.priority}</p>
      <div className="account-hypotheses" key={area.id} aria-label={`${area.name} Reducto hypotheses`}>{hypothesesFor(area).map(item=><HypothesisCard key={item.id} item={item}/>)}</div>
      <details className="brief-ranking"><summary>How the four hypotheses rank</summary><p>{brief.rankingMethod}</p>
        <table className="brief-table" aria-label="Hypothesis ranking"><thead><tr><th scope="col">Case</th><th scope="col">Impact and buyer</th><th scope="col">Evidence and feasibility</th></tr></thead><tbody>{brief.hypotheses.map(h=><tr key={h.id}><th scope="row">{h.rank}. {h.title}</th><td>{h.rankScores.impact}<p>{h.rankScores.buyer}</p></td><td>{h.rankScores.evidence}<p>{h.rankScores.feasibility}</p><p>{h.rankWhy}</p></td></tr>)}</tbody></table>
      </details>
      <div className="hypothesis-evidence"><div><a href={callUrl} target="_blank" rel="noopener noreferrer">Emon call</a><a href={diagramsUrl} target="_blank" rel="noopener noreferrer">Diagram and transcript map</a></div>
        <button className="text-button" onClick={()=>explore(area.id==='gpam'?'gpam':'all',area.id==='customs'?'customs':'all')}>Find people for this conversation<ArrowRight size={13}/></button></div>
    </div>
    <div className="brief-footnotes">
      <details><summary>Product proof required, including Atlas</summary>{brief.proofRequirements.map(p=><div key={p.label}><h3>{p.label}</h3><p>{p.proof} <Sources ids={p.refs}/></p></div>)}</details>
      <details><summary>Rejected ideas and remaining unknowns</summary>{brief.rejected.map(r=><p key={r.idea}><strong>{r.idea}:</strong> {r.reason}</p>)}<p><strong>Still unknown:</strong> {brief.unknowns}</p></details>
      <details><summary>Sources, dates and limits</summary>{brief.sources.map(s=><div key={s.id}><h3><a href={s.url} target="_blank" rel="noopener noreferrer">{s.id}: {s.title}</a></h3><p>{s.date}. {s.finding}</p><p className="brief-note">{s.scope}</p></div>)}</details>
    </div>
    {copyError && <p className="hypothesis-copy-error">{copyError}</p>}
    <span className="sr-only" aria-live="polite">{copied?'Executive brief copied':copyError}</span>
  </section>;
}
