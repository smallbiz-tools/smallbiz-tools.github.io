import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const tools = [
  "01-budget-perso.html","02-prix-de-vente.html","03-convertisseur-tva.html",
  "04-calculateur-remise.html","05-calculateur-marge.html","06-devis-express.html",
  "07-facture-simple.html","08-relance-impaye.html","09-generateur-bio.html",
  "10-description-produit.html","11-post-reseaux.html","12-calendrier-contenu.html",
  "13-email-commercial.html","14-reponse-avis.html","15-brief-logo.html",
  "16-checklist-lancement.html","17-suivi-objectifs.html","18-calculateur-temps.html",
  "19-calculateur-frais.html","20-comparateur-offres.html","21-generateur-faq.html",
  "22-plan-reunion.html","23-compte-rendu.html","24-calculateur-stock.html",
  "25-calculateur-conversion.html","26-calculateur-cout-pub.html",
  "27-generateur-slogan.html","28-plan-formation.html","29-checklist-voyage-pro.html",
  "30-mini-crm.html","31-createur-cv.html"
];

const errors = [];
const exists = (file) => fs.existsSync(path.join(root, file));
const pages = ["index.html", "offres.html", "cv-signature-19.html", "guide-cv-efficace.html", "kit-gestion-entrepreneur.html", "404.html", ...tools];
for (const file of [...pages, "sw.js", "robots.txt", "sitemap.xml"]) {
  if (!exists(file)) errors.push(`Fichier manquant : ${file}`);
}
for (const file of pages) {
  if (!exists(file)) continue;
  const html = fs.readFileSync(path.join(root, file), "utf8");
  if (!/<html\b[^>]*lang=["']fr["']/i.test(html)) errors.push(`${file} : langue française absente`);
  if (!/<title>[^<]+<\/title>/i.test(html)) errors.push(`${file} : titre absent`);
  if (!/<meta\b[^>]*name=["']viewport["']/i.test(html)) errors.push(`${file} : viewport mobile absent`);
  if (!/<h1\b/i.test(html)) errors.push(`${file} : titre principal H1 absent`);
  const h1Count = (html.match(/<h1\\b/gi) || []).length;
  if (h1Count !== 1) errors.push(`${file} : ${h1Count} titres H1 détectés (un seul attendu)`);
  const ids = [...html.matchAll(/\\bid=[\\x22\\x27]([^\\x22\\x27]+)[\\x22\\x27]/gi)].map((match) => match[1]);
  const seenIds = new Set();
  for (const id of ids) {
    if (seenIds.has(id)) errors.push(`${file} : identifiant HTML dupliqué — ${id}`);
    seenIds.add(id);
  }

  const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
  scripts.forEach(([block, attrs, source], index) => {
    if (/type=["'](?:application\/ld\+json|importmap)["']/i.test(attrs)) return;
    if (!source.trim()) return;
    try {
      new vm.Script(source, { filename: `${file}#script-${index + 1}` });
    } catch (error) {
      errors.push(`${file} : script ${index + 1} invalide — ${error.message}`);
    }
  });

  const hrefs = [...html.matchAll(/\bhref=["']([^"'#]+)["']/gi)].map((m) => m[1]);
  for (const href of hrefs) {
    if (/^(?:https?:|mailto:|tel:|data:|javascript:|\/\/)/i.test(href)) continue;
    const target = decodeURIComponent(href.split(/[?#]/, 1)[0]);
    if (!target || target.endsWith("/")) continue;
    if (!exists(target)) errors.push(`${file} : lien local introuvable — ${href}`);
  }
}

if (exists("sw.js")) {
  const worker = fs.readFileSync(path.join(root, "sw.js"), "utf8");
  const precache = worker.match(/const APP_FILES = \[([\s\S]*?)\];/);
  if (!precache) {
    errors.push("sw.js : liste APP_FILES introuvable");
  } else {
    const entries = [...precache[1].matchAll(/["']([^"']+)["']/g)].map((match) => match[1]);
    for (const entry of entries) {
      if (/^(?:https?:|data:|\/\/)/i.test(entry)) continue;
      const target = decodeURIComponent(entry.replace(/^\.\//, "").split(/[?#]/, 1)[0]);
      if (target && !exists(target)) errors.push(`sw.js : ressource précachée introuvable — ${entry}`);
    }
  }
}

if (exists("index.html")) {
  const home = fs.readFileSync(path.join(root, "index.html"), "utf8");
  const listed = tools.filter((file) => home.includes(`href="${file}"`)).length;
  if (listed !== 31) errors.push(`Catalogue : ${listed}/31 outils liés depuis index.html`);
}
if (exists("sitemap.xml")) {
  const sitemap = fs.readFileSync(path.join(root, "sitemap.xml"), "utf8");
  const urls = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map((match) => match[1]);
  for (const url of urls) {
    let pathname;
    try { pathname = new URL(url).pathname; } catch { errors.push(`sitemap.xml : URL invalide — ${url}`); continue; }
    const relative = decodeURIComponent(pathname.replace(/^\/smallbiz-tools-\//, ""));
    if (relative && !exists(relative)) errors.push(`sitemap.xml : page introuvable — ${url}`);
  }
}
if (exists("robots.txt")) {
  const robots = fs.readFileSync(path.join(root, "robots.txt"), "utf8");
  if (!/^Sitemap:\s*https:\/\/vicocherion-del\.github\.io\/smallbiz-tools-\/sitemap\.xml\s*$/im.test(robots)) errors.push("robots.txt : référence sitemap absente ou incorrecte");
}
if (errors.length) {
  console.error("ÉCHEC — contrôles SmallBiz Tools");
  errors.forEach((error) => console.error(`- ${error}`));
  process.exit(1);
}
console.log("OK — 31 outils présents, métadonnées essentielles et scripts intégrés vérifiés, liens locaux contrôlés.");
