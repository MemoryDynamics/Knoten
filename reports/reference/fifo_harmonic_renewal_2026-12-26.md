# Kann der Einzel-FIFO eine raeumliche Mode unabhaengig erneuern?

Stand 2026-12-26. Analytischer Anschluss an die
[lokale Feldantwort](../project/meta/preregistration/shared_memory_local_transfer_2026-12-26.md#ergebnis-des-registrierten-aufrufs).
Keine neue Grundregel und kein weiterer Lauf. Die folgende
Schranke betrifft die rohe Ablage, nicht beliebige Feldvariablen.

## Warum diese Frage?

Das homogene lineare Vergleichsfeld laesst bei festem $k\ne0$
eine Aenderung bei $2k$ zu, waehrend $k$ ueber die ganze Zeit
unveraendert bleibt. Das ist etwa bei zwei getrennten Fouriermoden
in einer periodischen Box moeglich. Der lokale Kugelimpuls nutzt
viele Moden gemeinsam; sein Bestehen testet diese Unabhaengigkeit
nicht. Bei einem [einzelnen FIFO-Schreiber](fifo_single_writer_subsystems_2026-12-01.md)
stammen hingegen alle neuen Fourierbeitraege aus demselben Punkt.

## Eine Schranke ueber die volle Erneuerung

Zwei beliebige Bahnen $x_n^+,x_n^-$, gefuellter FIFO, ein
Punkteintrag je Schritt, Einheitsmasse und geometrische Gewichte
$w_j=(1-r)r^j$ mit $0<r<1$, $0\le j<H$. Siehe
[Schreibregel](../../src/emergenz_knoten/core.py) und
[Gewichte](../../src/emergenz_knoten/kernels.py). Die Bahnen
muessen weder demselben Rauschen noch demselben Kraftgesetz folgen.
Fuer einen festen sichtbaren Wellenvektor definiere

$$
z_n^\pm(k)=e^{-ik\cdot x_n^\pm},\quad d_n(k)=z_n^+(k)-z_n^-(k),
\quad D_n(k)=\sum_{j=0}^{H-1} w_j d_{n-j}(k),\quad
C_n(k)=\sum_{j=0}^{H-1} w_j |d_{n-j}(k)|.
$$

$D$ ist der Kontrast der komplexen Fourierkoeffizienten, nicht
der Leistungsdichten. $C$ laesst keine Ausloeschung zwischen
verschiedenen Altersplaetzen zu. Bei einer Projektion in weniger
Dimensionen setzt man die nicht beobachteten Komponenten von $k$
auf null.

Der entscheidende Zusammenhang ist punktweise:
$d_n(2k)=(z_n^+(k)+z_n^-(k))d_n(k)$. Daher gilt
$|D_n(2k)|\le2C_n(k)$. Aus der Differenz zweier aufeinanderfolgender
Reads folgt einschliesslich des austretenden Eintrags

$$
D_n(k)-rD_{n-1}(k)=(1-r)[d_n(k)-r^H d_{n-H}(k)].
$$

Ist $|D_n(k)|\le\delta$ bei **jedem** $n=0,\ldots,mH$, so ist
$|d_n(k)|\le r^H|d_{n-H}(k)|+(1+r)\delta/(1-r)$ ab $n=1$.
Gewichtetes Summieren ueber einen frischen Block ergibt
$C_{jH}\le r^H C_{(j-1)H}+(1-r^H)(1+r)\delta/(1-r)$.
Iteration und die punktweise Identitaet liefern

$$
|D_{mH}(2k)|\le
2r^{mH} C_0(k)+\frac{2(1+r)}{1-r}(1-r^{mH})\delta .
$$

Bei gleichen Anfangshistorien und exakt stummer Grundmode ist
auch die zweite Harmonische stumm, sogar nach jedem Schritt.
Bei verschiedenen Anfangshistorien bleibt fuer $\delta=0$ nach
einem Austausch hoechstens $4r^H(1-r^H)$, weil
$C_0\le2(1-r^H)$. Fuer die [L3-Gewichte](../project/meta/preregistration/fifo_native_empty_formation_gate_2026-12-14.md)
$r=0.995,H=2400$ ist das kleiner als $2.385\cdot10^{-5}$.
Schon ein Fehler von $10^{-6}$ in der Grundmode kann die Schranke
aber um fast $0.000798$ vergroessern. Die Konstante ist eine
Obergrenze, keine gemessene Verstaerkung. Kein L3-Dynamikbefund.

## Eine grobe Uhr kann das Gegenteil vortaeuschen

Gegeben seien gleiche Startbelegungen und $H\ge2$. Waehle die
beiden neuen Phasenfaktoren im Plus-Arm nacheinander als
$e^{i\theta},e^{-i\psi}$, im Minus-Arm komplex konjugiert.
Bei $\sin\psi=r\sin\theta$ ist $D_2(k)=0$, aber

$$
D_2(2k)=4i(1-r)r\sin\theta(\cos\theta-\cos\psi).
$$

Fuer $r=1/2,\theta=\pi/2,\psi=\pi/6$ ist das
$-i\sqrt3/2$. Wer nur jeden zweiten Schritt liest, sieht
also einen scheinbar unabhaengigen Modenwechsel. Bei Schritt
eins war $D_1(k)$ aber nicht null. Das Beispiel betrifft
vorgegebene Writes, nicht deren spontane Erzeugung durch die Drift.

## Wie gross ist die Zweischritt-Mehrdeutigkeit?

Bei geradem $H$ und exakt bekannten Startslots sind aus allen
geraden Reads bei $k$ auch die Summen $S=r z_1+z_2$ der je zwei
frischen Phasenfaktoren bestimmbar: Vom neuen Read die alte Spur
mal $r^2$ abziehen und das austretende Paar mit Gewicht $r^H$
wieder hinzurechnen. Fuer spaetere Austritte kennt man dessen
Summe bereits. Das setzt voraus, dass die komplexen Reads und
die Gewichte exakt vorliegen.

Mit $0<r<1$ ist $S$ nie null. Zwei Einheitszeiger zu derselben
Summe sind bis auf Spiegelung an $S$ eindeutig (Schnitt zweier
Kreise, Radien $r$ und eins). Ersetze beide durch
$z'_j=(S/\overline S)\overline{z_j}$. Dann ist $S'=S$.
Fuer $T=r z_1^2+z_2^2$ und $\theta=\arg(z_1\overline{z_2})$
ergibt Ausmultiplizieren von $T\overline S^2$:

$$
|T-T'|=\frac{2|\mathrm{Im}(T\overline S^2)|}{|S|^2}
=\frac{4r(1-r)|\sin\theta|(1-\cos\theta)}{|S|^2}.
$$

Damit koennen dieselben geraden Reads bei $k$ auf Dauer zwei
verschiedene zweite Harmonische verbergen. Wenn jedoch alle
Paarwinkel $|\theta|\le\beta<\pi$ erfuellen, liefert
$|S|^2=1+r^2+2r\cos\theta$ nach Summation ueber die letzten
$H/2$ Paare die Obergrenze

$$
|D_{2n}(2k)|\le
\frac{2r(1-r)(1-r^H)\beta^3}{(1+r)(1+r^2+2r\cos\beta)} .
$$

Das ist eine Schranke bei gleicher Paarspur, keine Behauptung
ueber die Wahrscheinlichkeit der alternativen Bahnen. Die
[konstruierten Tests](../../tests/test_fifo_harmonic_renewal.py)
verwenden die native Schreibkante, keine Zieltrajektorien.

## Naechste Entscheidung

Ein einzelner skalarer Rohspeicher ist kein exakter Ersatz fuer
eine unabhaengige zweite, dauerhaft erneuerte raeumliche Mode
bei vollstaendig bekannter erster Mode. Das betrifft weder
Ensemblemittel noch nichtlineare gemeinsame Observablen. Bei
Glaettung vor dem Read sind die beiden Fourierfaktoren separat
zu beruecksichtigen. Zeitliche Grobkoernung ist offen.

Am vorhandenen nativen Kontrollarchiv fuer eine vorab festgelegte
Laengenskala und Leserichtung die **maximal verborgene** zweite
Harmonische bei Zweischrittablesung gegen die Aufloesung eines
frischen Writes pruefen. Keine Auswahl guenstiger Achsen oder
Paarzeichen nach Sichtung. Ist bereits die geometrische Schranke
kleiner, kann der Uebergang von einem auf zwei Schritte dort
keinen aufloesbaren neuen Kanal erklaeren. Ist sie groesser,
genuegt das nicht: Die erforderlichen alternativen Bahnen muessen
auch dynamisch plausibel sein.
