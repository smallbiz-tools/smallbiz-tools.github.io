const CACHE_NAME = "smallbiz-tools-cache-v3";
const APP_FILES = ["./","./index.html","./offres.html","01-budget-perso.html","02-prix-de-vente.html","03-convertisseur-tva.html","04-calculateur-remise.html","05-calculateur-marge.html","06-devis-express.html","07-facture-simple.html","08-relance-impaye.html","09-generateur-bio.html","10-description-produit.html","11-post-reseaux.html","12-calendrier-contenu.html","13-email-commercial.html","14-reponse-avis.html","15-brief-logo.html","16-checklist-lancement.html","17-suivi-objectifs.html","18-calculateur-temps.html","19-calculateur-frais.html","20-comparateur-offres.html","21-generateur-faq.html","22-plan-reunion.html","23-compte-rendu.html","24-calculateur-stock.html","25-calculateur-conversion.html","26-calculateur-cout-pub.html","27-generateur-slogan.html","28-plan-formation.html","29-checklist-voyage-pro.html","30-mini-crm.html","guide-cv-efficace.html","cv-signature-19.html","31-createur-cv.html","kit-gestion-entrepreneur.html"];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(APP_FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key.startsWith("smallbiz-tools-cache-") && key !== CACHE_NAME).map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;
  event.respondWith(fetch(event.request).then(response => {
    if (response && response.ok) {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
    }
    return response;
  }).catch(() => caches.match(event.request).then(cached => cached || (event.request.mode === "navigate" ? caches.match("./index.html") : undefined))));
});
