# Gate FIFO-TWO-TURN-CLOCK-01: Zwei aufeinanderfolgende lokale Umlaeufe

Praeregistrierung vom 2026-12-23. Die [lokale Drehauslese](../../../reference/fifo_native_write_visibility_2026-12-23.md#ein-konkreter-lokaler-readout-fuer-den-naechsten-entwurf)
ist am einzelnen L3-Umlauf etabliert. Statt zwei Abbilder auf
derselben lokalen Uhr zu stapeln, bekommt jeder Ort einen ganzen
ununterbrochenen Umlaufblock und dazwischen bewegt sich der eine
Kopf zur anderen Region. Geprueft wird eine **notwendige native
Konsistenz** der festen Bahn, bevor ein echter Paarlauf in Frage
kommt. Keine neue Modellregel, kein Feld und kein zweiter Kopf.

## Eine feste Zeitordnung und alle vier Drehsinne

Radius $R$, Winkel $\theta$, Rauschen $\varepsilon$ und L3-Parameter
stammen unveraendert aus dem [Bildungsarchiv](fifo_native_empty_formation_gate_2026-12-14.md).
Setze $L=\operatorname{round}(2\pi/|\theta|)$ und
$\ell=2R\sin(\pi/L)$. Nimm Kreismittelpunkte $(\pm2R,0)$,
die beiden inneren Portale $(\pm R,0)$ und
$M=\lceil2R/\ell\rceil$ gerade Schritte je Uebergang.
Der Sollweg $z_n$ ist: ein voller $L$-Schritt-Umlauf links, $M$
Uebergangsschritte nach rechts, ein voller Umlauf rechts, $M$
Uebergangsschritte zurueck. An beiden Portalen wird die gemeinsame
Position nur einmal in derselben Phase gezaehlt. Jeder Pfadschritt
ist hoechstens eine Umlaufsehne lang. Der ganze Zyklus muss ins
vorhandene Fenster $H$ passen. Beide Kreise werden unabhaengig
links- oder rechtsherum gespeist; Startportale, Besuche, Umlauf-
und Reisezeiten bleiben gleich. Das ist eine Sollpraeparation,
keine Behauptung, dass das Modell diese Bahn selbst erzeugt.

## Notwendige Innovation fuer einen ganzen Bogen

Setze $\rho=\ell$. Bedinge auf eine feste oder zufaellige
Anfangshistorie im $\rho$-Schlauch und verlange, dass der spaetere
Kopf dort bleibt. Die Soll-Drift $b(z_k,\ldots,z_{k-H+1})$
kommt aus dem unveraenderten nativen Read, inklusive der alten
Writes der jeweils anderen Region und der Uebergaenge. Sie wird
auf den Sollhistorien ausgewertet, nicht zur erzwungenen
Bahnfortsetzung verwendet. Fuer einen festen Block $[a,b]$ sei

$$
D=z_b-z_a-\sum_{k=a}^{b-1}b(z_k,\ldots,z_{k-H+1}).
$$

Bleibt die Bahn im Schlauch, weichen beide Endpunkte zusammen
um hoechstens $2\rho$ ab. Fuer jeden Slot kann das relative
Abstandsargument um hoechstens $2\rho$ abweichen; der Selbstslot
bei Alter null hat immer Argument null und faellt weg.
Die jeweilige Gauss-Hessian-Schranke $L_{kj}$ ist die Summe der
Operatornorm-Schranken beider Gausskomponenten auf dem Intervall
$[\max(0,r_{kj}-2\rho),r_{kj}+2\rho]$. Fuer eine einzelne Komponente
mit $u=(r/s)^2$ reichen die Intervallenden und das innere Maximum
bei $u=3$ des Betrags $(u-1)e^{-u/2}$; der Tangentialterm
$e^{-u/2}$ hat sein Maximum am linken Ende. Damit kann die
Driftabweichung im ganzen Block nicht groesser werden als
$2\rho|\eta|\sum_{k,j\ge1}w_jL_{kj}$. Mit der Endpunktabweichung
heisst dieses Gesamtbudget $U$.

Projiziere die nativen frischen Innovationsvektoren auf die
fest aus $D$ berechnete Richtung $D/\|D\|$. Die Blocksumme
ist unter dem Startvertrag gaussverteilt mit Standardabweichung
$\varepsilon\sqrt{b-a}$. Um im Schlauch zu bleiben, muss diese
Summe mindestens $\|D\|-U$ erreichen. Bei positivem Wert ergibt
sich als notwendige Bedingung die Obergrenze

$$
P(\text{Schlauch})\le 1-\Phi\!\left(
\frac{\|D\|-U}{\varepsilon\sqrt{b-a}}\right).
$$

Es wird **nicht** darauf bedingt, dass die Sollbesuche gelungen
sind. Die Projektion betrachtet einen festen Block und gilt
auch, wenn die anderen Writes hoch korreliert sind. Keine
Schranke fuer Wegabweichungen ausserhalb des Schlauchs,
andere Radien, andere Zeitplaene oder ein beliebig gesetztes
Innovationsgesetz.

## Feste Rechnung und Stopps

- Je Drehsinnpaar genau zwei Bogenbloecke: von lokaler Phase
  $\lfloor L/4\rfloor$ bis $\lfloor L/2\rfloor$ im linken bzw.
  rechten Kreis. Die Blockgrenzen sind weit von den Portalwechseln
  entfernt. Rueckwaertige alte Soll-Writes werden periodisch
  aus demselben Zyklus gelesen. Keine laengeren Laufzeiten und
  keine Suche nach besseren Radien, Abstaenden oder Bogenfenstern.
- Positivkontrolle: der isolierte archivierte L3-Kreis mit exakt
  seinem archivierten Winkel, im selben Block. Sein Driftresiduum
  muss kleiner als $10^{-6}$ sein. Native Readouts werden fuer
  jeden Snapshot gegen eine getrennte radiale Kraftsumme bis
  $10^{-12}$ absolut abgeglichen. Der [Runner](../../../../experiments/current/reference/fifo_native_two_turn_clock.py)
  prueft Fingerabdruck und native Quelle; die
  [Vorabtests](../../../../tests/test_fifo_native_two_turn_clock.py)
  pruefen Geometrie, Hessian-Schranke und Blockidentitaet.
- `fixed-clock-tube-excluded-at-eight-sigma`, wenn die Kontrollen
  bestehen und je Vorzeichenpaar mindestens einer der beiden
  festen Boegen wenigstens acht Standardabweichungen notwendige
  Noise-Projektion verlangt. Sonst `inconclusive`. Ein Aufruf,
  ein Thread, maximal 60 Sekunden, keine Simulation neuer
  Trajektorien, kein automatisches Wiederholen.

Ein negatives Ergebnis schliesst genau diese neue Zeitordnung
und Vorlagenform als typischen nativen Lauf aus, nicht andere
erneuerbare lokale Formen. Echte
[Walking-Droplet-Paare](https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.3.013604)
haben bereits zwei Schreiber und ein gemeinsames, angetriebenes
Medium. Ihre Bindung ist keine Positivkontrolle fuer diese
Ein-Schreiber-Konstruktion.

## Ergebnis des registrierten Aufrufs

**`fixed-clock-tube-excluded-at-eight-sigma`.** Einmaliger Aufruf
am 2026-12-23 vom vorab gepushten Stand
`8fabb78a085c7cd3cd47d595b6ae8c5f06511f04`.
Der [Maschinenbericht](fifo_native_two_turn_clock_2026-12-23.json)
enthaelt alle Bogenvektoren, getrennten Budgets und Kontrollen.
Die Entscheidung wurde aus den archivierten Zahlen separat
rekonstruiert, ohne neue native Reads oder Bahnen.

Ein Umlauf hat 795, ein Uebergang 254 Schritte. Damit passen
2098 Schritte in die 2400 Altersplaetze. Die isolierte
L3-Kontrolle trifft den Bogen mit einem Residuum von
$2.05\cdot10^{-15}$. Der groesste Abstand zwischen direkter
Kraftsumme und nativem Read liegt bei $4.05\cdot10^{-16}$.

| Lokale Drehsinne | Bogenresiduum $\|D\|$ (je links und rechts) | Schlauchbudget $U$ | Mindestens noetige Standardabweichungen |
| --- | ---: | ---: | ---: |
| Gleichsinnig $(+,+)$ oder $(-,-)$ | 1.341738 | 0.227881 | 11818.86 |
| Gegenlaeufig $(+,-)$ oder $(-,+)$ | 1.313468 | 0.227703 | 11520.77 |

Auf dem linken Bogen betraegt die horizontale Sollverschiebung
$-0.9504$, die integrierte native Drift jedoch $+0.3560$ bis
$+0.3912$. Auf dem rechten Bogen kehren sich beide Zeichen um.
Das Vorzeichenproblem liegt also auch **innerhalb** der Umlaeufe,
nicht nur am Portal. Die Vektorsumme sagt fuer sich noch nicht,
welche Altersgruppe die Abweichung verursacht.

Als getrennte nachtraegliche Robustheitsrechnung dient die
globale Hessian-Schranke $L_K=1+3.5/9$ und $\sum_j w_j\le1$.
Damit gilt fuer jeden breiteren Schlauch
$U\le2\rho(1+m|\eta|L_K)$ bei $m=199$ Updates. Fuer
$\rho=4\ell\simeq0.02987$ bleiben mit denselben archivierten
Vektoren in allen acht Boegen noch mindestens 163.7 notwendige
Standardabweichungen. Der Ausschluss haengt somit nicht nur am
genauen Schlauchradius einer Umlaufsehne. Das ist keine Suche
nach einer anderen Bahn oder ein Beweis gegen alle groesseren
Schlaeuche.

**Lernpunkt:** Ein gemeinsamer Takt, der beiden Orten je einen
vollen lokalen Umlauf zuteilt, behebt hier das native Driftproblem
nicht. Die vier Drehsinnpraeparationen sind kombinierbar, aber
keine reproduzierbare Zwei-Traeger-Dynamik unter der nativen
Regel. Kein Paarsimulationslauf zu dieser Vorlage. Ein neuer
Kandidat braucht eine aus der Dynamik begruendete Rueckkehrform
statt einer Variation von Portabstand oder Umlaufdauer entlang
derselben Konstruktion.
