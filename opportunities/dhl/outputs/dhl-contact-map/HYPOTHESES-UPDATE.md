# Update the deployed app: organization hypotheses

The user reports that Devin has already deployed the contact map. Apply this addition to that existing deployment. This repository update does not prove the hosted site has been updated.

## Requested addition

Add a section immediately below the page introduction and above the contact metrics. Three accessible tabs: Global Forwarding, GPAM and Customs. Each tab has four Reducto hypotheses and separate country-manager, CIO and CEO problem statements. Every hypothesis includes a possible problem, how Reducto could help, a discovery question and a success measure. The content is grounded in Emon's account but explicitly marks business pain and outcomes as hypotheses. GPAM/Customs persona lenses do not imply separate executive positions in each function.

## Files for Devin

- src/hypotheses.ts: all 12 hypotheses and nine leadership problem statements.
- src/HypothesisPanel.tsx: keyboard-accessible tabs, copyable brief, source links and contact-filter action.
- src/hypotheses.css: responsive styling using the existing Reducto tokens.
- src/App.tsx: component imports and placement in the People/call-list and Structure views.

Rebuild the frontend with npm run build and redeploy through the existing platform. Preserve the current hostname, authentication configuration, session secret and persistent state volume. No database migration, note reset, contact refresh or enrichment is needed. If the deployed app differs from this source tree, merge the content/component into it rather than replacing Devin's existing customizations blindly.

Validation: production build, 12 unit/API tests and five browser tests passed. Browser checks include all three tabs, 4 hypotheses/3 personas each, keyboard navigation, GPAM contact filtering, desktop/mobile layout, cross-device notes and automated accessibility scans.
