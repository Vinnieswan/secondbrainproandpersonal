import data from './hypotheses-data.json' with { type: 'json' };

export const executiveBrief = data;
export const hypothesisAreas = data.areas;
export type HypothesisArea = typeof data.areas[number];
export type BusinessHypothesis = typeof data.hypotheses[number];

export function hypothesesFor(area: HypothesisArea): BusinessHypothesis[] {
  return data.hypotheses.filter(item => area.hypothesisIds.includes(item.id));
}

/** The downloadable report and clipboard use the same content as the screen. */
export function renderExecutiveBrief(area = hypothesisAreas[0]): string {
  const sources = (ids: string[]) => ids.map(id => {
    const source = data.sources.find(item => item.id === id);
    if (!source) throw new Error(`Unknown evidence reference: ${id}`);
    return `[${id}: ${source.title}](${source.url})`;
  }).join(' · ');
  const lines = [
    `# DHL Global Forwarding: executive point of view`,
    `${data.pov}`, `${data.economics}`, `${data.evidence} ${sources(data.evidenceRefs)}`,
    `As of ${data.asOf}. ${data.scopeNote}`,
    `## Role-to-KPI table`,
    `The role assignments and local KPIs below are hypotheses unless explicitly identified as public division metrics.`,
    `| Role | Business outcome and KPIs | Operational drivers | Investment problem and buying motivation | Evidence status |\n| --- | --- | --- | --- | --- |\n` + data.roles.map(role => `| ${role.role} | ${role.outcome} ${role.kpis} | ${role.drivers} | ${role.problem} ${role.motivation} | ${role.status} ${sources(role.refs)} |`).join('\n'),
    `## Ranked hypotheses`, data.rankingMethod, data.priority,
    `| Rank / business case | Likely impact | Evidence | Feasibility | Buyer relevance |\n| --- | --- | --- | --- | --- |\n` + data.hypotheses.map(h => `| ${h.rank}. ${h.title} | ${h.rankScores.impact} | ${h.rankScores.evidence} | ${h.rankScores.feasibility} | ${h.rankScores.buyer} |`).join('\n'),
    ...hypothesesFor(area).flatMap(h => [
      `### ${h.rank}. ${h.title}`, `**Executive owner:** ${h.owner} ${h.ownerWhy}`,
      `**Business priority and KPI:** ${h.kpi}`, `**Core hypothesis:** ${h.core}`,
      `**Workflow and documents:** ${h.workflow}`, `**Evidence:** ${h.evidence} ${sources(h.refs)}`,
      `**Assumed current constraint:** ${h.assumptions}`, `**Business impact:** ${h.impact}`,
      `**Reducto intervention:** ${h.intervention}`, `**Capabilities that matter:** ${h.capabilities}`,
      `**Causal chain:** ${h.chain.join(' → ')}`, `**Dependencies:** ${h.dependencies}`,
      `**Value model:**\n\n${h.valueModel.map(s => `- ${s}`).join('\n')}`,
      `**Discovery questions:**\n\n${h.questions.map(s => `- ${s}`).join('\n')}`,
      `**Required operational data:** ${h.data}`, `**Evaluation:** ${h.evaluation}`,
      `**Disconfirm / stop:** ${h.disprove}`, `**Why this rank:** ${h.rankWhy}`,
      `**Two-sentence executive message:** ${h.message}`,
    ]),
    `## GPAM and Customs leadership lenses`,
    ...data.areas.filter(a => a.id !== 'forwarding').flatMap(a => [
      `### ${a.name}`, a.pov, a.lens, ...a.problems.map(p => `**${p.persona}:** ${p.statement}`)
    ]),
    `## Product proof required`, ...data.proofRequirements.map(p => `**${p.label}:** ${p.proof} ${sources(p.refs)}`),
    `## Rejected recommendations`, ...data.rejected.map(r => `**${r.idea}:** ${r.reason}`),
    `## Still unknown`, data.unknowns,
    `## Sources and limits`,
    ...data.sources.map(s => `**[${s.id}: ${s.title}](${s.url})** — ${s.date}\n\n${s.finding}\n\nScope: ${s.scope}`),
  ];
  return lines.join('\n\n') + '\n';
}
