# Mac delivery

Requested destination: `~/Documents/ChatGPT/Blue Cross Blue Shield North Carolina`.

**Status: pending local execution.** The originating cloud session can save and push this account folder but cannot access the Mac filesystem. A saved installer is not a completed Mac copy.

After this account folder is present on the Mac through the private repository or downloaded package, run `SAVE-TO-MAC.command` from this folder. It copies the dossier, account POV, source evidence and context into the exact requested destination. It preserves `.git`, does not delete unrelated files, skips unchanged files and backs up changed destination files under `.dossier-backups/` before replacing them. It writes `MAC-COPY-RECEIPT.json` only after local execution and verifies the dossier bytes. Review that receipt to confirm local placement.

The installer also writes local project instructions that route natural-language dossier requests to the shared custom skill. The repository already contains that skill; this does not install it into every unrelated cloud session.
