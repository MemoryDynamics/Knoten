# Gate REF-L3-SYNC-01: Hilft eine groessere Zahl gleicher Schreiber?

Praeregistrierung 2026-12-28. **Klassische Referenz, keine neue
native Dynamik.** Der [Einzeltest](fifo_l3_projected_return_2026-12-28.md#ergebnis-des-registrierten-aufrufs)
zeigt Rueckwirkung schon ohne zweiten Schreiber. Jetzt pruefen wir
eine andere Groesse: den Abstand zweier zunaechst fast deckungsgleicher
Kopien. Schreiber und gemeinsame Leseregel werden hier eingesetzt,
nicht aus dem Einzelmodell hergeleitet.

**Claim:** Bei einem fuer alle identischen arithmetischen Mittel der
Speicher und unveraenderter Gesamtlesestaerke gibt es keine Schwelle
in der Schreiberzahl fuer die lineare Relativbewegung um Gleichlauf.
Auf den beiden gewaehlten L3-Verlaeufen erwarten wir eine starke
endliche Verstaerkung. Einziger Armwechsel: eigene oder gemittelte
Speichermasse. Keine lokale Nachbarschaft, Laufzeit oder Feldgleichung.

## Warum zwei Kopien reichen

Die Trennung von gemeinsamer und relativer Bewegung folgt dem Prinzip
von [Pecora und Carroll (1998)](https://doi.org/10.1103/PhysRevLett.80.2109).
Hier spezialisieren wir die [vorhandene FIFO-Variation, Abschnitte 2 und 3](../../../reference/collective_memory_stability_2026-11-07.md)
auf $G_{ij}=\eta/N$ einschliesslich $i=j$. Die Knoten lesen die
gemittelte **Dichte**, nicht den Kernel am mittleren Ort:

$$
x_{i,n+1}=x_{i,n}-\frac{\eta}{N}\sum_{k=1}^N
\sum_{a=0}^{H-1} w_a \nabla K(x_{i,n}-x_{k,n-a}).
$$

Auf der Diagonalen ist das exakt die Einzelregel. Setze dort
$B_{a,n}=w_a\nabla^2 K(X_n-X_{n-a})$. In der Variation entsteht
fuer jeden Leser derselbe Quellterm
$(\eta/N)\sum_{k,a} B_{a,n}\delta x_{k,n-a}$. Er faellt **erst
bei Subtraktion** weg, nicht durch Festhalten der Quellen.
Fuer $r_n=\delta x_{i,n}-\delta x_{j,n}$ bleibt

$$
r_{n+1}=A_n r_n,\qquad A_n=I-\eta\sum_{a=0}^{H-1} B_{a,n}.
$$

Der Term $a=0$ bleibt darin enthalten. Alle $N-1$ unabhaengigen
Differenzen folgen derselben Matrixfolge, auch wenn aeltere
relative Slots anfangs anders gestoert werden. Eine vergroesserte
Zahl exakt gleicher Quellen aendert nur die Vielfachheit. Sogar
nichtlinear bleibt bei gleicher Vervielfachung **jeder** Historie
die gemittelte Dichte gleich, also induktiv auch jede Kopie der
jeweiligen Bahn. Das gilt nicht fuer zusaetzliche andere Historien.

## Festgelegter Abgleich

- [Programm](../../../../experiments/current/reference/fifo_l3_shared_mean.py),
  [synthetische Tests](../../../../tests/test_fifo_l3_shared_mean.py).
  Stand auf dem Praeregistrierungscommit; unveraendertes src gegen
  9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef. Keine neue Startbildung.
  [FIFO-CLOCK-01](fifo_l3_switch_off_2026-12-27.md) stiller Arm,
  erste Spur jeder Vierergruppe (403000, 607000), SHA-256 der
  [Quelldaten](fifo_l3_switch_off_2026-12-27.npy)
  68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938.
- $H=2400$, $w_a=0.005(0.995)^a$, delta-Ablage,
  $K(d)=\exp(-\|d\|^2/2)-3.5\exp(-\|d\|^2/18)$,
  $\eta=0.075$, zwei Dimensionen, kein frischer Antrieb.
  Vorhersage entlang der archivierten Einzelspur, nicht eines
  idealisierten Kreises. Das erste Fenster (Zeilen 0 bis 2399)
  bildet den Startspeicher, Kopf 2399. Produkt $P=A_{4798}\cdots A_{2399}$
  bis einschliesslich des Schreibens von Zeile 4799.
- Je Achse $e$ beide ganzen Startspeicher um $\pm h e$ verschieben,
  $h=0.9448058117057436\cdot 10^{-10}$. Jeder Kopf liest vor beiden
  Updates die beiden aktuellen Historien mit je halben Gewichten
  (Referenz) oder nur seine eigene mit vollen Gewichten (Kontrolle).
  Keine vorgegebene Quelle in der Paarentwicklung. Alle Kontrollen
  zuerst. Maximale komponentenweise Abweichung von der jeweils
  verschobenen Einzelspur ueber das gesamte Fenster hoechstens
  $0.01h$; sonst Abbruch vor dem gemeinsamen Arm.
- Endabstaende als Vektoren geteilt durch $2h$ geben die beiden
  Spalten von $D$. Je Spur $\|D-P\|_2/\|P\|_2\le 0.01$
  (Spektralnorm) als Voraussetzung, sonst unklar. Das ist ein
  Gesamtabgleich, keine relative Fehlergarantie in der schwaechsten
  Richtung. **expansion** nur falls auf beiden Spuren alle
  $\det A_n>1.009$ und $\sigma_{\min}(P)>1000$;
  **contraction** nur falls beide $\sigma_{\max}(P)<0.99$;
  sonst **inconclusive**. Die Determinante allein wuerde nur
  Flaechenwachstum zeigen. Numerisch, kein Intervallbeweis.
- Ein Aufruf, ein CPU-Thread, maximal 120 Sekunden, 4800
  Hesse-Auswertungen und 38400 Kopfupdates. Bei technischem
  Fehler kein Urteil, keine automatische Wiederholung. Rohachsen:
  Arm (getrennt, gemeinsam), Seed, Achse, Write, Kopf (+,-), Koordinate.
- Bei Expansion reine Kopienvermehrung fuer diesen Gleichlauf
  zurueckstellen. Bei Kontraktion vor Interpretation Langzeitfrage
  pruefen. Bei unklarem Resultat zuerst Fehler oder Richtungsabhaengigkeit
  klaeren. Kein asymptotischer, quantenmechanischer oder kosmologischer
  Schluss aus einem Austausch. Kein Test phasenversetzter Bindung.

## Ergebnis des registrierten Aufrufs

**expansion.** Ein regulaerer Aufruf auf
[32736b3](https://github.com/MemoryDynamics/Knoten/commit/32736b3b79ad698fd09f393ca0d23c08bcffa17c).
Beide getrennten Kontrollen folgen der verschobenen Einzelbahn,
maximaler Komponentenfehler unter $0.000048h$.
[Maschinenbericht](fifo_l3_shared_mean_2026-12-28.json),
[alle Positionen](fifo_l3_shared_mean_2026-12-28.npy),
[unabhaengige Nachrechnung aus den Koordinaten](../../../../tests/test_fifo_l3_shared_mean_archive.py).

| Ausgangsspur | linear: kleinster / groesster Faktor | direkt: Faktor x- / y-Start | relativer Matrixfehler |
|---|---:|---:|---:|
| 403000 | 4074.96 / 3441654.52 | 1653256 / 3018571 | 0.00000733 |
| 607000 | 4074.96 / 3441654.46 | 918850 / 3316729 | 0.00001339 |

Alle 4800 Schrittdeterminanten liegen zwischen 1.0097825721
und 1.0097825730. Das lineare Produkt vergroessert also die
Flaeche im Relativraum um rund $1.40\cdot10^{10}$. Die beiden
Singulaerwerte zeigen zusaetzlich Verstaerkung in jeder Richtung
am Ende des Fensters. Die direkten Faktoren sind die Laengen
der beiden Spalten von $D$, nicht diese Extremwerte. Aus
$2h\approx1.89\cdot10^{-10}$ Anfangsabstand wurden $0.000174$
bis $0.000627$ (gerundet). Beide Kopien sind immer noch nahe
beieinander, verglichen mit dem Radius 0.945.

**Gelernt:** Blosse Vervielfachung aendert die lineare
Relativgleichung nicht und liefert hier keine Daempfung nach einem
Austausch; offen bleiben spaetere Entwicklung und andere Phasen.
Vor einem weiteren Kollektivlauf pruefen, ob Phasenverteilung
auf demselben Kreis dessen tangentialen Antrieb erhaelt.
