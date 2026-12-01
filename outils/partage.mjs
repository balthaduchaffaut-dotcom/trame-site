// Capture l'image de partage (og:image) depuis son gabarit.
// Usage : node outils/partage.mjs http://localhost:8790/   (le site doit être servi en local)
import { chrome } from './chrome.mjs';
import { writeFileSync } from 'node:fs';
const base = process.argv[2] || 'http://localhost:8767/';
const c = await chrome();
await c.go(new URL('outils/partage.html', base).href, 1200, 630);
const shot = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: 1200, height: 630, scale: 1 } });
writeFileSync(new URL('../assets/partage.png', import.meta.url), Buffer.from(shot.data, 'base64'));
console.log('assets/partage.png', c.errs.length ? c.errs : 'sans erreur', c.bad.join(' '));
c.close();
