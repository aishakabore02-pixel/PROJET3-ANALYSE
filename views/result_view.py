# views/result_view.py
class ResultView:
    def afficher_resultat(self, actions, cout_total, profit_total, temps_exec):
        print("\nMeilleure combinaison :")
        if actions:
            for a in actions:
                print(f"- {a[0]} (Coût: {a[1]}€, Profit: {a[2]}%)")
        else:
            print("Aucune action sélectionnée.")

        print(f"\nCoût total : {cout_total}€")
        print(f"Profit total : {profit_total}€")
        print(f"Temps exécution : {temps_exec:.2f} sec")
