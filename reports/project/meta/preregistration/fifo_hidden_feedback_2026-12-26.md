# Gate FIFO-HIDDEN-FEEDBACK-01: Vorhersage vor dem Eingriff

Praeregistrierung 2026-12-26. Anschluss an die
[verdeckte Projektion](../../../reference/fifo_hidden_projection_2026-12-24.md).
Nur ein nativer skalarer FIFO. Weder ein zweiter Knoten noch ein Feld
wird eingefuehrt. Keine Auswahl neuer Parameter aus Zielergebnissen.

**Claim.** Zwei sichtbare Koordinaten eines vorbereiteten
Drei-Platz-FIFO genuegen hier, um ohne Kenntnis der verborgenen
Koordinate die Querantwort auf eine spaetere Auslenkung vorherzusagen.
Die Gegenprobe spielt nur den verborgenen Verlauf vor. Sie stimmt
passiv fuer beliebig lange Zeit und auch beim ersten sichtbaren
Write nach der Auslenkung ueberein. Erst der naechste Write trennt
blosses Mitlaufen von Rueckwirkung.

## Wie die sichtbare Spur genuegt

Schreibe $X_t=(p_t,z_t)$ fuer sichtbare und verborgene Koordinaten.
Bekannte reine Gaussrepulsion mit Einheitsbreite und Einheitsgain,
positive Altersgewichte $w_j$, Punktablage, volle Historie und
$\varepsilon=0$. Setze $m=H-1$. Dann gilt

$$
p_{t+1}-p_t=\sum_{j=1}^m c_{tj}(p_t-p_{t-j}),\qquad
c_{tj}=w_j\exp(-\|X_t-X_{t-j}\|^2/2).
$$

Sind die $m$ sichtbaren Differenzen linear unabhaengig, liefert
das beobachtete Inkrement alle $c_{tj}$ eindeutig. Damit folgt

$$
\|z_t-z_{t-j}\|^2=-2\log(c_{tj}/w_j)-\|p_t-p_{t-j}\|^2.
$$

Der volle Rang bleibt in exakter Arithmetik erhalten: Die Matrix
der Zeilendifferenzen wird beim Write links mit
$L=S+\mathbf{1}c_t^\mathsf{T}$ multipliziert, mit $S$ als
einfacher Verschiebung nach unten und erster Zeile null.
Entwickeln nach der letzten Spalte nach Abzug der ersten Zeile
von allen anderen gibt $\det L=(-1)^{m-1}c_{tm}\ne0$.
Das garantiert **keine** gute numerische Kondition.

Aus den $H$ sichtbaren Startorten und $m$ folgenden Writes erhaelt
man fuer $t=0,\ldots,m-1$ alle paarweisen verborgenen
Abstandsquadrate im Fenster $-1,\ldots,m-1$: Das spaetere
Mitglied jedes Paars liefert seinen Abstand zum frueheren. In
Reihenfolge neu nach alt sei $D$ diese Matrix. Mit
$G_{ij}=(D_{0i}+D_{0j}-D_{ij})/2$ fuer $i,j=1,\ldots,m$
kennt man am Zeitpunkt $m-1$ die Gram-Matrix der verborgenen
Differenzen. $G'=LGL^\mathsf{T}$ bringt sie zum letzten
beobachteten Zeitpunkt $m$. Die Diagonale bestimmt zusammen
mit der sichtbaren Spur den naechsten Read. Ein nur sichtbarer
Eingriff laesst $G$ beim Eingriff unveraendert. Danach kann man
sowohl die neue Dynamik als auch den Verlauf mit aufgezeichneter
verborgener Bewegung rein aus den sichtbaren Daten vorausberechnen.

