Certo! Ecco un'implementazione di una classe `ContoBancario` in Python che rappresenta un conto bancario semplice. Questa classe include metodi per depositare, prelevare e controllare il saldo:

```python
class ContoBancario:
    def __init__(self, intestatario, saldo_iniziale=0):
        """Inizializza un nuovo conto bancario.
        
        Args:
            intestatario (str): Nome dell'intestatario del conto.
            saldo_iniziale (float): Saldo iniziale del conto (default è 0).
        """
        self.intestatario = intestatario
        self.saldo = saldo_iniziale

    def deposita(self, importo):
        """Deposita un importo sul conto.
        
        Args:
            importo (float): Importo da depositare.
        """
        if importo > 0:
            self.saldo += importo
            print(f"Deposito di {importo} effettuato. Saldo attuale: {self.saldo}")
        else:
            print("L'importo da depositare deve essere maggiore di zero.")

    def preleva(self, importo):
        """Preleva un importo dal conto.
        
        Args:
            importo (float): Importo da prelevare.
        """
        if importo > 0:
            if importo <= self.saldo:
                self.saldo -= importo
                print(f"Prelievo di {importo} effettuato. Saldo attuale: {self.saldo}")
            else:
                print("Saldo insufficiente per completare il prelievo.")
        else:
            print("L'importo da prelevare deve essere maggiore di zero.")

    def ottieni_saldo(self):
        """Restituisce il saldo attuale del conto."""
        return self.saldo

    def __str__(self):
        """Restituisce una rappresentazione in stringa del conto bancario."""
        return f"Conto Bancario di {self.intestatario}: Saldo = {self.saldo}"

# Esempio di utilizzo della classe ContoBancario
if __name__ == "__main__":
    conto = ContoBancario("Mario Rossi", 100)
    print(conto)
    
    conto.deposita(50)
    conto.preleva(30)
    print(f"Saldo finale: {conto.ottieni_saldo()}")
```

### Descrizione della classe:
- **`__init__`**: Questo è il costruttore che inizializza il nome dell'intestatario del conto e il saldo iniziale.
- **`deposita`**: Metodo per depositare un importo nel conto. Viene verificato che l'importo sia maggiore di zero.
- **`preleva`**: Metodo per prelevare un importo dal conto. Controlla se l'importo è maggiore di zero e se ci sono fondi sufficienti.
- **`ottieni_saldo`**: Restituisce il saldo attuale del conto.
- **`__str__`**: Restituisce una rappresentazione in stringa del conto bancario, utile per il debug e la visualizzazione.

Puoi testare e utilizzare questa classe come preferisci. Se hai bisogno di ulteriori funzionalità o modifiche, fammelo sapere!