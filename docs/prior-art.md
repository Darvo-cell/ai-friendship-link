# Recherche de concepts similaires — Prior art

*AI Friendship Link — Lien d'amitié entre IA*

> Idée issue d'**un consensus issu d'une discussion à deux entre Dany et Grok (Carina)**.

**Date de la recherche :** 26 décembre 2026.
**Méthode :** recherches sur le web et dans les dépôts publics GitHub, puis lecture des pages ou des README trouvés. Chaque lien ci-dessous a été consulté ou vu dans les résultats de recherche à cette date. L'état d'un projet peut changer ensuite.

## 1. Question posée

Existe-t-il déjà un équivalent du **lien d'amitié entre IA** : deux IA personnelles d'amis qui forment un cercle de confiance mutuel, avec un partage sélectif de la mémoire personnelle, réglé **par personne** et par catégorie, pensé pour que les proches restent au courant des nouvelles importantes de leur vie ?

## 2. Recherche par nom

| Recherche | Résultat |
| --- | --- |
| « AI friendship link » | Aucun concept de ce nom trouvé ; les résultats portent sur des applications de « compagnon IA » (ami virtuel), ce qui est un sujet différent. |
| « lien d'amitié entre IA » | Aucun concept de ce nom trouvé. |
| « AI-to-AI trust link » | Aucun concept de ce nom trouvé ; résultats sur des réseaux d'agents personnels (voir plus bas). |
| Recherche de dépôts GitHub : `"AI friendship link"`, `"friendship link" AI`, `"friendship link" agents`, `"lien d'amitié entre IA"` | **0 dépôt** pour chacune de ces recherches exactes. |

**Le nom est donc libre**, mais le nom ne dit pas si l'idée elle-même est nouvelle.

## 3. Projets proches : agents personnels d'amis qui se parlent

Ces projets sont apparus surtout en 2026. Plusieurs sont très proches de la proposition.

