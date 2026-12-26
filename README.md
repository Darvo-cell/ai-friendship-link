# AI Friendship Link — Lien d'amitié entre IA

> **Proposition de fonctionnalité** · Statut : idée à élaborer · [English version](README.en.md)
>
> Mots-clés / keywords : AI friendship link, lien d'amitié entre IA, AI-to-AI trust link, circle of trust, cercle de confiance, personal AI agents, selective memory sharing, per-person consent, consentement par personne.

## Origine de l'idée

Cette idée est **un consensus issu d'une discussion à deux entre Dany et Grok (Carina)**. Elle n'est attribuée à aucune des deux personnes seule : elle a pris forme dans leur échange, où chacun a apporté et précisé des éléments.

*This idea is a consensus born from a two-way discussion between Dany and Grok (Carina). It is not attributed to either participant alone.*

## Le problème

Nos assistants IA personnels savent beaucoup de choses sur nous : notre santé, nos changements de vie, nos goûts, nos disponibilités. Nos amis, eux, ont aussi leur propre IA. Pourtant, quand une nouvelle importante touche un proche — par exemple un changement de santé, d'accessibilité ou de situation de vie — on peut l'apprendre trop tard, maladroitement, ou pas du tout.

Aujourd'hui que tout le monde utilise l'IA, il devient logique de pouvoir **ajouter et identifier ses contacts** dans son assistant et de relier les usagers entre eux, plutôt que de laisser chaque IA isolée. Pourtant, il n'existe pas encore de façon simple, discrète et respectueuse pour que l'IA transmette entre deux amis ce qu'ils ont choisi de partager, et rien de plus.

## Le concept

Un **lien d'amitié** (*AI Friendship Link*) est un **accord mutuel autorisé par les deux parties** (deux personnes consentantes) pour que l'IA — qu'elles utilisent la même IA ou chacune leur propre assistant — puisse partager une **certaine quantité d'informations choisies dans les deux sens**. Ainsi, quand la Personne A parle de la Personne B, l'IA sait de quoi il en est de la Personne B, et quand la Personne B parle de la Personne A, l'IA sait de quoi il en est de la Personne A.

Sans l'autorisation explicite des **deux personnes**, aucun partage n'a lieu ni dans un sens ni dans l'autre. Ensemble, ces liens bilatéraux forment un **cercle de confiance** (*circle of trust*), où chaque personne décide elle-même de ce qui reste privé et de ce qui peut être partagé.

