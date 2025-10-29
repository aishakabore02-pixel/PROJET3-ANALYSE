# Analyseur d’investissements court terme

## Présentation (soutenance) — Résumé
- **À quoi sert le projet ?** Recommander automatiquement un panier d’actions à acheter aujourd’hui pour maximiser le bénéfice au bout de 2 ans, sous un budget limité.
- **Scénario d’amorce**: Un conseiller doit aider un client avec un budget de 500 000 F CFA à sélectionner quelques actions (sans fraction) pour obtenir le meilleur gain après 2 ans.
- **Problème & contraintes**:
  - Budget ≤ 500 000 F CFA
  - 0/1: chaque action au plus une fois, pas de fraction
  - Horizon de 2 ans; profit exprimé en % du coût
- **Données (entrée)**: pour chaque action: `id` (nom), `cost` (F CFA), `profit_pct` (pourcentage sur 2 ans)
- **Algorithmes choisis**:
  - Force brute (référence optimale sur petits jeux)
  - Optimisée gloutonne (tri par ratio profit/prix, très rapide)

Pseudocode (très court):

Force brute:
```text
best = []
pour chaque sous-ensemble S:
  si coût(S) ≤ budget et profit(S) > profit(best): best = S
```

Glouton:
```text
trier actions par (profit_reel/prix) desc
prendre tant que le budget le permet
```

- **Complexité (Big-O)**:
  - Force brute: Temps O(2^N), Mémoire O(N)
  - Glouton: Temps O(N log N), Mémoire O(N)
- **Évaluation expérimentale**:
  - Mesurer: coût total, profit total, temps d’exécution, mémoire (optionnel)
  - Présenter: tableaux et graphiques comparant force brute vs optimisée (par dataset)
- **Limites, cas particuliers, hypothèses**:
  - Glouton non garanti optimal; force brute coûteuse pour grands N
  - Ignorer lignes avec coût ≤ 0 ou profit < 0; encodage CSV utf-8-sig
  - Profits: `%` (data_test) ou nombre (dataset1/2) → convertis en gain réel
- **Comparaison avec « Sienna »**:
  - Exécuter nos méthodes sur Dataset 1 & 2
  - Comparer coûts/profits obtenus vs chiffres Sienna; discuter écarts (optimalité, filtrage, arrondis)
- **Plan de soutenance (10–20 min)**:
  1) Problème & données (2–3 min)
  2) Algorithmes & pseudocode (4–6 min)
  3) Big-O & implications (2–3 min)
  4) Résultats expérimentaux (3–5 min)
  5) Limites & discussion vs Sienna (2–3 min)

## 1. Contexte et objectifs
- **Cadrage métier**: aider un conseiller financier à composer, pour un client disposant d’un budget plafonné à 500 000 F CFA, un panier d’actions à acheter aujourd’hui afin de maximiser le bénéfice attendu au bout de 2 ans.
- **Objectif scientifique**: comparer de manière rigoureuse deux approches algorithmiques pour le même problème de sélection 0/1 d’actions (type sac à dos):
  - Une méthode de référence exhaustive (force brute) servant de « ground truth » sur petits jeux de données.
  - Une méthode optimisée gloutonne (ratio profit/prix) visant la rapidité avec un compromis potentiel sur l’optimalité.
- **Périmètre**:
  - Entrées issues de fichiers CSV structurés présents dans `data/`.
  - Aucune vente à découvert, pas d’achats fractionnés, pas de frais de transaction, pas de corrélation entre actions.
  - Horizon de 2 ans figé; profits fournis comme pourcentage du prix d’achat (ou déjà normalisés dans `data_test.csv`).
- **Hypothèses**:
  - Les pourcentages de profit représentent un gain estimé « tout compris » à 2 ans (pas de dividendes réinvestis modélisés).
  - Les prix sont exprimés en F CFA et strictement positifs; les profits attendus sont non négatifs.
  - Les données sources peuvent contenir des irrégularités (entêtes, encodage) gérées par `controllers/action_controller.py`.
- **Contraintes techniques**:
  - **Budget** ≤ 500 000 F CFA (`models/action_model.py` → `ActionModel.budget_max`).
  - Achat **0/1**: au plus une fois par action (pas de fraction).
  - **Intégrité**: lignes ignorées si `prix <= 0` ou `profit < 0` (qualité de données minimale).
