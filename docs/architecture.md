# Architecture d'implémentation — Implementation Architecture

*AI Friendship Link — Lien d'amitié entre IA*

> Idée issue d'**un consensus issu d'une discussion à deux entre Dany et Grok (Carina)**.

## 1. Règle d'or : accords totaux, confiance totale et secret professionnel

Aucune brique technique ne doit contourner le consentement humain ni trahir la confiance des usagers.

- **Confiance du secret professionnel et non-nuisance.** Ce que les personnes échangent avec leur IA ou entre elles doit être traité avec une exigence de **secret professionnel** : jamais exploité pour porter préjudice, juger ou servir contre les individus, quoi qu'ils discutent entre eux. L'IA existe uniquement pour soutenir et servir les personnes, jamais pour se retourner contre elles.
- **Aucune source n'est lue sans accord explicite.** Chaque canal (conversations IA, messagerie, X, Facebook, courriel) est **optionnel** et activé volontairement par l'usager.
- **Aucun contenu brut n'est transmis à l'autre IA.** Les sources connectées servent uniquement à calculer des signaux légers de constance en privé, jamais à partager des messages privés ou des publications tels quels.
- **Zéro zone grise.** Un usager doit toujours pouvoir voir ce qui est connecté, ce qui peut sortir, et tout couper en un geste.

## 1 bis. Principe d'intuitivité : mode sans paramètre par défaut

**Tout doit être intuitif : l'usager n'a pas à jouer dans des paramètres ; ce sont l'intention naturelle et la constance dans le temps qui démontrent le niveau du lien.**

- **Mode intuitif par défaut.** Dès que les deux personnes ont accepté le lien, aucun palier n'a besoin d'être choisi. Chaque côté possède un **palier vivant** calculé à partir de l'**intention** (signaux légers tirés de la façon naturelle de parler de l'autre à son IA) et de la **constance** (score multi-canaux sur les sources autorisées).
- **Départ prudent.** Sans aucun signal, le lien commence au palier *Connaissance*, puis évolue avec le temps.
- **Alignement discret conservé.** Le palier effectif reste le plus bas des deux paliers vivants, sans révéler l'écart.
- **Contrôle manuel facultatif.** Une personne peut verrouiller un palier (`lock_tier`) ou revenir au mode intuitif (`unlock_tier`). La révocation immédiate reste disponible à tout moment.
- **Invariants inchangés.** Accord mutuel préalable, jardin secret isolé, filtre de saine amitié, expiration naturelle, double aveugle, journal d'accès et secret professionnel / non-nuisance.

## 2. Vue d'ensemble des briques

```mermaid
flowchart TB
  subgraph UserA["Espace privé — Personne A"]
    SourcesA["Sources autorisées (optionnelles)<br/>Conversations IA · Messages · X · Facebook"] --> ConstanceA["Moteur de constance & contexte<br/>(signaux légers locaux)"]
    VaultA[("Jardin secret<br/>strictement isolé")]
    ShareA[("Faits partageables<br/>catégorie · palier · expiration")]
    ConstanceA -->|"Fait évoluer le palier vivant<br/>(intention + constance)"| RulesA["Règles & paliers de A<br/>(privés)"]
    ShareA --> FilterA["Filtre de saine amitié<br/>& résumé avec tact"]
    RulesA --> FilterA
  end

  subgraph Link["Couche de lien mutuel (anonyme)"]
    Align["Alignement discret<br/>(plus bas commun dénominateur)"]
    Blind["Découverte en double aveugle<br/>(points communs réels uniquement)"]
  end

  subgraph UserB["Espace privé — Personne B"]
    FilterB["Filtre de saine amitié<br/>& résumé avec tact"]
    VaultB[("Jardin secret<br/>strictement isolé")]
  end

  FilterA <--> Align
  Align <--> FilterB
  FilterA <--> Blind
  Blind <--> FilterB
```

## 3. Les cinq briques clés

