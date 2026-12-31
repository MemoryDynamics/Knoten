# Gate REF-FLUX-01: Kann Geschwindigkeitsstreuung den fehlenden Zug liefern?

Praeregistrierung 2026-12-31. Numerische Kontrolle der
[gewichteten Impulsbilanz](../../../reference/fifo_collective_momentum_gap_2026-12-31.md).
Der analytische Ausschluss betrifft eine gemeinsame Kontinuumsgrenze.
Hier pruefen wir **nur** ihre endliche FIFO-Schranke und die Richtung
des Transportbeitrags. Ein 3D-Punktgitter ist keine Wellenfunktion.
Weder der Raum noch mehrere Schreiber werden aus einem Einzelkopf
hergeleitet.

## Festgelegter Vergleich

$H=3$, Typ A wie [im Paarvergleich](fifo_critical_pair_balance_2026-12-30.md),
$w=(1/2,1/4,1/8)$, $W=7/8$, $B=5/4$, $\eta=36/11$,
$\lambda=1-1/B=1/5$, $\delta=1/256$, $\chi=1$.
Delta-Ablage, $K(r)=e^{-r^2/2}-3.5 e^{-r^2/18}$,
kein frischer Zufall, keine Seeds. Unveraenderter
[Einzelschritt](../../../../src/emergenz_knoten/core.py)
mit Eigengewichten $\eta w$ und Fremdgewichten
$\delta^2w/(P-1)$ bei Gesamtfaktor eins. Alle lesen nur alte Orte.

Punktgitter in **korrigierten** Orten $Y=(s,z_1,z_2)$:
Produkt der 37 Mittelpunktsquantile von
$\tfrac12\mathcal N(-2,1)+\tfrac12\mathcal N(2,1)$ und je fuenf
Mittelpunktsquantilen von $\mathcal N(0,16^2)$ pro Querachse.
Quantilstufen $(i+1/2)/m$, $0\le i<m$.
Jeden der 925 Orte doppelt verwenden, $P=1850$.
Einzige Aenderung: statt Ruhe zwei entgegengesetzte
Geschwindigkeiten $\pm v e_s$ mit $v=1/8$ an jedem Ort.
Zu jeder Geschwindigkeit $U$ gehoeren die drei alten Marken
$Y+(\lambda-\ell)\delta U$ fuer $\ell=0,1,2$.
Ortsmass und mittlerer Strom sind damit je effektivem Ort gleich;
die momentanen **Rohorte** muessen es nicht sein.

Fuer die alte und neue Geschichte bilde
$Y=x-\lambda(x-x_{-1})$ und
$U=((x-x_{-1})+(B-1)(x_{-1}-x_{-2}))/(B\delta)$.
Mit $\theta=\Theta(Y_s)$ und den Definitionen aus der Herleitung
($L=\nu=1$) pruefe die Rate

$$
D=\langle\theta^+U_s^+-\theta U_s\rangle/\delta
=T+F,\quad T=\langle(\theta^+-\theta)U_s^+\rangle/\delta,\quad
F=\langle\theta(U_s^+-U_s)\rangle/\delta .
$$

Die Klammern sind arithmetische Mittel. $T$ ist Transport, $F$ die
beschleunigungsbedingte Aenderung einschliesslich Memory-Rest.

## Unabhaengige Vorhersage

Sei $d=s-s'$ und $a=z_1-z_1'$ fuer unabhaengiges Ziehen zweier
Gitterkoordinaten **mit** Zuruecklegen. Fuer $r=1,3$ setze
$D_r=\mathbb E[e^{-a^2/(2r^2)}]^2$ und
$J_r=D_r\,\mathbb E[\Theta(s)d\,e^{-d^2/(2r^2)}]$.
Mit $c=WP/(B(P-1))$ liefert die Produktzerlegung exakt im kalten
Arm $F_0=c(J_1-7J_3/18)$. In beiden Armen muss gelten

$$
|F-F_0|\le\delta C(v),\qquad D\ge-A-\delta C(v),\qquad
A=\frac{7c}{12\sqrt e}D_3 .
$$

