# Asset and source notices

This is a private internal workspace. The application bundle is not offered under an open-source license, and no license is asserted over customer/account research, contact data, source documents or third-party publications.

## Interface

The interface follows the available Reducto design guidance: neutral-first surfaces, restrained typography and semantic colors. The canonical design-system CSS, proprietary font assets and logo files were not accessible in this environment, so the implementation adapts the documented principles rather than claiming to redistribute those unavailable files. No Reducto logo has been redrawn.

The local Geist Latin fonts (400, 500 and 600 weights) are from `@fontsource/geist@5.3.0` and are governed by the accompanying SIL Open Font License in `public/assets/fonts/LICENSE`. Preserve that license with the font assets. The fonts are served locally; the deployed app does not depend on a Google Fonts or other font CDN call.

Display headings use a local system serif fallback. Devin can add an approved Reducto Serif font file later if the team supplies it; no unavailable proprietary font is bundled or represented as present.

## Research and evidence

Public-source material and the user-supplied FM Sound Policy transcript retain the rights and attribution of their respective authors/publishers. Their inclusion supports the user's authorized internal account workspace; no public redistribution rights are asserted. Source URLs and evidence dates are retained in the data and document manifests.

Visible conversation exports contain user and assistant content only, as labeled in the archive coverage. They do not contain hidden reasoning, tool traces, system/developer prompts or connector credentials.

## Container build

The optional Dockerfile references the upstream Node and nginx-unprivileged images. Their software remains subject to the upstream licenses and image notices. No image or runtime is redistributed in the source archive itself. The internal platform should use its approved image versions and digests.
