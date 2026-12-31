# Gate FIFO-READ-01: Zwei Messorte sind keine zwei Kopien eines Signals

Praeregistrierung 2026-12-28. **Klassische Diagnose an unveraenderten
Einzelschreiberdaten, kein Quantengate.** Die offene Frage nach
einer unteilbaren Anregung verlangt zuerst eine Negativkontrolle:
Welche scheinbare Antikorrelation liefert schon ein einzelner
rotierender Speicher, obwohl beide Abfragen jederzeit positiv sind?

**Claim.** Zwei gegenueberliegende Abfragen des vollen L3-Potentials
sind im festgelegten Fenster negativ korreliert. Ein vorab berechneter
Zeitversatz kehrt das Vorzeichen um. Einzige Aenderung im Hauptvergleich:
Zeitpunkt der zweiten passiven Abfrage. Keine Aenderung an Bewegung,
Gewichten, Potential oder Zentrum. Keine neue Modelltrajektorie.

## Was waere ein Strahlteilertest?

[Grangier, Roger und Aspect (1986)](https://doi.org/10.1209/0295-5075/1/4/004)
verglichen bedingte Detektionen an zwei Ausgaengen; [Sperling et al.
(2017)](https://doi.org/10.1103/PhysRevLett.118.163602) verwenden
die Mischungsstruktur einer symmetrischen Multiplexmessung. Hier
betrachten wir nur einen notwendigen Momententest unter ausdruecklichen
Annahmen. Fuer zwei nichtnegative, quadratintegrierbare Messwerte
mit positiven Mittelwerten sei

$$
G(A,B)=\frac{\langle AB\rangle}{\langle A\rangle\langle B\rangle}.
$$

Bei binaeren Werten und festem Vorbereitungskriterium ist dies
das Verhaeltnis von gemeinsamer zu faktorisierter Klickwahrscheinlichkeit.
Bei den hier gelesenen kontinuierlichen Werten ist es **nicht**
die optische Photonenkorrelation. Im [Grundmodell](../../../../src/emergenz_knoten/core.py)
gibt es genau einen Schreibort je Schritt. Fuer die Indikatoren
zweier disjunkter Schreibgebiete ist $G=0$, selbst ohne Wechselwirkung.
Eine zweite Detektionsmoeglichkeit existiert in dieser Zaehlerregel nie.

Sei $S$ die gemeinsame Eingabe einschliesslich der relevanten
Vorgeschichte, $a=\mathbb E[A\mid S]$, $b=\mathbb E[B\mid S]$.
Das Gesetz der totalen Kovarianz gibt

$$
\langle A\rangle\langle B\rangle(G-1)=
\mathbb E[\operatorname{Cov}(A,B\mid S)]
+\tfrac14\operatorname{Var}(a+b)-\tfrac14\operatorname{Var}(a-b).
$$

Gleiche bedingte Antwort und bedingt unabhaengige Messungen geben
$G\ge1$, auch wenn die Quelle selbst nicht markovsch ist. Gleiche
Randverteilungen reichen nicht. Bei einer **unabhaengig** begruendeten
Schranke $\operatorname{Var}(a-b)\le d^2$ und mittlerer bedingter
Kovarianz mindestens $-c$ bleibt
$G\ge 1-(c+d^2/4)/(\langle A\rangle\langle B\rangle)$.
Den Unterschied erst aus den
Zieldaten zu bestimmen liefert nur eine Zerlegung, keinen Zeugen.
Ein gemeinsamer Ausloeser darf nicht nach dem Ausgang selektieren.
Ein Exklusivschalter in der Auslese verletzt die geforderte Unabhaengigkeit.

## Vorhersage ohne Positionsdaten

Benutze $I(p)=-\Phi(p)$, also das volle Potential mit Nullpunkt im
Unendlichen und umgekehrtem Vorzeichen. Jede Quelle liefert
$3.5\exp(-r^2/18)-\exp(-r^2/2)>0$. Keine Schwelle, kein Abzug
eines Mittelwerts, keine Identifikation mit Energie oder Intensitaet.
Ein additiver Offset veraendert die Groesse von $G-1$, nicht das
Vorzeichen der Kovarianz. Der Kopf liest nur an seinem eigenen Ort;
unsere beiden Orte sind passive mathematische Abfragen derselben
gespeicherten Dichte, keine zusaetzlichen Empfaenger im Modell.

Fuer die [Kreisgeometrie](fifo_l3_phase_mean_2026-12-28.md#rechnung-fuer-beliebige-phasen)
liefert die Winkelharmonische $m$ des Potentials den reellen
Koeffizienten $b_m$ wie dort (hier insgesamt umgekehrtes Vorzeichen).
Das Alter filtert die Amplitude durch $W_m$. Bei gleichverteilter
Anfangsphase eines idealen Kreises bleiben beim Mitteln des Produkts
nur entgegengesetzte Frequenzpaare. Mit $q=0.995$, $H=2400$ gilt

$$
W_m=0.005\frac{1-(q e^{im\theta})^H}{1-q e^{im\theta}},\qquad
G_{\rm Kreis}(\delta)
=1+2\sum_{m\ge1}\frac{|b_m W_m|^2}{|b_0 W_0|^2}\cos(m\delta).
$$

Fuer Selbstvergleich, Gegenort und zeitversetzten Gegenort ist
$\delta=0,\pi,\pi-L\theta$. Das gilt fuer beide Drehsinne. Die
ersten 20 Harmonischen (je 16 Potenzreihenterme) liefern ungefaehr
**1.00019649, 0.99988342, 1.00019649**. Das ist eine Vorhersage
fuer eine ideale Phasenmittelung, keine exakte Identitaet fuer
endliche Zeitfenster oder getriebene Bahnen.

## Abgleich und Entscheidung

- [Programm](../../../../experiments/current/reference/fifo_l3_two_reads.py),
  [Vorabtests](../../../../tests/test_fifo_l3_two_reads.py), Stand
  des Praeregistrierungscommits. [Archiv](fifo_l3_switch_off_2026-12-27.npy)
  von [FIFO-CLOCK-01](fifo_l3_switch_off_2026-12-27.md) mit allen
  Parametern, Seeds 403000 bis 403003 und 607000 bis 607003 jeweils
  mit und ohne fortgesetzte Anregung. SHA-256
  68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938.
  Unveraendertes src gegen 9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef.
- $R=0.9448058117057436$, $\theta=0.007906661462435524$,
  $L=\operatorname{round}(\pi/\theta)=397$. Mittelpunkt pro Verlauf
  allein aus Zeilen 2399 und 2002 (nullbasiert): in komplexer
  Schreibweise $C=X_{2399}-(X_{2399}-X_{2002})/(1-e^{-isL\theta})$
  mit archiviertem Drehsinn $s$. Feste Orte $C\pm R e_x$.
- Fenster $n=2400,\ldots,3988$ (1589 Schritte, rund zwei
  Umlaeufe). Zuerst alle Schreibortkontrollen: $x_n<C_x$ gegen
  Komplement; links Anteil 0.45 bis 0.55 und Produkt exakt null.
  Sonst Abbruch. Dann die [native Potentialfunktion](../../../../src/emergenz_knoten/kernels.py)
  mit je 2400 Slotgewichten, neuester Slot $X_n$. Speichere
  $A_n=I(C-R e_x)$, $B_n=I(C+R e_x)$ bis Zeile 4385.
- Je Spur $G(A_n,A_n)$, $G(A_n,B_n)$ und $G(A_n,B_{n+397})$.
  Vergleich ueber alle Schritte, ohne Ereignisauswahl. Der
  Selbstvergleich entspricht algebraisch einer proportionalen
  Teilung, nicht einem Test physisch unabhaengiger Messgeraete.
  **spatial-contrast** nur wenn bei allen 16 Verlaeufen der
  maximale absolute Prognosefehler hoechstens $10^{-5}$ ist,
  erster und dritter Wert ueber 1.0001, zweiter unter 0.99995.
  Dann Ortskontrast als Einzelkontrolle behalten, nicht als
  Quantensignal. **sign-conflict** bei zweitem Wert mindestens
  eins oder drittem hoechstens eins auf mindestens einer Spur:
  zuerst Kreisannahme und Filter pruefen. Sonst **inconclusive**.
- Ein Archivaufruf, ein CPU-Thread, maximal 90 Sekunden, 63552
  Auswertungen ohne neue Bewegung, Zufallszug oder automatische
  Wiederholung. Rohachsen: Arm (angeregt, still), Seed, Zeile
  2400 bis 4385, Ort (links, rechts). Nichtpositive oder nichtendliche
  Werte sind technische Fehler. Keine Behandlung der Writes als
  unabhaengige Versuche und kein Signifikanztest.

## Ergebnis des registrierten Aufrufs

**spatial-contrast.** Ein regulaerer Aufruf auf
[ffb6a86](https://github.com/MemoryDynamics/Knoten/commit/ffb6a86f61886c0ddabe2ee8b55d6b6ede56f718).
Alle 16 Schreibortkontrollen bestanden: Linksanteil 0.49968 bis
0.50032, keine Doppelbelegung. Dagegen waren **alle** 63552
Potentialabfragen positiv (2.611 bis 2.731). Auch ohne einen
einzigen Nullwert ist der gleichzeitige Kontrast negativ.

| Paarung | Kreisprognose | Bereich ueber alle Verlaeufe |
|---|---:|---:|
| Derselbe Ort und Zeitpunkt | 1.00019649 | 1.00019633 bis 1.00019661 |
| Gegenort gleichzeitig | 0.99988342 | 0.99988338 bis 0.99988346 |
| Gegenort 397 Schritte spaeter | 1.00019649 | 1.00019640 bis 1.00019654 |

Der groesste absolute Fehler ist kleiner als $1.56\cdot10^{-7}$
mit frischer Anregung und $9.04\cdot10^{-8}$ ohne. Alle acht
Verlaeufe je Arm bestehen. [Maschinenbericht](fifo_l3_two_reads_2026-12-28.json),
[Rohwerte](fifo_l3_two_reads_2026-12-28.npy),
[unabhaengige Nachrechnung durch zeitliche Faltung und Fourier-Quadratur](../../../../tests/test_fifo_l3_two_reads_archive.py).

**Gelernt:** Ein Messwert unter eins kann aus der raeumlichen
Verschiebung zweier kontinuierlicher Signale stammen. Die beiden
Orte lesen nicht dieselbe Eingabe. Fuer einen weitergehenden Test
[gemeinsames Produkt und Interferenz an denselben Armen](../../../reference/fifo_coherence_coincidence_2026-12-28.md)
verlangen. Aus dem Ortsvergleich allein folgt keine Quantisierung.
