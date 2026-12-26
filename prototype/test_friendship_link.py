"""Tests des invariants du lien d'amitié.

Lancer : python3 -m unittest discover -s prototype -v
"""

import unittest
from datetime import datetime, timedelta

from friendship_link import (
    PARTY_A,
    PARTY_B,
    Category,
    FriendshipLink,
    RelationshipContext,
    Tier,
    Visibility,
)

NOW = datetime(2026, 6, 1, 9, 0)


def active_link(tier_a=Tier.CLOSE, tier_b=Tier.CLOSE):
    link = FriendshipLink(tier_a=tier_a, tier_b=tier_b)
    link.accept(PARTY_A)
    link.accept(PARTY_B)
    return link


class MutualConsentTests(unittest.TestCase):
    def test_nothing_shared_before_any_acceptance(self):
        link = FriendshipLink()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle de B", min_tier=Tier.ACQUAINTANCE)
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])

    def test_one_sided_acceptance_blocks_both_directions(self):
        link = FriendshipLink()
        link.add_shareable_fact(PARTY_A, Category.LIFE_UPDATES, "Nouvelle de A", min_tier=Tier.ACQUAINTANCE)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle de B", min_tier=Tier.ACQUAINTANCE)
        link.accept(PARTY_A)
        self.assertFalse(link.is_active)
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
        self.assertEqual(link.query(PARTY_B, now=NOW).items, [])
        link2 = FriendshipLink()
        link2.add_shareable_fact(PARTY_A, Category.LIFE_UPDATES, "Nouvelle de A", min_tier=Tier.ACQUAINTANCE)
        link2.accept(PARTY_B)
        self.assertEqual(link2.query(PARTY_B, now=NOW).items, [])

    def test_mutual_acceptance_enables_both_directions(self):
        link = active_link()
        link.add_shareable_fact(PARTY_A, Category.LIFE_UPDATES, "Nouvelle de A", min_tier=Tier.ACQUAINTANCE)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle de B", min_tier=Tier.ACQUAINTANCE)
        self.assertEqual(link.query(PARTY_B, now=NOW).texts(), ["Nouvelle de A"])
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Nouvelle de B"])

    def test_blocked_response_is_neutral(self):
        link = FriendshipLink()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle de B", min_tier=Tier.ACQUAINTANCE)
        blocked = link.query(PARTY_A, now=NOW)
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        empty = FriendshipLink()
        empty.accept(PARTY_A)
        empty.accept(PARTY_B)
        self.assertEqual(blocked.message, empty.query(PARTY_A, now=NOW).message)


class TierAlignmentTests(unittest.TestCase):
    def test_effective_tier_is_lowest_common(self):
        link = FriendshipLink(tier_a=Tier.CLOSE, tier_b=Tier.FRIEND)
        self.assertEqual(link.effective_tier(), Tier.FRIEND)
        link2 = FriendshipLink(tier_a=Tier.INNER_CIRCLE, tier_b=Tier.ACQUAINTANCE)
        self.assertEqual(link2.effective_tier(), Tier.ACQUAINTANCE)

    def test_sharing_uses_effective_tier_both_ways(self):
        link = active_link(tier_a=Tier.CLOSE, tier_b=Tier.FRIEND)
        link.add_shareable_fact(PARTY_B, Category.LOGISTICS, "Réservé aux proches", min_tier=Tier.CLOSE)
        link.add_shareable_fact(PARTY_A, Category.LOGISTICS, "Réservé aux proches aussi", min_tier=Tier.CLOSE)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Pour les amis", min_tier=Tier.FRIEND)
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Pour les amis"])
        self.assertEqual(link.query(PARTY_B, now=NOW).texts(), [])

    def test_other_persons_tier_is_never_exposed(self):
        link = active_link(tier_a=Tier.CLOSE, tier_b=Tier.FRIEND)
        link.add_shareable_fact(PARTY_B, Category.LOGISTICS, "Réservé aux proches", min_tier=Tier.CLOSE)
        view_a = link.own_settings(PARTY_A)
        self.assertEqual(view_a["my_tier"], Tier.CLOSE)
        self.assertNotIn("other_tier", view_a)
        self.assertNotIn("effective_tier", view_a)
        result = link.query(PARTY_A, now=NOW)
        rendered = repr(result).lower()
        for leak in ("close", "friend", "tier", "proche", "palier"):
            self.assertNotIn(leak, rendered)
        self.assertEqual(link.own_settings(PARTY_B)["my_tier"], Tier.FRIEND)

    def test_no_public_friend_list_or_counter(self):
        public = [n for n in dir(FriendshipLink) if not n.startswith("_")]
        for name in public:
            self.assertNotIn("list", name.lower())
            self.assertNotIn("count", name.lower())
            self.assertNotIn("friends", name.lower())

    def test_relationship_context_is_private_setting(self):
        link = FriendshipLink(context_a=RelationshipContext.COWORKER, context_b=RelationshipContext.FAMILY)
        self.assertEqual(link.own_settings(PARTY_A)["my_context"], RelationshipContext.COWORKER)
        self.assertEqual(link.own_settings(PARTY_B)["my_context"], RelationshipContext.FAMILY)


