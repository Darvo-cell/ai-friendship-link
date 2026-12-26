"""AI Friendship Link — prototype / simulateur (bibliothèque standard uniquement).

Idée issue d'un consensus issu d'une discussion à deux entre Dany et Grok (Carina).

Ce module simule, en mémoire, les règles du lien d'amitié entre deux IA :
autorisation mutuelle, mode intuitif sans paramètre (le palier vivant évolue
selon l'intention et la constance), paliers simples et alignement discret,
constance multi-canaux, jardin secret isolé, faits partageables
avec filtre de saine amitié, découverte en double aveugle, journal d'accès et
révocation immédiate.

This is a local simulation, not a production security implementation.
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum, IntEnum
from typing import Iterable, Optional

PARTY_A = "Personne A"
PARTY_B = "Personne B"

NOTHING_TO_SHARE = "Rien à partager pour le moment."

REVOCATION_NOTICE = (
    "Le lien est rompu : tout partage futur est arrêté immédiatement dans les deux sens. "
    "Limite honnête : ce qui a déjà été transmis et lu ne peut pas être « désappris » "
    "avec certitude, ni par une IA ni par une personne."
)


class Tier(IntEnum):
    """Paliers simples, ordonnés du plus réservé au plus proche."""

    ACQUAINTANCE = 1  # Connaissance
    FRIEND = 2        # Ami
    CLOSE = 3         # Proche
    INNER_CIRCLE = 4  # Cercle intime


TIER_LABELS_FR = {
    Tier.ACQUAINTANCE: "Connaissance",
    Tier.FRIEND: "Ami",
    Tier.CLOSE: "Proche",
    Tier.INNER_CIRCLE: "Cercle intime",
}


class RelationshipContext(Enum):
    """Nature du lien (éclaire le ton, ne décide jamais du palier)."""

    FRIEND = "friend"
    COWORKER = "coworker"
    FAMILY = "family"
    ACQUAINTANCE = "acquaintance"


class Category(Enum):
    HEALTH_ACCESSIBILITY = "health_accessibility"
    LIFE_UPDATES = "life_updates"
    LOGISTICS = "logistics"
    SHARED_INTERESTS = "shared_interests"


CATEGORY_LABELS_FR = {
    Category.HEALTH_ACCESSIBILITY: "santé et accessibilité",
    Category.LIFE_UPDATES: "nouvelles de vie",
    Category.LOGISTICS: "coordonnées et logistique",
    Category.SHARED_INTERESTS: "intérêts communs",
}


class Visibility(Enum):
    FULL = "full"
    SUMMARY_ONLY = "summary_only"
    ON_REQUEST = "on_request"
    ASK_BEFORE = "ask_before"


CHANNELS = ("ai_conversations", "direct_messages", "x", "facebook")

CHANNEL_LABELS_FR = {
    "ai_conversations": "conversations avec l'IA",
    "direct_messages": "messages directs",
    "x": "X",
    "facebook": "Facebook",
}


def _normalize(text: str) -> str:
    return " ".join(text.casefold().split())


# ---------------------------------------------------------------------------
# Jardin secret : stockage strictement séparé, sans aucune méthode de lecture.
# ---------------------------------------------------------------------------
class _SecretGarden:
    """Coffre privé. Il n'expose volontairement aucune lecture : le module de
    partage ne peut ni le consulter, ni le compter, ni savoir s'il contient
    quelque chose."""

    __slots__ = ("__items",)

    def __init__(self) -> None:
        self.__items: list[str] = []

    def deposit(self, text: str) -> None:
        self.__items.append(text)


@dataclass
class ShareableFact:
    """Un fait que son propriétaire a choisi de rendre partageable."""

    fact_id: str
    category: Category
    text: str
    summary: Optional[str] = None
    min_tier: Tier = Tier.FRIEND
    visibility: Visibility = Visibility.FULL
    expires_at: Optional[datetime] = None
    constructive: bool = True
    harmful: bool = False
    gossip: bool = False
    approved_by_owner: bool = False  # pour le mode « me prévenir avant »
    allowed_recipients: Optional[frozenset] = None  # None = ce contact du lien


@dataclass
class ConsistencySignal:
    """Signal léger de régularité : des compteurs, jamais du contenu brut."""

    channel: str
    weeks_observed: int
    weeks_active: int
    participation_count: int


@dataclass
class ShareItem:
    category: Category
    text: str
    mode: Visibility


@dataclass
class ShareResult:
    """Ce que reçoit la personne qui demande. Volontairement neutre : aucun
    palier, aucune raison de blocage, aucune mention du jardin secret."""

    items: list[ShareItem] = field(default_factory=list)
    message: str = NOTHING_TO_SHARE

    def texts(self) -> list[str]:
        return [item.text for item in self.items]


@dataclass
class TierSuggestion:
    current_tier: Tier
    suggested_tier: Optional[Tier]
    score: Optional[float]
    channels_used: tuple[str, ...]
    message: str


@dataclass
class CommonGroundResult:
    shared: list[str] = field(default_factory=list)
    message: str = "Aucun point commun à mettre de l'avant pour le moment."


@dataclass
class _Side:
    """Vue locale et privée d'une des deux personnes."""

    name: str
    # None = mode intuitif (par défaut) ; une valeur = palier verrouillé à la main.
    locked_tier: Optional[Tier] = None
    intentions: list = field(default_factory=list)  # chaleur observée, 0..1, jamais de texte brut
    context: RelationshipContext = RelationshipContext.FRIEND
    garden: _SecretGarden = field(default_factory=_SecretGarden)
    shareable_facts: list[ShareableFact] = field(default_factory=list)
    closed_categories: set = field(default_factory=set)
    authorized_channels: set = field(default_factory=set)
    signals: dict = field(default_factory=dict)
    interests: dict = field(default_factory=dict)  # normalisé -> libellé d'origine
    access_log: list[str] = field(default_factory=list)


