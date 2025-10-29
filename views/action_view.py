# views/action_view.py
from colorama import Fore, Style

class ActionView:
    def calculer_rendement(self, action, fichier_csv):
        if 'data_test.csv' in fichier_csv:
            return action['profit']*100
        else:
            return action['profit']

    def afficher_resultats(self, combinaison, cout_total, profit_total, temps_exec):
        print("\n" + "="*60)
        print("        RÉSULTATS DE L'ANALYSE DES ACTIONS")
        print("="*60 + "\n")

        if not combinaison:
            print(f"{Fore.YELLOW}Aucune combinaison valide trouvée.{Style.RESET_ALL}")
            return

        print(f"{'Action':<30}{'Coût':>10}{'Rendement':>12}{'Profit':>12}")
        print("-"*65)

        for a in combinaison:
            if 'data_test.csv' in a.get('fichier_csv',''):
                rendement = a['profit']*100
                gain = a['prix']*a['profit']
            else:
                rendement = a['profit']
                gain = (a['prix']*a['profit'])/100
            print(f"{a['nom']:<30}{a['prix']:>9.2f} F CFA{rendement:>11.1f}%{gain:>11.2f} F CFA")

        print("-"*65)
        rendement_total = (profit_total/cout_total)*100 if cout_total>0 else 0
        print(f"\nCoût total :      {Fore.CYAN}{cout_total:>9.2f} F CFA{Style.RESET_ALL}")
        print(f"Profit total :    {Fore.GREEN}{profit_total:>9.2f} F CFA{Style.RESET_ALL}")
        print(f"Rendement total : {rendement_total:>9.1f}%")
        print(f"Temps exécution : {temps_exec:.3f} sec")
        print("\n" + "="*60)

    def render_result_text(self, combinaison, cout_total, profit_total, temps_exec) -> str:
        """
        Retourne une version texte (sans couleurs) des résultats, pour export dans des fichiers.
        """
        lines = []
        lines.append("".join(["\n", "="*60]))
        lines.append("        RÉSULTATS DE L'ANALYSE DES ACTIONS")
        lines.append("="*60 + "\n")

        if not combinaison:
            lines.append("Aucune combinaison valide trouvée.")
            return "\n".join(lines)

        lines.append(f"{'Action':<30}{'Coût':>10}{'Rendement':>12}{'Profit':>12}")
        lines.append("-"*65)

        for a in combinaison:
            if 'data_test.csv' in a.get('fichier_csv',''):
                rendement = a['profit']*100
                gain = a['prix']*a['profit']
            else:
                rendement = a['profit']
                gain = (a['prix']*a['profit'])/100
            lines.append(f"{a['nom']:<30}{a['prix']:>9.2f} F CFA{rendement:>11.1f}%{gain:>11.2f} F CFA")

        lines.append("-"*65)
        rendement_total = (profit_total/cout_total)*100 if cout_total>0 else 0
        lines.append(f"\nCoût total :      {cout_total:>9.2f} F CFA")
        lines.append(f"Profit total :    {profit_total:>9.2f} F CFA")
        lines.append(f"Rendement total : {rendement_total:>9.1f}%")
        lines.append(f"Temps exécution : {temps_exec:.3f} sec")
        lines.append("\n" + "="*60)
        return "\n".join(lines)