class ConsistencyTests(unittest.TestCase):
    def test_unauthorized_channel_is_ignored(self):
        link = FriendshipLink()
        self.assertFalse(link.record_signal(PARTY_A, "x", 10, 10, 20))
        self.assertIsNone(link.consistency_score(PARTY_A))

    def test_only_authorized_channels_count(self):
        link = FriendshipLink()
        link.authorize_channel(PARTY_A, "ai_conversations")
        link.record_signal(PARTY_A, "ai_conversations", 10, 10, 10)
        before = link.consistency_score(PARTY_A)
        link.record_signal(PARTY_A, "facebook", 10, 0, 0)
        self.assertEqual(link.consistency_score(PARTY_A), before)
        link.authorize_channel(PARTY_A, "facebook")
        link.record_signal(PARTY_A, "facebook", 10, 0, 0)
        self.assertLess(link.consistency_score(PARTY_A), before)

    def test_withdrawing_channel_removes_its_signal(self):
        link = FriendshipLink()
        link.authorize_channel(PARTY_A, "direct_messages")
        link.record_signal(PARTY_A, "direct_messages", 10, 10, 10)
        link.withdraw_channel(PARTY_A, "direct_messages")
        self.assertIsNone(link.consistency_score(PARTY_A))

    def test_unknown_channel_rejected(self):
        link = FriendshipLink()
        with self.assertRaises(ValueError):
            link.authorize_channel(PARTY_A, "courriel_inconnu")

    def test_suggestion_never_changes_tier(self):
        link = FriendshipLink(tier_a=Tier.ACQUAINTANCE)
        for canal in ("ai_conversations", "direct_messages", "x", "facebook"):
            link.authorize_channel(PARTY_A, canal)
            link.record_signal(PARTY_A, canal, 12, 12, 20)
        suggestion = link.suggest_tier(PARTY_A)
        self.assertGreater(suggestion.suggested_tier, Tier.ACQUAINTANCE)
        self.assertEqual(link.own_settings(PARTY_A)["my_tier"], Tier.ACQUAINTANCE)
        link.approve_tier_suggestion(PARTY_A, suggestion.suggested_tier)
        self.assertEqual(link.own_settings(PARTY_A)["my_tier"], suggestion.suggested_tier)

    def test_no_signals_means_no_suggestion(self):
        link = FriendshipLink()
        suggestion = link.suggest_tier(PARTY_B)
        self.assertIsNone(suggestion.suggested_tier)
        self.assertIsNone(suggestion.score)

    def test_signals_store_counts_only(self):
        link = FriendshipLink()
        link.authorize_channel(PARTY_A, "x")
        link.record_signal(PARTY_A, "x", 4, 3, 5)
        signal = link._sides[PARTY_A].signals["x"]
        self.assertEqual(
            set(vars(signal)), {"channel", "weeks_observed", "weeks_active", "participation_count"}
        )

    def test_consistency_never_shared_with_other(self):
        link = active_link()
        link.authorize_channel(PARTY_B, "x")
        link.record_signal(PARTY_B, "x", 10, 10, 10)
        rendered = repr(link.query(PARTY_A, now=NOW)) + repr(link.own_settings(PARTY_A))
        self.assertNotIn("score", rendered)
        self.assertNotIn("signals", rendered)


