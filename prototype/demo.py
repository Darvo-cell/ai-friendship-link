#!/usr/bin/env python3
"""Démonstration du lien d'amitié entre IA (prototype, bibliothèque standard).

Lancer : python3 prototype/demo.py
Personas neutres : Personne A et Personne B.

Principe illustré : tout est intuitif. Personne n'ouvre de menu de réglages ;
ce sont l'intention naturelle et la constance dans le temps qui démontrent le
niveau du lien. Le contrôle manuel et la révocation restent disponibles.
"""

from datetime import datetime, timedelta

from friendship_link import (
    PARTY_A,
    PARTY_B,
    Category,
    FriendshipLink,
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


def paliers(link: FriendshipLink) -> None:
    """Vue interne du moteur, pour la démonstration seulement : ces valeurs ne
    sont jamais montrées à l'autre personne."""
    a = TIER_LABELS_FR[link.own_settings(PARTY_A)["my_tier"]]
    b = TIER_LABELS_FR[link.own_settings(PARTY_B)["my_tier"]]
    print(f"  [vue interne] palier vivant de A : {a} · de B : {b} · "
          f"palier effectif (le plus bas) : {TIER_LABELS_FR[link.effective_tier()]}")


def main() -> None:
    print("AI Friendship Link — démonstration du prototype")
    print("Idée issue d'un consensus issu d'une discussion à deux entre Dany et Grok (Carina).")
    print("Tout est intuitif : personne n'a à régler de paramètres ; l'intention et la constance démontrent le lien.")

    # Aucun palier n'est fourni : le mode intuitif est le mode par défaut.
    link = FriendshipLink()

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
        min_tier=Tier.CLOSE,  # réservé au palier Proche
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

    titre("2. Les deux acceptent, sans rien régler")
    link.accept(PARTY_B)
    print("  Les deux personnes ont accepté. Aucun palier n'a été choisi, aucun paramètre touché.")
    print(f"  Mode intuitif pour A : {link.is_intuitive(PARTY_A)} · pour B : {link.is_intuitive(PARTY_B)}")
    paliers(link)
    print("  Le lien commence prudemment ; il évoluera avec l'intention et la constance.")
    montrer("Personne A", link.query(PARTY_A, now=NOW))

    titre("3. L'intention et la constance font évoluer le lien naturellement")
    # Intentions naturelles observées dans les conversations avec leur propre IA.
    for chaleur in (0.85, 0.9, 0.8):
        link.observe_intention(PARTY_A, chaleur)
    for chaleur in (0.6, 0.5, 0.55):
        link.observe_intention(PARTY_B, chaleur)
    # Constance : compteurs légers sur les canaux que chaque personne a autorisés.
    for canal in ("ai_conversations", "direct_messages", "x"):
        link.authorize_channel(PARTY_A, canal)
        link.authorize_channel(PARTY_B, canal)
    refuse = link.record_signal(PARTY_A, "facebook", 12, 12, 30)
    print(f"  Signal Facebook (non autorisé) enregistré ? {'oui' if refuse else 'non'}")
    for canal, actif, echanges in (("ai_conversations", 11, 15), ("direct_messages", 12, 16), ("x", 10, 12)):
        link.record_signal(PARTY_A, canal, 12, actif, echanges)
    for canal, actif, echanges in (("ai_conversations", 6, 5), ("direct_messages", 5, 4), ("x", 4, 3)):
        link.record_signal(PARTY_B, canal, 12, actif, echanges)
    print(f"  Personne A — intention : {link.intention_score(PARTY_A)} · constance : {link.consistency_score(PARTY_A)}")
    print(f"  Personne B — intention : {link.intention_score(PARTY_B)} · constance : {link.consistency_score(PARTY_B)}")
    paliers(link)
    print("  Personne n'a ouvert de réglages : le lien a évolué tout seul, et s'aligne discrètement sur le plus bas.")

    titre("4. Partage avec tact, jardin secret, expiration et filtre")
    resultat = link.query(PARTY_A, now=NOW)
    montrer("Personne A", resultat)
    print("  - Le jardin secret n'apparaît pas et n'est jamais évoqué.")
    print("  - La nouvelle temporaire expirée est retenue automatiquement.")
    print("  - Le commérage est bloqué par le filtre de saine amitié.")
    print("  - Le fait de santé est transmis en résumé seulement.")
    print("  - Le fait réservé au palier Proche ne passe pas (alignement sur le palier de B).")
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

    titre("6. Contrôle manuel facultatif (jamais obligatoire)")
    link.lock_tier(PARTY_B, Tier.ACQUAINTANCE)
    print("  Personne B choisit, si elle le souhaite, de limiter son palier à Connaissance.")
    paliers(link)
    montrer("Personne A", link.query(PARTY_A, now=NOW))
    link.unlock_tier(PARTY_B)
    print("  Personne B revient au mode intuitif.")
    paliers(link)

    titre("7. Journal d'accès en langage clair (propriétaire seulement)")
    print("  Journal de Personne B :")
    for ligne in link.access_log(PARTY_B):
        print(f"    {ligne}")
    print("  Journal de Personne A :")
    for ligne in link.access_log(PARTY_A):
        print(f"    {ligne}")

    titre("8. Révocation immédiate")
    avis = link.revoke(PARTY_B)
    print(f"  {avis}")
    montrer("Personne A", link.query(PARTY_A, now=NOW))
    montrer("Personne B", link.query(PARTY_B, now=NOW))
    print(f"  Points communs après révocation : {link.common_ground(now=NOW).message}")


if __name__ == "__main__":
    main()
