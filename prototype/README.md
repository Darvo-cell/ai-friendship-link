# Prototype — AI Friendship Link / Lien d'amitié entre IA

> Idée issue d'**un consensus issu d'une discussion à deux entre Dany et Grok (Carina)**.
>
> *Idea born from a consensus in a two-way discussion between Dany and Grok (Carina).*

Simulateur local, en **Python 3 sans aucune dépendance externe** (bibliothèque standard seulement). Il illustre les règles du lien d'amitié ; ce n'est pas une implémentation de sécurité pour la production.

*A local simulator in Python 3 with zero external dependencies (standard library only). It illustrates the friendship-link rules; it is not a production security implementation.*

## Lancer / Run

Depuis la racine du dépôt / From the repository root:

```bash
python3 prototype/demo.py
python3 -m unittest discover -s prototype -v
```

## Fichiers / Files

| Fichier / File | Contenu / Content |
| --- | --- |
| `friendship_link.py` | Moteur : accord mutuel, paliers, alignement discret, constance multi-canaux, jardin secret, faits partageables, double aveugle, journal, révocation. / Engine implementing all link rules. |
| `demo.py` | Démonstration en français, scénario par scénario. / French end-to-end demo. |
| `test_friendship_link.py` | Tests unitaires des invariants. / Unit tests for every invariant. |

## Règles illustrées / Rules illustrated

- **Accord mutuel** : rien ne circule tant que Personne A et Personne B n'ont pas accepté. / Nothing flows until both accept.
- **Alignement discret** : le palier effectif est le plus bas des deux, sans révéler le choix de l'autre. / Effective tier is the lowest of the two, without exposing either choice.
- **Constance** : signaux légers (compteurs) sur les canaux autorisés seulement ; l'IA suggère, la personne décide. / Lightweight signals on authorized channels only; the AI suggests, the person decides.
- **Jardin secret** : stockage séparé, sans lecture possible par le module de partage. / Separate storage with no read path for the sharing module.
- **Saine amitié** : expiration, filtre contre le commérage et la nuisance, résumé seulement, sur demande, me prévenir avant. / Expiration, healthy-friendship filter, summary only, on request, ask before.
- **Double aveugle** : seules les correspondances réelles ressortent. / Only genuine shared points surface.
- **Journal et révocation** : journal en langage clair pour le propriétaire ; révocation immédiate dans les deux sens, avec la limite honnête du « désapprentissage ». / Plain-language owner log; instant two-way revocation with the honest "unlearning" limit.