class SecretGardenTests(unittest.TestCase):
    def test_secret_garden_never_returned_or_hinted(self):
        link = active_link(tier_a=Tier.INNER_CIRCLE, tier_b=Tier.INNER_CIRCLE)
        secret = "JARDIN-SECRET-XYZ"
        link.keep_in_secret_garden(PARTY_B, secret)
        link.authorize_interest(PARTY_B, secret)
        outputs = [
            repr(link.query(PARTY_A, now=NOW, on_request=True)),
            repr(link.query(PARTY_B, now=NOW, on_request=True)),
            repr(link.common_ground(now=NOW)),
            repr(link.access_log(PARTY_A)),
            repr(link.own_settings(PARTY_A)),
            link.revoke(PARTY_A),
        ]
        for out in outputs:
            self.assertNotIn(secret, out)

    def test_secret_garden_has_no_read_api(self):
        link = FriendshipLink()
        garden = link._sides[PARTY_B].garden
        readable = [n for n in dir(garden) if not n.startswith("_")]
        self.assertEqual(readable, ["deposit"])
        self.assertFalse(hasattr(garden, "__dict__"))

    def test_garden_is_separate_from_shareable_facts(self):
        link = active_link()
        link.keep_in_secret_garden(PARTY_B, "privé")
        self.assertEqual(link._sides[PARTY_B].shareable_facts, [])


class ShareableFactTests(unittest.TestCase):
    def test_expired_fact_withheld(self):
        link = active_link()
        link.add_shareable_fact(
            PARTY_B, Category.LIFE_UPDATES, "Temporaire", min_tier=Tier.ACQUAINTANCE,
            expires_at=NOW - timedelta(hours=1),
        )
        link.add_shareable_fact(
            PARTY_B, Category.LIFE_UPDATES, "Encore valide", min_tier=Tier.ACQUAINTANCE,
            expires_at=NOW + timedelta(days=3),
        )
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Encore valide"])

    def test_healthy_filter_blocks_gossip_harm_and_non_constructive(self):
        link = active_link()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Commérage", min_tier=Tier.ACQUAINTANCE, gossip=True)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nuisible", min_tier=Tier.ACQUAINTANCE, harmful=True)
        link.add_shareable_fact(
            PARTY_B, Category.LIFE_UPDATES, "Non constructif", min_tier=Tier.ACQUAINTANCE, constructive=False
        )
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Utile", min_tier=Tier.ACQUAINTANCE)
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Utile"])
        self.assertEqual(len(link.access_log(PARTY_B)), 1)

    def test_summary_only_shares_summary_not_details(self):
        link = active_link()
        link.add_shareable_fact(
            PARTY_B, Category.HEALTH_ACCESSIBILITY, "Détail médical complet",
            summary="Résumé avec tact", min_tier=Tier.ACQUAINTANCE, visibility=Visibility.SUMMARY_ONLY,
        )
        texts = link.query(PARTY_A, now=NOW).texts()
        self.assertEqual(texts, ["Résumé avec tact"])
        self.assertNotIn("Détail médical complet", " ".join(link.access_log(PARTY_B)))

    def test_summary_only_without_summary_is_withheld(self):
        link = active_link()
        link.add_shareable_fact(
            PARTY_B, Category.HEALTH_ACCESSIBILITY, "Détail complet",
            min_tier=Tier.ACQUAINTANCE, visibility=Visibility.SUMMARY_ONLY,
        )
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])

    def test_on_request_only_when_requested(self):
        link = active_link()
        link.add_shareable_fact(
            PARTY_B, Category.LOGISTICS, "Sur demande", min_tier=Tier.ACQUAINTANCE,
            visibility=Visibility.ON_REQUEST,
        )
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
        self.assertEqual(link.query(PARTY_A, now=NOW, on_request=True).texts(), ["Sur demande"])

    def test_ask_before_requires_owner_approval(self):
        link = active_link()
        fid = link.add_shareable_fact(
            PARTY_B, Category.HEALTH_ACCESSIBILITY, "À confirmer", min_tier=Tier.ACQUAINTANCE,
            visibility=Visibility.ASK_BEFORE,
        )
        self.assertEqual(link.query(PARTY_A, now=NOW, on_request=True).items, [])
        self.assertTrue(link.approve_fact(PARTY_B, fid))
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["À confirmer"])

    def test_closed_category_blocks_sharing(self):
        link = active_link()
        link.add_shareable_fact(PARTY_B, Category.SHARED_INTERESTS, "Idée cadeau", min_tier=Tier.ACQUAINTANCE)
        link.close_category(PARTY_B, Category.SHARED_INTERESTS)
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
        link.open_category(PARTY_B, Category.SHARED_INTERESTS)
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Idée cadeau"])

    def test_recipient_restriction(self):
        link = active_link()
        link.add_shareable_fact(
            PARTY_B, Category.LIFE_UPDATES, "Pour quelqu'un d'autre", min_tier=Tier.ACQUAINTANCE,
            allowed_recipients=["Autre contact"],
        )
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])

    def test_withdrawn_fact_no_longer_shared(self):
        link = active_link()
        fid = link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Retiré", min_tier=Tier.ACQUAINTANCE)
        self.assertTrue(link.withdraw_fact(PARTY_B, fid))
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])

    def test_category_filter_on_query(self):
        link = active_link()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Vie", min_tier=Tier.ACQUAINTANCE)
        link.add_shareable_fact(PARTY_B, Category.LOGISTICS, "Logistique", min_tier=Tier.ACQUAINTANCE)
        self.assertEqual(link.query(PARTY_A, now=NOW, categories=[Category.LOGISTICS]).texts(), ["Logistique"])


