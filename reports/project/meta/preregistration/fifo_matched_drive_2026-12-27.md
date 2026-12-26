# Gate FIFO-BACKGROUND-01: Bleibt nach einer Periode ein Dreierterm?

Praeregistrierung 2026-12-27. Test der
[Produktformel bei gleicher Anfangskraft](../../../reference/fifo_common_background_2026-12-27.md).
Im Vergleich der beiden Arme aendert sich nur der vorgegebene
Hintergrund. Keine Behauptung, dass der FIFO diesen erzeugt.

**Claim.** Zwei gegenueberliegende Phasen erzeugen entgegengesetzte
Vorzeichen der dritten Differenz des zweiten Inkrementquadrats,
heben sich aber nicht vollstaendig auf. Im Mittel bleibt ein
negativer Rest. Eine explizite Untergrenze verhindert, dass jede
numerische Abweichung von null als Bestaetigung zaehlt.

## Feste Eingaben und Daten

Wie [FIFO-ORDER-01](fifo_three_input_readout_2026-12-27.md):
$d=1,H=4,\alpha=1/2,\eta=1/16$, Einheitsmasse, Punktablage,
reine Gaussrepulsion der Breite und Staerke eins. Die vorbereitete
Geometrie ist jetzt auf gleiche Anfangskraft ausgelegt. Neu nach
alt $(0,A_a,B_b,C_c)$, je zwei Alternativen

$$
u=\sqrt{2\log(4)/15},\quad v=4u,\quad
A=(u,v),\quad B=(-u,-v),\quad C=(2,3).
$$

Alle acht Tripel, fuer jedes dieselben beiden Eingaben. Im
[unveraenderten Update](../../../../src/emergenz_knoten/core.py)
ist $\varepsilon=\eta$. Am Eingang fuer die Innovation stehen
in der Kontrolle zwei Nullen, sonst zwei aufeinanderfolgende
Werte der periodischen Folge $\cos(m\pi/3)$:
$(1,1/2,-1/2,-1,-1/2,1/2)$, alle sechs Startphasen einschliesslich
des Uebergangs vom letzten zum ersten Wert. Keine Zufallsziehungen,
kein Gaussgesetz, keine unabhaengigen Replikate. Pro Phase werden
zwei Schritte ab identischer Praeparation verglichen, **keine**
freie Langzeitbahn. Im Bericht steht je $c$ die Liste der Paare
aus erstem Ort und zweitem Inkrement in der Reihenfolge
$ab=00,01,10,11$. Die sechs Phasen sind eine exakte endliche
Verteilung, keine Quadratur fuer eine kontinuierliche Phase.

## Vorhersage ohne Ziellauf

Sei $f(x)=xe^{-x^2/2}$. Die Wahl $v=4u$ gibt $f(v)=f(u)$.
Beim ersten Beitrag $Z$ ist der erste Ort fuer alle $a,b$
gleich $X=Z+t_c$ mit $t_c=-(2f(u)+f(2+c))/256$.
Die aelteste Position ist beim zweiten Read fort. Wegen des
gemeinsamen Orts heben sich in der gemischten Differenz des
Quadrats alle gemeinsamen Beitraege zum zweiten Inkrement auf.
Mit $h(x)=f(x-v)-f(x-u)$, $L(x)=-h(x)h(-x)$ gilt daher

$$
P_c=\Delta_a\Delta_b (x_2-x_1)^2
=L(Z+t_c)/16384,\qquad D=P_1-P_0.
$$

Die Effekte des ersten Hintergrundwertes auf den Leseort bleiben
erhalten. Der zweite Wert geht in jedes einzelne Inkrement ein,
nicht aber in $P_c$. Diese Formel ist fuer den einzelnen Versuch,
nicht erst im Mittel, zu pruefen.

**Uniforme Schranke.** Die folgenden groben Einschluesse genuegen:
$0.390<f(u)<0.394$, $0.270<f(2)<0.271$, $0.033<f(3)<0.034$
und $1.17<-h'(0)<1.21$. Sie folgen durch Einsetzen
($1.38629<\log 4<1.38630$; fuer die Exponentialwerte etwa
Taylorpolynome von Grad 24 und 25 fuer $e^{-x}$ auf $[0,4.5]$).
Es gilt $t_0<t_1<0$ und $|Z+t_c|<0.07$ fuer $|Z|\le1/16$.

Die Extrema von $f''(x)=(x^3-3x)e^{-x^2/2}$ liegen bei
$x^2=3\pm\sqrt6$, also $|f''|<1.5$. Aus $|h''|<3$ folgt
auf dem Intervall $|x|\le0.07$ die Schranke
$0.9<-h'(x)<1.5$ und wegen $h(0)=0$ auch $|h(x)|\le1.5|x|$.
Damit

