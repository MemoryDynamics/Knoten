# Gate FIFO-WORK-01: Kann der Speicher am Kopfanschluss Arbeit liefern?

Praeregistrierung 2026-12-28. **Ein Claim:** Die freie L3-Bewegung
ist kein Nachweis fuer einen passiven Energievorrat. Der
festgelegte Kopfanschluss ist oberhalb der Bewegungsschwelle
aktiv. Wir pruefen die [bestehende Aktualisierungsbilanz](../../../../docs/reference/memory_pair_energy.md#2-exakte-diskrete-bilanz)
an den acht freien Einzelspuren und den entscheidenden geschlossenen
Arbeitsvergleich ohne weiteren Schreiber. Kein Detektormodell.

## Kraftanschluss und Satz

Wie beim [vorhandenen Kraftversuch](../../../../src/emergenz_knoten/force_work_port.py)
wirkt die zusaetzliche Kraft als $\alpha f_n$, mit zugefuehrter
Arbeit $f_n\cdot v_n$ am Kopf, $v_n=x_{n+1}-x_n$. Hier ist die
Folge der Eingaben nicht auf die dortigen kurzen Pulsprofile
beschraenkt. Die folgende Aussage betrifft **diesen** definierten
Anschluss. Er ist nicht als physikalisch vollstaendiger Anschluss
hergeleitet. Zur Zyklusbedingung siehe
[van der Schaft (2021)](https://arxiv.org/abs/2003.10143).
Zur bekannten Eigenbewegung bei einer einzelnen Zeitverzoegerung
siehe [Phys. Rev. E 107, 024611](https://doi.org/10.1103/PhysRevE.107.024611).
Keine Neuheitsbehauptung.

Fester endlicher, gefuellter und bahnkonsistenter FIFO, kein
frischer Zufall, $w_a\ge0$, $\alpha>0$, $\eta\ge0$. Es gelte

$$
v_n=\eta\sum_{a=1}^{H-1}w_a c(\|d_{a,n}\|)d_{a,n}+\alpha f_n,
\qquad d_{a,n}=x_n-x_{n-a}=\sum_{j=1}^a v_{n-j}.
$$

Sei $c$ stetig, $c(0)=\kappa>0$, $|c(r)|<\kappa$ fuer $r>0$
und $c(r)\to0$ fuer $r\to\infty$. Bei L3 ist
$c(r)=\exp(-r^2/2)-(3.5/9)\exp(-r^2/18)$, $\kappa=11/18$.
Die obere Schranke folgt durch Ausklammern der breiteren
Gaussfunktion, die untere aus $c\ge-3.5/9>-\kappa$.
Die Voraussetzung gilt auch fuer den rein repulsiven Gausskernel,
nicht fuer jeden Kernel mit Vorzeichenwechsel.

Setze $\mu_1=\sum_a a w_a$ und $g=\eta\kappa\mu_1$.
Dann gilt fuer diesen Anschluss:

- $g\le1$: passiv, d.h. es gibt eine nichtnegative Zustandsfunktion
  $S$ mit $S_{n+1}-S_n\le f_n\cdot v_n$ fuer alle Zustaende
  und Kraefte. Kein ungestoerter Lauf mit konstanter, von null
  verschiedener Geschwindigkeit.
- $g>1$: Es gibt eine gleichfoermige freie Bewegung und einen
  extern gefuehrten geschlossenen Zyklus mit strikt negativer
  zugefuehrter Arbeit. Daher kann **keine** Zustandsfunktion des
  vorhandenen FIFO die Passivitaetsungleichung universell erfuellen.

**Hinreichender Vorrat.** Schreibe

$$
S_n=\frac{\eta\kappa}{2\alpha}
\sum_{a=1}^{H-1}w_a\sum_{j=1}^a(a-j+1)\|v_{n-j}\|^2.
$$

Fuer jedes Alter entsteht beim Schieben in der inneren Summe
$a\|v_n\|^2-\sum_{j=1}^a\|v_{n-j}\|^2$.
Mit $2c(\|d\|)v_{n-j}\cdot v_n\le \kappa(\|v_{n-j}\|^2+\|v_n\|^2)$ folgt direkt

$$
f_n\cdot v_n\ge S_{n+1}-S_n+
\frac{1-g}{\alpha}\|v_n\|^2.
$$

Der Vorrat ist ein mathematisches Zertifikat, nicht eindeutig
und keine Identifikation einer mechanischen Energie.

**Gleichfoermige Bewegung.** Fuer einen konstanten Schritt der
Laenge $h>0$ reduziert sich die freie Gleichung auf
$1=\eta\sum_a a w_a c(ah)$. Die rechte Seite hat bei null
den Wert $g$, ist fuer $h>0$ bei positiver Kopplung und
$\mu_1>0$ strikt kleiner und tendiert gegen null. Stetigkeit
liefert die behauptete genau-dann-wenn-Aussage. Weder Stabilitaet
noch Entstehung aus Ruhe folgen daraus. Fuer die reine Repulsion
in Breiten-Einheiten ist dies dasselbe erste Altersmoment wie am
[kritischen Gain in Paper I](../../../../paper/paper_i/research/critical_empty_start_crossover_2026-12-12.md).
Die Transportresultate mit Rauschen werden nicht auf L3 uebertragen.

**Notwendigkeit der Grenze.** Bei $g>1$ waehle ein kleines $h>0$
mit $\eta\sum_a a w_a c(ah)>1$. Starte mit allen Slots bei null.
Gehe $m\ge H$ Schritte der Groesse $h$ geradeaus, halte $H$
Schritte, gehe in $m$ Schritten zurueck und halte wieder $H$.
Die jeweils erforderliche Kraft ist durch die Gleichung eindeutig
bestimmt und liegt auf derselben Achse. Bei den Halten ist die
Arbeit am Kopf null, nicht unbedingt die Kraft. Auf jedem Weg
ist im Bewegungsschritt $k=1,\ldots,m$ der Abstand der Marke
vom Alter $a$ gleich $h\min(a,k-1)$, parallel zum Schritt.
Im Verhaeltnis zur positiven Arbeit ohne Memory-Kraft ist also

$$
\frac{W}{W_{\rm frei}}=
1-\eta\sum_a w_a\frac1m\sum_{k=1}^m
\min(a,k-1)c(h\min(a,k-1)),\qquad
W_{\rm frei}=2mh^2/\alpha .
$$

Bei festem $h$ und endlichem $H$ ist der Grenzwert fuer grosses
$m$ negativ. Schon ein endliches $m$ genuegt. Der komplette
Zustand kehrt zurueck, also muesste die Summe der zugefuehrten
Arbeit bei jedem passiven Speicher nichtnegativ sein. Das ist
ein Widerspruch. Keine Annahme ueber einen Attraktor noetig.

## Endliche Vorhersage und native Kontrolle

**L3-Zyklus.** $H=m=2400$, $\alpha=0.005$, $q=0.995$,
$w_a=\alpha q^a$, $\eta=0.075$, $d=2$, nur x-Kraft, kein
Rauschen, delta-Ablage. $h=R/H$ mit $R=0.9448058117057436$,
hier nur eine feste Strecke. Fuer $0\le r\le R$ ist
$c(r)\ge\exp(-R^2/2)-3.5/9>0.24$. Ferner ist
$\mu_1=199-(H+199)q^H>198$. Das Mittel von $\min(a,k-1)$
ist $a-a(a+1)/(2H)\ge a/2$. Es folgt ohne Simulation

$$
W/W_{\rm frei}\le 1-0.075\cdot0.24\cdot198/2<-0.75 .
$$

Die **einzige Aenderung** im gefuehrten Vergleich ist $\eta=0$
gegen $\eta=0.075$ bei identischer Ortsvorgabe. In jedem Schritt
zuerst der unveraenderte freie Schritt, dann die benoetigte
Kraft aus Ziel minus freiem Ort geteilt durch $\alpha$. Den so
erreichten Ort mit der nativen Schieberegel fortschreiben.
Kein Zuruecksetzen der Historie oder Nachregeln von Parametern.
Die Eingabe erzwingt die Bahn; dies ist keine spontane Bildung.

**Anschluss an freie Bewegung, kein weiterer Arm.** Im
[Archiv](fifo_l3_switch_off_2026-12-27.npy) von
[FIFO-CLOCK-01](fifo_l3_switch_off_2026-12-27.md) alle acht stillen
Spuren, Seeds 403000 bis 403003 sowie 607000 bis 607003,
Zeilen 2399 bis 4799 inklusive. SHA-256
68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938.
Ueber je 2400 Uebergaenge trenne

$$
U_n=\Phi_n(x_n),\quad B_n=\Phi_n(x_{n+1}),\quad
D_n=U_n-B_n,\quad J_n=U_{n+1}-B_n.
$$

$D_n$ ist der Abfall bei festem Speicher, $J_n$ die Aktualisierung
am festgehaltenen neuen Ort. Gegenprobe durch
$J_n=-\alpha B_n+\alpha K(0)-\alpha q^H K(x_{n+1}-x_{n-H+1})$.
Da die Hesse-Norm des Potentials durch $1+3.5/9<1.4$ beschraenkt
ist, folgt auf den freien Schritten per Taylor
$D_n\ge(1/\eta-0.7)\|v_n\|^2$. Keines der beiden Potentialstuecke
ist schon an eine Sonde abgegebene Arbeit. Dieser Archivvergleich
veranschaulicht die Bilanz, er ist kein Beweis der Portgrenze.

## Entscheidung und Budget

- [Programm](../../../../experiments/current/reference/fifo_l3_cyclic_work.py)
  und [Vorabtests](../../../../tests/test_fifo_l3_cyclic_work.py),
  Stand Praeregistrierungscommit; src gegen
  9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef. Ein Aufruf, ein CPU-Thread,
  hoechstens 180 Sekunden, kein Fit, keine Wiederholung.
- Erst Transportkontrolle $W_{\rm frei}$ auf $10^{-12}$,
  dann 38408 Potentialabfragen an den archivierten Uebergaengen
  und zuletzt der gekoppelte Weg. Zusammen 19200 kontrollierte
  Schritte. Maximaler Orts- und Endspeicherfehler $10^{-13}$,
  Aktualisierungsfehler $10^{-12}$, Teleskopfehler $10^{-11}$.
  Bei technischen Fehlern kein Urteil.
- **archive-conflict** falls auf einer Einzelspur die Abstiegsschranke
  um mehr als $10^{-12}$ verfehlt wird, $\sum D_n\le1$ oder
  $|\sum(J_n-D_n)|\ge0.01\sum D_n$. Dann zuerst Anschluss an die
  freie Bewegung klaeren. Sonst **active-port** bei
  $W<-0.75W_{\rm frei}$, **sign-conflict** bei $W\ge0$, sonst
  **inconclusive**. Bei Widerspruch Beweis und Kraftkonvention
  pruefen, bei Erfolg diesen Anschluss als aktive Modellregel
  behandeln. Keine automatische Deutung als reale Energiequelle.
- Strukturierte Rohdaten: potential (Seed, Schritt, Werte
  $U_n,B_n,U_{n+1}$), cycle (Transport, gekoppelt als zwei Arme;
  Schritt; neuer x-Ort, Kraft, Arbeit). Keine Energiekosten des
  externen Reglers, keine Temperatur und keine physikalischen
  Einheiten abgeleitet.

## Ergebnis des registrierten Aufrufs

**active-port.** Ein regulaerer Aufruf auf
[f9c2ece](https://github.com/MemoryDynamics/Knoten/commit/f9c2ece19be50b7e54a4a6f11dceca01d1354697).
Die Rechnung liefert $\mu_1=198.984505$ und $g=9.120123$.
[Maschinenbericht](fifo_l3_cyclic_work_2026-12-28.json),
[Rohwerte](fifo_l3_cyclic_work_2026-12-28.npy),
[unabhaengige Nachrechnung aus Altersgewichten und Ortsarchiv](../../../../tests/test_fifo_l3_cyclic_work_archive.py).

| Groesse | Wert in der festgelegten Normierung |
|---|---:|
| Zugefuehrte Arbeit ohne Memory-Kraft | +0.148776337 |
| Zugefuehrte Arbeit mit Memory-Kraft | -1.066286518 |
| Verhaeltnis | -7.167043760 |
| Groesster Endabstand eines Slots vom Startwert | unter $4.34\cdot10^{-19}$ |

Die direkte Alterssumme und die kontrollierten Schritte stimmen
bei der Arbeit auf $10^{-12}$ ueberein. Beim Halten ist die
Verschiebung null; der Regler kann trotzdem eine Kraft ausueben.
Das exakte Schliessen im Beweis folgt aus der vorgegebenen
Ortsfolge, nicht aus der endlichen Rechengenauigkeit.

Auf allen acht **freien** Spuren sind sowohl der aufsummierte
Abfall als auch die aufsummierte Erhoehung durch Aktualisierung
jeweils 1.79025158 (gerundet). Die Nettoveraenderung von $U$
bleibt betragsmaessig unter $1.41\cdot10^{-9}$, der groesste
einzelne Fehler der Aktualisierungsformel unter $1.79\cdot10^{-15}$.
Die Bewegung senkt das Lesepotential, das laufende Ersetzen der
Spur hebt es wieder an. Die beiden Zahlen gehoeren nicht in die
Arbeitszeilen der Tabelle: anderer Versuch, andere Normierung,
kein angeschlossener Verbraucher.

**Gelernt:** Selbst ohne frischen Zufall ist L3 an diesem Anschluss
aktiv. Die beobachtete Erneuerung des Lesepotentials erklaert
keine physikalische Energiezufuhr. Das ist eine Grenze der
Interpretation, kein Nachweis kostenloser Energie.

## Folgerung fuer gekoppelte Koepfe

Nachtraegliche analytische Folgerung, **kein Paarlauf**. Betrachte
beliebig viele, aber endlich viele Koepfe der obigen Klasse,
jeweils $g_i\le1$, $\eta_i>0$, $w_{i,1}>0$. Alle nichtinternen
Einfluesse seien im Kraftanschluss erfasst. Eine Kopplung mit
eigenem, nach unten beschraenktem Vorrat $E$ erfuelle fuer jeden
Schritt $\Delta E+\sum_i f_i\cdot v_i\le0$. Ein endliches
Anfangsbudget und keine weitere Zufuhr sind wesentlich.

Im obigen Vorratsbeweis laesst sich fuer Alter eins der
verbleibende nichtnegative Rest behalten. Mit unterdruecktem
Kopfindex ist

$$
f_n\cdot v_n-\Delta S_n\ge
\frac{1-g}{\alpha}\|v_n\|^2+
\frac{\eta w_1}{2\alpha}
[\kappa-|c(\|v_{n-1}\|)|]\|v_{n-1}\|^2 .
$$

Das folgt aus $d_{1,n}=v_{n-1}$ und derselben Produktschranke
mit $|c|$ statt $\kappa$ fuer genau diesen Summanden. Die Summe
aller rechten Seiten ueber Koepfe und Zeit ist durch den anfangs
verfuegbaren Gesamtvorrat begrenzt. Fuer jedes $\delta>0$ gilt
$\sup_{r\ge\delta}|c(r)|<\kappa$ wegen Stetigkeit und Abfall
gegen null. Jeder Schritt mit Laenge mindestens $\delta$ kostet
somit einen festen positiven Betrag, auch im kritischen Fall.
**Alle Schrittweiten gehen gegen null.** Das beweist weder
Konvergenz der Orte noch den Ausschluss statischer Bindung, einer
eigenen Feldbewegung oder einer endlich langen Anregung.

Weder die [direkten Kreuzreads](../../../reference/fifo_pair_translation_balance_2026-12-23.md)
noch ein quantisiertes Feld sind hier als passive Kopplung
nachgewiesen. L3 selbst hat $g>1$, liegt also **ausserhalb**
dieser Mehrkopfaussage.

## Gegenprobe ohne Wegvorgabe

Analytische Lastreferenz, **nicht** Teil der registrierten
Simulation. Setze am selben Anschluss eine lineare Bremse
$f_n=-\gamma v_n$, $\gamma>0$. Sie nimmt bei jedem Schritt
$\gamma\|v_n\|^2$ auf und kann nie Arbeit einspeisen. Die Kraft
bezieht sich auf den **aktuellen** Schritt, nicht den vorherigen.
Die implizite Gleichung ist eindeutig aufloesbar:

$$
v_n=\frac{\eta}{1+\alpha\gamma}
\sum_a w_a c(\|d_{a,n}\|)d_{a,n},
\qquad g_{\rm Last}=\frac{g}{1+\alpha\gamma}.
$$

Bei $g>1$ existiert daher fuer jede Bremse mit
$0<\gamma<(g-1)/\alpha$ eine passend vorbereitete gleichfoermige
Bewegung, die ohne weitere Eingabe dauerhaft positive Arbeit
pro Schritt an die Last abgibt. Eine passive **endliche**
Energiequelle im Anfangs-FIFO kann auch dies nicht bezahlen.
Fuer $g_{\rm Last}\le1$ und $w_1>0$ klingen die Schritte nach
dem vorigen Argument fuer die effektive Einzelregel ab. Das ist
keine Aussage ueber den Gesamtbetrag der Bremsarbeit am Grenzpunkt.
Die Gleichung beweist keine Attraktion der geraden Bahn, keinen
belasteten stabilen Kreis und keine physikalische Realisierung
der Bremse. Eine stationaere volle Historie bleibt exakt in Ruhe.