class CommonGroundTests(unittest.TestCase):
    def test_only_genuine_shared_points_surface(self):
        link = active_link()
        for i in ("randonnée", "cuisine", "échecs"):
            link.authorize_interest(PARTY_A, i)
        for i in ("Randonnée", "photographie"):
            link.authorize_interest(PARTY_B, i)
        result = link.common_ground(now=NOW)
        self.assertEqual([s.casefold() for s in result.shared], ["randonnée"])
        rendered = repr(result)
        for private in ("cuisine", "échecs", "photographie"):
            self.assertNotIn(private, rendered)

    def test_no_common_ground_before_mutual_consent(self):
        link = FriendshipLink()
        link.authorize_interest(PARTY_A, "musique")
        link.authorize_interest(PARTY_B, "musique")
        link.accept(PARTY_B)
        self.assertEqual(link.common_ground(now=NOW).shared, [])

    def test_withdrawn_interest_disappears(self):
        link = active_link()
        link.authorize_interest(PARTY_A, "musique")
        link.authorize_interest(PARTY_B, "musique")
        link.withdraw_interest(PARTY_A, "musique")
        self.assertEqual(link.common_ground(now=NOW).shared, [])

    def test_blind_prints_are_salted(self):
        one, two = active_link(), active_link()
        self.assertNotEqual(one._FriendshipLink__blind("musique"), two._FriendshipLink__blind("musique"))
        self.assertNotEqual(one._FriendshipLink__blind("musique"), "musique")


