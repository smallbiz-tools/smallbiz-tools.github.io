# Plan de recette fonctionnelle — SmallBiz Tools

Version de travail — 30 décembre 2026  
Périmètre : 31 outils HTML autonomes, branche `finalisation-outils-cgv-dec-2026`.

Ce document est un protocole de test. Les cases ne sont pas cochées tant qu'un essai réel n'a pas été exécuté et observé. Le contrôle JavaScript statique et le workflow GitHub ne remplacent pas les essais dans un navigateur.

## Règles communes de validation

Pour chaque outil :
- ouvrir la page sur Android (Chrome) et sur ordinateur (Chrome ou Firefox) ;
- vérifier l'affichage à 320–390 px, l'absence de défilement horizontal et l'accès clavier ;
- essayer un cas normal, les champs vides, zéro, une valeur négative si elle n'a pas de sens, une très grande valeur et du texte inattendu ;
- vérifier que le résultat correspond à un calcul manuel indépendant ;
- vérifier les boutons, messages d'erreur, copie, impression et remise à zéro lorsqu'ils existent ;
- confirmer que les données saisies ne sont pas envoyées à un serveur si l'outil est présenté comme local ;
- noter navigateur, appareil, date, résultat, anomalie et capture éventuelle.

## Cas de recette par outil

