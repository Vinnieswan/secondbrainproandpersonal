# Google Slides export

Built 2026-12-09 at Vinnie's request. The Google Slides copy is an editable rebuild of the 7-slide deck, not screenshots.

- Google Slides (private to Vinnie): https://docs.google.com/presentation/d/1V17o1HcjeD_KHlL11_vduosvlo7LEelbJm0H37yL58s/edit
- PowerPoint uploaded to make it: `../../2026-12-09-hexaware-commercial-deck.pptx`

How it was made:
1. Render each slide with `render_local.py`, inject `measure.js` into each `slide-N.html`, and dump the DOM with headless Chrome (`--dump-dom --virtual-time-budget=5000`). This records the position, colour and text of every box and text block as `m-N.json`.
2. Run `python build_pptx.py <dir with m-N.json and logo.png> out.pptx` (needs python-pptx). The logo PNG is the brand `logo.svg` rendered at 1200×401.
3. Upload the PPTX to Drive with conversion to Google Slides.

Fonts: Google Slides doesn't have Roobert or Reducto Serif, so the copy uses Inter, Inter Medium and Source Serif 4 (serif at 90% size). Speaker notes come over from each slide's notes.

The Google Slides copy doesn't update itself. After a deck change, rebuild and upload it again.
