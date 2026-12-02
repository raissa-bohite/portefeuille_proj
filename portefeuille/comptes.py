class Compte:
    def __init__(self, titulaire, solde=0):
        self.titulaire = titulaire
        self._solde = solde
    def __str__(self):
        return f"{self.titulaire} : {self.solde} FCFA"
    @property
    def solde(self):
        return self._solde

    def deposer(self,montant):
        if montant <= 0:
            raise ValueError("Le montant doit etre positif")
        self._solde += montant
        return self._solde

    def retirer(self,montant):
        if montant <= 0:
            raise ValueError("Le montant doit etre positif")
        self._solde -= montant
        return self._solde

class CompteCourant(Compte):
    def __init__(self, titulaire, solde=0, decouvert=50000):
        super().__init__(titulaire, solde)
        self.decouvert = decouvert

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit etre positif")
        if montant > self._solde + self.decouvert:
            raise ValueError("Découvert dépassé")
        self._solde -= montant
        return self._solde

class CompteEpargne(Compte):
    def __init__(self, titulaire, solde=0, taux=0.03):
        super().__init__(titulaire, solde)
        self.taux = taux

    def ajouter_interets(self):
        self._solde += self._solde * self.taux
        return self._solde
