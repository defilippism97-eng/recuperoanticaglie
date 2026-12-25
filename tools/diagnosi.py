#!/usr/bin/env python3
"""RecuperoAnticaglie: diagnosi di un telefono Android via adb (SOLA LETTURA).

Uso:  python3 tools/diagnosi.py            -> scrive report.md
      ADB=/percorso/adb python3 tools/diagnosi.py

Non modifica nulla sul telefono. Non raccoglie numero di serie, IMEI o account.
Il report contiene l'elenco delle app installate: controllalo prima di condividerlo.
"""
import os
import subprocess
import sys

ADB = os.environ.get("ADB", "adb")

PROPS = [
    ("Produttore", "ro.product.manufacturer"),
    ("Modello", "ro.product.model"),
    ("Nome in codice", "ro.product.device"),
    ("Android", "ro.build.version.release"),
    ("API level", "ro.build.version.sdk"),
    ("Patch di sicurezza", "ro.build.version.security_patch"),
    ("Architettura", "ro.product.cpu.abi"),
    ("Chipset", "ro.board.platform"),
    ("Bootloader bloccato", "ro.boot.flash.locked"),
    ("Sblocco OEM supportato", "ro.oem_unlock_supported"),
    ("Project Treble", "ro.treble.enabled"),
]

SEZIONI = [
    ("Memoria RAM", "cat /proc/meminfo | grep -E 'MemTotal|MemAvailable|SwapTotal|SwapFree'"),
    ("Spazio dati", "df -h /data"),
    ("Batteria", "dumpsys battery"),
    ("Temperatura / throttling", "dumpsys thermalservice | head -n 30"),
    ("Acceso da", "uptime"),
    ("Animazioni", "for k in window_animation_scale transition_animation_scale "
                   "animator_duration_scale; do echo \"$k=$(settings get global $k)\"; done"),
    ("RAM per processo", "dumpsys meminfo | sed -n '/Total PSS by process/,/Total PSS by OOM/p;"
                         "/Total RAM/,$p' | head -n 45"),
    ("App di sistema attive", "pm list packages -s -e | sort"),
    ("App installate da te", "pm list packages -3 | sort"),
    ("App disattivate", "pm list packages -d | sort"),
]


def adb(*args):
    try:
        r = subprocess.run([ADB, *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except FileNotFoundError:
        sys.exit("adb non trovato: installa Android 'platform-tools' o imposta la variabile ADB.")
    except subprocess.TimeoutExpired:
        return 1, "(timeout)"
    return r.returncode, (r.stdout if r.returncode == 0 else r.stderr or r.stdout).strip()


def shell(cmd):
    code, out = adb("shell", cmd)
    return out if code == 0 and out else f"(non disponibile) {out}".strip()


def main():
    code, stato = adb("get-state")
    if code != 0 or stato != "device":
        sys.exit("Nessun telefono pronto. Attiva il Debug USB, collega il cavo, "
                 f"accetta la richiesta sullo schermo e riprova.\n{stato}")
    righe = ["# Diagnosi RecuperoAnticaglie", "", "## Dispositivo", ""]
    righe += [f"- {nome}: {shell('getprop ' + prop)}" for nome, prop in PROPS]
    for titolo, cmd in SEZIONI:
        print(f"Leggo: {titolo}...")
        righe += ["", f"## {titolo}", "", "```", shell(cmd), "```"]
    with open("report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(righe) + "\n")
    print("Fatto: report.md")


if __name__ == "__main__":
    main()
