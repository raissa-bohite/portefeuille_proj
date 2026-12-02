from portefeuille.comptes import Compte, CompteCourant, CompteEpargne
from portefeuille.clients import Client


def main():
    compte = Compte("Raissa", 20000)
    print(compte.solde)
    print(compte.deposer(5000))

    ami = Client("Ami")
    ami.ajouter_compte(CompteCourant("Ami", 100000))
    ami.ajouter_compte(CompteEpargne("Ami", 50000))
    print(ami)


if __name__ == "__main__":
    main()
