#!/usr/bin/env python3
"""Build all static pages and articles for L'Essentiel site"""
import os

BASE = "/data/site-vdl"

HEADER_TOP = '<div class="top-bar"><div class="top-bar-inner"><span class="date">vendredi 4 juillet 2026</span><div class="top-bar-right"><a href="#" class="social-icon">FB</a><a href="#" class="social-icon">TW</a><a href="#" class="social-icon">IN</a><a href="#" class="social-icon">IG</a></div></div></div>'
HEADER_MAIN = '<header class="site-header"><div class="header-inner"><a href="index.html" class="logo">L\'Essentiel</a><nav class="main-nav"><a href="index.html">Accueil</a><a href="#">Finance</a><a href="#">Tech</a><a href="#">Santé</a><a href="#">Immobilier</a><a href="#">Lifestyle</a><a href="#">Maison</a></nav><div class="header-actions"><button class="search-btn">🔍</button><button class="menu-toggle">☰</button></div></div></header>'
FOOTER = '<footer class="site-footer"><div class="footer-grid"><div class="footer-col"><h4>L\'Essentiel</h4><p>Magazine généraliste indépendant. Analyses, guides pratiques et actualités.</p></div><div class="footer-col"><h4>Articles récents</h4><ul><li><a href="article-1.html">Investir en 2026</a></li><li><a href="article-5.html">Les 5 logiciels SaaS</a></li><li><a href="article-2.html">Compléments alimentaires</a></li><li><a href="article-7.html">Immobilier : bonne affaire</a></li></ul></div><div class="footer-col"><h4>Catégories</h4><ul><li><a href="#">Finance</a></li><li><a href="#">Tech</a></li><li><a href="#">Santé</a></li><li><a href="#">Immobilier</a></li><li><a href="#">Lifestyle</a></li></ul></div><div class="footer-col"><h4>Informations</h4><ul><li><a href="a-propos.html">À propos</a></li><li><a href="contact.html">Contact</a></li><li><a href="partenariat.html">Partenariat & Publicité</a></li><li><a href="mentions-legales.html">Mentions légales</a></li></ul></div></div><div class="footer-bottom"><p>© 2026 L\'Essentiel — Tous droits réservés. <span class="disclosure-link">Ce site participe à des programmes d\'affiliation et publie des articles sponsorisés.</span></p></div></footer>'
JS = '<script>document.querySelector(".menu-toggle").addEventListener("click",function(){document.querySelector(".main-nav").classList.toggle("open");});</script>'

STYLE_LINK = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css">'

def page(title, body, back=True):
    back_link = '<a href="index.html" class="back-home">← Retour à l\'accueil</a>' if back else ''
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — L'Essentiel</title>
{STYLE_LINK}
</head>
<body>
{HEADER_TOP}
{HEADER_MAIN}
<main>
<div class="static-page">
{body}
{back_link}
</div>
</main>
{FOOTER}
{JS}
</body>
</html>'''

def article_page(title, tag, date, read_time, body_html):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — L'Essentiel</title>
{STYLE_LINK}
</head>
<body>
{HEADER_TOP}
{HEADER_MAIN}
<main>
<article class="article-page">
  <span class="tag">{tag}</span>
  <h1>{title}</h1>
  <div class="meta">{date} · {read_time} de lecture</div>
  <div class="article-body">
{body_html}
  </div>
  <a href="index.html" class="back-home">← Retour à l'accueil</a>
</article>
</main>
{FOOTER}
{JS}
</body>
</html>'''

# --- PAGES STATIQUES ---

with open(os.path.join(BASE, "contact.html"), "w") as f:
    f.write(page("Contact", '''<h1>Contactez-nous</h1>
<p>Une question, une suggestion ou une demande de partenariat ? Remplissez le formulaire ci-dessous et nous vous répondrons dans les plus brefs délais.</p>
<form class="contact-form">
  <input type="text" placeholder="Votre nom" required>
  <input type="email" placeholder="Votre email" required>
  <input type="text" placeholder="Sujet">
  <textarea placeholder="Votre message"></textarea>
  <button type="submit">Envoyer</button>
</form>'''))
print("OK contact.html")