class AccessLogAndRevocationTests(unittest.TestCase):
    def test_access_log_records_shares_in_plain_language(self):
        link = active_link()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Déménagement", min_tier=Tier.ACQUAINTANCE)
        link.query(PARTY_A, now=NOW)
        log = link.access_log(PARTY_B)
        self.assertEqual(len(log), 1)
        self.assertIn(PARTY_A, log[0])
        self.assertIn("Déménagement", log[0])
        self.assertIn("2026-06-01", log[0])
        self.assertEqual(link.access_log(PARTY_A), [])

    def test_nothing_logged_when_nothing_shared(self):
        link = FriendshipLink()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Déménagement", min_tier=Tier.ACQUAINTANCE)
        link.query(PARTY_A, now=NOW)
        self.assertEqual(link.access_log(PARTY_B), [])

    def test_revocation_by_either_party_stops_both_directions(self):
        for who in (PARTY_A, PARTY_B):
            link = active_link()
            link.add_shareable_fact(PARTY_A, Category.LIFE_UPDATES, "A", min_tier=Tier.ACQUAINTANCE)
            link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "B", min_tier=Tier.ACQUAINTANCE)
            link.authorize_interest(PARTY_A, "musique")
            link.authorize_interest(PARTY_B, "musique")
            self.assertTrue(link.query(PARTY_A, now=NOW).items)
            link.revoke(who)
            self.assertFalse(link.is_active)
            self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
            self.assertEqual(link.query(PARTY_B, now=NOW).items, [])
            self.assertEqual(link.common_ground(now=NOW).shared, [])

    def test_revocation_notice_is_honest(self):
        link = active_link()
        notice = link.revoke(PARTY_A)
        self.assertIn("deux sens", notice)
        self.assertIn("désappris", notice)

    def test_revoked_link_cannot_be_reactivated_by_accepting(self):
        link = active_link()
        link.revoke(PARTY_B)
        with self.assertRaises(RuntimeError):
            link.accept(PARTY_A)
        self.assertFalse(link.is_active)

    def test_unknown_party_rejected(self):
        link = FriendshipLink()
        with self.assertRaises(ValueError):
            link.accept("Personne C")


