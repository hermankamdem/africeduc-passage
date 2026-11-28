# Journal d'usage de l'IA

## Outils utilisés

- **Claude (Anthropic), assistant conversationnel** : conception étape par étape, écriture du
  code, des tests, des migrations et de la documentation. Il a écrit la grande majorité du
  code de ce dépôt ; je ne le cache pas.
- **Dans le produit** : appel optionnel à l'API Anthropic pour la synthèse du jour (voir le
  README, section « Mode dégradé »).

## Ce que je leur ai confié

Le plan du projet, l'architecture Django, les modèles de données, les badges à code tournant,
la synchronisation hors ligne, la détection des anomalies, les messages aux parents, la
synthèse assistée par IA, les tests automatisés et les trois documents (README, DECISIONS,
JOURNAL).

## Ce que j'ai fait moi-même

- J'ai choisi la pile : Python, ma pile la plus maîtrisée. L'assistant a recommandé Django
  plutôt que FastAPI ; j'ai suivi cette recommandation après avoir lu ses raisons (D1).
- J'ai installé l'environnement, créé le dépôt GitHub public et exécuté moi-même chaque
  commande : migrations, données de départ, tests, commits et envois.
- J'ai lu les erreurs affichées et corrigé celles venues de mes copies (voir plus bas), au
  lieu de les ignorer.
- J'ai vérifié qu'aucun secret n'est dans l'historique Git (`git log -S`).
- J'ai demandé une explication complète du projet avant de continuer, pour pouvoir le
  défendre en entretien.
- J'ai donné le nom HK_checking à l'application.
- J'ai moi-même sollicité mes références professionnelles.

## Cas où j'ai corrigé ce que l'assistant proposait

1. **Version de Django dans `requirements.txt`.** L'assistant avait écrit `django>=5.0,<6`,
   alors que `pip` avait installé Django 6.1.3. La CI aurait installé une autre version que
   la mienne. J'ai corrigé en `django>=6.1,<7`.
2. **Activation de l'environnement virtuel.** Les instructions donnaient la commande Linux
   avec la variante Windows en commentaire. J'ai exécuté la commande Linux, qui a échoué sous
   Windows, et les paquets se sont installés globalement. J'ai réactivé l'environnement avec
   `.venv\Scripts\activate` et réinstallé.

## Erreurs de ma part, détectées par les tests ou par Git

3. **Réglage oublié.** J'ai sauté l'ajout de `HORLOGE_ECART_MAX_S` dans `settings.py` : dix
   tests de synchronisation échouaient avec `AttributeError`. Je l'ai ajouté et les tests sont
   repassés.
4. **Ligne mal indentée dans `sync.py`.** Un scan avec une horloge inexploitable faisait planter
   la synchronisation (`UnboundLocalError`) au lieu d'être refusé. Le test
   `test_horloge_inexploitable_est_refusee` l'a révélé, et j'ai corrigé l'indentation.
5. **Champ placé dans la mauvaise classe.** J'ai mis le champ `chemin` dans la liste de choix
   `Origine` au lieu de `Synthese`, ce qui bloquait toutes les commandes. J'ai lu l'erreur,
   compris que cette énumération n'accepte que du texte, et déplacé le champ.
6. **Gabarit collé deux fois.** Django a signalé un bloc défini deux fois dans
   `connexion.html` ; j'ai nettoyé le fichier.
7. **Fichiers mal nommés.** `git status` m'a montré `.env.example.txt` et `ci.yaml` au mauvais
   endroit ; je les ai renommés et déplacés avant le premier commit.

## Ce que j'ai compris et que je peux expliquer

- **Badge tournant** : le badge est un code `uid.pas.signature`. La signature est calculée
  avec un secret qui reste sur le serveur et le code change toutes les 30 secondes, donc une
  photo devient inutile en moins de 90 secondes.
- **Synchronisation sans doublon** : chaque scan a un identifiant créé sur la tablette. La base
  refuse deux passages avec le même couple (appareil, identifiant), donc renvoyer un lot ne
  duplique rien, et la tablette ne retire un scan de sa file qu'après confirmation.
- **Horloge fausse** : à chaque lot, la tablette envoie son heure. Le serveur calcule l'écart,
  corrige l'heure du scan et garde l'heure brute, l'heure corrigée et l'écart.
- **Détection d'absence** : une absence ne déclenche aucun événement, donc une commande
  planifiée cherche chaque minute les fenêtres closes sans passage et crée l'anomalie, sans
  doublon grâce à une contrainte d'unicité.
- **Garde-fous de l'IA** : le code calcule tous les chiffres et le modèle ne fait que rédiger.
  Sa réponse est validée (JSON strict, aucun nombre inventé), puis le gabarit prend le relais
  en cas d'erreur, de réponse invalide ou de plafond de coût atteint.