Das ist eine modellbedingte Rekonstruktion aus einer **geordneten
Bahn**, nicht aus ihrer Autokorrelation. Vergleiche zur Einordnung
[Zeitverzoegerung und Vorhersage](https://doi.org/10.1007/s00220-024-05004-8)
und [Villamaina et al. zur Wahl der Korrelationsvariablen](https://arxiv.org/abs/0907.2791).
Weder ein generischer Einbettungssatz noch eine thermische
Fluktuations-Dissipations-Relation wird hier auf den FIFO uebertragen.
Bei flacher sichtbarer Historie bleibt die sichtbare Bahn immer
konstant, doch die Antwort auf eine Auslenkung kann vom verborgenen
Abstand abhaengen. Kein allgemeiner Schluss von Passivdaten auf Kausalitaet.

## Feste Praeparation und Trennsignal

Bei $H=3$, $\alpha=1/2$, Memory-Masse eins und sonst wie oben
sind $w_1=1/4,w_2=1/8$. Fuer $s=+1,-1$ seien die drei Orte

$$
X_{-2}=(0,-1,s),\quad X_{-1}=(-1,0,1),\quad X_0=(0,0,0).
$$

Die ersten beiden Komponenten heissen $x,y$. Nur $z$ ist verborgen.
Die beiden passiven ersten sichtbaren Schritte stimmen ueberein,
denn $X_1=(u,v,-u-sv)$ mit $u=e^{-1}/4,v=u/2$.
Bei $t=1$ sind beide vollen Abstaende zu den alten Orten im
positiven Arm groesser, also ist $y_2$ dort kleiner.
Das sind zwei Praeparationen, **keine** angenommene Haeufigkeitsverteilung.

Der Praediktor erhaelt ausschliesslich die sichtbaren Orte von
$-2$ bis $2$, die bekannten Gewichte, Auslenkung und Vorhersagelaenge.
Er berechnet vor jeder nativen Fortsetzung die Positionen zu
$t=3,4,5$ in drei Armen:

1. passiv, unveraendert;
2. einmalige Auslenkung $x_2\mapsto x_2+1/2$ von Kopf und
   juengster Ablage, danach native Dynamik;
3. gleiche Auslenkung und volle sichtbare Neuberechnung, aber
   nach jedem Write wird ausschliesslich $z$ durch den Wert
   des passiven Arms ersetzt. Ohne Auslenkung ist dies per
   Induktion exakt die passive Bahn. Keine neue Modellregel im Zielarm.

**Vorzeichen und Groessenordnung.** Schreibe $b_i=X_i-X_{i-1}$
fuer passive Schritte. Die ersten beiden haben positive $x,y$-
und negative $z$-Komponenten. Die Auslenkung vergroessert beim
Read von $X_2$ beide Abstaende und reduziert beide Koeffizienten
mindestens um den relativen Anteil $1-e^{-1/8}$. Der erste
sichtbare Write stimmt in Arm 2 und 3 noch ueberein. Aber
$z_3^{\rm live}$ liegt weniger weit im Negativen als
$z_3^{\rm passiv}$, beide liegen unter $z_2$. Beim naechsten
Read sind daher beide Koeffizienten im lebenden Arm groesser
als beim Abspielen. Beide $y$-Differenzen sind positiv, also
$y_4^{\rm live}-y_4^{\rm replay}>0$.

Eine grobe Schranke reicht: $\|b_1\|<0.18$, $v>0.045$,
$c_{11}>0.24$, $\|b_2\|\le\|b_1\|/4+(\|b_1\|+\sqrt2)/8<0.25$.
Damit sind $b_{2y}$ und $-b_{2z}$ groesser als $0.01$.
Es gilt $c_{22}>0.11$ und daher
$z_3^{\rm live}-z_3^{\rm passiv}>
(1-e^{-1/8})\,0.11\,(0.045+0.01)>0.0006$.
Der dritte Schritt ab dem ausgelenkten Kopf hat Norm unter
$0.75/4+0.93/8<0.31$; passiv ebenfalls. Sogar mit
abgespieltem $z$ ist der Abstand zum ersten Ort $X_1$
kleiner als $0.75+2(0.31)<1.5$.
Entlang des Intervalls der beiden $z_3$ ist also $c_{32}>0.04$.
Die Ableitung dieses Koeffizienten nach $z_3$ ist
$c_{32}(z_1-z_3)>0.04(0.01)$. Allein dieser aeltere Term
liefert im Querread mehr als $0.04(0.01)(0.0006)(0.01)=2.4\cdot10^{-9}$.

## Entscheidung vor Ausfuehrung

- [Programm](../../../../experiments/current/reference/fifo_hidden_feedback.py)
  und [Nichtzielkontrollen](../../../../tests/test_fifo_hidden_feedback.py).
  Ein Aufruf, ein CPU-Thread, maximal 30 Sekunden, keine
  Wiederholung oder Suche. Pro Vorzeichen zwei passive Writes
  und dreimal drei Folgewrites. Seed 0 je Block, Ziehungen mit
  null multipliziert. Binaer64, absolute Fehler.
- Beide Arme bis einschliesslich $p_1$ gleich bis $10^{-12}$,
  Abstand der passiven $y_2$ groesser als $10^{-6}$,
  sichtbare Konditionszahlen unter 100. Rangverlust, inkonsistente
  Gram-Daten oder technischer Fehler stoppen die Auswertung.
- Alle 36 vorhergesagten Ortskomponenten bis $10^{-11}$ korrekt,
  erste sichtbare Differenz nach Auslenkung je Arm hoechstens
  $10^{-12}$, $y_4^{\rm live}-y_4^{\rm replay}>10^{-9}$
  fuer beide Vorzeichen: dann **predicted-delayed-feedback**,
  sonst **inconclusive** und zuerst Herleitung und Umsetzung pruefen.
  Der Abstand bei $t=5$ nach vollem Austausch wird angegeben, aber
  nicht zur Auswahl verwendet.
- Bei Erfolg diese Gegenprobe fuer einen spaeteren Medienvergleich
  behalten. Kein Nachweis einer thermischen Rauschquelle, zweier
  lokaler Traeger, einer Feldkopplung oder von Quantenstatistik.
  Keine Extrapolation auf den gemischten L3-Kernel mit langem Speicher.

## Ergebnis des registrierten Aufrufs

[Maschinenbericht](fifo_hidden_feedback_2026-12-26.json) zu
[33f194f](https://github.com/MemoryDynamics/Knoten/commit/33f194f5f053749525cabba48d3449f4ed6226f9):
**predicted-delayed-feedback**. Ein Aufruf, 22 native Updates
einschliesslich der Kontrollen, keine Wiederholung. Die beiden
sichtbaren Spuren stimmen bis $p_1$ exakt ueberein. Erst $y_2$
trennt die Praeparationen um $0.0002711195905$. Groesste
Konditionszahl 26.168. Der maximale absolute Fehler der 36
vorausberechneten Ortskomponenten lag bei $2.22\cdot10^{-16}$.

| alte verborgene Koordinate | erster sichtbarer Abstand | Differenz in y beim zweiten Write | beim dritten Write |
| --- | ---: | ---: | ---: |
| $+1$ | 0 | 0.000002361206 | 0.000004634810 |
| $-1$ | 0 | 0.000000866873 | 0.000001692191 |

Differenzen jeweils dynamisch minus abgespielt bei **gleicher**
Auslenkung. Der dritte Write ersetzt den letzten Eintrag vom
Zeitpunkt der Auslenkung. Das zeigt keine dauerhafte Speicherung:
Die Aufzeichnung wird auch dann weiter eingespielt und bereits
entstandene Lageunterschiede wirken fort.

**Einordnung nach der Auswertung, kein Kriterium:** Im Verhaeltnis
zu $|y_4^{\rm live}-y_4^{\rm passiv}|$ betragen die Differenzen
nur 0.0763 bzw. 0.0271 Prozent. Die meiste Querantwort gibt es
auch ohne dynamische Rueckwirkung des verborgenen Kanals.
Das Verhaeltnis ist kein Anteil an einer Energiebilanz.
Die hohe Rechengenauigkeit bei exakten Eingangsdaten sagt nichts
ueber die Aufloesbarkeit bei Messrauschen oder unbekanntem Kernel.

**Lernpunkt:** Die geordnete Projektion des bekannten Einzel-FIFO
sagt eine kleine, verzoegerte Rueckwirkung voraus, die eine passiv
identische Aufzeichnung verfehlt; deshalb im Medienvergleich das
verdeckte Signal allein abspielen und die direkte Antwort beibehalten.