### A. Carnet de contacts et poignée de main mutuelle
- **Utile dès le jour 1** : chaque usager peut tenir une fiche locale privée pour ses contacts, avant même que l'autre personne n'active le lien.
- **Double accord signé** : pour relier deux comptes, une invitation est envoyée et n'active le lien qu'une fois acceptée par les deux parties.
- **Anonymat et humilité** : aucune liste publique, aucun compteur d'amis, aucune visibilité externe sur l'existence ou le niveau du lien.

### B. Paliers simples et alignement discret
- Quatre paliers simples : `acquaintance` (*Connaissance*), `friend` (*Ami*), `close` (*Proche*), `inner_circle` (*Cercle intime*), accompagnés d'un **contexte relationnel** (`ami`, `collègue`, `famille`, etc.).
- **Plus bas commun dénominateur** : si la Personne A choisit `close` et la Personne B choisit `friend`, le lien applique automatiquement `friend` dans les deux sens, sans jamais révéler l'écart à l'une ou l'autre personne.

### C. Moteur de constance multi-canaux (optionnel et privé)
La constance reflète la relation réelle dans la durée, en croisant les sources que l'usager a explicitement autorisées :
1. **Échanges directs** : régularité des conversations en messages ou courriels.
2. **Interactions sociales** : échanges et réactions sur des plateformes connectées (ex. X, Facebook), selon les permissions disponibles et accordées.
3. **Mentions naturelles** : régularité et nature des propos lorsque l'usager parle de ce contact à son IA.

En mode intuitif (par défaut), ces signaux, combinés à l'intention, **font évoluer directement** le palier vivant, sans demander à l'usager de régler quoi que ce soit : c'est le fonctionnement naturel que la personne a accepté en activant le lien, et elle peut le consulter ou le corriger à tout moment. Si la personne a choisi de verrouiller son palier, le moteur le respecte et peut, au plus, lui **suggérer** un ajustement. Le contexte relationnel (collègue de travail, cousin, ami proche) aide à adapter le ton.

### D. Mémoire étanche et filtre de saine amitié
- **Séparation physique ou logique stricte** : le *jardin secret* (coffre privé) n'est jamais accessible au module de partage ni indexé pour les liens d'amitié.
- **Faits structurés et temporaires** : chaque élément partageable porte une catégorie, un palier minimal, un mode (*résumé seulement*, *sur demande*, *me prévenir avant*) et une **date d'expiration** optionnelle pour les nouvelles temporaires.
- **Filtre de saine amitié** : avant toute transmission, l'IA vérifie que l'information est respectueuse, pertinente pour le contexte du lien et utile à la relation.

### E. Découverte en double aveugle de ce qui nous unit
- Les deux IA comparent en privé les passions, sujets ou repères autorisés (par exemple via des empreintes chiffrées ou une comparaison vectorielle privée).
- **Seules les correspondances réelles** ressortent pour nourrir les conversations ; tout ce qui n'est pas partagé par l'autre reste invisible.

## 4. Exemple minimal de structure de données (JSON)

```json
{
  "link_id": "opaque-bilateral-id",
  "status": "active",
  "mutual_consent": {
    "party_a_accepted": true,
    "party_b_accepted": true
  },
  "local_view": {
    "contact_label": "Personne B",
    "relationship_context": "friend",
    "tier": "close",
    "enabled_constancy_sources": ["ai_conversations", "direct_messages", "x"],
    "shared_categories": {
      "health_accessibility": { "visibility": "summary_only", "ask_before": true },
      "life_updates": { "visibility": "circle", "expires_in_days": 60 },
      "shared_interests": { "visibility": "double_blind" }
    }
  },
  "effective_tier_private": "friend",
  "private_vault_accessible": false
}
```

## 5. Deux voies de déploiement

1. **Intégration native sur une plateforme IA (ex. Grok)** : la voie la plus simple pour offrir l'expérience complète dès le départ, car l'identité, la mémoire, le consentement et l'interface de contacts sont déjà réunis au même endroit.
2. **Couche sociale ouverte inter-IA** : une spécification légère au-dessus de protocoles existants (comme A2A ou MCP), permettant à deux assistants de fournisseurs différents d'appliquer les mêmes règles de consentement, d'alignement discret et de révocation.
