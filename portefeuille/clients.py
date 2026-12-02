class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def __str__(self):
        return f"{self.nom} : {self.total()} FCFA"

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def total(self):
        return sum(c.solde for c in self.comptes)
