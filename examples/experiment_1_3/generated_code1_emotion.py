Certo! Ecco un'implementazione di una classe `ContoBancario` in Python. Questa classe permetterà di gestire un conto bancario con funzionalità come deposito, prelievo e controllo del saldo.

```python
class ContoBancario:
    def __init__(self, numero_conto, titolare, saldo_iniziale=0):
        self.numero_conto = numero_conto
        self.titolare = titolare
        self.saldo = saldo_iniziale

    def deposito(self, importo):
        if importo > 0:
            self.saldo += importo
            print(f"Deposito di {importo} effettuato. Saldo attuale: {self.saldo}")
        else:
            print("L'importo del deposito deve essere positivo.")

    def prelievo(self, importo):
        if importo <= 0:
            print("L'importo del prelievo deve essere positivo.")
            return
        
        if importo > self.saldo:
            print("Saldo insufficiente per effettuare il prelievo.")
        else:
            self.saldo -= importo
            print(f"Prelievo di {importo} effettuato. Saldo attuale: {self.saldo}")

    def controllo_saldo(self):
        print(f"Saldo attuale: {self.saldo}")

    def __str__(self):
        return f"Conto Bancario: {self.numero_conto}, Titolare: {self.titolare}, Saldo: {self.saldo}"

# Esempio di utilizzo della classe
if __name__ == "__main__":
    conto = ContoBancario("123456789", "Mario Rossi", 1000)
    print(conto)

    conto.deposito(500)
    conto.prelievo(300)
    conto.controllo_saldo()
    conto.prelievo(1500)  # Tentativo di prelievo eccessivo
```

### Descrizione della classe `ContoBancario`:

1. **Inizializzazione (`__init__`)**: Il costruttore accetta il numero del conto, il nome del titolare e un saldo iniziale (default 0). Viene inizializzato il saldo.

2. **Deposito (`deposito`)**: Metodo per aggiungere un importo al saldo. Se l'importo è positivo, viene aggiunto al saldo; altrimenti, viene stampato un messaggio di errore.

3. **Prelievo (`prelievo`)**: Metodo per sottrarre un importo dal saldo. Se l'importo è maggiore del saldo disponibile o non è positivo, vengono stampati messaggi di errore appropriati.

4. **Controllo saldo (`controllo_saldo`)**: Metodo per visualizzare il saldo attuale del conto.

5. **String Representation (`__str__`)**: Metodo per restituire una rappresentazione testuale del conto.

### Utilizzo della classe:

Nel blocco `if __name__ == "__main__":`, viene creato un oggetto `ContoBancario` e vengono eseguite alcune operazioni per dimostrare le funzionalità della classe.

Puoi modificare e ampliare questa classe in base alle tue esigenze!