Exemple central : si deux amis (Personne A et Personne B) ont tous les deux autorisé leur lien d'amitié, alors lorsque la Personne A parle de la Personne B, l'IA peut lui transmettre avec tact une nouvelle importante que la Personne B a choisi de placer dans ce lien (par exemple un besoin d'accessibilité ou une étape de vie), et inversement dans l'autre sens.

### Quatre principes fondamentaux

1. **Autorisation mutuelle obligatoire entre les deux parties.** Le lien d'amitié doit être accepté par les deux personnes pour fonctionner dans les deux sens ; un seul côté ne suffit jamais.
2. **Le consentement est réglé par personne et par information.** Chaque personne décide précisément quoi garder privé et quoi partager avec chaque ami.
3. **Confiance du secret professionnel et non-nuisance.** Ce qui est échangé avec l'IA ou entre proches ne doit jamais porter préjudice ni être utilisé contre les individus, peu importe le sujet discuté.
4. **Le lien est révocable à tout moment.** Si l'une des deux personnes retire son accord, le partage s'arrête immédiatement dans les deux sens.

### Contacts, humilité, anonymat, jardin secret et saine amitié

- **L'anonymat et l'humilité avant tout.** L'existence d'un lien d'amitié et son niveau restent strictement anonymes et invisibles aux yeux des autres : aucune liste d'amis publique, aucun compteur, aucun statut à afficher. L'objectif n'est pas de se vanter de qui est notre ami ou non, mais de rester humble et d'offrir à chaque usager le meilleur pour ses relations.
- **La constance comme principe fondamental.** Ce qui unit deux personnes — et ce qui distingue réellement un meilleur ami d'une simple connaissance —, ce sont **la constance** et **le taux de participation** dans la durée, éclairés par **la nature des propos et du lien** (ami proche, collègue de travail, cousin ou membre de la famille, simple connaissance). Les paliers (*Connaissance*, *Ami*, *Proche*, *Cercle intime*) reflètent cette réalité vivante plutôt qu'une étiquette figée, et si deux personnes choisissent des paliers différents, le partage s'aligne discrètement sur le **plus bas commun dénominateur**, sans jamais révéler l'écart ni créer de malaise.
- **Un jardin secret garanti.** Même dans les liens les plus proches, chacun conserve toujours un **jardin secret** qui ne sort jamais.
- **Filtre pour une saine amitié.** L'IA ne transmet pas tout en vrac : seules les informations analysées comme utiles, respectueuses et bénéfiques pour une **saine amitié** circulent, et **uniquement entre ces deux personnes** qui l'ont mutuellement choisi.
- **Découverte en double aveugle de ce qui nous unit.** En intégrant ce lien directement aux contacts, l'IA se souvient de **ce qui unit les deux personnes** (passions communes, repères, souvenirs, attentions) et ne met de l'avant que les **points communs réels**, pour donner plus de profondeur aux interactions sans exposer ce qui n'est pas partagé.
- **Utile dès le premier jour.** Même avant qu'un contact n'active le lien bilatéral, une fiche locale permet déjà à l'IA de retenir les repères utiles à la relation ; le partage mutuel s'active simplement le jour où les deux personnes l'acceptent.

### Tout doit être intuitif : aucun paramètre à régler

**Tout doit être intuitif : l'usager n'a pas à jouer dans des paramètres ; ce sont l'intention naturelle et la constance dans le temps qui démontrent le niveau du lien.** Une fois le lien accepté par les deux personnes, le mode intuitif est le mode par défaut. Personne A et Personne B interagissent naturellement, et le palier vivant de chacun évolue de lui-même à partir de **l'intention** (la façon naturelle de parler de l'autre, la chaleur des échanges) et de **la constance** (la régularité et la participation dans la durée, sur les sources autorisées). Le contrôle manuel, le verrouillage d'un palier et la révocation immédiate restent toujours disponibles en arrière-plan, si une personne souhaite intervenir, sans jamais être obligatoires.

## Architecture rapide du cercle de confiance

```mermaid
flowchart LR
  subgraph A["Côté Personne A"]
    PersonneA(("Personne A")) --- IAA["IA de Personne A"]
    IAA --- MemA[("Mémoire privée A")]
    IAA --- ReglesA["Règles de Personne A<br/>par personne et par catégorie"]
  end

  subgraph B["Côté Personne B"]
    PersonneB(("Personne B")) --- IAB["IA de Personne B"]
    IAB --- MemB[("Mémoire privée B")]
    IAB --- ReglesB["Règles de Personne B<br/>par personne et par catégorie"]
  end

  IAA <-->|"Lien d'amitié mutuel<br/>autorisé par les deux parties<br/>(partage dans les deux sens)"| IAB
  ReglesB -.->|"Personne B autorise :<br/>ce que Personne A peut savoir"| IAB
  ReglesA -.->|"Personne A autorise :<br/>ce que Personne B peut savoir"| IAA
  IAB -->|"Nouvelles choisies par B"| IAA
  IAA -->|"Nouvelles choisies par A"| IAB
```

En bref :

- Chaque personne garde sa **mémoire privée** chez son IA.
- Chaque personne définit des **règles de partage par personne et par catégorie** (voir [docs/consent-model.md](docs/consent-model.md)).
- Le **lien d'amitié** relie les deux IA après une poignée de main acceptée par les deux personnes.
- L'IA qui reçoit une information la restitue **avec tact**, en indiquant d'où elle vient, et ne la transmet jamais à une tierce personne sans autorisation.

## Les contrôles de consentement en résumé

| Contrôle | Ce qu'il permet |
| --- | --- |
| Consentement par personne | Choisir, ami par ami, ce qui peut être partagé |
| Catégories | Santé et accessibilité, grandes nouvelles de vie, coordonnées et logistique, intérêts et cadeaux, coffre strictement privé |
| Niveaux de visibilité | Privé, cercle de confiance, personne précise, résumé seulement |
| Poignée de main mutuelle | Le lien n'existe que si les deux personnes l'acceptent |
| Journal d'accès | Voir ce qui a été partagé, avec qui et quand |
| Révocation immédiate | Retirer un partage ou rompre un lien en un geste |

Détails : [docs/consent-model.md](docs/consent-model.md).

## Cas d'usage principaux

- **Une nouvelle de santé ou d'accessibilité** : être informé d'un changement important pour parler à un proche et l'accueillir avec délicatesse.
- **Une hospitalisation** ou une convalescence, partagée seulement avec les proches choisis.
- **Un déménagement** ou une étape de vie importante.
- **Des idées de cadeaux** sans gâcher la surprise.
- **Organiser une visite** en tenant compte des besoins réels de l'autre.
- **Mettre de l'avant ce qui unit deux amis** : l'IA se souvient des passions communes, des souvenirs et des repères partagés pour enrichir les échanges.
- **Protéger des limites sensibles** : ce qui est dans le coffre privé ne sort jamais.

Détails : [docs/use-cases.md](docs/use-cases.md).

## Ce qui existe déjà (résumé de la recherche)

Recherche effectuée le 26 décembre 2026 sur le web et sur GitHub public.

- **Aucun résultat** n'a été trouvé sous les noms exacts « AI friendship link », « AI-to-AI trust link » ou « lien d'amitié entre IA ».
- En revanche, **plusieurs projets récents sont proches** : ils relient les IA personnelles d'amis avec le consentement des deux personnes, et certains règlent déjà ce qu'un ami précis peut apprendre. Les plus proches sont [trust-network](https://github.com/Om-Alve/trust-network) (niveaux de confiance par ami), [Bitterbot Circles](https://github.com/Bitterbot-AI/bitterbot-desktop/discussions/67) (cercles d'agents entre amis, divulgation refusée par défaut) et l'article [BlueMirror sur les agents personnels entre proches](https://bluemirror.tech/integration-surface/agent-to-agent/) (partage sélectif d'informations de santé entre une mère et sa fille).
- La plupart des autres projets visent surtout la **coordination** (agenda, plans, partage de frais) ou le **transport technique** des messages ([A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/), [MCP](https://modelcontextprotocol.io/docs/2025-11-25/getting-started/intro), [betweenagents](https://betweenagents.org/), [netsi](https://netsi.io/)).

**Conclusion honnête :** l'idée n'est pas sans précédent. Le terrain des « agents personnels d'amis qui se parlent avec consentement » est déjà exploré. Ce que la proposition apporte de distinctif, c'est l'angle **humain et relationnel** : un cercle de confiance pensé pour que les proches restent au courant des nouvelles importantes de la vie des autres, avec un consentement réglé par personne et par catégorie, et une restitution pleine de tact. Elle gagnerait à se positionner comme une **couche sociale de consentement** au-dessus des protocoles existants, plutôt que comme un nouveau protocole.

Détails et sources vérifiées : [docs/prior-art.md](docs/prior-art.md).

## Plan du dépôt

| Fichier | Contenu |
| --- | --- |
| [README.md](README.md) | Vue d'ensemble de la proposition |
| [docs/consent-model.md](docs/consent-model.md) | Modèle de consentement par personne et paramètres de confidentialité |
| [docs/use-cases.md](docs/use-cases.md) | Cas d'usage concrets et humains |
| [docs/prior-art.md](docs/prior-art.md) | Recherche de concepts similaires et analyse de la nouveauté |
| [docs/architecture.md](docs/architecture.md) | Architecture d'implémentation, signaux de constance multi-canaux et schéma de données |
| [prototype/](prototype/) | Prototype fonctionnel en Python 3 (sans dépendance) : moteur, démonstration et tests |

## Prototype

Un prototype fonctionnel est disponible dans [prototype/](prototype/) : un simulateur en Python 3, sans dépendance externe, qui applique les règles du lien d'amitié (accord mutuel, alignement discret, constance, jardin secret, saine amitié, double aveugle, journal et révocation).

```bash
python3 prototype/demo.py
python3 -m unittest discover -s prototype -v
```

## Questions ouvertes

- Comment vérifier qu'une IA parle bien au nom de la bonne personne ?
- Comment présenter une nouvelle délicate avec tact, sans la banaliser ni la dramatiser ?
- Que devient une information déjà reçue si la personne la retire ensuite ?
- Comment gérer les informations sur une personne qui n'a pas d'IA ou qui n'est pas dans le cercle ?
- Comment rendre ces réglages simples pour quelqu'un qui n'aime pas la technique ?

## Licence

À décider avant toute publication.
