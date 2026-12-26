#!/usr/bin/env python3
"""Démonstration du lien d'amitié entre IA (prototype, bibliothèque standard).

Lancer : python3 prototype/demo.py
Personas neutres : Personne A et Personne B.
"""

from datetime import datetime, timedelta

from friendship_link import (
    PARTY_A,
    PARTY_B,
    Category,
    FriendshipLink,
    RelationshipContext,
    Tier,
    TIER_LABELS_FR,
    Visibility,
)

NOW = datetime(2026, 6, 1, 9, 0)  # date fixe pour une démo reproductible


def titre(texte: str) -> None:
    print("\n" + "=" * 72)
    print(texte)
    print("=" * 72)


def montrer(qui: str, resultat) -> None:
    print(f"  {qui} reçoit : {resultat.message}")
    for item in resultat.items:
        print(f"    - {item.text}")


def main() -> None:
    print("AI Friendship Link — démonstration du prototype")
    print("Idée issue d'un consensus issu d'une discussion à deux entre Dany et Grok (Carina).")

    # Personne A classe Personne B comme Proche ; Personne B classe Personne A comme Ami.
    link = FriendshipLink(
        tier_a=Tier.CLOSE,
        tier_b=Tier.FRIEND,
        context_a=RelationshipContext.FRIEND,
        context_b=RelationshipContext.FRIEND,
    )

    # Données de Personne B (jardin secret séparé des faits partageables).
    link.keep_in_secret_garden(PARTY_B, "Note strictement privée de Personne B : SURPRISE-CADEAU-B")
    link.keep_in_secret_garden(PARTY_A, "Note strictement privée de Personne A : SECRET-A")
    link.add_shareable_fact(
        PARTY_B, Category.HEALTH_ACCESSIBILITY,
        "Personne B suit un traitement et préfère les rencontres courtes, l'après-midi.",
        summary="Personne B préfère en ce moment des rencontres courtes, l'après-midi.",
        min_tier=Tier.FRIEND, visibility=Visibility.SUMMARY_ONLY,
    )
    link.add_shareable_fact(
        PARTY_B, Category.LIFE_UPDATES,
        "Personne B est en convalescence pour quelques semaines.",
        min_tier=Tier.ACQUAINTANCE, expires_at=NOW - timedelta(days=1),  # déjà expirée
    )
    link.add_shareable_fact(
        PARTY_B, Category.LIFE_UPDATES,
        "Commérage non constructif au sujet d'une tierce personne.",
        min_tier=Tier.ACQUAINTANCE, constructive=False, gossip=True,
    )
    link.add_shareable_fact(
        PARTY_B, Category.LOGISTICS,
        "Personne B est joignable en soirée cette semaine.",
        min_tier=Tier.CLOSE,  # réservé au palier Proche : ne passera pas
    )
    link.add_shareable_fact(
        PARTY_A, Category.LIFE_UPDATES,
        "Personne A a commencé un nouveau projet cette semaine.",
        min_tier=Tier.FRIEND,
    )

    titre("1. Avant le double accord : rien ne circule")
    montrer("Personne A", link.query(PARTY_A, now=NOW))
    link.accept(PARTY_A)
    print("  Personne A accepte le lien. Personne B ne l'a pas encore accepté.")
    montrer("Personne A", link.query(PARTY_A, now=NOW))
    montrer("Personne B", link.query(PARTY_B, now=NOW))

    titre("2. Les deux acceptent : alignement discret des paliers")
    link.accept(PARTY_B)
    print("  Les deux personnes ont accepté. Le lien est actif.")
    print(f"  [vue interne du moteur] palier effectif = {TIER_LABELS_FR[link.effective_tier()]}")
    print("  Cette valeur n'est montrée à aucune des deux personnes ; chacune ne voit que son propre choix :")
    print(f"    réglages de Personne A : mon palier = {TIER_LABELS_FR[link.own_settings(PARTY_A)['my_tier']]}")
    print(f"    réglages de Personne B : mon palier = {TIER_LABELS_FR[link.own_settings(PARTY_B)['my_tier']]}")

    titre("3. Constance multi-canaux : suggestion seulement")
    for canal in ("ai_conversations", "direct_messages", "x"):
        link.authorize_channel(PARTY_A, canal)
    # Facebook n'est pas autorisé : le signal est refusé.
    refuse = link.record_signal(PARTY_A, "facebook", 12, 12, 30)
    print(f"  Signal Facebook (non autorisé) enregistré ? {'oui' if refuse else 'non'}")
    link.record_signal(PARTY_A, "ai_conversations", 12, 10, 14)
    link.record_signal(PARTY_A, "direct_messages", 12, 11, 16)
    link.record_signal(PARTY_A, "x", 12, 9, 12)
    suggestion = link.suggest_tier(PARTY_A)
    print(f"  Canaux utilisés : {', '.join(suggestion.channels_used)}")
    print(f"  Score de constance (privé) : {suggestion.score}")
    print(f"  {suggestion.message}")
    print(f"  Palier de Personne A après la suggestion (inchangé) : "
          f"{TIER_LABELS_FR[link.own_settings(PARTY_A)['my_tier']]}")

    titre("4. Partage avec tact, jardin secret, expiration et filtre")
    resultat = link.query(PARTY_A, now=NOW)
    montrer("Personne A", resultat)
    print("  - Le jardin secret n'apparaît pas et n'est jamais évoqué.")
    print("  - La nouvelle temporaire expirée est retenue automatiquement.")
    print("  - Le commérage est bloqué par le filtre de saine amitié.")
    print("  - Le fait de santé est transmis en résumé seulement.")
    print("  - Le fait réservé au palier Proche ne passe pas (alignement sur Ami).")
    montrer("Personne B", link.query(PARTY_B, now=NOW))

    titre("5. Découverte en double aveugle de ce qui unit")
    for interet in ("randonnée", "jeux de stratégie", "cuisine"):
        link.authorize_interest(PARTY_A, interet)
    for interet in ("Randonnée", "jeux de stratégie", "photographie"):
        link.authorize_interest(PARTY_B, interet)
    commun = link.common_ground(now=NOW)
    print(f"  {commun.message}")
    for point in commun.shared:
        print(f"    - {point}")
    print("  Les intérêts propres à une seule personne restent invisibles.")

    titre("6. Journal d'accès en langage clair (propriétaire seulement)")
    print("  Journal de Personne B :")
    for ligne in link.access_log(PARTY_B):
        print(f"    {ligne}")
    print("  Journal de Personne A :")
    for ligne in link.access_log(PARTY_A):
        print(f"    {ligne}")

    titre("7. Révocation immédiate")
    avis = link.revoke(PARTY_B)
    print(f"  {avis}")
    montrer("Personne A", link.query(PARTY_A, now=NOW))
    montrer("Personne B", link.query(PARTY_B, now=NOW))
    print(f"  Points communs après révocation : {link.common_ground(now=NOW).message}")


if __name__ == "__main__":
    main()
