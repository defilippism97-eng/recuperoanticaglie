# RecuperoAnticaglie

Ridare vita a un vecchio telefono: più fluido, più autonomia, meno zavorra.

## 1. Diagnosi (sola lettura, Android)

1. Sul computer installa Python 3 e gli [SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools) (contengono `adb`).
2. Sul telefono: *Info telefono* → tocca 7 volte *Numero build*, poi *Opzioni sviluppatore* → *Debug USB*.
3. Collega il cavo, accetta la richiesta sul telefono e lancia `python3 tools/diagnosi.py` (su Windows: `py tools\diagnosi.py`).
4. Condividi `report.md` (contiene l'elenco delle tue app: controllalo prima).

## 2. Piano di intervento

| Livello | Cosa | Rischio |
|---|---|---|
| 1. Pulizia | Backup, spazio libero, app inutili, animazioni ridotte | Basso |
| 2. Debloat senza root | Disattivare il software del produttore | Medio: togliere il pacchetto sbagliato può rompere funzioni |
| 3. Messa a punto | Limiti alle attività in background, launcher leggero, ricompilazione delle app (ART) | Basso/medio |
| 4. ROM alternativa | Es. LineageOS, se esiste per il modello | Alto: cancella i dati, può invalidare la garanzia, rischio di blocco del telefono |
| Hardware | Sostituire una batteria usurata | Dipende dal modello |

## Progetti utili

- [UAD-ng](https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation): debloat da computer, senza root
- [Canta](https://github.com/samolego/Canta) con [Shizuku](https://github.com/RikkaApps/Shizuku): debloat direttamente dal telefono
- [scrcpy](https://github.com/Genymobile/scrcpy): comandare il telefono dal computer (utile con schermo rovinato)

Prima di qualsiasi modifica: **backup**.
