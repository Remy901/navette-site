#!/usr/bin/env python3
"""Génère les pages du site Navette (FR à la racine, EN dans en/) : python3 generer.py"""
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAIL = 'remylegrand901@gmail.com'

# Équivalences de pages entre langues
VERS_EN = {'index.html': 'index.html', 'assistance.html': 'support.html', 'confidentialite.html': 'privacy.html'}
VERS_FR = {v: k for k, v in VERS_EN.items()}


def page(lang, fich, titre, corps, desc):
    r = '../' if lang == 'en' else ''
    if lang == 'fr':
        liens = [('./', 'Accueil', 'index.html'), ('assistance.html', 'Assistance', 'assistance.html'),
                 ('confidentialite.html', 'Confidentialité', 'confidentialite.html'), ('en/' + VERS_EN[fich], 'EN', None)]
    else:
        liens = [('./', 'Home', 'index.html'), ('support.html', 'Support', 'support.html'),
                 ('privacy.html', 'Privacy', 'privacy.html'), ('../' + VERS_FR[fich], 'FR', None)]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if f == fich else ""}>{n}</a>' for h, n, f in liens)
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0A0418">
<link rel="icon" type="image/png" href="{r}favicon.png"><link rel="apple-touch-icon" href="{r}icon.png"><link rel="stylesheet" href="{r}style.css"></head>
<body><header><div class="wrap"><a class="brand" href="./"><img src="{r}icon.png" alt="">Navette</a><nav>{nav}</nav></div></header>
<main class="wrap">{corps}</main><footer>© 2026 Rémy Legrand · Navette</footer></body></html>
'''


fr_index = '''<div class="hero"><img src="icon.png" alt="Icône de Navette"><h1>Navette</h1><p>Votre téléphone Android, sur votre Mac.</p></div>
<div class="card"><p>Branchez votre téléphone Android au Mac avec un câble USB : ses photos, vidéos et téléchargements apparaissent dans Navette. Glissez des fichiers dans un sens ou dans l'autre, Colis s'occupe de la livraison.</p></div>
<h2>Ce que fait Navette</h2><ul><li>Parcourir le téléphone comme dans le Finder</li><li>Envoyer des fichiers du Mac vers le téléphone, et l'inverse</li><li>Aperçu rapide des photos et vidéos (barre d'espace)</li><li>Connexion par câble USB, ou en Wi-Fi avec le débogage USB activé</li><li>Installer une appli .apk en la glissant dans la fenêtre</li></ul>
<h2>Prix</h2><p>Vos 3 premiers transferts sont gratuits. Ensuite, un achat unique de 1,99 € débloque Navette pour toujours. Sans abonnement, sans publicité, sans compte.</p>'''
en_index = '''<div class="hero"><img src="../icon.png" alt="Navette icon"><h1>Navette</h1><p>Your Android phone, on your Mac.</p></div>
<div class="card"><p>Plug your Android phone into your Mac with a USB cable: its photos, videos and downloads show up in Navette. Drag files either way and Colis handles the delivery.</p></div>
<h2>What Navette does</h2><ul><li>Browse the phone just like in Finder</li><li>Send files from the Mac to the phone, and back</li><li>Quick Look for photos and videos (space bar)</li><li>USB cable connection, or Wi-Fi with USB debugging enabled</li><li>Install an .apk app by dragging it into the window</li></ul>
<h2>Price</h2><p>Your first 3 transfers are free. After that, a one-time purchase unlocks Navette forever. No subscription, no ads, no account.</p>'''
fr_conf = f'''<h1>Confidentialité</h1><p class="muted">Dernière mise à jour : 30 novembre 2026</p>
<div class="card"><p><strong>En résumé : Navette ne collecte aucune donnée.</strong> Pas de serveur, pas de compte, pas de publicité, pas de statistiques.</p></div>
<h2>Vos fichiers</h2><p>Les fichiers passent directement entre votre Mac et votre téléphone, par le câble USB ou par votre réseau Wi-Fi local. Ils ne sont envoyés à aucun serveur, ni chez nous, ni ailleurs.</p>
<h2>Données enregistrées sur votre Mac</h2><p>Navette garde uniquement ses réglages (sons, affichage), le nombre de transferts de l'essai gratuit et de petits aperçus d'images temporaires, sur votre Mac. Ils disparaissent si vous supprimez l'application.</p>
<h2>Achat</h2><p>L'achat intégré est traité par Apple. Nous ne recevons ni votre nom, ni vos coordonnées bancaires.</p>
<h2>Contact</h2><p>Une question ? Écrivez à <a href="mailto:{MAIL}">{MAIL}</a>.</p>'''
en_conf = f'''<h1>Privacy</h1><p class="muted">Last updated: November 30, 2026</p>
<div class="card"><p><strong>In short: Navette collects no data.</strong> No server, no account, no ads, no analytics.</p></div>
<h2>Your files</h2><p>Files go directly between your Mac and your phone, over the USB cable or your local Wi-Fi network. They are never sent to any server, ours or anyone else's.</p>
<h2>Data stored on your Mac</h2><p>Navette only keeps its settings (sounds, view), the free trial transfer count and small temporary image previews on your Mac. They are removed if you delete the app.</p>
<h2>Purchase</h2><p>The in-app purchase is handled by Apple. We never receive your name or payment details.</p>
<h2>Contact</h2><p>Questions? Write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>'''
fr_ass = f'''<h1>Assistance</h1>
<div class="card"><p>Un souci, une idée ? Écrivez à <a href="mailto:{MAIL}">{MAIL}</a>. Nous lisons chaque message.</p></div>
<h2>Le téléphone n'apparaît pas</h2><ul><li>Déverrouillez le téléphone.</li><li>Touchez la notification « Recharge via USB » et choisissez « Transfert de fichiers ».</li><li>Fermez Photos, Transfert d'images ou Android File Transfer, qui peuvent bloquer le téléphone.</li><li>Débranchez puis rebranchez, ou essayez un autre câble ou port USB.</li></ul>
<h2>Wi-Fi, installation d'APK, recherche</h2><p>Ces options demandent le débogage USB : Paramètres › À propos du téléphone › touchez 7 fois « Numéro de build », puis Options pour les développeurs › Débogage USB. Acceptez ensuite l'autorisation affichée sur le téléphone.</p>
<h2>Restaurer mon achat</h2><p>Lancez un transfert : dans la fenêtre de déblocage, choisissez « Restaurer mon achat » avec le même compte Apple.</p>'''
en_ass = f'''<h1>Support</h1>
<div class="card"><p>A problem or an idea? Write to <a href="mailto:{MAIL}">{MAIL}</a>. We read every message.</p></div>
<h2>The phone doesn't show up</h2><ul><li>Unlock the phone.</li><li>Tap the "Charging via USB" notification and choose "File transfer".</li><li>Quit Photos, Image Capture or Android File Transfer, which can lock the phone.</li><li>Unplug and plug again, or try another cable or USB port.</li></ul>
<h2>Wi-Fi, APK install, search</h2><p>These options need USB debugging: Settings › About phone › tap "Build number" 7 times, then Developer options › USB debugging. Then accept the prompt on the phone.</p>
<h2>Restore my purchase</h2><p>Start a transfer: in the unlock window, choose "Restore purchase" with the same Apple account.</p>'''

PAGES = [
    ('fr', 'index.html', 'Navette — votre Android sur votre Mac', fr_index, "Navette transfère vos fichiers entre votre Mac et votre téléphone Android."),
    ('fr', 'confidentialite.html', 'Confidentialité - Navette', fr_conf, "Politique de confidentialité de Navette : aucune donnée collectée."),
    ('fr', 'assistance.html', 'Assistance - Navette', fr_ass, "Aide et contact pour Navette."),
    ('en', 'index.html', 'Navette — your Android on your Mac', en_index, "Navette moves files between your Mac and your Android phone."),
    ('en', 'privacy.html', 'Privacy - Navette', en_conf, "Navette privacy policy: no data collected."),
    ('en', 'support.html', 'Support - Navette', en_ass, "Help and contact for Navette."),
]
os.makedirs('en', exist_ok=True)
for lang, f, titre, corps, desc in PAGES:
    open(('en/' if lang == 'en' else '') + f, 'w', encoding='utf-8').write(page(lang, f, titre, corps, desc))
    print(('en/' if lang == 'en' else '') + f)
