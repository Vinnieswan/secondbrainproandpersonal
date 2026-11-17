# Native fallback recovery

The four provider calls completed successfully but each retained raw payload had an empty person object and no email. The declared SDK email getter raised a missing-list error on that empty payload, which marked the projection rows failed. This is distinct from an upstream provider outage. No accepted email was lost: all four original outputs were inspected directly and recovered evidence is saved in final-four-recovered-evidence.json.

The local working source now reads the retained raw response before shaping email values, so a missing address is represented by an empty array. The original failed source is preserved separately. No live rerun, publication or scheduled-trigger change was made; the raw recovery found zero additional addresses. The fixed local source is type-checked but not live-verified. All four original calls show zero final credits charged in their retained receipts.

Canonical run billing later recorded 0.07 credits of run-level usage; the four provider calls themselves were zero-charge.