$C(v)$ ist die explizite Restkonstante der Herleitung mit
$\mu_1=1/2,\mu_3=5/4$, bei Ruhe $C(0)=0$.
Im bewegten Arm erwarten wir zusaetzlich
$T\approx T_*=v^2\mathbb E[\Theta'(s)]$.
Das Integral der glatten Referenz setzt den Vergleichsmassstab
$Q=e^{-2}(4/\cosh^2(1/2)-1)/(4\sqrt{2\pi})$.
Keine Gleichsetzung der endlichen Quantilstichprobe mit dieser
glatten Dichte. Insbesondere dient das Raster nicht zur numerischen
Differentiation der Wellenfunktion.

## Entscheidung und Budget

Abbruch bei ungueltigen Daten oder Komponentenfehlern ueber
$10^{-12}$ in Startort, Summe gepaarter Geschwindigkeiten,
positiver Startgeschwindigkeit oder $Y^+-Y=\delta U^+$.
Bilanzrest $|D-T-F|\le10^{-10}$ erforderlich.

1. **balance-miss**, wenn eine der beiden obigen Schranken
   um mehr als $10^{-8}$ verletzt ist oder $T<-10^{-10}$.
2. **unresolved**, wenn $A+\delta C(1/8)>Q/2$.
3. **transport-miss**, wenn $T_*\le10^{-6}$ oder im bewegten
   Arm $|T/T_*-1|>0.05$.
4. **masked**, wenn $D_{\rm bewegt}-D_{\rm Ruhe}<T_*/2$.
5. Sonst **separated** (erwartet). Dann nicht weitere
   Geschwindigkeitsverteilungen suchen: Im nativen Zustandsraum
   nach einer unabhaengigen, vorzeichenfaehigen Spannung fragen.
   Bei Fehlschlag zuerst endliche Schritt- und Gitterbilanz klaeren.

[Programm](../../../../experiments/current/reference/fifo_transverse_momentum.py),
[statische Tests und Kleingitter](../../../../tests/test_fifo_transverse_momentum.py).
Kernbasis `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, ein Aufruf,
ein CPU-Thread, hoechstens 120 Sekunden, genau ein synchrones
Update je Arm (3700 Kopfupdates), keine Parametersuche oder
Wiederholung. JSON und NPY mit Achsen Ruhe/bewegt, Kopf,
Alter 0/1/2/neuer Ort, drei Koordinaten.

## Ergebnis des registrierten Aufrufs

**separated**, ein regulaerer Aufruf auf
[d9b19ae](https://github.com/MemoryDynamics/Knoten/commit/d9b19ae76642de9e824ff63e24723e08879e5d24).
Beide Arme beginnen auf denselben 925 effektiven Orten mit je
zwei Koepfen und lokalem mittlerem Strom null.

| Arm | Rate $D$ | Transport $T$ | Kraft $F$ |
|---|---:|---:|---:|
| Ruhe | -0.003715730 | 0 | -0.003715730 |
| Gegenstroeme | -0.002132120 | +0.001583610 | -0.003715730 |

Der kalt aus eindimensionalen Produktsummen vorhergesagte
Kraftwert ist $-0.0037157297461$, die Abweichung im Ruhearm
kleiner als $3\cdot10^{-13}$. Bei Gegenstroemen ist $T$ relativ
um $3.35\cdot10^{-6}$ kleiner als die Vorhersage $0.001583615$.
Die Kraft aendert sich dagegen absolut um weniger als $8\cdot10^{-11}$.
Die Bewegung macht den Zug **schwaecher**, nicht staerker.

Der endliche Rasterwert $D_3=0.04131022$ liefert $A=0.01023670$.
Auch mit dem groesseren Altersrest $0.00047418$ bleibt die
Schranke unter $Q/2=0.01448167$. Die gemessenen Raten respektieren
also die Schranke mit Abstand. Der Wert $Q$ kommt aus der glatten
Wellenreferenz, **nicht** aus den Rasterdaten. Das Raster hat
einen groesseren Ueberlapp als der stetige Grenzwert $9/521$.
Der Lauf ist keine Messung der Konvergenz in der Kopfzahl.

[Kennzahlen](fifo_transverse_momentum_2026-12-31.json),
[alle Speicher und neuen Orte](fifo_transverse_momentum_2026-12-31.npy)
und [Archivpruefung](../../../../tests/test_fifo_transverse_momentum_archive.py)
mit unabhaengigen Summen fuer die 3700 Updates, die Quantile,
die Transportrate und die endliche Anziehungsgrenze.

**Gelernt:** Die zusaetzliche Geschwindigkeitsstreuung liefert
das falsche Vorzeichen, deshalb muss eine alternative Auslese
eine vom Kopftransport verschiedene, endliche Impulswirkung
aus den vorhandenen Speicherzustaenden begruenden.
