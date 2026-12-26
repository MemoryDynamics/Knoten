# Gate FIFO-ANGLE-01: Bleibt die Trennung bei freien Winkeln bestehen?

Praeregistrierung 2026-12-27. Die [beiden Endlagen](fifo_hidden_address_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
sind schon bekannt, einschliesslich der entgegengesetzten Vorzeichen
der gemischten Differenz. Der Vergleich ist kein Blindtest.
Einzige Aenderung: statt einer gibt es zwei verborgene Raumrichtungen.
Die verborgenen Laengen bleiben eins. Der alte Test kann bei
freiem Winkel nicht mehr trennen: Die gemischte Differenz hat als
stetige Funktion zwischen den Endlagen eine Nullstelle. Das gibt
aber zunaechst nur **ein** passendes Wertetupel.

**Staerkere Frage.** Kann eine gemeinsame additive Darstellung
gleichzeitig die vier **ganzen Wertebereiche** des sichtbaren
zweiten Inkrements reproduzieren? Nicht verlangt werden dieselben
Haeufigkeiten, die spezielle Kraftform oder eine freie Fortsetzung.

## Gleiche Adressen, freie Orientierung

Wie FIFO-ADDRESS-01: $u=\sqrt{2\log(4)/15},v=4u$, $a,b$ hier
die Abstaende aus $\{u,v\}$, $c=0,1$. Neu nach alt:
$(0,0,0),(a,1,0),(-b,t,\sqrt{1-t^2}),(2+c,0,0)$.
Erste Koordinate sichtbar, $t$ Kosinus des Winkels der beiden
verborgenen Einheitsvektoren. Reine Gaussrepulsion mit Breite
und Amplitude eins, Punktablage, Einheitsmasse, $H=4$,
$\alpha=1/2,\eta=1/16$, keine Anregung. Der
[native Kern](../../../../src/emergenz_knoten/core.py) ist unveraendert.

Schreibe $g(x)=e^{-x^2/2}, f(x)=xg(x)$. Erster sichtbarer Ort
$X=(-g(1)f(a)/4+g(1)f(b)/8-f(2+c)/16)/16$. Fuer die verborgenen
Richtungen $e_A,e_B$ ist der erste verborgene Ort $-p e_A-q e_B$
mit $p=g(1)g(a)/64$, $q=g(1)g(b)/128$. Also ist dessen
Quadratnorm $p^2+q^2+2pqt$. Fuer die beiden alten Abstaende
ersetzt man $p$ durch $1+p$ bzw. $q$ durch $1+q$.
Mit $k=g(p)g(q)/16$ folgt fuer das zweite sichtbare Inkrement

$$
U(t)=k\left[\frac{f(X)}4e^{-pqt}
+\frac{f(X-a)g(1)e^{-p}}8e^{-(1+p)qt}
+\frac{f(X+b)g(1)e^{-q}}{16}e^{-(1+q)pt}\right].
$$

Mehr verborgene Richtungen aendern an dieser Formel nichts, solange
genau diese beiden verborgenen Einheitsvektoren die Historie bestimmen.
Die Verteilung von $t$ muss deshalb nicht dieselbe bleiben.

## Einschluss aller Winkel ohne Raster

Indiziere die vier Einstellungen mit $i=00,01,10,11$. Das Bild
$S_i$ von $[-1,1]$ unter $U_i$ ist ein abgeschlossenes Intervall.
Es enthaelt das Intervall zwischen den Endwerten, mit Mitte $m_i$
und Halblaenge $r_i$. Fuer $U_i(t)=\sum_j A_j e^{-B_jt}$ gilt
$|U_i''|\le K_i=\sum_j |A_j| B_j^2 e^{|B_j|}$.

- Bei $r_i>2K_i$ ist $U_i$ streng monoton: Die Ableitung stimmt
  irgendwo mit der Sekantensteigung ueberein und kann sich auf
  der ganzen Strecke um hoechstens $2K_i$ aendern. Setze $e_i=0$.
- Sonst setze $e_i=K_i/2$ aus dem Fehler der linearen Interpolation
  $K_i(1-t^2)/2$. In beiden Faellen ist $S_i$ im Intervall mit
  Mitte $m_i$ und Radius $r_i+e_i$ enthalten.

Mit $s=(1,-1,-1,1)$ seien

$$
M_i=\sum_j r_j-2r_i-\left|\sum_j s_jm_j\right|-e_i .
$$

Sind alle $M_i$ positiv, laesst sich jeder einzelne Wert aus
jedem $S_i$ zu einem Tupel $y$ mit $\sum s_j y_j=0$ ergaenzen.
Dazu genuegen die Endwertintervalle der drei anderen Einstellungen:
Ihre signierte Summe erreicht jede Abweichung bis
$\sum_{j\ne i}r_j$ vom Mittelpunkt. Verlangt wird hoechstens
$|\sum s_jm_j|+r_i+e_i$.

**Konstruktion der Nullklasse.** Fuer jedes $i$ waehle je ein
solches Tupel am wahren Minimum und Maximum von $S_i$. Ziehe
unabhaengig von der Einstellung eine der vier Strecken zwischen
den beiden Tupeln und darauf gleichverteilt einen Punkt $y$.
Wegen Konvexitaet liegt er in allen Intervallen und auf der Ebene.
Jede Koordinate hat genau das verlangte Intervall als Traeger
ihrer Verteilung, da ihre eigene Strecke das ganze Intervall
ueberdeckt. Fuer jedes $y$ liefert
$y_{00}+a'(y_{10}-y_{00})+b'(y_{01}-y_{00})$ mit den Eingabebits
$a',b'$ alle vier Antworten. Das ist eine explizite additive
Darstellung mit gemeinsamem Hintergrund, nicht notwendigerweise
eine Bahn des FIFO. Die Konstruktion gilt pro festem $c$.

## Entscheidung vor Auswertung

[Programm](../../../../experiments/current/reference/fifo_hidden_angle.py)
und [synthetische Tests](../../../../tests/test_fifo_hidden_angle.py).
Intervallrechnung mit mpmath.iv, 50 Dezimalstellen. Endwerte,
Obergrenzen fuer Kruemmung und Zuschlag sowie Untergrenzen der
Reserven nach aussen gerundet in Einheiten von $10^{-15}$.
Die bekannten Endwerte werden aus dem alten Bericht gelesen.
Ein neuer nativer Vergleich fuer die drei inneren Winkel
$120,90,60$ Grad ($t=-1/2,0,1/2$), jeweils alle acht
Kombinationen und zwei Schritte. Die drei Winkel pruefen den
Adapter, nicht die Vollstaendigkeit des Intervalls.

- Ein Aufruf, ein Thread, maximal 30 Sekunden, 48 native Schritte,
  keine Wiederholung oder Winkelsuche.
- Maximaler Abstand jedes archivierten Endwertes und jedes neuen
  Inkrements zur direkten Formel kleiner als $10^{-15}$, interne
  Intervallbreite vor Rundung hoechstens $10^{-17}$. Verletzte
  Voraussetzung oder ungueltige Rechnung: technischer Stopp.
- In beiden Kontexten alle vier abgerundeten Reserven strikt
  ueber $10^{-8}$: **additive-ranges**. Sonst **inconclusive**;
  ein ungenuegender Einschluss widerlegt die Nullklasse nicht.
  Bei Erfolg fuer freie Winkel keine Entscheidung mehr aus den
  blossen Wertebereichen ableiten. Vor weiteren Laeufen die vier
  Gates kuratieren, insbesondere gemeinsame Vorbereitung gegen
  ungekoppelte Stichproben abgrenzen.

## Ergebnis des registrierten Aufrufs

**additive-ranges.** Ein regulaerer Aufruf auf
[d8d4d8e](https://github.com/MemoryDynamics/Knoten/commit/d8d4d8e9436928b6ef6d5b7b803bd1b63ae9d433).
48 native Schritte, mpmath.iv 1.3.0 mit 50 Dezimalstellen.
Alle 16 Endwerte aus der vorherigen Pruefung und alle 24
inneren Antworten stimmen im vorgegebenen Fehlerband mit der
Winkelformel ueberein. [Maschinenbericht](fifo_hidden_angle_2026-12-27.json)
und [Nachpruefung der Intervallprojektionen](../../../../tests/test_fifo_hidden_angle_archive.py).

| Untergrenzen $M_i$ in Einheiten von $10^{-15}$ | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| $c=0$ | 11906954791 | 73084202 | 133500143 | 12113287677 |
| $c=1$ | 11931450457 | 49747770 | 90938736 | 12085451735 |

Die kleinste Reserve ist $4.9747770\cdot10^{-8}$ und damit
groesser als $10^{-8}$. Bei 00 in beiden Kontexten und 11 im
zweiten ist die einfache Monotoniebedingung nicht nachgewiesen;
hier ist der volle Kruemmungszuschlag schon abgezogen.
Die drei Winkelproben allein haetten die Aussage fuer die
Zwischenwinkel nicht gerechtfertigt.

**Gelernt:** Bei freiem Winkel kann eine gemeinsame additive
Darstellung alle vier Wertebereiche zugleich treffen. Das ist
keine Gleichheit der Haeufigkeiten oder der Reaktion auf dieselbe
Praeparation. Die [getrennte Rechnung zu Streuung und Fortsetzung](../../../reference/fifo_orientation_and_motion_2026-12-27.md)
benutzt die vorliegenden Daten, ohne einen weiteren Lauf.