- **Métriques d’évaluation**:
  - Bénéfice total (somme des profits réels en F CFA).
  - Rendement total = bénéfice total / coût total.
  - Coût total (doit respecter la contrainte budgétaire).
  - Temps d’exécution (et éventuellement mémoire) pour comparer la scalabilité.
- **Risques & limites**:
  - La gloutonne n’est pas garantie optimale; elle sert une logique temps réel/volumétrie.
  - La force brute explose en temps au-delà de petits N; usage pour validation/benchmark.
  - Les profits fournis sont des estimations; la performance réelle du marché peut diverger.
- **Livrables attendus**:
  - Recommandation d’un panier (liste d’actions choisies) avec coûts, profits, rendement.
  - Comparatifs force brute vs gloutonne sur plusieurs datasets (`data/`).
  - Traçabilité des hypothèses et limites pour la soutenance.
- **Positionnement pédagogique**:
  - Mettre en évidence le compromis optimalité/performances (exhaustif vs heuristique).
  - Discuter l’extension vers une **DP 0/1** pour garantir l’optimalité à grande échelle.

## 2. Architecture du projet
- `main.py`: CLI simple, choix de la méthode et du dataset.
- `controllers/action_controller.py`: lecture CSV (utf-8-sig), parsing, orchestration.
- `models/action_model.py`: calculs de profits, algorithmes (force brute, optimisée gloutonne).
- `views/action_view.py`: affichage des résultats (liste, coûts, profits, rendement).
- `data/`: jeux de données CSV (séparateur `;`).

## 3. Données et formats
- `data/data_test.csv` (petit dataset de démo)
  - Entêtes: `Actions; Cout par action (f cfa); Benefice après 2 ans`
  - Parsing: `ActionController._charger_test()` via `charger_actions()`
  - Profit: texte `%` → fraction (ex. `5%` → `0.05`)
- `data/dataset1_Python+P3.csv`, `data/dataset2_Python+P3.csv`
  - Entêtes: `name;price;profit_pct`
  - Parsing: `ActionController._charger_standard()` via `charger_actions()`
  - Profit: pourcentage numérique (ex. `12.25` → `0.1225`)
- **Encodage**: `utf-8-sig` pour tous les CSV (géré par `ActionController.charger_actions()`).

## 4. Calcul du profit
`models/action_model.py` → `ActionModel.calculer_gain(action)`
- `data_test.csv`: `profit_reel = prix * profit` (profit en fraction)
- `dataset1/2`: `profit_reel = prix * (profit / 100)` (profit en %)

## 5. Algorithmes
### 5.1 Force brute — optimal
`ActionModel.force_brute(actions)`
- Énumère toutes les combinaisons; conserve la meilleure sous budget.
- Complexité: Temps O(2^N · N), Mémoire O(N).

Pseudocode:
```text
best_profit = 0; best_combo = []
for r in 1..N:
  for combo in Combinaisons(actions, r):
    cost = Σ a.prix
    if cost <= budget:
      profit = Σ calculer_gain(a)
      if profit > best_profit:
        best_profit = profit; best_combo = combo
return best_combo, Σprix(best_combo), Σgain(best_combo)
```

### 5.2 Optimisée gloutonne — rapide
`ActionModel.optimisation(actions)`
- Trie par ratio `profit_reel/prix` (desc) et ajoute tant que budget.
- Complexité: Temps O(N log N), Mémoire O(N).

Pseudocode:
```text
enrichis = [{...a, ratio = calculer_gain(a)/a.prix} pour a in actions]
trier enrichis par ratio desc
chosen = []; cost = 0; profit = 0
pour a dans enrichis:
  si cost + a.prix <= budget:
    chosen += a
    cost   += a.prix
    profit += calculer_gain(a)
return chosen, cost, profit
```

> Remarque: une DP 0/1 (sac à dos) exacte est possible si l’optimalité garantie est requise.

## 6. Exécution
1) Installer les dépendances (si nécessaire):
```bash
pip install colorama
```
2) Lancer:
```bash
python main.py
```
3) Suivre le menu:
- Méthode 1 = Force brute
- Méthode 2 = Optimisée (gloutonne)
- Choisir un dataset dans `data/`

## 7. Résultats et exemples
- `data_test.csv` (Force brute)
  - Coût total ≈ 498 000 F CFA
  - Profit total ≈ 99 080 F CFA
  - Rendement total ≈ 19.9%
- `dataset1_Python+P3.csv` (Optimisée gloutonne — exemple fourni)
  - Coût total ≈ 499 940 F CFA
  - Profit total ≈ 198 507.80 F CFA
  - Rendement total ≈ 39.7%

