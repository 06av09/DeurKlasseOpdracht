# Dit is de Deur Klasse Definitie
class Deur:
    """
    Representeert een deur met een slot en een klink.
    De klasse voert GEEN print/echo uit, maar retourneert strings.
    """
    def __init__(self, deurNaam):
        self.opSlot = True      # Deur is standaard op slot
        self.deurOpen = False   # Deur is standaard dicht
        self.deurNaam = deurNaam

    def sleutelGebruiken(self, richting):
        """
        Vergrendelt of ontgrendelt de deur.
        """
        if richting == "links":
            if self.opSlot:
                self.opSlot = False
                return "Deur is ontgrendeld"
            else:
                return f"{self.deurNaam} is al ontgrendeld"
        
        elif richting == "rechts":
            if not self.opSlot:
                self.opSlot = True
                self.deurOpen = False # Zorg dat de deur sluit bij vergrendeling
                return "Deur is vergrendeld"
            else:
                return f"{self.deurNaam} is al op slot"
        
        else:
            return "Ongeldige sleutelrichting"

    def deurOpenen(self):
        """
        Opent de deur (klink gebruiken), alleen als deze niet op slot is.
        """
        if self.opSlot:
            # Foutmelding 1
            return f"{self.deurNaam} is nog op slot\nDeur is nog op slot en kan niet open"
        
        if not self.deurOpen:
            self.deurOpen = True
            return "Deur is geopend!"
        else:
            return f"{self.deurNaam} is al open"

    def doorDeurLopen(self):
        """
        Controleert of de persoon door de deur kan lopen.
        """
        if self.opSlot:
            # Foutmelding 1 (uitgebreid)
            return f"{self.deurNaam} is nog op slot\nDeur is nog op slot en kan niet open\nJe stoot tegen de {self.deurNaam}!"
        
        elif not self.deurOpen:
            # Foutmelding 2
            return f"Deur is ontgrendeld\nJe stoot tegen de {self.deurNaam}!"
        
        else:
            # Succesvol
            return "Deur is ontgrendeld\nDeur is geopend!\nJe bent in je huiskamer!"


# =================================================================
# TESTPROGRAMMA (De Persoon die de deur gebruikt)
# Dit deel genereert de outputs voor de 3 screenshots
# =================================================================

def run_discrete_tests():
    # Deur initialiseren
    voordeur = Deur("Voordeur")

    print("--- START VAN DE TEST UITVOER ---\n")

    # === TEST 1: Deur op Slot (Foutmelding pt.1) ===
    print("=== TEST 1: Deur op Slot (Foutmelding pt.1) ===")
    print(voordeur.doorDeurLopen()) 
    print("\n" + "="*50 + "\n")


    # === TEST 2: Ontgrendeld, Dicht (Foutmelding pt.2) ===
    # Stap A: Deur ontgrendelen
    print(voordeur.sleutelGebruiken("links")) 
    # Stap B: Probeer te lopen
    print(voordeur.doorDeurLopen())
    print("\n" + "="*50 + "\n")


    # === TEST 3: Succes (Verwachte output) ===
    # Stap A: Deur openen (klink gebruiken)
    print(voordeur.deurOpenen()) 
    # Stap B: Loop door de deur
    print(voordeur.doorDeurLopen())
    print("\n--- EINDE VAN DE TEST UITVOER ---")


# Dit blok zorgt ervoor dat de functie automatisch wordt uitgevoerd
if __name__ == "__main__":
    run_discrete_tests()