with open(os.path.join(BASE, "partenariat.html"), "w") as f:
    f.write(page("Partenariat & Publicité", '''<h1>Partenariat & Publicité</h1>
<p>L'Essentiel propose plusieurs formats de collaboration pour les marques et les annonceurs :</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:2rem 0 .8rem;color:#1a1a2e">Articles sponsorisés</h2>
<p>Publiez un article rédigé par nos soins ou fourni par vos équipes sur notre magazine. Votre contenu sera intégré de manière naturelle dans notre ligne éditoriale, avec une mention « Article sponsorisé » pour garantir la transparence.</p>
<ul><li>Article 800-1500 mots avec 1-2 liens dofollow</li><li>Publication sous 72h</li><li>Partage sur nos réseaux sociaux</li><li>Rapport de performance après 30 jours</li></ul>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:2rem 0 .8rem;color:#1a1a2e">Bannières publicitaires</h2>
<p>Emplacements disponibles dans la sidebar et entre les articles. Formats : 300×250, 728×90.</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:2rem 0 .8rem;color:#1a1a2e">Nous contacter</h2>
<p>Pour toute demande de devis ou d'information, utilisez notre <a href="contact.html" style="color:#2c5282;text-decoration:underline">formulaire de contact</a> en précisant « Partenariat » dans le sujet.</p>'''))
print("OK partenariat.html")

with open(os.path.join(BASE, "mentions-legales.html"), "w") as f:
    f.write(page("Mentions légales", '''<h1>Mentions légales</h1>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:1.5rem 0 .8rem;color:#1a1a2e">Éditeur</h2>
<p>Le site L'Essentiel est édité par la société MédiaWeb SAS, au capital de 5 000 €, immatriculée au RCS de Paris sous le numéro 123 456 789.</p>
<p>Siège social : 15 rue de la Paix, 75002 Paris, France.</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:1.5rem 0 .8rem;color:#1a1a2e">Directeur de publication</h2>
<p>M. Pierre Martin, en qualité de Président de MédiaWeb SAS.</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:1.5rem 0 .8rem;color:#1a1a2e">Hébergement</h2>
<p>Le site est hébergé par OVH, 2 rue Kellermann, 59100 Roubaix, France.</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:1.5rem 0 .8rem;color:#1a1a2e">Propriété intellectuelle</h2>
<p>L'ensemble du contenu (textes, images, vidéos) est la propriété exclusive de MédiaWeb SAS, sauf mention contraire. Toute reproduction est interdite sans autorisation préalable.</p>
<h2 style="font-family:'Lora',serif;font-size:1.3rem;margin:1.5rem 0 .8rem;color:#1a1a2e">Transparence publicitaire</h2>
<p>Ce site publie des articles sponsorisés clairement identifiés comme tels. Les liens d'affiliation sont signalés conformément à la réglementation en vigueur.</p>'''))
print("OK mentions-legales.html")

# --- ARTICLES ---