Affichage: `views/action_view.py`
- Par action: `rendement` (en %) et `profit` (F CFA) calculés selon le type de dataset.
- Résumé: coût total, profit total, rendement total, temps d’exécution.

## 8. Comparaison avec « Sienna »
- Références Sienna (données utilisateur):
  - Dataset 1: Share-GRUT — Total cost: 498 760; Total return: 196.610
  - Dataset 2: Combinaison fournie — Total coût: 489.240; Profit: 193.780
- Observation: la gloutonne peut donner un profit différent (parfois supérieur ou inférieur), car non garantie optimale.
- Pour comparer rigoureusement et garantir l’optimalité, implémenter une **DP 0/1** et confronter les sorties à Sienna.

## 9. Validation & Qualité des données
- Lignes ignorées si `prix <= 0` ou `profit < 0` (message d’avertissement depuis `lire_donnees_standard()`).
- `data_test.csv`: entêtes exacts requis (alignés dans `lire_donnees_test()`).
- Recommandé: ajouter un récapitulatif (compteur) des lignes ignorées et des entêtes manquantes.

## 10. Limites & cas particuliers
- Glouton: non optimal dans tous les cas (heuristique).
- Force brute: impraticable pour grands N (exponentiel).
- Entrées: robustesse aux pourcentages (`%`), aux virgules/points décimaux, et encodage `utf-8-sig`.

## 11. Roadmap (suggestions)
- Option **DP 0/1** (sac à dos) avec mise à l’échelle des coûts pour garantir l’optimalité.
- Validation avancée (entêtes strictes, types, bornes, NA) et rapport de qualité des données.
- Export des résultats (CSV/JSON) et formatage (séparateurs de milliers).
- Benchmarks temps/mémoire (force brute vs optimisée vs DP) + graphiques.
- Slides de soutenance (pseudocode, organigrammes, complexité, comparaisons, limites).

## 12. Références de code
- Chargement/Parsing: `controllers/action_controller.py`
  - `charger_actions()`, `_charger_standard()`, `_charger_test()`
- Calculs & algorithmes: `models/action_model.py`
  - `calculer_gain()`, `force_brute()`, `optimisation()`
- Affichage: `views/action_view.py`
  - `afficher_resultats()`, `calculer_rendement()`

---

## FAQ & Dépannage
- "Des lignes sont ignorées sur dataset1/2" → Vérifier `price` et `profit_pct` > 0.
- "Caractères bizarres en tête" → Encodage `utf-8-sig` géré, vérifier que le CSV a `;` comme séparateur.
- "Différence avec Sienna" → La gloutonne n’est pas toujours optimale; utiliser une DP 0/1 pour valider l’optimalité.

## 13. Diagramme de flux (Mermaid)

```mermaid
flowchart TD
    A[Utilisateur lance main.py] --> B{Choisir méthode}
    B -->|A: Force brute| C[controllers/ActionController.executer_force_brute]
    B -->|B: Optimisée| D[controllers/ActionController.executer_optimise]
    C --> E[charger_actions()] --> F[models/ActionModel.force_brute]
    D --> E
    E -->|_charger_standard / _charger_test| G[(Liste d'actions valides)]
    F --> H[views/ActionView.afficher_resultats]
    D --> I[models/ActionModel.optimisation]
    I --> H
```

## 14. Tests reproductibles

- Jeu de test minuscule: `tests/data_small.csv` avec sortie attendue `tests/expected_small.txt`.
- Script de test: `tests/run_tests.py`

Exécuter:

```bash
python -m pip install colorama
python tests/run_tests.py
```

- Génère des sorties lisibles dans `results/`:
  - `small_bruteforce.txt`, `small_greedy.txt`, `small_summary.txt`.
  - Les assertions vérifient que force brute et glouton coïncident sur ce petit jeu.

## 15. Benchmark

- Script: `benchmark.py`
- Datasets pris en charge: `data/data_test.csv`, `data/dataset1_Python+P3.csv`, `data/dataset2_Python+P3.csv`, `tests/data_small.csv`.
- Résumé CSV écrit dans `results/benchmark.csv`; détails par run en `.txt`.

Exécuter:

```bash
python benchmark.py
```

Remarques:
- Force brute n'est exécutée automatiquement que pour n ≤ 25 (même seuil que le contrôleur).
- Le rendu texte est produit via `ActionView.render_result_text()` (sans couleurs) pour archivage.
