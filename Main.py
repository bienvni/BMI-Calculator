class IMC:
    def __init__(self, poids_kg, taille_m):
        self.poids = poids_kg
        self.taille = taille_m
        self._valider_donnees()
    
    def _valider_donnees(self):
        if self.poids <= 0 or self.taille <= 0:
            raise ValueError("Le poids et la taille doivent être supérieurs à 0")
    
    def calculer(self):
        """Calcule l'IMC : poids / taille²"""
        return round(self.poids / (self.taille ** 2), 2)
    
    def categorie(self):
        """Retourne la catégorie selon l'OMS"""
        imc = self.calculer()
        
        if imc < 18.5:
            return "Insuffisance pondérale"
        elif 18.5 <= imc < 25:
            return "Corpulence normale"
        elif 25 <= imc < 30:
            return "Surpoids"
        else:
            return "Obésité"
    
    def afficher_resultat(self):
        imc = self.calculer()
        cat = self.categorie()
        print(f"IMC: {imc}")
        print(f"Catégorie: {cat}")
        return {"imc": imc, "categorie": cat}

# Utilisation
if __name__ == "__main__":
    try:
        poids = float(input("Poids en kg: "))
        taille = float(input("Taille en mètres: "))
        
        personne = IMC(poids, taille)
        personne.afficher_resultat()
        
    except ValueError as e:
        print(f"Erreur: {e}")
    finally:
           print("\n\n\n     programmé par bienvni")
#Just as iron sharpens iron, Bienvni sharpens these skills. 
