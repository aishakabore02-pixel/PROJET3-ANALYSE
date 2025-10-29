# controllers/action_controller.py
import csv
import time
from models.action_model import ActionModel
from views.action_view import ActionView
from colorama import init, Fore, Style

class ActionController:
    def __init__(self, fichier_csv):
        self.model = ActionModel(fichier_csv)
        self.view = ActionView()
        init()

    def charger_actions(self):
        try:
            with open(self.model.fichier_csv, newline='', encoding='utf-8-sig') as f:
                if 'data_test.csv' in self.model.fichier_csv:
                    return self._charger_test(f)
                else:
                    return self._charger_standard(f)
        except FileNotFoundError:
            print(f"{Fore.RED}Erreur : fichier introuvable.{Style.RESET_ALL}")
            return []

    def _charger_standard(self, f):
        actions = []
        reader = csv.reader(f, delimiter=';')
        next(reader)
        invalid_count = 0
        for row in reader:
            try:
                nom = row[0].strip()
                prix = float(row[1].strip())
                profit = float(row[2].strip())
                # Filtrage: prix positif, profit positif, et prix <= budget
                if prix <= 0 or profit <= 0 or prix > self.model.budget_max:
                    invalid_count += 1
                    continue
                actions.append({'nom': nom, 'prix': round(prix, 2), 'profit': profit, 'fichier_csv': self.model.fichier_csv})
            except Exception:
                invalid_count += 1
                continue
        if invalid_count:
            print(f"{Fore.YELLOW}⚠ {invalid_count} lignes ignorées (données invalides ou hors budget){Style.RESET_ALL}")
        return actions

    def _charger_test(self, f):
        actions=[]
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            try:
                prix = float(row[' Cout par action (f cfa)'].strip())
                profit = float(row[' Benefice après 2 ans'].replace('%','').strip())/100
                if prix<=0 or profit<0:
                    continue
                actions.append({'nom':row['Actions'].strip(),'prix':round(prix,2),'profit':profit,'fichier_csv':self.model.fichier_csv})
            except:
                continue
        return actions

    def executer_force_brute(self):
        actions = self.charger_actions()
        if actions:
            print(f"\n{Fore.CYAN}Analyse de {len(actions)} actions...{Style.RESET_ALL}")
            # Protection contre l'explosion combinatoire
            if len(actions) > 25:
                print(f"{Fore.MAGENTA}Je bascule automatiquement sur l'analyse optimisée (jeu de données trop grand pour la force brute).{Style.RESET_ALL}")
                start = time.time()
                combinaison, cout, profit = self.model.optimisation(actions)
                temps = time.time() - start
                self.view.afficher_resultats(combinaison, cout, profit, temps)
                return
            start = time.time()
            combinaison, cout, profit = self.model.force_brute(actions)
            temps = time.time() - start
            self.view.afficher_resultats(combinaison, cout, profit, temps)

    def executer_optimise(self):
        actions = self.charger_actions()
        if actions:
            print(f"\n{Fore.CYAN}Analyse de {len(actions)} actions...{Style.RESET_ALL}")
            start=time.time()
            combinaison, cout, profit = self.model.optimisation(actions)
            temps = time.time()-start
            self.view.afficher_resultats(combinaison, cout, profit, temps)