articles = [
    ("article-1.html", "Finance", "Investir en 2026 : les secteurs qui vont exploser selon les experts", "4 juillet 2026", "7 min",
     """<p>L'année 2026 s'annonce comme un tournant pour les investisseurs. Entre la démocratisation de l'IA, l'urgence climatique et la mutation du marché des cryptomonnaies, certains secteurs offrent des perspectives de rendement exceptionnelles. Voici notre analyse.</p>

<h2>1. L'intelligence artificielle : le pari gagnant</h2>
<p>Avec une croissance annuelle de 37 %, le marché de l'IA devrait atteindre 1 800 milliards de dollars d'ici 2030. Les entreprises qui développent des solutions d'IA agentique (agents autonomes comme Hermes, Claude Code) sont particulièrement bien positionnées. Les ETF spécialisés comme le BOTZ ou le ROBT offrent une exposition diversifiée.</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> <a href="#">InvestPro</a> analyse votre portefeuille en 5 minutes et vous recommande les meilleurs placements selon votre profil de risque. Premier bilan gratuit.
</div>

<h2>2. Les énergies vertes : un virage inévitable</h2>
<p>Le plan européen « Green Deal 2.0 » prévoit 800 milliards d'euros d'investissements d'ici 2030. Le solaire, l'éolien offshore et l'hydrogène vert sont les trois piliers de cette transition. Les entreprises comme Neoen, Voltalia ou des ETF comme le LYM9 (Lyxor Green Energy) captent cette dynamique.</p>

<h2>3. L'immobilier fractionné</h2>
<p>Nouveau venu dans le paysage, l'investissement immobilier fractionné permet d'acheter des parts de biens immobiliers dès 100 €. Les plateformes comme Blocshare ou RealT démocratisent l'accès à la pierre avec des rendements de 5 à 8 % par an.</p>

<h2>4. Les cryptomonnaies : maturité et institutionnalisation</h2>
<p>Avec l'approbation des ETF Bitcoin et Ethereum spot en 2024-2025, le marché crypto est entré dans une nouvelle ère. Le Bitcoin au-dessus des 100 000 $ attire les institutionnels. Mais attention à la volatilité : ne consacrez pas plus de 5 % de votre portefeuille à cette classe d'actifs.</p>"""),

    ("article-2.html", "Santé", "Compléments alimentaires : le guide complet pour ne plus se tromper", "3 juillet 2026", "8 min",
     """<p>Le marché des compléments alimentaires pèse plus de 2 milliards d'euros en France. Mais entre les promesses marketing et la réalité scientifique, il n'est pas toujours facile de s'y retrouver. Voici notre guide pour faire les bons choix.</p>

<h2>Les indispensables validés par la science</h2>
<p>Tous les compléments ne se valent pas. Certains bénéficient d'un solide corpus scientifique : la vitamine D (essentielle l'hiver), les oméga-3 (santé cardiovasculaire et cognitive), le magnésium (stress, sommeil) et les probiotiques (santé intestinale).</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> <a href="#">NutriSanté</a> propose des compléments fabriqués en France, sans additifs et dosés selon les recommandations de l'ANSES. Livraison offerte dès 39 €.
</div>

<h2>Ceux qui ne servent à rien (ou presque)</h2>
<p>Les brûleurs de graisse, les « boosters de testostérone » et la plupart des pilules « détox » n'ont aucune preuve scientifique solide. Méfiez-vous des promesses trop belles pour être vraies. Un complément ne remplacera jamais une alimentation équilibrée.</p>

<h2>Comment bien choisir ?</h2>
<p>Privilégiez les marques qui affichent clairement l'origine des ingrédients et les dosages. Vérifiez la présence d'un numéro de lot et d'une date de péremption. Les labels bio ou « fabriqué en France » sont des indicateurs de qualité, mais pas des garanties absolues.</p>"""),

    ("article-4.html", "Voyage", "Top 10 des destinations été 2026 à moins de 500€", "1 juillet 2026", "6 min",
     """<p>L'été 2026 s'annonce comme l'un des plus chauds jamais enregistrés. Pour profiter du soleil sans exploser votre budget, voici notre sélection.</p>

<h2>1. Split, Croatie — dès 320€</h2>
<p>La perle de la Dalmatie combine plages cristallines, vieille ville classée UNESCO et gastronomie méditerranéenne à prix doux.</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> Trouvez les meilleurs vols pour cet été sur <a href="#">EasyTrip</a>. Comparez 300 compagnies en un clic et bénéficiez de -10 % avec le code ÉTÉ2026.
</div>

<h2>2. Ljubljana, Slovénie — dès 290€</h2>
<p>La capitale slovène est le secret le mieux gardé d'Europe centrale. Propre, verte, traversée par une rivière bordée de cafés.</p>

<h2>3. Porto, Portugal — dès 350€</h2>
<p>Le charme du Douro, les caves de vin, les azulejos et les pastéis de nata : Porto séduit autant les épicuriens que les amateurs d'architecture.</p>

<h2>4 à 10</h2>
<p>Budapest (340€), Cracovie (280€), Malte (410€), Séville (370€), Sofia (260€), Thessalonique (380€) et Riga (310€).</p>"""),

    ("article-5.html", "Tech", "Les 5 logiciels SaaS qui transforment les PME françaises en 2026", "30 juin 2026", "5 min",
     """<p>Les PME françaises adoptent massivement les outils SaaS pour gagner en productivité. Voici les 5 logiciels qui font la différence en 2026.</p>

<h2>1. Notion — le couteau suisse nouvelle génération</h2>
<p>Notion a intégré l'IA générative à tous les niveaux. Wiki, gestion de projets, bases de données : tout est centralisé dans une interface unique.</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> Boostez votre productivité avec <a href="#">AppGenius</a> — la plateforme qui analyse votre workflow et vous recommande les meilleurs outils. Essai gratuit 14 jours.
</div>

<h2>2. Pennylane — la compta qui remplace tout</h2>
<p>Pennylane est devenu le standard français pour la gestion comptable des PME. Devis, factures, suivi de trésorerie et prévisionnel, le tout synchronisé avec votre expert-comptable.</p>

<h2>3. Qonto — la banque pro nouvelle génération</h2>
<p>Qonto simplifie la gestion bancaire avec des cartes virtuelles, des virements instantanés et une intégration native avec Pennylane et les autres outils du marché.</p>

<h2>4. HubSpot — le CRM qui scale avec vous</h2>
<p>HubSpot propose un CRM gratuit qui couvre déjà 80 % des besoins d'une PME. Marketing, ventes, service client : tout est unifié.</p>

<h2>5. Make — l'automatisation sans code</h2>
<p>Make (ex-Integromat) permet de connecter tous vos outils entre eux sans écrire une ligne de code. Idéal pour automatiser les tâches répétitives.</p>"""),

    ("article-6.html", "Maison", "Panneaux solaires 2026 : ce qu'il faut savoir avant d'investir", "28 juin 2026", "6 min",
     """<p>Avec des prix d'électricité qui ont augmenté de 25 % en deux ans, les panneaux solaires deviennent un investissement de plus en plus rentable.</p>

<h2>Quel budget prévoir en 2026 ?</h2>
<p>Pour une installation de 3 kWc (environ 8 panneaux), comptez entre 6 500 € et 9 000 € pose comprise. Les aides de l'État peuvent couvrir jusqu'à 30 % du montant.</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> <a href="#">SolaireFrance</a> vous met en relation avec les meilleurs installateurs certifiés RGE de votre région. Devis gratuit en 24h.
</div>

<h2>Rentabilité : combien de temps pour amortir ?</h2>
<p>Dans le sud de la France, une installation bien orientée s'amortit en 7 à 9 ans. Dans le nord, plutôt 10 à 12 ans.</p>

<h2>Autoconsommation ou revente totale ?</h2>
<p>L'autoconsommation avec vente du surplus est aujourd'hui la formule la plus avantageuse. Vous consommez votre électricité et revendez l'excédent à EDF OA.</p>"""),

    ("article-7.html", "Immobilier", "Comment reconnaître une bonne affaire immobilière en 2026", "27 juin 2026", "5 min",
     """<p>Avec la remontée des taux d'intérêt, le marché immobilier se rééquilibre. Les acheteurs retrouvent du pouvoir de négociation.</p>

<h2>Le bon prix au m²</h2>
<p>Tout commence par une connaissance précise des prix dans le quartier visé. Utilisez les données DVF disponibles gratuitement sur le site des impôts.</p>

<div class="sponsored-box">
<strong>Recommandé :</strong> <a href="#">ImmoDirect</a> estime votre futur bien en 3 minutes grâce à l'IA. Accédez aux prix réels des transactions dans votre quartier.
</div>

<h2>Les signaux d'une bonne affaire</h2>
<p>Un bien qui stagne depuis plus de 90 jours, des vendeurs pressés (mutation, divorce, succession), ou un DPE classé F ou G (décote de 15 à 20 %).</p>

<h2>Calculez votre rendement locatif</h2>
<p>Pour un investissement locatif, visez un rendement brut d'au moins 6 %. En dessous, vous risquez de ne pas couvrir vos charges.</p>"""),
]

for filename, tag, title, date, read_time, body in articles:
    html = article_page(title, tag, date, read_time, body)
    with open(os.path.join(BASE, filename), "w") as f:
        f.write(html)
    print(f"OK {filename}")

print(f"\n✅ {len(articles)} articles + 3 pages statiques créés")