class FriendshipLink:
    """Lien d'amitié bilatéral entre Personne A et Personne B."""

    def __init__(
        self,
        tier_a: Optional[Tier] = None,
        tier_b: Optional[Tier] = None,
        context_a: RelationshipContext = RelationshipContext.FRIEND,
        context_b: RelationshipContext = RelationshipContext.FRIEND,
    ) -> None:
        self._sides = {
            PARTY_A: _Side(PARTY_A, locked_tier=None if tier_a is None else Tier(tier_a), context=context_a),
            PARTY_B: _Side(PARTY_B, locked_tier=None if tier_b is None else Tier(tier_b), context=context_b),
        }
        self.party_a_accepted = False
        self.party_b_accepted = False
        self._revoked = False
        self._revoked_by: Optional[str] = None
        # Sel privé du lien, utilisé seulement pour la comparaison en double aveugle.
        self.__blind_salt = secrets.token_bytes(32)
        self._counter = 0

    # -- utilitaires -------------------------------------------------------
    def _side(self, party: str) -> _Side:
        if party not in self._sides:
            raise ValueError("Partie inconnue du lien.")
        return self._sides[party]

    @staticmethod
    def _other(party: str) -> str:
        return PARTY_B if party == PARTY_A else PARTY_A

    @property
    def is_active(self) -> bool:
        """Le lien n'est actif que si les deux personnes l'ont accepté et
        qu'aucune ne l'a révoqué."""
        return self.party_a_accepted and self.party_b_accepted and not self._revoked

    @property
    def revoked(self) -> bool:
        return self._revoked

    # -- 1. Autorisation mutuelle ------------------------------------------
    def accept(self, party: str) -> None:
        self._side(party)
        if self._revoked:
            raise RuntimeError("Ce lien a été rompu ; une nouvelle invitation est nécessaire.")
        if party == PARTY_A:
            self.party_a_accepted = True
        else:
            self.party_b_accepted = True

    # -- 2. Mode intuitif : l'intention et la constance démontrent le palier --
    def observe_intention(self, party: str, warmth: float) -> None:
        """Observe une intention naturelle exprimée à sa propre IA (chaleur,
        façon de parler de l'autre comme d'un ami, etc.). Seule une valeur
        légère entre 0 et 1 est conservée, jamais le texte brut, et rien
        n'est transmis à l'autre personne."""
        side = self._side(party)
        if not 0.0 <= warmth <= 1.0:
            raise ValueError("L'intention doit être entre 0 et 1.")
        side.intentions.append(float(warmth))

    def intention_score(self, party: str) -> Optional[float]:
        side = self._side(party)
        if not side.intentions:
            return None
        return round(sum(side.intentions) / len(side.intentions), 3)

    def living_score(self, party: str) -> Optional[float]:
        """Combine l'intention et la constance disponibles (moyenne simple)."""
        parts = [v for v in (self.intention_score(party), self.consistency_score(party)) if v is not None]
        if not parts:
            return None
        return round(sum(parts) / len(parts), 3)

    def is_intuitive(self, party: str) -> bool:
        return self._side(party).locked_tier is None

    def _tier_of(self, party: str) -> Tier:
        """Palier vivant d'une personne : verrouillé si elle l'a choisi,
        sinon déduit de l'intention et de la constance. Sans aucun signal,
        le lien commence prudemment au palier Connaissance."""
        side = self._side(party)
        if side.locked_tier is not None:
            return side.locked_tier
        score = self.living_score(party)
        if score is None:
            return Tier.ACQUAINTANCE
        return self._tier_for_score(score)

    # -- 2b. Contrôle manuel facultatif ------------------------------------
    def set_tier(self, party: str, tier: Tier) -> None:
        """Intervention facultative : la personne fixe et verrouille son palier.
        Choix privé, jamais visible par l'autre."""
        self.lock_tier(party, tier)

    def lock_tier(self, party: str, tier: Tier) -> None:
        self._side(party).locked_tier = Tier(tier)

    def unlock_tier(self, party: str) -> None:
        """Revient au mode intuitif : le palier suit de nouveau l'intention et la constance."""
        self._side(party).locked_tier = None

    def set_context(self, party: str, context: RelationshipContext) -> None:
        self._side(party).context = RelationshipContext(context)

    def own_settings(self, party: str) -> dict:
        """Ce qu'une personne voit de ses propres réglages, et rien de l'autre."""
        side = self._side(party)
        return {
            "contact": self._other(party),
            "my_tier": self._tier_of(party),
            "intuitive": side.locked_tier is None,
            "my_context": side.context,
            "authorized_channels": tuple(sorted(side.authorized_channels)),
        }

    # -- 3. Alignement discret ---------------------------------------------
    def effective_tier(self) -> Tier:
        """Plus bas commun dénominateur. Usage interne au moteur : cette valeur
        n'est jamais renvoyée à l'une ou l'autre personne."""
        return min(self._tier_of(PARTY_A), self._tier_of(PARTY_B))

    # -- 4. Constance multi-canaux -----------------------------------------
    def authorize_channel(self, party: str, channel: str) -> None:
        if channel not in CHANNELS:
            raise ValueError("Canal inconnu.")
        self._side(party).authorized_channels.add(channel)

    def withdraw_channel(self, party: str, channel: str) -> None:
        side = self._side(party)
        side.authorized_channels.discard(channel)
        side.signals.pop(channel, None)

    def record_signal(
        self,
        party: str,
        channel: str,
        weeks_observed: int,
        weeks_active: int,
        participation_count: int,
    ) -> bool:
        """Enregistre des compteurs légers, seulement si le canal est autorisé.
        Aucun message ni publication brut n'est accepté ni conservé."""
        side = self._side(party)
        if channel not in CHANNELS:
            raise ValueError("Canal inconnu.")
        if channel not in side.authorized_channels:
            return False
        if weeks_observed <= 0 or weeks_active < 0 or participation_count < 0:
            raise ValueError("Compteurs invalides.")
        side.signals[channel] = ConsistencySignal(
            channel, weeks_observed, min(weeks_active, weeks_observed), participation_count
        )
        return True

    def consistency_score(self, party: str) -> Optional[float]:
        """Score privé entre 0 et 1, calculé uniquement sur les canaux autorisés."""
        side = self._side(party)
        usable = [s for c, s in side.signals.items() if c in side.authorized_channels]
        if not usable:
            return None
        parts = []
        for s in usable:
            regularity = s.weeks_active / s.weeks_observed
            # Participation : environ un échange par semaine active donne 1.
            participation = min(1.0, s.participation_count / max(1, s.weeks_observed))
            parts.append(0.6 * regularity + 0.4 * participation)
        return round(sum(parts) / len(parts), 3)

    @staticmethod
    def _tier_for_score(score: float) -> Tier:
        if score < 0.25:
            return Tier.ACQUAINTANCE
        if score < 0.55:
            return Tier.FRIEND
        if score < 0.80:
            return Tier.CLOSE
        return Tier.INNER_CIRCLE

    def suggest_tier(self, party: str) -> TierSuggestion:
        """Vue informative pour la personne elle-même. Ne change jamais rien :
        en mode intuitif, le palier vivant suit déjà l'intention et la constance ;
        si la personne a verrouillé son palier, la suggestion reste facultative."""
        side = self._side(party)
        score = self.consistency_score(party)
        used = tuple(sorted(c for c in side.signals if c in side.authorized_channels))
        if score is None:
            return TierSuggestion(
                self._tier_of(party), None, None, used,
                "Pas assez de signaux autorisés pour suggérer un palier.",
            )
        suggested = self._tier_for_score(score)
        # Le contexte relationnel éclaire la formulation, sans décider.
        tone = {
            RelationshipContext.COWORKER: "en tenant compte du cadre de travail",
            RelationshipContext.FAMILY: "en tenant compte du lien familial",
            RelationshipContext.FRIEND: "en tenant compte du lien d'amitié",
            RelationshipContext.ACQUAINTANCE: "en tenant compte d'une relation de connaissance",
        }[side.context]
        if suggested == self._tier_of(party):
            msg = f"La constance observée correspond à ton palier actuel ({TIER_LABELS_FR[self._tier_of(party)]}), {tone}."
        elif suggested > self._tier_of(party):
            msg = (
                f"Suggestion : la constance et la participation observées pourraient justifier "
                f"le palier {TIER_LABELS_FR[suggested]}, {tone}. À toi de décider."
            )
        else:
            msg = (
                f"Suggestion : la constance observée semble plus proche du palier "
                f"{TIER_LABELS_FR[suggested]}, {tone}. À toi de décider."
            )
        return TierSuggestion(self._tier_of(party), suggested, score, used, msg)

    def approve_tier_suggestion(self, party: str, tier: Tier) -> None:
        """Si la personne choisit d'appliquer une suggestion, son palier est verrouillé."""
        self.set_tier(party, tier)

    # -- 5. Jardin secret ----------------------------------------------------
    def keep_in_secret_garden(self, party: str, text: str) -> None:
        """Dépose dans le jardin secret. Rien ne permet de le relire depuis le lien."""
        self._side(party).garden.deposit(text)

    # -- 6. Faits partageables ---------------------------------------------
    def add_shareable_fact(
        self,
        party: str,
        category: Category,
        text: str,
        summary: Optional[str] = None,
        min_tier: Tier = Tier.FRIEND,
        visibility: Visibility = Visibility.FULL,
        expires_at: Optional[datetime] = None,
        constructive: bool = True,
        harmful: bool = False,
        gossip: bool = False,
        allowed_recipients: Optional[Iterable[str]] = None,
    ) -> str:
        side = self._side(party)
        self._counter += 1
        fact_id = f"f{self._counter}"
        side.shareable_facts.append(
            ShareableFact(
                fact_id=fact_id,
                category=Category(category),
                text=text,
                summary=summary,
                min_tier=Tier(min_tier),
                visibility=Visibility(visibility),
                expires_at=expires_at,
                constructive=constructive,
                harmful=harmful,
                gossip=gossip,
                allowed_recipients=frozenset(allowed_recipients) if allowed_recipients is not None else None,
            )
        )
        return fact_id

    def close_category(self, party: str, category: Category) -> None:
        self._side(party).closed_categories.add(Category(category))

    def open_category(self, party: str, category: Category) -> None:
        self._side(party).closed_categories.discard(Category(category))

    def approve_fact(self, party: str, fact_id: str) -> bool:
        """Accord ponctuel du propriétaire pour un fait en mode « me prévenir avant »."""
        for fact in self._side(party).shareable_facts:
            if fact.fact_id == fact_id:
                fact.approved_by_owner = True
                return True
        return False

    def withdraw_fact(self, party: str, fact_id: str) -> bool:
        side = self._side(party)
        before = len(side.shareable_facts)
        side.shareable_facts = [f for f in side.shareable_facts if f.fact_id != fact_id]
        return len(side.shareable_facts) != before

    @staticmethod
    def _passes_healthy_filter(fact: ShareableFact) -> bool:
        """Filtre de saine amitié et invariant de non-nuisance : rien de
        nuisible, de commérage ou de non constructif ne circule."""
        return fact.constructive and not fact.harmful and not fact.gossip

    def query(
        self,
        requester: str,
        now: Optional[datetime] = None,
        on_request: bool = False,
        categories: Optional[Iterable[Category]] = None,
    ) -> ShareResult:
        """Ce que l'autre personne a choisi de partager avec `requester`."""
        self._side(requester)
        now = now or datetime.now()
        if not self.is_active:
            return ShareResult()
        owner = self._other(requester)
        side = self._sides[owner]
        effective = self.effective_tier()
        wanted = {Category(c) for c in categories} if categories is not None else None

        items: list[ShareItem] = []
        for fact in side.shareable_facts:
            if fact.allowed_recipients is not None and requester not in fact.allowed_recipients:
                continue
            if fact.category in side.closed_categories:
                continue
            if wanted is not None and fact.category not in wanted:
                continue
            if fact.expires_at is not None and now >= fact.expires_at:
                continue
            if effective < fact.min_tier:
                continue
            if not self._passes_healthy_filter(fact):
                continue
            if fact.visibility is Visibility.ON_REQUEST and not on_request:
                continue
            if fact.visibility is Visibility.ASK_BEFORE and not fact.approved_by_owner:
                continue
            if fact.visibility is Visibility.SUMMARY_ONLY:
                if not fact.summary:
                    continue  # jamais le texte complet à la place du résumé
                text = fact.summary
            else:
                text = fact.text
            items.append(ShareItem(fact.category, text, fact.visibility))
            side.access_log.append(
                f"{now:%Y-%m-%d %H:%M} — {requester} a reçu "
                f"({CATEGORY_LABELS_FR[fact.category]}, {self._mode_label(fact.visibility)}) : « {text} »"
            )

        if not items:
            return ShareResult()
        return ShareResult(items=items, message=f"{len(items)} élément(s) partagé(s) avec tact.")

    @staticmethod
    def _mode_label(mode: Visibility) -> str:
        return {
            Visibility.FULL: "complet",
            Visibility.SUMMARY_ONLY: "résumé seulement",
            Visibility.ON_REQUEST: "sur demande",
            Visibility.ASK_BEFORE: "après accord",
        }[mode]

    # -- 7. Découverte en double aveugle -----------------------------------
    def authorize_interest(self, party: str, label: str) -> None:
        """Intérêt ou repère que la personne accepte de comparer en privé."""
        self._side(party).interests[_normalize(label)] = label.strip()

    def withdraw_interest(self, party: str, label: str) -> None:
        self._side(party).interests.pop(_normalize(label), None)

    def __blind(self, normalized: str) -> str:
        return hmac.new(self.__blind_salt, normalized.encode("utf-8"), hashlib.sha256).hexdigest()

    def common_ground(self, now: Optional[datetime] = None) -> CommonGroundResult:
        """Compare des empreintes salées et ne retourne que l'intersection.
        Les intérêts non partagés par l'autre ne ressortent jamais."""
        if not self.is_active:
            return CommonGroundResult()
        a = self._sides[PARTY_A].interests
        b = self._sides[PARTY_B].interests
        prints_b = {self.__blind(k) for k in b}
        shared_keys = sorted(k for k in a if self.__blind(k) in prints_b)
        shared = [a[k] for k in shared_keys]
        if not shared:
            return CommonGroundResult()
        stamp = (now or datetime.now()).strftime("%Y-%m-%d %H:%M")
        for key in shared_keys:
            self._sides[PARTY_A].access_log.append(
                f"{stamp} — Point commun mis de l'avant avec {PARTY_B} : « {a[key]} »"
            )
            self._sides[PARTY_B].access_log.append(
                f"{stamp} — Point commun mis de l'avant avec {PARTY_A} : « {b[key]} »"
            )
        return CommonGroundResult(
            shared=shared,
            message=f"{len(shared)} point(s) commun(s) réel(s) mis de l'avant.",
        )

    # -- 8. Journal d'accès et révocation -----------------------------------
    def access_log(self, owner: str) -> list[str]:
        """Journal en langage clair, lisible seulement par son propriétaire."""
        return list(self._side(owner).access_log)

    def revoke(self, by_party: str) -> str:
        """L'une ou l'autre personne peut rompre le lien, sans l'accord de l'autre."""
        self._side(by_party)
        self._revoked = True
        self._revoked_by = by_party
        self.party_a_accepted = False
        self.party_b_accepted = False
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        for side in self._sides.values():
            side.access_log.append(f"{stamp} — Lien rompu par {by_party} : partage arrêté dans les deux sens.")
        return REVOCATION_NOTICE