$$
0.9 < L''(x)=2h'(x)h'(-x)-h''(x)h(-x)-h(x)h''(-x)<5.2.
$$

Bei allen sechs Phasen gilt $|Z|\ge1/32$. Daher sind $Z+t_0,Z+t_1$
beide vom Vorzeichen von $Z$. Wegen der geraden, streng konvexen
Funktion $L$ hat dann $D$ dasselbe Vorzeichen wie $Z$.
Fuer **jede** symmetrische Verteilung auf $[-1/16,1/16]$ ist
$M(t)=E[L(Z+t)]$ gerade, $M'(0)=0$, und dieselben Grenzen fuer
$M''$ gelten zwischen $t_0$ und null. Zweimaliges Integrieren
liefert

$$
\frac{0.45(t_0^2-t_1^2)}{16384}<-E[D]<
\frac{2.6(t_0^2-t_1^2)}{16384}.
$$

Mit $256^2(t_0^2-t_1^2)=(f(2)-f(3))(4f(u)+f(2)+f(3))$
liegt $E[D]$ strikt im Band $(-1.1\cdot10^{-9},-1.8\cdot10^{-10})$.
Das umfasst die Kontrolle $Z=0$, jedes Gegenphasenpaar und
den vollen Zyklus. Keine Aussage fuer beliebig breite oder
asymmetrische Verteilungen.

## Feste Entscheidung

- [Auswertung](../../../../experiments/current/reference/fifo_matched_drive.py)
  und [synthetische Vorabtests](../../../../tests/test_fifo_matched_drive.py).
  Ein Aufruf, ein CPU-Thread, maximal 30 Sekunden, hoechstens
  $7\cdot8\cdot2=112$ native Updates, keine Wiederholung.
- Fuer jede Phase und Ecke erster Ort und zweites Inkrement gegen
  direkte Rechnung mit 60 Dezimalstellen. Beide $P_c$ gegen die
  Produktformel. Je absolut hoechstens $10^{-15}$. Bei Abweichung,
  nichtendlichen Werten oder Codewechsel technischer Stopp.
- Zuerst muss die Kontrolle das Band treffen, sonst **control-mismatch**
  ohne Phasenarm. Nur mit allen sechs Vorzeichen und allen drei
  Gegenphasenmitteln sowie dem Gesamtmittel im Band:
  **signed-residual**. Bei $|\overline{D}|\le10^{-15}$ trotz
  bestandener Kontrolle **unresolved-mean**, sonst **prediction-mismatch**.
- Bei Erfolg ist die symmetrische begrenzte Anregung keine
  allgemeine Reparatur dieser Auslese. Als Naechstes pruefen,
  was sich aendert, wenn die verborgene Bewegung selbst die
  Speichergeometrie liest. Bei Widerspruch zuerst die Herleitung
  und den Bedeutungsumfang der gemeinsamen Reaktion revidieren.
  Keine Amplituden- oder Phasensuche.

## Ergebnis des registrierten Aufrufs

**signed-residual.** Ein regulaerer Aufruf auf
[d0b06d9](https://github.com/MemoryDynamics/Knoten/commit/d0b06d92725a267a667a04045816bc6295b7121c),
112 native Updates. [Maschinenbericht](fifo_matched_drive_2026-12-27.json)
und [Nachrechnung aus den Einzelinkrementen](../../../../tests/test_fifo_matched_drive_archive.py).

| Phase und Gegenphase | $D$ bei erster Phase | $D$ bei Gegenphase | Mittel |
|---|---:|---:|---:|
| 0, 3 | 9.349993 | -10.490995 | -0.570501 |
| 1, 4 | 4.410313 | -5.573475 | -0.581581 |
| 2, 5 | -5.573475 | 4.410313 | -0.581581 |

Werte in Einheiten von $10^{-9}$. Kontrolle ohne Anregung
$-5.85293\cdot10^{-10}$, Gesamtmittel der sechs Phasen
$-5.77887\cdot10^{-10}$. Jeder Einzelwert hat das vorhergesagte
Vorzeichen. Alle drei Gegenphasenmittel, das Gesamtmittel und die
Kontrolle liegen im vorab begrenzten Band. Bei exakter Quadrierung
der archivierten binaeren Inkremente weicht keine der 14 gemischten
Differenzen um mehr als $8.47\cdot10^{-19}$ von der direkten
Produktformel ab. Das ist eine Konsistenzkontrolle der Rechnung,
kein Unsicherheitsband fuer ein physikalisches Experiment.

**Gelernt:** Selbst kraeftige entgegengesetzte Ausschlaege koennen
einen festen Dreierterm hinterlassen; als naechsten Unterschied
zur gemeinsamen Anregung deshalb den eigenen Zugriff einer
verborgenen Koordinate auf die alten Positionen pruefen.
