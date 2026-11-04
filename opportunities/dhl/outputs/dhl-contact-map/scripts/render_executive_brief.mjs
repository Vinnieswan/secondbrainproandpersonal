import { writeFileSync } from 'node:fs';
import { renderExecutiveBrief } from '../src/hypotheses.ts';
writeFileSync(new URL('../EXECUTIVE-POV.md', import.meta.url), renderExecutiveBrief());
console.log('Rendered EXECUTIVE-POV.md from the app content.');