| Fichier | Scénario nominal | Cas limites / contrôle attendu |
| --- | --- | --- |
| 01-budget-perso.html | Saisir plusieurs revenus et dépenses, vérifier le solde. | Valeurs vides, zéro, montants négatifs, décimales ; vérifier le signe et le total. |
| 02-prix-de-vente.html | Calculer un prix à partir d'un coût et d'une marge cible. | Marge à 0 %, proche de 100 % et égale/supérieure à 100 % ; bloquer les divisions impossibles et nommer clairement la marge sur prix de vente. |
| 03-convertisseur-tva.html | Convertir HT en TTC et TTC en HT avec un taux choisi. | Taux 0 %, décimales, montant nul ; vérifier l'arrondi au centime. |
| 04-calculateur-remise.html | Appliquer une remise à un prix initial. | Remise 0 %, 100 %, supérieure à 100 % ou négative ; refuser les taux incohérents. |
| 05-calculateur-marge.html | Calculer marge brute et taux à partir du prix et du coût. | Prix nul, coût supérieur au prix, décimales ; distinguer taux de marge et taux de marque. |
| 06-devis-express.html | Compléter émetteur, client, dates, ligne, quantité et TVA puis générer/imprimer. | Champs obligatoires absents, quantité/prix négatifs, date de validité passée ; vérifier HT/TVA/TTC et lisibilité imprimée. |
| 07-facture-simple.html | Créer un brouillon avec date, échéance, client, ligne et TVA. | Échéance antérieure, données manquantes, montants invalides ; vérifier le caractère brouillon et l'avertissement de conformité. |
| 08-relance-impaye.html | Générer une relance avec client, référence et montant. | Champ vide, montant nul, ton choisi ; vérifier qu'aucune pénalité ou échéance légale n'est inventée. |
| 09-generateur-bio.html | Générer une bio avec activité et spécialité. | Texte vide, caractères accentués et texte long ; vérifier que le résultat reste éditable et non trompeur. |
| 10-description-produit.html | Générer une fiche à partir des caractéristiques saisies. | Champs incomplets, texte long, caractères spéciaux ; vérifier qu'aucune caractéristique non fournie n'est inventée. |
| 11-post-reseaux.html | Générer un post avec objectif et plateforme. | Entrées vides, longueur importante ; vérifier la pertinence du format et l'absence de fausse preuve ou promesse. |
| 12-calendrier-contenu.html | Générer sept idées et vérifier leur différenciation. | Niche vide, thème très précis ; vérifier le nombre d'idées et l'absence de répétitions manifestes. |
| 13-email-commercial.html | Générer un email de prospection avec cible et offre. | Champs vides, texte long ; vérifier objet, personnalisation et absence d'affirmations non fournies. |
| 14-reponse-avis.html | Préparer une réponse à un avis positif ou négatif. | Avis vide ou agressif ; vérifier ton professionnel, absence de données personnelles et de réponse défensive. |
| 15-brief-logo.html | Structurer un brief à partir de marque, secteur et style. | Champs vides, contraintes contradictoires ; vérifier que les préférences saisies sont reprises fidèlement. |
| 16-checklist-lancement.html | Générer une checklist adaptée à une activité. | Activité vide ou atypique ; vérifier que les obligations variables sont signalées comme à vérifier. |
| 17-suivi-objectifs.html | Calculer la progression entre réalisé et objectif. | Objectif nul/négatif, réalisé supérieur à l'objectif ; vérifier pourcentage et affichage du dépassement. |
| 18-calculateur-temps.html | Convertir durée et tarif horaire en montant. | Durée nulle, décimales, durée élevée ; vérifier les unités et le calcul. |
| 19-calculateur-frais.html | Estimer un trajet à partir de distance et coût au kilomètre saisis. | Distance nulle, aller-retour, coût négatif ; préciser que le barème n'est pas déterminé automatiquement. |
| 20-comparateur-offres.html | Comparer deux propositions selon plusieurs montants/critères. | Critères incomplets, valeurs égales ; vérifier que le résultat ne masque pas les compromis non chiffrés. |
| 21-generateur-faq.html | Saisir plusieurs questions et leurs réponses, générer la FAQ. | Réponse vide, caractères HTML, doublons ; vérifier que le contenu final provient des réponses saisies. |
| 22-plan-reunion.html | Créer un ordre du jour avec objectif et durée. | Durée nulle, nombreux sujets ; vérifier cohérence et total des durées si affiché. |
| 23-compte-rendu.html | Saisir participants, décisions, actions et points en attente. | Sections vides, texte long ; vérifier que décisions et actions ne sont pas fusionnées ou inventées. |
| 24-calculateur-stock.html | Calculer le stock restant et comparer au seuil. | Sorties supérieures au stock, seuil nul, valeurs négatives ; refuser les stocks impossibles. |
| 25-calculateur-conversion.html | Calculer conversions à partir de visiteurs et conversions. | Visiteurs nuls, conversions supérieures aux visiteurs ; vérifier pourcentage et blocage des incohérences. |
| 26-calculateur-cout-pub.html | Calculer CPA et CPC à partir des dépenses, clics et conversions. | Clics/conversions nuls, conversions supérieures aux clics ; éviter toute division par zéro. |
| 27-generateur-slogan.html | Générer des pistes à partir de marque et positionnement. | Champs vides, caractères spéciaux ; présenter les résultats comme pistes à vérifier, pas comme slogans juridiquement disponibles. |
| 28-plan-formation.html | Construire un plan à partir du public et de l'objectif. | Durée absente, public imprécis ; vérifier progression, objectifs et activités cohérents. |
| 29-checklist-voyage-pro.html | Générer une checklist selon destination et durée. | Durée nulle, destination vide ; ne pas présenter les règles de voyage comme informations officielles à jour. |
| 30-mini-crm.html | Ajouter, modifier, rechercher, supprimer et exporter un contact de test. | Export CSV avec valeurs commençant par =, +, - et @ ; vérifier protection contre les formules, persistance locale et comportement si stockage indisponible. |
| 31-createur-cv.html | Saisir un profil, vérifier l'aperçu et imprimer en PDF. | Texte avec <, >, &, apostrophes et retours ; vérifier échappement, champs vides, mise en page A4 et absence d'informations inventées. |

## Contrôles transversaux avant fusion

- [ ] Le workflow « Vérification du site » termine avec succès.
- [ ] Les 31 outils ont été testés sur Android et ordinateur.
- [ ] Les calculs ont été recoupés avec des exemples calculés indépendamment.
- [ ] Le mini CRM a été testé avec export ouvert dans Excel et LibreOffice.
- [ ] L'impression PDF du CV, du devis et du brouillon de facture est lisible.
- [ ] Les liens internes du catalogue, des pages complémentaires et des retours fonctionnent.
- [ ] Le cache hors ligne est actualisé après une nouvelle version et ne sert pas une ancienne page.
- [ ] Les avertissements, limites et mentions « brouillon » restent visibles.
- [ ] Les documents commerciaux ne sont ni publiés ni reliés au paiement tant que les données réelles et le parcours ne sont pas finalisés.

## Registre d'anomalies

| Date | Outil / page | Appareil et navigateur | Étapes de reproduction | Résultat attendu | Résultat observé | Gravité | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| À renseigner après essai | | | | | | | |

## Décision de sortie

Une page est considérée comme testée uniquement après un essai manuel documenté. La présence du fichier, la syntaxe JavaScript valide ou le succès du workflow ne suffisent pas à la qualifier de fonctionnellement validée.
