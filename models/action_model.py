# models/action_model.py
from itertools import combinations
from typing import List, Dict, Tuple

class ActionModel:
    def __init__(self, fichier_csv: str):
        self.fichier_csv = fichier_csv
        self.budget_max = 500000.0

    def calculer_gain(self, action: Dict) -> float:
        if 'data_test.csv' in self.fichier_csv:
            return action['prix'] * action['profit']
        else:
            return float(action['profit']) * (float(action['prix'])/100)

    def force_brute(self, actions: List[Dict]) -> Tuple[List[Dict], float, float]:
        meilleure_combinaison = []
        meilleur_gain = 0
        meilleur_cout = 0

        for r in range(1, len(actions)+1):
            for combo in combinations(actions, r):
                cout_total = sum(a['prix'] for a in combo)
                if cout_total <= self.budget_max:
                    profit_total = sum(self.calculer_gain(a) for a in combo)
                    if profit_total > meilleur_gain:
                        meilleur_gain = profit_total
                        meilleure_combinaison = list(combo)
                        meilleur_cout = cout_total
        return meilleure_combinaison, meilleur_cout, meilleur_gain

    def optimisation(self, actions: List[Dict]) -> Tuple[List[Dict], float, float]:
        actions_ratio = []
        for a in actions:
            gain = self.calculer_gain(a)
            ratio = gain / a['prix']
            actions_ratio.append({**a, 'ratio': ratio})

        actions_tries = sorted(actions_ratio, key=lambda x: x['ratio'], reverse=True)
        combinaison = []
        cout_total = 0
        profit_total = 0

        for a in actions_tries:
            if cout_total + a['prix'] <= self.budget_max:
                combinaison.append(a)
                cout_total += a['prix']
                profit_total += self.calculer_gain(a)
        return combinaison, cout_total, profit_total
