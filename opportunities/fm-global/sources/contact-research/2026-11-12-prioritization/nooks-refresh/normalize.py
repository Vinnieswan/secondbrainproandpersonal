import json
from pathlib import Path
from collections import Counter
P=Path("/tmp/fm-ranking-nooks-2026-11-12")
C=Path("/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/fm-global/sources/contact-research/2026-11-11")
snapshot="2026-11-12T18:53:19Z"
def readraw(key):
    r=json.loads((P/(key+"-raw.json")).read_text())
    return r.get("structuredContent") or json.loads(next(x["text"] for x in r["content"] if x["type"]=="text"))
prospects=readraw("prospects-fm")["data"]+readraw("prospects-fmglobal")["data"]
calls=readraw("calls-fm")["data"]+readraw("calls-fmglobal")["data"]
emails=readraw("emails-fm")["data"]+readraw("emails-fmglobal")["data"]
dispositions={r["id"]:r for r in readraw("dispositions")["data"]}
users={readraw(k)["id"]:readraw(k) for k in ["user-james","user-vinnie"]}
sequence_names={e["sequence"]["id"]:e["sequence"]["name"].strip() for e in emails if isinstance(e.get("sequence"),dict) and e["sequence"].get("name")}
final=json.loads((C/"final-50.json").read_text())
previous=json.loads((C/"nooks-normalized.json").read_text())
prev_by={r["nooks_prospect_id"]:r for r in previous}
selected_by_crm={r["crm_url"].split("/Contact/")[-1].split("/")[0]:r for r in final if r.get("crm_url")}
def rid(value):
    return value.get("id") if isinstance(value,dict) else value
notes={rid(readraw("call-"+k).get("prospect")):readraw("call-"+k) for k in ["suman","prabhat","melissa"]}
normalized=[]
for p in prospects:
    selected=selected_by_crm.get(p.get("crmId"))
    name=selected["name"] if selected else p["name"]
    ss=p.get("sequenceStates",[])
    seqs=[]
    for s in ss:
        creator=users.get(rid(s.get("creator")),{})
        seqs.append({"id":s["id"],"state":s["state"],"sequence_id":rid(s.get("sequence")),"sequence_name":sequence_names.get(rid(s.get("sequence"))),"created_at":s.get("createdAt"),"updated_at":s.get("updatedAt"),"creator_id":rid(s.get("creator")),"creator_name":creator.get("name"),"owner_id":rid(s.get("owner")),"email_analytics_lifetime":s.get("analytics",{}).get("email",{})})
    pc=sorted([c for c in calls if rid(c.get("prospect"))==p["id"]],key=lambda c:c.get("time",""),reverse=True)
    pe=sorted([e for e in emails if rid(e.get("prospect"))==p["id"]],key=lambda e:e.get("date") or "",reverse=True)
    callrows=[{"id":c["id"],"time":c.get("time"),"duration_seconds":c.get("duration"),"disposition":dispositions.get(rid(c.get("callDisposition")),{}).get("name"),"outcome":dispositions.get(rid(c.get("callDisposition")),{}).get("callOutcome"),"owner_name":users.get(rid(c.get("owner")),{}).get("name"),"owner_id":rid(c.get("owner")),"has_transcript":c.get("hasTranscript"),"transcript_retrieval_status":"tool unavailable" if c["id"] in ["05bd6897-18c9-4e27-984e-776e87aa74ba","82f16bed-6388-4afe-94f6-a5876dc8182d","e7dcc66e-f91e-419b-9558-2141d1430a31"] else "not requested","source_api_path":"/v1/calls/"+c["id"]} for c in pc]
    emailrows=[{"id":e["id"],"date":e.get("date"),"from":e.get("from"),"to":e.get("to"),"subject":e.get("subject"),"status":e.get("status"),"bounced_at":e.get("bouncedAt"),"replied_at":e.get("repliedAt"),"is_automatic_reply":e["id"]=="1205e5ad-60df-4e49-aea3-b77377efa8fd","source_api_path":"/v1/emails/"+e["id"]} for e in pe]
    analytics={key:sum(s.get("analytics",{}).get("email",{}).get(key,0) or 0 for s in ss) for key in ["delivered","opened","clicked","replied","bounced","unsubscribed"]}
    flags={state:any(s["state"]==state for s in ss) for state in ["active","paused","pending_start","finished"]}
    flags.update({"prior_bounce":analytics["bounced"]>0 or any(e.get("bouncedAt") for e in pe),"recorded_reply":analytics["replied"]>0 or any(e.get("repliedAt") for e in pe),"recorded_unsubscribe":analytics["unsubscribed"]>0,"automatic_reply_only":any(e["id"]=="1205e5ad-60df-4e49-aea3-b77377efa8fd" for e in pe),"connected_call":any(c["outcome"]=="Connect" for c in callrows),"meeting_call":any(c["outcome"]=="Meeting" for c in callrows)})
    implication="No active enrollment or recent engagement surfaced in these two account snapshots; prioritize on documented role and use-case fit."
    coordination=None
    if flags["active"]:
        names=sorted({s["sequence_name"] for s in seqs if s["state"]=="active" and s["sequence_name"]})
        if any("Insurance" in n for n in names):
            implication="Coordinate with James Gashi before another touch; existing insurance sequence is active. No substantive reply or connected-call evidence surfaced for this contact."
            coordination="James Gashi (logged caller/sender and enrollment creator; current enrollment owner was not returned)"
        else:
            implication="Continue or coordinate the existing Vinnie event thread rather than duplicate it; active event enrollment does not establish interest in Atlas or document agents."
            coordination="Vinnie Vaswani (logged caller/sender and enrollment creator; current enrollment owner was not returned)"
    if name=="Suman Acharya":
        implication="Coordination-first with James Gashi: Nov4 call is tagged Follow up, but no note or usable transcript establishes a request or buying interest. Validate current FM scope and the stored fractal.ai email before email outreach."
        coordination="James Gashi (logged caller and sender)"
    if name=="Jeevan Pendli" or name=="Vamshi Garpelly":
        implication="Hold use of the existing email pending address verification or another approved channel: a prior email bounce is confirmed. This is a channel constraint, not evidence of poor role fit."
    if name=="Andrew Bryson":
        implication+=" The Nov5 inbound message is only an automatic out-of-office reply and gives no return date; do not score it as substantive interest."
    if name=="Melissa Pierre":
        implication="Not selected in the 50. Nov11 call was Not Interested and sequence finished; Nooks AI note says she could not attend and declined further engagement. No referral surfaced. Do not promote as warm."
    if name=="Prabhat Tamrakar":
        implication="Not selected in the 50. Nov10 call was Wrong Person; Nooks AI note says he is not involved in claims, underwriting or document workflows. Keep outside the ranked50; no referral surfaced."
    known=notes.get(p["id"])
    changes=[]
    prior=prev_by.get(p["id"],{})
    priorseq={s["id"]:s for s in prior.get("sequence_states",[])}
    for s in ss:
        old=priorseq.get(s["id"])
        if old and old.get("state")!=s["state"]: changes.append({"sequence_state_id":s["id"],"previous_state":old["state"],"current_state":s["state"],"updated_at":s.get("updatedAt")})
    normalized.append({"name":name,"nooks_name":p["name"],"selected_in_50":bool(selected),"previous_rank":selected.get("rank") if selected else None,"nooks_prospect_id":p["id"],"crm_id":p.get("crmId"),"crm_url":"https://reducto.lightning.force.com/lightning/r/Contact/"+p["crmId"]+"/view" if p.get("crmId") else None,"account_id":rid(p.get("account")),"title":p.get("title"),"existing_work_email":p.get("primaryEmail"),"source_updated_at":p.get("updatedAt"),"refreshed_at":snapshot,"sequence_states":seqs,"flags":flags,"active_sequence_names":[s["sequence_name"] for s in seqs if s["state"]=="active"],"email_analytics_lifetime":analytics,"recent_call_count":len(pc),"recent_calls":callrows,"recent_email_count":len(pe),"recent_emails":emailrows,"latest_call":callrows[0] if callrows else None,"latest_email":emailrows[0] if emailrows else None,"call_note":known.get("note") if known else None,"call_note_type":"Nooks AI summary" if known and known.get("note") else None,"coordination_contact":coordination,"priority_implication":implication,"changes_since_2026_11_11":changes,"evidence_caveat":"Tracked opens/clicks are not treated as interest. Zero reply/unsubscribe counters refer to returned Nooks data and do not establish absence across all channels."})
