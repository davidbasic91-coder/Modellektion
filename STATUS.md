# STATUS

Task | wer | Stand | Commit | Beleg
---|---|---|---|---
0 | Leitung | läuft (Schritte 1–3 erledigt, weiter mit 4) | | siehe «Task 0: Ausgangswerte»
1 | Leitung | bereit | | nachrichten/leitung-an-b.md 07.12. 15:30
2 | Leitung | offen | | 
3 | Leitung | offen | | 
4 | Opus B | läuft? (Commit auf m9/b, kein Eintrag von B) | 86690ecc | gemessen: `git ls-remote`
5 | Opus B | offen | | 
6 | Opus B | offen | | 
7 | Opus B | offen | | 
8 | Opus B | offen | | 
9 | beide | offen | | 
10 | beide | offen | | 
11 | Leitung | offen | | 
12 | Leitung | offen | | 
13 | Leitung | offen | | 

## Task 0: Ausgangswerte (Leitung, 07.12.2026)

Schritte 1–3 erledigt in der Cloud-Sitzung. Deren STATUS-Eintrag wurde nie gepusht und ist hier neu geschrieben.

- Zweige: `m9/leitung` und `m9/b` sind auf GitHub angelegt. Lokal liegt der Worktree unter `Lernwerkzeug-Ueberarbeitung/.worktrees/m9-leitung` (gemessen).
  - `m9/leitung` = `b73cb54b` (gemessen, `git ls-remote`).
  - `m9/b` = `86690ecc` «m9 Task 4 (Teil): Zuordnung über Marker data-lw-quelle/-attr/-berechnet», ein Commit über `b73cb54b` (gemessen). Opus B hat also mit Task 4 begonnen. In `nachrichten/b-an-leitung.md` steht noch nichts.
- Bau: `neu/index.html` sha256 `d7cd5b11…` = Live-Fassung (Angabe der Cloud-Sitzung, hier nicht neu gemessen).
- Tests: `werkzeuge/q01/alle-tests.sh` ist schon bei `b73cb54b` ROT, 2 von 160 Reihen (Angabe der Cloud-Sitzung, hier nicht neu gemessen):
  - `test-m01-app-schliessen`: «HTML-Original speichert still»
  - Rundgang-Liste veraltet
  Diese 2 Reihen sind der **Ausgangswert**. Rot zählt erst, wenn mehr oder andere Reihen fehlschlagen.
- Lokaler Befund (gemessen): Eine kaputte Ref-Datei `.git/refs/remotes/origin/claude-studio 2` (Duplikat, zeigte auf ein fehlendes Objekt) hat `git fetch` blockiert. Sie ist mit Davids OK in den Scratchpad verschoben, nicht gelöscht.
