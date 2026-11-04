export type Affiliation = 'supported' | 'unverified' | 'former';
export type Category = 'dgf' | 'gpam' | 'gsc';
export type CallStatus = 'not_started' | 'planned' | 'contacted' | 'follow_up' | 'not_relevant';
export type Contact = {
  id: string; name: string; title: string; organization: string; organizationNote: string;
  category: Category; division: string; unit: string; layer: string; region: string;
  countries: { code: string; name: string }[]; location: string;
  affiliation: Affiliation; affiliationLabel: string;
  evidenceGrade: 'sourced' | 'title+product' | 'title_only'; rank: number | null; suggestedOrder: number;
  route: string; routeKey: string; buyingRole: string; warm: boolean;
  whyCall: string; hypothesis: string; discoveryQuestion: string; nextAction: string;
  observedContext: string; supportedScope: string; sourceSays: string; verificationGaps: string[];
  sourceDate: string | null; checkedDate: string; gpamRelationship: string;
  email: string | null; emailStatus: string; emailValidated: boolean; emailOrigin: string;
  phone: string | null; phoneStatus: string; linkedin: string | null; crmId: string | null;
  sources: { url: string; kind: string }[];
};
export type Activity = {
  contactId: string; status: CallStatus; pinned: boolean; notes: string; nextCall: string;
  updatedAt: string; updatedBy: string; version: number;
};
export type ActivityMap = Record<string, Activity>;
export type Snapshot = {
  meta: {
    title: string; owner: string; dataAsOf: string; callDate: string; total: number; supported: number;
    toVerify: number; former: number; gpam: number; gsc: number; coverageComplete: boolean;
    phoneValuesAvailable: number; sourceCommit: string; readmeUrl: string; callUrl: string;
    granolaUrl: string; diagramsUrl: string;
  };
  contacts: Contact[];
  countryCoverage: { code: string; name: string; status: string; head: string; cio: string; gaps: string[] }[];
  regionalCoverage: { Region: string; CEO: string; CIO: string; 'VPs Identified': string; Gaps: string }[];
  excerpts: { id: string; label: string; timestamp: string; text: string; url: string; attribution: string }[];
  principles: { title: string; text: string; timestamp: string }[];
  screenshots: { file: string; label: string; timestamp: string; alt: string }[];
};
export type Filters = {
  q: string; org: string; region: string; country: string; affiliation: string; role: string;
};
export type View = 'people' | 'structure' | 'list';