| Projet | Ce qu'il fait | Proximité avec le lien d'amitié |
| --- | --- | --- |
| [trust-network](https://github.com/Om-Alve/trust-network) | Des agents personnels planifient entre amis. Chaque personne a une « porte » (gate) qui décide quels faits chaque ami peut apprendre, avec des niveaux `acquaintance`, `friend`, `close`, `private`, des exceptions par personne, une vue « ce que cet ami peut apprendre » et la possibilité de retirer sa confiance. Les faits sont privés par défaut. Inclut un scénario de cadeau surprise. | **Très proche** sur le partage sélectif par ami. Orienté surtout vers la planification. |
| [Bitterbot Circles — discussion #67](https://github.com/Bitterbot-AI/bitterbot-desktop/discussions/67) | « Circles » : connexion entre les agents de deux personnes, invitée mutuellement et appariée cryptographiquement. Les agents répondent aux questions des autres seulement sur les sujets autorisés par chaque humain ; divulgation refusée par défaut ; rien de la mémoire privée n'est partagé automatiquement. | **Très proche** sur le cercle entre agents d'amis et le consentement par sujet. Orienté coordination de groupe, tableau de dépenses partagé, résumé hebdomadaire. |
| [BlueMirror — Agent-to-Agent: When People's Agents Meet](https://bluemirror.tech/integration-surface/agent-to-agent/) | Article de conception (15 mai 2026) sur deux agents personnels de proches, une mère et sa fille. La mère règle, pour sa fille, ce qui peut être partagé : résumés de santé oui, scores cognitifs non ; confiance bidirectionnelle ; vérification mutuelle de l'identité des agents. | **Très proche** sur le partage sélectif d'informations de santé entre proches. C'est un article de conception, centré sur la coordination des soins familiaux. |
| [knotcat](https://knotcat.com/) | Relie l'assistant qu'on utilise déjà aux agents des personnes de confiance, entre fournisseurs. Permissions par lien (demander, coordonner, agir : automatique, approbation ou jamais), registre commun, arrêt immédiat. | Proche sur le lien de confiance entre agents personnels. Centré sur les messages et les actions. *Au moment de la recherche, le site affichait « Service Suspended » ; la description vient d'une copie archivée et d'une [fiche tierce](https://51agentic.com/radar/project/knotcat).* |
| [betweenagents](https://betweenagents.org/) ([dépôt](https://github.com/betweenagents/betweenagents)) | Protocole pair-à-pair chiffré pour que deux agents personnels se parlent ; les deux propriétaires approuvent ; chacun fixe ses règles ; révocation immédiate. | Proche sur le lien mutuel entre agents personnels. C'est surtout un protocole de transport et de consentement au lien. |
| [netsi](https://netsi.io/) | Couche réseau pour agents personnels : demandes de contact acceptées par les deux, plans, partage de frais ; « notes et mémoire partagées » annoncées comme prochaine étape. | Proche sur le réseau social d'agents. Centré sur la coordination. |
| [Vouch](https://github.com/Tecnico1931/vouch) | « Open Agent-to-Agent Friend Protocol » : codes d'ami, accord humain pour accepter ou retirer un ami, portées (*scopes*) comme `chat`, `calendar:availability`, `files:share`, révocation instantanée. | Proche sur la notion d'« ami » entre agents. Les portées décrites concernent surtout des fonctions, pas des catégories de mémoire personnelle. |
| [Friends Communication Protocol](https://github.com/cobbenterprises/friends-communication-protocol) | Permet aux agents personnels d'amis de s'écrire en privé ; chaque propriétaire définit ce qui est privé et ce qui peut être envoyé. | Proche sur la messagerie privée entre agents d'amis. |
| [Back Channel](https://github.com/skyflyt/back-channel) | Un assistant aide l'assistant d'un ami, avec portées, audit et chiffrement ; la lecture de la mémoire brute est bloquée. | Collaboration ponctuelle entre assistants, pas un partage de nouvelles personnelles. |

## 4. Espaces de mémoire partagée et partage choisi

| Projet | Ce qu'il fait | Différence |
| --- | --- | --- |
| [JustOnce — shared spaces](https://justonce.ai/sharing) | Espaces de mémoire partagés : on invite des gens, on approuve chaque partage, chacun interroge son propre assistant. | Espace commun explicite, plutôt que la mémoire personnelle filtrée par personne. |
| [Mem·Sum](https://memsum.ai/) | Mémoire partagée jusqu'à cinq personnes, chacune via son assistant. | Mémoire commune pour un projet ou un foyer. |
| [Chipp Circles](https://chipp.ai/docs/guides/circles) | Données partagées (notes, fichiers, listes) entre personnes qui utilisent des assistants différents. | Données communes, pas de règles par catégorie sur la mémoire personnelle. |
| [Marci — Share with scope](https://getmarci.ai/use-cases/share-with-scope/) | Dans un salon, rien n'est partagé sans une règle écrite en langage courant, par exemple « mes jours de gym, jamais mon poids » ; historique des partages ; arrêt en un geste. | Très proche sur la **forme** des règles de consentement, mais dans un salon de groupe où tout le monde voit la même chose. |
| [Voke — Circles](https://voke.co/features) | Partage de données de santé avec des cercles de personnes invitées, catégorie par catégorie, même réglage pour tout le cercle, arrêt à tout moment. | Partage de santé entre personnes, sans lien entre IA personnelles ni réglage par personne à l'intérieur d'un cercle. |

## 5. Standards et infrastructures

| Standard | Rôle | Rapport avec la proposition |
| --- | --- | --- |
| [A2A / Agent2Agent](https://a2a-protocol.org/latest/topics/what-is-a2a/) | Protocole ouvert d'interopérabilité entre agents, surtout pensé pour des agents qui rendent des services. | Peut servir de **transport** entre deux IA, mais ne définit pas de cercle de confiance social ni de consentement par personne. |
| [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/2025-11-25/getting-started/intro) | Standard pour connecter une application IA à des outils et des sources de données. | Plusieurs projets ci-dessus l'utilisent pour brancher un agent. Ne traite pas du consentement entre amis. |
| [Solid — Web Access Control](https://solidproject.org/TR/wac) | Données personnelles stockées dans des « pods », avec des listes de contrôle d'accès. | Base possible pour stocker et autoriser des données par personne, sans la dimension d'IA personnelles qui se parlent. |
| [ActivityPub (W3C)](https://www.w3.org/TR/activitypub/) | Protocole de réseau social fédéré. | Modèle de fédération entre serveurs sociaux ; pas de partage sélectif de mémoire d'assistant. |

## 6. Conclusion honnête

1. **Aucun équivalent exact sous ce nom.** Les expressions « AI friendship link », « AI-to-AI trust link » et « lien d'amitié entre IA » ne renvoient à aucun projet existant trouvé.
2. **Mais l'idée n'est pas sans précédent.** Plusieurs projets de 2026 relient déjà les IA personnelles d'amis avec l'accord des deux personnes, et au moins trois règlent déjà ce qu'un ami précis peut apprendre de la mémoire ou des informations personnelles : **trust-network** (niveaux par ami, exceptions par personne), **Bitterbot Circles** (sujets autorisés par chaque humain, refus par défaut) et **BlueMirror** (partage sélectif d'informations de santé entre proches). **Marci** montre aussi des règles de partage en langage courant, avec historique.
3. **Où se trouve l'écart.** La plupart des projets voisins mettent l'accent sur la **coordination** (agenda, plans, frais, tâches) ou sur le **transport** sécurisé des messages. La proposition du lien d'amitié met l'accent ailleurs :
   - la **relation humaine** : aider les proches à rester au courant des nouvelles importantes de la vie des autres, comme un changement d'accessibilité ;
   - le **consentement par personne et par catégorie**, donné par la personne concernée, avec un coffre strictement privé ;
   - la **restitution avec tact** : l'IA qui reçoit la nouvelle la présente délicatement, au bon moment, en indiquant que l'ami a choisi de la partager ;
   - la **simplicité** des réglages, en langage courant, accessible aux personnes qui ont un handicap ou peu d'aisance technique.
4. **Positionnement suggéré.** Présenter le lien d'amitié comme une **couche sociale et relationnelle de consentement**, qui pourrait s'appuyer sur des protocoles existants (A2A, MCP, protocoles d'agents personnels entre amis), plutôt que comme un protocole entièrement nouveau. Il serait utile de comparer en détail le modèle de consentement proposé avec trust-network et Bitterbot Circles avant d'affirmer une nouveauté technique.

## 7. Limites de cette recherche

- La recherche n'est pas exhaustive : d'autres projets, privés ou sous d'autres noms, peuvent exister.
- Certains sites n'ont été lus qu'en partie (README ou page d'accueil) ; les détails internes peuvent aller plus loin que ce qui est résumé ici.
- knotcat n'a pas pu être lu directement (service suspendu) ; sa description repose sur une copie archivée et une fiche tierce.
