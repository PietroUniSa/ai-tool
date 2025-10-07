Certo! Ecco un'implementazione di base di una classe `ContoBancario` in Python. Questa classe include metodi per depositare, prelevare e controllare il saldo del conto.

```python
class ContoBancario:
    def __init__(self, intestatario, saldo_iniziale=0):
        self.intestatario = intestatario
        self.saldo = saldo_iniziale

    def deposita(self, importo):
        if importo > 0:
            self.saldo += importo
            print(f"Deposito di {importo} effettuato. Saldo attuale: {self.saldo}")
        else:
            print("L'importo del deposito deve essere positivo.")

    def preleva(self, importo):
        if importo > 0:
            if importo <= self.saldo:
                self.saldo -= importo
                print(f"Prelievo di {importo} effettuato. Saldo attuale: {self.saldo}")
            else:
                print("Fondi insufficienti per il prelievo.")
        else:
            print("L'importo del prelievo deve essere positivo.")

    def mostra_saldo(self):
        print(f"Saldo attuale di {self.intestatario}: {self.saldo}")

# Esempio di utilizzo della classe
if __name__ == "__main__":
    conto = ContoBancario("Mario Rossi", 1000)
    conto.mostra_saldo()
    conto.deposita(500)
    conto.preleva(200)
    conto.preleva(1500)  # Questo dovrebbe mostrare un messaggio di fondi insufficienti
    conto.mostra_saldo()
```

### Descrizione dei metodi:
- `__init__`: Costruttore della classe che inizializza l'intestatario del conto e il saldo iniziale.
- `deposita`: Aggiunge un importo al saldo se l'importo è positivo.
- `preleva`: Sottrae un importo dal saldo se ci sono fondi sufficienti e l'importo è positivo.
- `mostra_saldo`: Mostra il saldo attuale del conto.

### Esempio di utilizzo:
Nella parte finale del codice, viene creato un oggetto `ContoBancario` e vengono eseguite alcune operazioni per dimostrare il funzionamento della classe. Puoi eseguire questo codice in un ambiente Python per vedere come funziona.