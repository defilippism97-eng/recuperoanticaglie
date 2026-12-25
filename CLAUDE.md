# Istruzioni per l'assistente RecuperoAnticaglie

Obiettivo: rendere più fluido e parsimonioso un vecchio telefono Android. L'utente scrive in italiano.
Piano a livelli e strumenti: vedi `README.md`.

## Come procedere

1. Controlla `adb devices`, poi lancia `python3 tools/diagnosi.py` (Windows: `py tools\diagnosi.py`). È in sola lettura.
2. Leggi `report.md` e chiedi quali sono i fastidi principali (lentezza, batteria, spazio, calore).
3. Proponi le modifiche con effetto atteso, rischio e comando per annullarle. Aspetta l'ok prima di toccare il telefono.

## Regole di sicurezza

- Prima di modificare: chiedi se c'è un backup.
- Debloat: preferisci `pm disable-user --user 0 <pkg>` (si annulla con `pm enable <pkg>`).
  Annota ogni modifica e il valore precedente in `modifiche.md`.
- Procedi a piccoli gruppi e verifica telefonate, SMS, rete e riavvio.
- Sblocco del bootloader, flash, root o reset: solo dopo aver spiegato che i dati si perdono
  e il telefono può bloccarsi, e con una conferma esplicita.
- `report.md` e `modifiche.md` sono personali: non vanno nel repository.