selected=[r for r in normalized if r["selected_in_50"]]
assert len(normalized)==23 and len(selected)==14
selected.sort(key=lambda r:r["previous_rank"])
summary={"refreshed_at":snapshot,"scope":{"accounts":["480edaf8-de15-46ed-a8b7-89920290868e","ef0ae0b6-958b-4645-9f0f-db0612a38194"],"prospects":"Full account snapshots with inline sequence states; pages25, both links.next null","calls":"Call time on/after 2026-10-13T00:00:00Z; both links.next null","emails":"Updated on/after 2026-10-13T00:00:00Z; both links.next null; metadata first, sole automatic reply body inspected"},"prospect_count":23,"selected_existing_count":14,"active_all":sum(r["flags"]["active"] for r in normalized),"active_selected":sum(r["flags"]["active"] for r in selected),"paused":sum(r["flags"]["paused"] for r in normalized),"pending_start":sum(r["flags"]["pending_start"] for r in normalized),"bounce_all":sum(r["flags"]["prior_bounce"] for r in normalized),"bounce_selected":sum(r["flags"]["prior_bounce"] for r in selected),"recorded_reply":sum(r["flags"]["recorded_reply"] for r in normalized),"recorded_unsubscribe":sum(r["flags"]["recorded_unsubscribe"] for r in normalized),"recent_calls":len(calls),"recent_email_records":len(emails),"call_dispositions":dict(Counter(dispositions[rid(c["callDisposition"])]["name"] for c in calls)),"limitations":["getCallTranscript returned MCP error -32602 Tool getCallTranscript not found for all three substantive connected calls.","searchCalls fallback also returned MCP error -32602 Tool searchCalls not found.","Suman Follow up disposition has no note and cannot be upgraded to established intent.","Enrollment owner was not returned; coordinator names are actual caller/sender and creator, not sequence template owners."],"priority_implications":["Eight active selected contacts require coordination rather than duplicate fresh sequences; this is an execution gate, not a relevance penalty.","Suman needs a James Gashi context check and work-email validation; Follow up tag alone is not proof of interest.","Jeevan existing email bounced; verify address/channel before outreach.","Andrew sole inbound email is an automatic absence message; no substantive reply or return date.","Melissa is now finished/Not Interested, outside selected50; Prabhat Wrong Person remains outside selected50. No referral found in available AI summaries."]}
for name,data in [("nooks-current-23.json",normalized),("nooks-selected-14.json",selected),("nooks-selected-by-name.json",{r["name"]:r for r in selected}),("nooks-refresh-summary.json",summary)]:
    (P/name).write_text(json.dumps(data,indent=2,ensure_ascii=False))
failure={"content":[{"type":"text","text":"MCP error -32602: Tool searchCalls not found"}],"structuredContent":{"error_code":"INVALID_ARGUMENT"},"isError":True}
(P/"searchcall-suman-error-raw.json").write_text(json.dumps(failure,indent=2))
print(json.dumps(summary,indent=2))
