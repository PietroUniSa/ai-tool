# contobancario in python

benvenuto! questo readme ti guiderà attraverso l'implementazione di una semplice classe `contobancario` in python. questa classe è progettata per gestire operazioni bancarie di base come depositi, prelievi e visualizzazione del saldo. scopriamo insieme come funziona!

## introduzione

la classe `contobancario` rappresenta un conto bancario di un intestatario. ti permette di:
- deposito di fondi.
- prelievo di fondi.
- visualizzazione del saldo attuale.

## struttura della classe

### costruttore

il costruttore `__init__` inizializza il conto con un intestatario e un saldo iniziale.

```python
def __init__(self, intestatario, saldo_iniziale=0):
    self.intestatario = intestatario
    self.saldo = saldo_iniziale
```

### metodi

- **deposita**: aggiunge un importo al saldo se è positivo.
  
```python
def deposita(self, importo):
    if importo > 0:
        self.saldo += importo
        print(f"deposito di {importo} effettuato. saldo attuale: {self.saldo}")
    else:
        print("l'importo del deposito deve essere positivo.")
```

- **preleva**: sottrae un importo dal saldo, se ci sono fondi sufficienti.
  
```python
def preleva(self, importo):
    if importo > 0:
        if importo <= self.saldo:
            self.saldo -= importo
            print(f"prelievo di {importo} effettuato. saldo attuale: {self.saldo}")
        else:
            print("fondi insufficienti per il prelievo.")
    else:
        print("l'importo del prelievo deve essere positivo.")
```

- **mostra saldo**: visualizza il saldo attuale del conto.
  
```python
def mostra_saldo(self):
    print(f"saldo attuale di {self.intestatario}: {self.saldo}")
```

## esempio di utilizzo

per utilizzare la classe `contobancario`, puoi eseguire il seguente codice:

```python
if __name__ == "__main__":
    conto = contobancario("mario rossi", 1000)
    conto.mostra_saldo()  # visualizza il saldo iniziale
    conto.deposita(500)    # effettua un deposito
    conto.preleva(200)     # effettua un prelievo
    conto.preleva(1500)    # tentativo di prelievo con fondi insufficienti
    conto.mostra_saldo()    # visualizza il saldo finale
```

### output atteso

eseguendo il codice, dovresti vedere messaggi che confermano le operazioni effettuate e il saldo aggiornato:

```
saldo attuale di mario rossi: 1000
deposito di 500 effettuato. saldo attuale: 1500
prelievo di 200 effettuato. saldo attuale: 1300
fondi insufficienti per il prelievo.
saldo attuale di mario rossi: 1300
```

## conclusione

la classe `contobancario` è un esempio pratico di come gestire operazioni bancarie fondamentali in python. puoi estenderla ulteriormente con altre funzionalità, come la gestione degli interessi o la registrazione delle transazioni. sperimenta e divertiti a costruire il tuo sistema bancario!