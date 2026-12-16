"""Palier · python construit.py [--sans-captures]"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path.home() / '.claude/skills/mise-en-page/web/site'))

import site_web as site
from illus_hero import hero, hero_mobile, relais, relais_mobile
from illus_cle import avant, apres
from illus_fuite import email, precisions, plombier, creneau
from illus_decisions import quittance, devis


class Palier(site.Site):
    def page(self):
        # Le kit mesure chaque illustration visible avec ResizeObserver.
        # Le parent masqué ne réserve aucune place, même au changement de format.
        css = """
        .page { --espace:120px }
        .h3, .pied__titre, .entete p { text-wrap:balance }
        #relais { overflow-x:clip }
        .relais__scene { padding-block:56px }
        .relais__mobile { display:none; max-width:380px; margin-inline:auto }
        @media (width < 760px) {
            .relais__large { display:none }
            .relais__mobile { display:block }
            .relais__scene { padding-block:32px }
        }
        @media (max-width:600px) {
            #fuite .et__onglet { flex-direction:column; padding:0 2px; height:70px;
                gap:5px; font-size:clamp(13px,3.6vw,15px); white-space:nowrap }
            #appel .entete { padding-inline:0; min-width:0 }
        }
        @media (max-width:369px) {
            #fuite .et__panneau .h3 { font-size:clamp(24px,7.5vw,28px) }
            #appel .h2 { font-size:30px }
            #fuite .et__onglets { grid-template-columns:repeat(2,1fr) }
            #fuite .et__onglet { flex-direction:row; height:54px; font-size:15px }
            #fuite .et__onglet:nth-child(3) { border-left:0 }
            #fuite .et__onglet:nth-child(n+3) { border-top:1px solid var(--trait) }
        }
        """
        html = super().page().replace('</head>', f'<style>{css}</style></head>', 1)
        # « e-mail » ne se coupe jamais au trait d'union (texte visible seulement, pas les attributs)
        return re.sub(r'>[^<>]*\be-mail[^<>]*<', lambda m: m[0].replace('e-mail', 'e\u2011mail'), html)


# Les mots liés restent dans le même groupe pendant l'animation des lettres.
s = Palier('Palier', logo='logo.svg', cta=('Contacter Palier', '#appel'),
           titre_page='Palier | Agent IA pour la gestion locative',
           description='Palier reçoit les demandes de vos locataires par e-mail et sur WhatsApp, contacte vos artisans et vous demande votre accord si un devis dépasse votre limite.')

incidents = [('Clé perdue', '#cle'), ('Fuite d’eau', '#fuite')]
gestion = [('Quittances et devis', '#decisions'), ('Questions', '#questions')]
s.nav(incidents + gestion, forme='souligne')
s.hero('Vos locataires savent où en est leur demande.',
       'Par e-mail ou sur WhatsApp, Palier pose les questions utiles, contacte votre artisan et tient le locataire au courant.',
       badge='Agent IA de gestion locative', secondaire=('Voir un exemple', '#fuite'),
       illustration=hero(), illustration_mobile=hero_mobile())

bande = '<div class="bande" aria-hidden="true"></div>'
s.html('<section class="grille-section" id="relais">'
       + s._entete('DU LOCATAIRE À L’ARTISAN', 'Vous n’êtes plus au milieu',
                   'Vos locataires écrivent par e-mail ou sur WhatsApp. Palier pose les questions utiles, puis contacte l’artisan que vous avez choisi.')
       + bande + '<div class="c relais__scene" data-anim>'
       + s._illu(relais(), 'relais__large')
       + s._illu(relais_mobile(), 'relais__mobile')
       + '</div>' + bande + '</section>')

s.avant_apres('cle', 'Qui prévient le serrurier ?', surtitre='CLÉ PERDUE',
    texte='Votre locataire a perdu sa clé et ne peut plus rentrer.',
    avant=dict(etiquette='Sans Palier', icone='chat-bubble-left-right',
               titre='Le locataire vous relance', illustration=avant(),
               texte='Vous venez d’écrire au serrurier. Le locataire vous demande si vous avez pu le joindre.'),
    apres=dict(etiquette='Avec Palier', icone='key',
               titre='Le locataire est informé', illustration=apres(),
               texte='Palier contacte le serrurier que vous avez choisi et le fait savoir au locataire.'))

s.etapes('fuite', '« Ça coule sous l’évier. »', [
    dict(onglet='E-mail', icone='envelope', titre='Le premier message', illustration=email(),
         texte='Le locataire signale une fuite dans la cuisine. Palier reçoit son e-mail.'),
    dict(onglet='Précisions', icone='chat-bubble-left-right', titre='D’où vient l’eau ?', illustration=precisions(),
         texte='Palier demande à quel endroit l’eau coule. Le locataire précise que le siphon goutte.'),
    dict(onglet='Plombier', icone='wrench', titre='Votre plombier est prévenu', illustration=plombier(),
         texte='Palier contacte le plombier que vous avez choisi et lui indique où se trouve la fuite.'),
    dict(onglet='Créneau', icone='calendar-days', titre='Un créneau proposé', illustration=creneau(),
         texte='Palier propose un créneau au locataire pour le passage du plombier.')],
    surtitre='FUITE D’EAU', texte='Voici comment Palier passe de ce premier e-mail à une proposition de passage.',
    auto=7, barre='bas')

s.bento('decisions', 'Quand faut-il votre accord ?', surtitre='VOTRE RÔLE', cases=[
    dict(etiquette='QUITTANCE', icone='document-text', titre='Une réponse préparée', illustration=quittance(),
         texte='Un locataire demande sa quittance de loyer par e-mail. Palier prépare votre réponse.'),
    dict(etiquette='DEVIS', icone='document-currency-euro', titre='À vous de décider', illustration=devis(),
         texte='Si le devis dépasse le montant que vous avez fixé, Palier vous demande votre accord.')])

s.faq('questions', 'Vos questions sur Palier', surtitre='EN PRATIQUE', questions=[
    ('Je gère mes logements sans agence. Puis-je utiliser Palier ?',
     'Oui. Palier s’adresse aux propriétaires qui gèrent plusieurs logements et aux petites agences de gestion locative.'),
    ('Comment mes locataires peuvent-ils écrire à Palier ?',
     'Ils peuvent envoyer un e-mail ou un message sur WhatsApp.'),
    ('Et si le locataire dit juste « ça ne marche plus » ?',
     'Palier lui demande ce qui ne fonctionne plus. Pour une chaudière, il peut par exemple demander si le locataire a encore de l’eau chaude.'),
    ('Puis-je garder mes artisans habituels ?',
     'Oui. C’est vous qui choisissez l’artisan que Palier contacte.'),
    ('Que reçoit le locataire après la prise de contact ?',
     'Palier le tient au courant des démarches et lui propose un créneau de passage.'),
    ('Qui fixe le montant au-delà duquel mon accord est nécessaire ?',
     'Vous fixez ce montant. Si un devis le dépasse, Palier vous le soumet pour accord.')])

s.appel('Quelle demande revient le plus ?', surtitre='CONTACT',
        texte='Parlez-nous des messages que vous recevez de vos locataires et des échanges que vous aimeriez déléguer.')
s.pied(titre='Vos artisans, vos décisions.',
       description='L’agent IA des petites agences de gestion locative et des propriétaires de plusieurs logements.',
       colonnes={'Incidents': incidents, 'Gestion': gestion,
                 'Palier': [('Accueil', '#haut'), ('Contact', '#appel')]},
       mentions=[], copyright='© Palier', bouton=False)

if __name__ == '__main__':
    s.ecrire('index.html')
    if '--sans-captures' not in sys.argv:
        s.captures('captures')
    print(s.verifier())
