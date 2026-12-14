# Gate ARCH-RECEIVER-CAL-01: Wann ist das einlaufende Signal dasselbe?

Praeregistrierung vom 2026-12-14. Architekturvergleich in der
[bestehenden 3D-Referenz](../../../reference/shared_memory_rotating_carrier_2026-12-06.md)
und ihrer [profilabgeglichenen Sofortkontrolle](../../../reference/shared_memory_carrier_identification_2026-12-07.md).
Nur der unabhaengige Speicherzustand wird im Vergleich ersetzt;
der gleiche Eingang koppelt an dasselbe sichtbare Wellenfeld $u$.
Kein neuer Feldterm, keine Aenderung des nativen FIFO, kein
Traegerlauf. Vor dem eigentlichen A-auf-B-Test wird geprueft, ob
Ankunft, Feldspur und Energiefluss schon im Medium auseinanderfallen.

## Die drei Abgleiche passen nicht gleichzeitig

Im Vakuum, fuer eine Feldpolarisation, lauten die linearen
Gleichungen des Referenzmodells mit einer Testquelle $J$:

$$
u_{tt}-c^2\Delta u+a u-gm=J,\qquad
m_{tt}+\Omega^2m-gu=0.
$$

Bei $z=\omega^2\ne\Omega^2$ und Wellenzahl $k$ ist die inverse
Antwort auf $J$ deshalb

$$
D_M(z,k)=c^2 k^2 + a-z-\frac{g^2}{\Omega^2-z}.
$$

Eine lokale isotrope zweite Ordnung fuer $u$ allein, konservativ im
linearen Vakuum und mit derselben Quellen- und Ausgabeeinheit,
hat hier die Form $D_I(z,k)=C k^2+K-Mz$. Der statische Abgleich
fuer alle $k$ fixiert $C=c^2$, $K=a-g^2/\Omega^2$. Bei fester
Profilfrequenz $z_0\in(0,\Omega^2)$ fixiert $D_I(z_0,k)=D_M(z_0,k)$
auch den kinetischen Koeffizienten:

$$
M=1+\frac{g^2}{\Omega^2(\Omega^2-z_0)}.
$$

Im Vollmodell ist der raeumliche Hauptteil der Wellenoperator mit
Geschwindigkeit $c$; der lokale Oszillator liefert keine eigene
raeumliche Vorderkante. In der profilabgeglichenen Kontrolle
laeuft die Front dagegen mit $c/\sqrt M$. Falls stattdessen
die Front festgehalten wird, muss $M=1$ sein und der Profilabgleich
hat das Residuum $-g^2 z_0/[\Omega^2(\Omega^2-z_0)]\ne0$.
Fuer $g\ne0$ passen **statische Antwort, eine endliche
Profilfrequenz und die Frontgeschwindigkeit** nicht mitsamt
den genannten Kontrollen in diese Ein-Feld-Klasse.

