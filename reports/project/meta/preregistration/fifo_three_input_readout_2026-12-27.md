# Gate FIFO-ORDER-01: Bleibt die Antwort paarweise?

Praeregistrierung 2026-12-27 nach der
[Kuration](../../../../docs/status/project_priorities.md#kuration-von-feldantwort-und-modenvergleich).
Die [Vorhersage](../../../reference/fifo_local_setting_access_2026-12-27.md#was-eine-dritte-adresse-unterscheiden-kann)
betrifft ein Diagnosemass, keine Detektionswahrscheinlichkeit.

**Claim.** Beim ersten Schritt der skalaren Regel enthaelt das
Inkrementquadrat nur Einzel- und Paarterme in drei getrennt
praeparierten alten Orten. Das bleibt nicht erhalten, wenn der
Kopf am aktualisierten Ort liest. Einzige Variation gegen die
algebraische Kontrolle des zweiten Schritts: Kraftleseort null
oder neuer Kopf $x_1$, jeweils mit korrektem Alterswechsel.
Im eingefrorenen Vergleich steht der juengste Eintrag ebenfalls
bei null. Sein Selbstterm ist in beiden Faellen null.

**Feste Eingaben.** Alle acht Bittripel in lexikographischer
Reihenfolge. Historie neu nach alt $(0,1+a,-3-b,-1-c)$, eine
Dimension, $H=4,\alpha=1/2$, reine Gaussrepulsion mit Breite
und Amplitude eins, Punktablage, Speichermasse eins,
$\varepsilon=0$, $\eta=1/16$ (Wert des letzten Gewichts).
Der Generator mit Seed 42 je Ecke wird mit null multipliziert.
Die Positionen sind vorbereitet, nicht spontan erzeugt.

Setze $I_n=(x_n-x_{n-1})^2$ und $D_n=\Delta_a\Delta_b\Delta_c I_n$,
pro Bit Wert bei eins minus Wert bei null. Zuerst direkte
60-stellige Dezimalrechnung nach der angegebenen Formel: $D_1$
bis auf $10^{-50}$ und die dritte Differenz bei festgehaltenem
Lesepunkt exakt null. Dann je Ecke zwei
[native Schritte](../../../../src/emergenz_knoten/core.py)
mit FIFO-Write dazwischen. Die Vergleichsformel nutzt weder
den nativen Gradienten noch dessen Gewichtsarray.

**Grenzen.** Jede Ecke muss beide direkten Werte bis auf absolut
$10^{-16}$ erreichen, $|D_1|\le10^{-15}$ und $D_2$ bis auf
$10^{-15}$ der direkten Formel entsprechen. Der erste Paarterm
$|\Delta_a\Delta_b I_1(c=0)|$ muss mindestens $10^{-8}$ betragen.
Bei Kontrollfehler oder falschem Code technischer Stopp.
Die kleine Schrittstaerke motiviert das Vorzeichen, garantiert
aber fuer sich keinen bestimmten Effekt bei diesem endlichen Wert.

- $D_2<-10^{-10}$: **negative-third-difference**. Der zweite
  Schritt zerstoert die rein paarweise Form wie vorhergesagt.
- $D_2>10^{-10}$: **opposite-third-difference**. Paarform ebenfalls
  widerlegt, aber Vorzeichenprognose bei diesem Gain verfehlt.
- $|D_2|\le10^{-15}$: **no-resolved-contrast**. Kein Effekt an
  diesem Punkt aufgeloest. Dazwischen **inconclusive**.

Bei Trennung die unbedingte Gleichsetzung dieses Quadrats mit
einer paarweisen Ausleseregel streichen, andernfalls die endliche
Naeherungsgenauigkeit analysieren. Keine Uebertragung der absoluten
Groesse auf optische Versuche, keine Folgerung fuer alle Memory-
Observablen. [Programm](../../../../experiments/current/reference/fifo_three_input_readout.py),
ein Aufruf auf einem Thread, 16 native Updates, maximal 30 Sekunden,
keine Wiederholung und kein Scan.
