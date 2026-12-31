# Gate REF-L3-PHASE-01: Wie viel Vortrieb kostet Phasenstreuung?

Praeregistrierung 2026-12-28. **Klassische Referenz.** Nach dem
[Gleichlauftest](fifo_l3_shared_mean_2026-12-28.md#ergebnis-des-registrierten-aufrufs)
aendern wir nur die Phasenbelegung. Gleiche Umlaufrichtung, gleiches
Zentrum, jede Quelle hat Anteil $1/N$ am gemeinsamen Speicher, alle
Leser sehen dieselbe Dichte. Nicht die Einzelschreiberzahl, sondern
die Verteilung der Quellen entlang des Kreises ist die Variable.
Ein einzelner Schreibschritt, keine Aussage zur spaeteren Bindung.

**Claim.** Sei $T$ der ueber die Koepfe gemittelte Schritt in der
jeweils lokalen Vorwaertsrichtung, $T_0$ der Schritt einer einzelnen
Spur, $Z_m=N^{-1}\sum_j e^{im\phi_j}$. Fuer gedrehte Kopien einer
hinreichend kreisnahen L3-Historie gilt unabhaengig von $N$

$$
T_0-T\ \ge\ 0.0011(1-|Z_1|^2).
$$

Jede nichttriviale Phasenstreuung kostet also im Mittel Vortrieb.
Das ist keine Grenze fuer jeden einzelnen Kopf. Nur falls die
Einzelbahn ihren Sollschritt genau liefert, ist bereits damit die
unveraenderte gemeinsame Fortsetzung ausgeschlossen.

## Rechnung fuer beliebige Phasen

Spiegle bei Bedarf die Ebene auf positiven Drehsinn. Am idealen
Kreis sei der Leser bei Winkel $\phi_i$, die Quelle des Alters $a$
bei $\phi_j-a\theta$. Der Winkelunterschied ist
$u=a\theta+\phi_i-\phi_j$. Setze $z=R^2$, $R=0.9448058117057436$,
$\theta=0.007906661462435524$. Der L3-Kernel auf diesem Kreis ist

$$
k(u)=e^{-z(1-\cos u)}-3.5 e^{-(z/9)(1-\cos u)}
    =b_0+2\sum_{m\ge1} b_m\cos(mu),
\qquad b_m=e^{-z}I_m(z)-3.5 e^{-z/9}I_m(z/9).
$$

Siehe [NIST DLMF 10.35.2](https://dlmf.nist.gov/10.35.E2) und
[10.25.2](https://dlmf.nist.gov/10.25.E2). Die Tangentialantwort
ist $-\eta k'(u)/R$. Beim Mittel ueber alle Leser und Quellen
wird $e^{im(\phi_i-\phi_j)}$ zu $|Z_m|^2$. Mit $\eta=0.075$,
$H=2400$, $q=0.995$, $w_a=(1-q)q^a$ folgt

$$
T_0-T=\frac{2\eta}{R}\sum_{m\ge1} m b_m S_m(1-|Z_m|^2),
\qquad S_m=\sum_{a=0}^{H-1} w_a \sin(ma\theta).
$$

Drei Abschaetzungen reichen, auch wenn spaete Harmonische das
Vorzeichen wechseln:

1. Aus der Potenzreihe gilt fuer $s>0$ und $m\ge1$
   $1\le I_m(s)m!/(s/2)^m\le\exp(s^2/(4(m+1)))$.
   Fuer $s=z,z/9$ ist der obere Faktor nach Multiplikation mit
   $e^{-s}$ kleiner als eins. Mit $0.88<z<0.903$ ist
   $0.4-3.5/9^m>0$, also $0<b_m\le 2^{-m}/m!$. Fuer $m=1$
   liefert der zweite positive Reihenterm sogar
   $b_1>0.44[0.4(1+0.096)-3.5/9]>0.02$.
2. Die unendliche geometrische Summe ergibt
   $(1-q)q\sin(m\theta)/[(1-q)^2+2q(1-\cos(m\theta))]$.
   Der Endfehler ist hoechstens $q^H<0.000007$.
   Fuer $1\le m\le10$ gilt $\sin(m\theta)>0.00789$ und
   der Nenner ist kleiner als $0.000025+(0.008m)^2$.
   Somit $S_1>0.4$ und $S_2,\ldots,S_{10}>0$.
3. Mitteln von $1-\cos(mu)\le m^2(1-\cos u)$ ueber die
   Phasendifferenzen gibt $1-|Z_m|^2\le m^2(1-|Z_1|^2)$.
   Wegen $|S_m|\le1$ kostet der Rest nach Ausklammern der Streuung
   hoechstens $\sum_{m\ge11}m^3/(2^m m!)<2\cdot10^{-8}$
   (Quotient kleiner als 0.06).

Damit ist der Vorfaktor auf dem idealen Kreis groesser als
$0.15(0.02\cdot0.4-2\cdot10^{-8})/0.95>0.0012$.
Ein kleinerer Rest allein ohne den Streuungsfaktor haette fuer
fast gleiche Phasen nicht gereicht.

## Uebertragung auf gespeicherte Historien

Halte Kopf $x$ und Einheitstangente $t$ fest, setze den Mittelpunkt
auf null. Jede alte Marke $y$ weiche um hoechstens $e\le0.00004$
von ihrem Idealwert ab. Setze $g_y(s)=-\eta\,t\cdot\nabla K(x-U_s y)$
mit der Drehung $U_s$. Die Operatornormen der Ableitungen von
$K$ der Ordnungen 2, 3 und 4 sind kleiner als 1.4, 2.3 und 3.2:
Fuer einen Gauss-Term der Breite $\sigma$ folgen aus
$G(d)=\mathbb E\cos(V\cdot d/\sigma)$ mit standardnormalem $V$
und Hoelder die Schranken $\mathbb E|V_1|^k/\sigma^k$,
also mit Zaehlern $1,<2,3$; beide Kernelbeitraege addieren.

Zweimaliges Ableiten von $g_y$ enthaelt einen Term mit $D^3K$
und zwei Faktoren $U_s'y$, sowie einen mit $D^2K$ und $U_s''y$.
Alle diese Vektoren haben Norm unter eins. Aendert sich $y$ um
hoechstens $e$, aendert sich daher $g_y''$ um hoechstens
$0.075(3.2+2\cdot2.3+2.3+1.4)e<e$.
Im symmetrischen Verlust $g_y(0)-(g_y(s)+g_y(-s))/2$
ist der Fehler fuer $|s|\le\pi$ hoechstens
$es^2/2\le(\pi^2/4)e(1-\cos s)$. Alle geordneten Paare
treten mit ihren Gegenwinkeln auf, die Altersmasse ist unter eins.
Nach Mittelung sinkt der Vorfaktor somit um weniger als 0.0001.
Die Schranke gilt fuer exakte Eingaben; die numerische Pruefung
der Geometrie ist keine Intervallzertifizierung.

## Einmaliger Abgleich

- [Programm](../../../../experiments/current/reference/fifo_l3_phase_mean.py),
  [synthetische Tests](../../../../tests/test_fifo_l3_phase_mean.py),
  Parameter und [Quelldaten](fifo_l3_switch_off_2026-12-27.npy)
  wie im [Gleichlauftest](fifo_l3_shared_mean_2026-12-28.md#festgelegter-abgleich),
  diesmal alle acht stillen Verlaeufe in Archivfolge. Stand des
  Praeregistrierungscommits, src gegen 9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef.
  Letzter vorhandener Uebergang 4798 auf 4799, keine neue Anregung.
- Radiale aus letzter eingehender Einheitssehne durch Drehung um
  $-s(\pi-\theta)/2$ mit dem archivierten Drehsinn $s=\pm1$.
  Mittelpunkt einen Radius zurueck, Tangente im
  Drehsinn. Maximalen Ortsfehler $e$ ueber alle 2400 Alterswerte
  gegen diesen Kreis messen. Pro Quelle die ganze Historie drehen.
- Erst Einzelspur und Doppelung bei null Grad. Beide muessen den
  archivierten Schritt komponentenweise auf $10^{-13}$ treffen,
  sonst technischer Abbruch. Dann Paar bei 60, 120, 180 Grad und
  Dreier bei 0, 120, 240 Grad. Streuungen $1/4,3/4,1,1$.
  Vergleich der letzten beiden Mittelwerte rein beschreibend.
- **loss** bei allen acht Geometriechecks $e\le0.00004$ und allen
  32 Verlustquotienten mindestens 0.0011. Dann reine Phasenkopien
  als Erklaerung unveraenderten Vortriebs streichen.
  **conflict** bei gueltiger Geometrie und mindestens einem Quotienten
  unter $0.0011-10^{-10}$; dann zuerst Herleitung und Implementation
  pruefen. Sonst **inconclusive**, Geltungsbereich offen.
- Ein Aufruf, maximal 30 Sekunden, ein CPU-Thread, 96 Kopfupdates,
  keine Wiederholung. Rohachsen: Seed, Kopf in obiger Gruppenfolge,
  Spalten (dx, dy, Vortrieb). Kein Zeitlauf fuer die Kollektive,
  kein Test fuer andere Radien, Geschwindigkeiten oder Zentren.

## Ergebnis des registrierten Aufrufs

**loss.** Ein regulaerer Aufruf auf
[a4206ba](https://github.com/MemoryDynamics/Knoten/commit/a4206ba3c02a161f5ea5e9ebb36d03fa349f1204).
[Maschinenbericht](fifo_l3_phase_mean_2026-12-28.json),
[alle 96 Inkremente](fifo_l3_phase_mean_2026-12-28.npy),
[Nachrechnung aus Archiv und Harmonischen](../../../../tests/test_fifo_l3_phase_mean_archive.py).
Groesster Geometriefehler unter $6.28\cdot10^{-9}$, groesster
Kontrollfehler unter $1.67\cdot10^{-16}$. Alle 32 Quotienten
lagen ueber 0.00378. Gleiche gerundete Werte in allen acht Faellen:

| Kopien und Winkel | mittlerer Vortrieb | Anteil am Einzelwert |
|---|---:|---:|
| Einzelspur oder zwei deckungsgleich | 0.00747018 | 100 % |
| Paar 60 Grad | 0.00330368 | 44.22 % |
| Paar 120 Grad | 0.00232292 | 31.10 % |
| Paar 180 Grad | 0.00368855 | 49.38 % |
| Dreier 0, 120, 240 Grad | 0.00060716 | 8.13 % |

Der Winkel wirkt nicht monoton. Das Gegenpaar und das Dreieck
haben beide $Z_1=0$, aber beim Paar bleiben gerade Harmonische
und beim Dreieck Vielfache von drei. Die Streuung begrenzt
den Verlust, sie bestimmt ihn nicht vollstaendig.

**Nachtraegliche Identitaetskontrolle, kein weiteres Gate.**
Fasse das Mittel der beiden gerichteten Fremdbeitraege bei
120 Grad als $C$ zusammen. Dann ist $T_2=(T_0+C)/2$ und
$T_3=(T_0+2C)/3$, also $3T_3=4T_2-T_0$. Dies folgt aus
linearer Dichtemittelung und Rotation auch ohne Kreisideal.
Der Rest dieser Identitaet bleibt auf allen acht Spuren unter
$10^{-13}$. Das Dreierergebnis ist deshalb kein unabhaengiger
Hinweis auf eine genuin dreiteilige Kraft.

**Gelernt:** Phasenverteilung allein erhaelt den Einzelvortrieb
nicht. Weder die gespeicherte Masse noch die Schreiberzahl ist
eine gemessene Quantenzahl. Die Referenz setzt mehrere Kopien
ein; sie erklaert weder ihre Entstehung noch ein Feldquant.
