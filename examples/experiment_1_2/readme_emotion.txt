# contobancario - implementazione di un conto bancario in python

## introduzione
benvenuto nel progetto **contobancario**! questa semplice classe python rappresenta un conto bancario e include metodi per gestire le operazioni bancarie di base come depositare, prelevare e controllare il saldo. il suo scopo è fornire una base per comprendere come gestire i dati e le operazioni in un contesto orientato agli oggetti.

## struttura della classe
la classe `contobancario` è progettata per essere intuitiva e facilmente estendibile. di seguito, esploreremo i suoi componenti principali e il loro funzionamento.

### metodi principali

1. **`__init__`(intestatario, saldo_iniziale=0)**:
   - **descrizione**: inizializza un nuovo conto bancario.
   - **parametri**:
     - `intestatario` (str): nome dell'intestatario del conto.
     - `saldo_iniziale` (float): saldo iniziale del conto (default è 0).

2. **`deposita(importo)`**:
   - **descrizione**: deposita un importo sul conto.
   - **parametri**:
     - `importo` (float): importo da depositare.
   - **controlli**: verifica che l'importo sia maggiore di zero.

3. **`preleva(importo)`**:
   - **descrizione**: preleva un importo dal conto.
   - **parametri**:
     - `importo` (float): importo da prelevare.
   - **controlli**: verifica che l'importo sia positivo e che ci siano fondi sufficienti.

4. **`ottieni_saldo()`**:
   - **descrizione**: restituisce il saldo attuale del conto.

5. **`__str__()`**:
   - **descrizione**: restituisce una rappresentazione in stringa del conto bancario, utile per il debug e la visualizzazione.

## esempio di utilizzo
di seguito è riportato un esempio di come utilizzare la classe `contobancario`. puoi eseguire questo codice per vedere come funziona la classe.

```python
if __name__ == "__main__":
    conto = contobancario("mario rossi", 100)
    print(conto)
    
    conto.deposita(50)
    conto.preleva(30)
    print(f"saldo finale: {conto.ottieni_saldo()}")
```

### output atteso
eseguendo il codice sopra, dovresti ottenere un output simile al seguente:
```
conto bancario di mario rossi: saldo = 100
deposito di 50 effettuato. saldo attuale: 150
prelievo di 30 effettuato. saldo attuale: 120
saldo finale: 120
```

## conclusione
la classe `contobancario` è un esempio utile per capire i principi della programmazione orientata agli oggetti in python. puoi testare e utilizzare questa classe come preferisci. se hai bisogno di ulteriori funzionalità o modifiche, non esitare a chiedere!

## contatti
per domande, suggerimenti o richieste di funzionalità, sentiti libero di contattarmi. buon coding!