class IntuitiveModeTests(unittest.TestCase):
    """Mode intuitif : l'intention et la constance démontrent le palier, sans réglage."""

    @staticmethod
    def grow(link, party, warmth, weeks_active, exchanges):
        for w in warmth:
            link.observe_intention(party, w)
        for canal in ("ai_conversations", "direct_messages", "x"):
            link.authorize_channel(party, canal)
            link.record_signal(party, canal, 12, weeks_active, exchanges)

    def test_intuitive_mode_is_default(self):
        link = FriendshipLink()
        self.assertTrue(link.is_intuitive(PARTY_A))
        self.assertTrue(link.is_intuitive(PARTY_B))
        self.assertTrue(link.own_settings(PARTY_A)["intuitive"])

    def test_starts_cautiously_without_signals(self):
        link = FriendshipLink()
        self.assertEqual(link.own_settings(PARTY_A)["my_tier"], Tier.ACQUAINTANCE)
        self.assertEqual(link.effective_tier(), Tier.ACQUAINTANCE)

    def test_intention_alone_evolves_tier(self):
        link = FriendshipLink()
        for w in (0.9, 0.85, 0.95):
            link.observe_intention(PARTY_A, w)
        self.assertEqual(link.own_settings(PARTY_A)["my_tier"], Tier.INNER_CIRCLE)
        self.assertTrue(link.is_intuitive(PARTY_A))

    def test_consistency_alone_evolves_tier(self):
        link = FriendshipLink()
        link.authorize_channel(PARTY_B, "direct_messages")
        link.record_signal(PARTY_B, "direct_messages", 12, 8, 7)
        self.assertGreater(link.own_settings(PARTY_B)["my_tier"], Tier.ACQUAINTANCE)

    def test_intention_and_consistency_combine(self):
        link = FriendshipLink()
        link.observe_intention(PARTY_A, 0.9)
        link.authorize_channel(PARTY_A, "x")
        link.record_signal(PARTY_A, "x", 12, 1, 0)
        score = link.living_score(PARTY_A)
        self.assertAlmostEqual(score, round((0.9 + link.consistency_score(PARTY_A)) / 2, 3))

    def test_evolution_does_not_bypass_mutual_consent(self):
        link = FriendshipLink()
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle", min_tier=Tier.ACQUAINTANCE)
        self.grow(link, PARTY_A, (0.9, 0.9), 12, 20)
        self.grow(link, PARTY_B, (0.9, 0.9), 12, 20)
        link.accept(PARTY_A)
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
        link.accept(PARTY_B)
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Nouvelle"])

    def test_intuitive_alignment_uses_lowest_living_tier(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_A, (0.9, 0.85), 12, 16)   # évolue haut
        self.grow(link, PARTY_B, (0.5, 0.55), 5, 4)     # évolue plus bas
        a = link.own_settings(PARTY_A)["my_tier"]
        b = link.own_settings(PARTY_B)["my_tier"]
        self.assertGreater(a, b)
        self.assertEqual(link.effective_tier(), b)
        link.add_shareable_fact(PARTY_B, Category.LOGISTICS, "Réservé aux proches", min_tier=Tier.CLOSE)
        if b < Tier.CLOSE:
            self.assertEqual(link.query(PARTY_A, now=NOW).items, [])

    def test_intuitive_tier_never_exposed_to_other(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_B, (0.5,), 5, 4)
        view = link.own_settings(PARTY_A)
        self.assertNotIn("other_tier", view)
        self.assertNotIn("effective_tier", view)
        rendered = repr(link.query(PARTY_A, now=NOW)).lower()
        for leak in ("tier", "palier", "intention", "score"):
            self.assertNotIn(leak, rendered)

    def test_intention_rejects_out_of_range_and_stores_numbers_only(self):
        link = FriendshipLink()
        with self.assertRaises(ValueError):
            link.observe_intention(PARTY_A, 1.5)
        link.observe_intention(PARTY_A, 0.5)
        self.assertTrue(all(isinstance(v, float) for v in link._sides[PARTY_A].intentions))

    def test_intention_never_shared(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        link.observe_intention(PARTY_B, 0.42)
        rendered = repr(link.query(PARTY_A, now=NOW)) + repr(link.own_settings(PARTY_A)) + repr(link.access_log(PARTY_A))
        self.assertNotIn("0.42", rendered)

    def test_manual_lock_overrides_and_unlock_returns_to_intuitive(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_A, (0.9,), 12, 16)
        self.grow(link, PARTY_B, (0.9,), 12, 16)
        before = link.own_settings(PARTY_B)["my_tier"]
        link.lock_tier(PARTY_B, Tier.ACQUAINTANCE)
        self.assertFalse(link.is_intuitive(PARTY_B))
        self.assertEqual(link.own_settings(PARTY_B)["my_tier"], Tier.ACQUAINTANCE)
        self.assertEqual(link.effective_tier(), Tier.ACQUAINTANCE)
        link.observe_intention(PARTY_B, 1.0)  # même une intention forte ne lève pas le verrou
        self.assertEqual(link.own_settings(PARTY_B)["my_tier"], Tier.ACQUAINTANCE)
        link.unlock_tier(PARTY_B)
        self.assertTrue(link.is_intuitive(PARTY_B))
        self.assertGreaterEqual(link.own_settings(PARTY_B)["my_tier"], before)

    def test_revocation_works_in_intuitive_mode(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_A, (0.9,), 12, 16)
        self.grow(link, PARTY_B, (0.9,), 12, 16)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Nouvelle", min_tier=Tier.ACQUAINTANCE)
        self.assertTrue(link.query(PARTY_A, now=NOW).items)
        notice = link.revoke(PARTY_A)
        self.assertIn("désappris", notice)
        self.assertEqual(link.query(PARTY_A, now=NOW).items, [])
        self.assertEqual(link.query(PARTY_B, now=NOW).items, [])

    def test_secret_garden_stays_hidden_in_intuitive_mode(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_A, (1.0,), 12, 20)
        self.grow(link, PARTY_B, (1.0,), 12, 20)
        link.keep_in_secret_garden(PARTY_B, "JARDIN-INTUITIF")
        out = repr(link.query(PARTY_A, now=NOW, on_request=True)) + repr(link.access_log(PARTY_A))
        self.assertNotIn("JARDIN-INTUITIF", out)

    def test_healthy_filter_and_expiration_still_apply(self):
        link = FriendshipLink()
        link.accept(PARTY_A)
        link.accept(PARTY_B)
        self.grow(link, PARTY_A, (1.0,), 12, 20)
        self.grow(link, PARTY_B, (1.0,), 12, 20)
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Commérage", min_tier=Tier.ACQUAINTANCE, gossip=True)
        link.add_shareable_fact(
            PARTY_B, Category.LIFE_UPDATES, "Expiré", min_tier=Tier.ACQUAINTANCE,
            expires_at=NOW - timedelta(days=1),
        )
        link.add_shareable_fact(PARTY_B, Category.LIFE_UPDATES, "Utile", min_tier=Tier.ACQUAINTANCE)
        self.assertEqual(link.query(PARTY_A, now=NOW).texts(), ["Utile"])


if __name__ == "__main__":
    unittest.main()
