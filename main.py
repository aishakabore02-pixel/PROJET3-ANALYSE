# main.py
import os
import platform
from colorama import init, Fore, Style
from controllers.action_controller import ActionController

def clear_screen():
    """Efface la console selon le système"""
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def afficher_header():
    print(Fore.BLUE + "="*60)
    print(Fore.CYAN + "      SIMULATEUR D'INVESTISSEMENTS 2025".center(60))
    print(Fore.BLUE + "="*60 + Style.RESET_ALL)
    print(f"{Fore.YELLOW}💰 Budget max : 500 000 F CFA\t⏳ Horizon : 2 ans{Style.RESET_ALL}")
    print("-"*60)

def choisir_methode():
    print("\nSélectionnez votre stratégie d'analyse :")
    print(f"{Fore.MAGENTA}[A]{Style.RESET_ALL} Analyse exhaustive (force brute)")
    print(f"{Fore.MAGENTA}[B]{Style.RESET_ALL} Analyse rapide (optimisée)")
    print(f"{Fore.MAGENTA}[Q]{Style.RESET_ALL} Quitter")
    choix = input("\nVotre choix : ").strip().upper()
    while choix not in ['A', 'B', 'Q']:
        print(f"{Fore.RED}⚠ Sélection incorrecte !{Style.RESET_ALL}")
        choix = input("Veuillez réessayer : ").strip().upper()
    return choix

def choisir_dataset(datasets):
    print("\nSélectionnez le fichier de données :")
    for i, d in enumerate(datasets, start=1):
        print(f"{Fore.MAGENTA}[{i}]{Style.RESET_ALL} {os.path.basename(d)}")
    choix = input("\nVotre choix (1-3) : ").strip()
    while choix not in ['1','2','3']:
        print(f"{Fore.RED}⚠ Sélection invalide !{Style.RESET_ALL}")
        choix = input("Veuillez réessayer : ").strip()
    return datasets[int(choix)-1]

def lancer_simulation():
    init(autoreset=True)
    fichiers = [
        r"data\data_test.csv",
        r"data\dataset1_Python+P3.csv",
        r"data\dataset2_Python+P3.csv"
    ]

    while True:
        clear_screen()
        afficher_header()

        action = choisir_methode()
        if action == 'Q':
            print(f"\n{Fore.GREEN}Merci d'avoir utilisé le simulateur ! 👋{Style.RESET_ALL}")
            break

        dataset = choisir_dataset(fichiers)
        controller = ActionController(dataset)
        print(f"\n{Fore.YELLOW}⏳ Analyse en cours...{Style.RESET_ALL}")

        if action == 'A':
            controller.executer_force_brute()
        else:
            controller.executer_optimise()

        input(f"\n{Fore.CYAN}Appuyez sur Entrée pour continuer...{Style.RESET_ALL}")

if __name__ == "__main__":
    lancer_simulation()