Der [Sommerfeld-Brillouin-Referenzvergleich von Pleshko und Palocz](https://doi.org/10.1103/PhysRevLett.22.1201)
motiviert die Trennung von Vorderkante und Pulsantwort in
einem Medium mit Oszillator. Er beweist weder das hiesige
Modell noch eine konstitutive Lichtgeschwindigkeit fuer FIFO.

## Gleiche Signalspur reicht auch energetisch nicht aus

Betrachte zuerst nur den vorwaerts laufenden einfallenden Anteil
in einem homogenen Medium, an einer Bezugsebene vor B. In
beiden Theorien ist der lineare Energiefluss in diese Richtung
$S=-c^2 u_t\partial_x u$; nur $u$ hat einen raeumlichen Gradiententerm.
Fuer eine rein vorwaerts laufende monochromatische reelle Welle
$u=\operatorname{Re}(U e^{i(kx-\omega t)})$ gilt
$\langle S\rangle=c^2\omega k |U|^2/2$.
Ein endlicher Puls mit gleicher reeller Feldspur $U(t)$ an der
Bezugsebene hat entsprechend den zeitintegrierten Fluss pro Flaeche

$$
\int_{\mathbb R} S\,dt=\frac{c^2}{2\pi}\int_{\mathbb R}
|\omega| k(|\omega|)|\widehat U(\omega)|^2\,d\omega.
$$

Das folgt aus der vorwaerts gerichteten Dispersionsrelation und
Parseval; ruecklaufende Anteile sind in diesem Vergleich nicht
eingeschlossen. Denn bei $z_0<z<\Omega^2$ gilt

$$
D_M-D_I=-\frac{g^2 z(z-z_0)}{\Omega^2(\Omega^2-z)(\Omega^2-z_0)}<0.
$$

Wo beide Wellen reelles $k>0$ haben, ist daher $k_M>k_I$.
Bei gleicher Feldspur und nichtverschwindendem rein vorwaerts
laufendem Puls aus diesem Band hat das Vollmodell **mehr**
einlaufenden Energiefluss. Das ist eine Mediumsantwort ohne B,
kein Befund ueber einen Kern. Diese Einschraenkung betrifft weder
beliebige mehrkanalige Kontrollen noch andere Messfenster.

## Feste Rechnung und Konsequenz

Berechne am bereits dokumentierten Referenzpunkt
$a=5/2,\ \Omega^2=g=c=1,\ z_0=49/100$ genau einen algebraischen
Probevergleich bei $z=3/5$ (beide Wellen laufend). Der
[Runner](../../../../experiments/current/reference/shared_memory_receiver_calibration.py)
verwendet rationale Zahlen fuer $M$, Frontverhaeltnis im Quadrat,
Luecken, Residuen und das Flussverhaeltnis im Quadrat. Die
[Vorabtests](../../../../tests/test_shared_memory_receiver_calibration.py)
pruefen getrennt Statik, Vorzeichenwechsel und das einseitig
evaneszente Band. Ein Aufruf, maximal 30 Sekunden, kein Traeger,
kein PDE-Lauf, keine Parameterwahl nach Ergebnis.

`vacuum-calibration-obstruction-pass` falls die exakten statischen
und Profilgleichheiten bestehen, der Frontabgleich bei $z_0$ ein
nichtverschwindendes Residuum hat und am festen Probevergleich
bei gleicher Spur ein strikter Flussunterschied besteht.
Sonst `inconclusive`. Ein Pass verwirft den Laufzeitunterschied oder
die rohe Empfaengeramplitude als alleinigen Vergleich der beiden
Modelle. Fuer einen spaeteren Paartest erst je Modell den direkt
einlaufenden Anteil ohne B erfassen; anschliessend eine B-eigene
Nachlaufgroesse bei deklarierter **Flussnormierung** und dokumentierter
Eingangsspur vergleichen. Gleiche Feldspur und Energiefluss duerfen
hier nicht als dieselbe Kontrolle ausgegeben werden. Ob ein B-Kern
einen persistenten relativen Zustand speichert, bleibt offen.

## Ergebnis des freigegebenen Abgleichs

**`vacuum-calibration-obstruction-pass`.** Der
[Maschinenbericht](shared_memory_receiver_calibration_2026-12-14.json)
enthaelt die exakten Brueche. Eine getrennte Rechnung mit der
zweidimensionalen Fourier-Determinante und dem gemittelten
Wellenfluss reproduzierte beide Verhaeltnisse.

| Kontrolleingang | Folge am festgelegten Referenzpunkt |
| --- | --- |
| Statik und Profilfrequenz in der Sofortkontrolle festhalten | Frontgeschwindigkeit relativ zum Vollmodell $\sqrt{51/151}\simeq0.58116$ |
| Statik und Frontgeschwindigkeit festhalten | Inverse Antwort Vollmodell minus Sofortkontrolle bei $z_0$: $-49/51$ |
| Gleiche vorwaerts laufende Feldspur bei $z=3/5$ | Energiefluss Vollmodell durch Sofortkontrolle $\sqrt{102/47}\simeq1.47316$ |

Zusaetzlich ist im Intervall $1/2<z<153/302$ das Vollmodell
propagierend, die profilabgeglichene Kontrolle aber evaneszent.
Der Vergleich liegt bewusst oberhalb dieser beiden Kanten. Kein
Wert in dieser Tabelle haengt von einem Empfaenger B ab.

**Gelernt:** Ein Laufzeit- oder Amplitudenvorsprung ist in diesen
beiden Modellen ohne B bereits eingebaut. Vor einem Empfaengertest
muessen Quelle und Detektor daher erst im jeweiligen Medium ohne
B charakterisiert werden. Der konkrete naechste Abgleich kann
ein gemeinsames propagierendes Frequenzband mit gleichem
einlaufendem Flussspektrum benutzen. Bei gleicher spektraler Phase
an der Bezugsebene erfordert das

$$
\widehat U_I(\omega)=\sqrt{k_M(|\omega|)/k_I(|\omega|)}
\,\widehat U_M(\omega).
$$

Gleichheit der Eingangs-Feldspur wird dadurch bewusst aufgegeben;
sie wird mitprotokolliert. Das Band soll Abstand von beiden
Kanten und dem Speicherpol haben. Ein exakt bandbegrenztes
Signal hat keinen kompakten Zeittraeger und kann deshalb nicht
zugleich die strikte Front testen. Keine Aenderung der Grundregel
und kein neuer Paarlauf aus diesem Gate.
