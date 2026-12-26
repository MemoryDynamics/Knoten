# Gate FIFO-ALIAS-01: Wie viel kann jeder zweite Read verbergen?

Praeregistrierung 2026-12-26. Reiner Archivvergleich nach der
[Erneuerungsschranke](../../../reference/fifo_harmonic_renewal_2026-12-26.md).
Nur die zeitliche Auslese wird geaendert. Kein erneuter
Formationslauf, keine neue Wechselwirkung oder Parametersuche.

**Claim:** Bei einem nativen L3-Umlauf kann die Ausduennung von
jedem auf jeden zweiten komplexen Read der Grundmode eine zweite
Harmonische geometrisch verbergen. Bleibt selbst der groesste
moegliche Unterschied unter der Fluktuationsskala eines frischen
Writes, scheidet diese Ausduennung als Erklaerung eines Effekts
dieser Groesse bei exakt gleicher Grundmode aus.

## Vorliegende Daten und feste Auslese

- [FIFO-FORMATION-01](fifo_native_empty_formation_gate_2026-12-14.md)
  mit [Metadaten](../../../../paper/paper_i/evidence/native_empty_formation_gate_2026-12-14/summary.json),
  [vorbereiteten](../../../../paper/paper_i/evidence/native_empty_formation_gate_2026-12-14/prepared_positions.npy)
  und [selbst entstandenen](../../../../paper/paper_i/evidence/native_empty_formation_gate_2026-12-14/empty_positions.npy)
  Positionen. Je zwei Panels zu vier Seeds, in Archivfolge
  403000 bis 403003 sowie 607000 bis 607003. Die beiden Startarten
  sind je Seed gepaart. Keine Auswahl nach Drehsinn. Alle drei
  SHA-256-Werte stehen vor Auswertung im Programm.
- Volle, exakt bekannte Historie am Schritt 9000. Paare
  $(9001,9002),\ldots,(11999,12000)$, keine zweite Blockphase.
  Verglichen werden die rohen Fourierkoeffizienten der Punktspur
  mit den idealen Gewichten $(1-r)r^j$, $r=199/200$, $H=2400$.
  Gespeicherte binaere Positionen gelten als exakt; kein Anspruch,
  die Rundungsfehler der urspruenglichen Dynamik zu zertifizieren.
- Feste Richtung $k=(1/\sigma_r,0)=(1,0)$ in den archivierten
  Einheiten, also eine Radiant Phasenaenderung je Repulsionsbreite.
  Keine Drehung der Bahnen. Zusatz: eine einheitliche obere Grenze
  fuer **alle** Richtungen bei $|k|=1$. Keine Wahl einer besten Achse.
- Referenzskala: Bedingt auf die Vorgeschichte ist der frische
  Beitrag bei $jk$ gleich $\alpha e^{-ij k\cdot(\mu+\varepsilon\xi)}$
  mit deterministischem $\mu$, $\alpha=1-r$ und isotroper
  Standardnormalinnovation. Sein komplexer RMS-Abstand vom
  bedingten Mittel ist mit $t=j\varepsilon$

$$
\rho_j=\alpha\sqrt{1-e^{-t^2}},\qquad
\frac{\alpha t}{1+t^2}\le\rho_j\le\alpha t.
$$

Das folgt aus der Gauss-Charakteristik und $1+t^2\le e^{t^2}$.
Verwendet wird $\varepsilon$ aus dem eingefrorenen Bericht. Die
Skala $\rho_2$ ist eine Vergleichseinheit fuer einen Write,
keine instrumentelle Nachweisgrenze, kein Fehler der Grundmode
und keine Aussage ueber den Mittelwert beliebig vieler Messungen.

## Durchmesser statt ausgewaehlter Gegenbahn

Seien $z_i=e^{-ik\cdot x_i}$, $S=r z_1+z_2$, $T=r z_1^2+z_2^2$.
Bei allen exakt bekannten geraden Reads der Grundmode ist jedes
$S$ eindeutig bekannt, einschliesslich der Austritte. Ohne
dynamische Beschraenkung bleiben pro Paar die beiden Spiegelbilder.
Unter allen dazu passenden Spuren sei $D$ der Durchmesser der
moeglichen komplexen zweiten Harmonischen am Auslesezeitpunkt.
Er ist eine obere Grenze fuer jeden Kontrast zur Originalbahn;
seine untere Grenze bedeutet nicht, dass die Originalbahn selbst
einen Endpunkt realisiert.

Fuer den Paarwinkel $\theta$ liefert die Spiegelung

$$
|T-T'|=\frac{4r(1-r)|\sin\theta|(1-\cos\theta)}{|S|^2}.
$$

Sei $\beta$ eine obere Grenze der Laengen aller 1500 inneren
Paarschritte in beiden Raumkoordinaten, $\beta<1$. Mit $p=1+r$
liegt $|T-T'|$ fuer jede feste Richtung zwischen
$L|\theta|^3$ und $U|\theta|^3$, wobei

$$
L=\frac{2r(1-r)(1-\beta^2/6)(1-\beta^2/12)}{p^2},
\qquad U=\frac{2r(1-r)}{p^2-r\beta^2}.
$$

Dies folgt aus den alternierenden Sinus- und Kosinusschranken.
Die Summe der gewichteten Paarbetraege begrenzt den Durchmesser
nach oben. Fuer eine Projektion auf eine feste Achse addieren
sich die projizierten Intervallbreiten, weil jede Paarspiegelung
unabhaengig moeglich ist. Das Mittel dieser Breiten ueber alle
Projektionswinkel ist $2/\pi$ mal die Summe der Laengen und damit
eine untere Grenze des Durchmessers. Es muss kein Vorzeichen
ausgewaehlt werden.

Fuer das letzte volle Fenster $9601,\ldots,12000$ setze
$C=\alpha\sum_{j=0}^{H/2-1}r^{2j}|\theta_j|^3$, neuestes Paar
zuerst, in der festen x-Richtung. Es folgt

$$
\frac7{11}LC\le D_x(12000)\le UC,\qquad
D_{\rm beliebig}(2n)\le U\beta^3/p .
$$

Die zweite Grenze benutzt die nach oben verlaengerte geometrische
Reihe; sie gilt gleichzeitig an allen 1500 Endpunkten, auch vor
dem ersten vollen Austausch. Die beiden Koordinatendifferenzen
werden aus den binaeren Daten rational gebildet und auf ein
$10^{-12}$-Raster nach aussen gerundet. Ganzzahlige Wurzelgrenze
fuer $\beta$ und getrennte Abrundung/Aufrundung von $C$ in
Einheiten von $10^{-36}$ nach jedem Paar. Ausgaben des Durchmessers
und der RMS-Skala nach aussen auf Vielfache von $10^{-18}$ gerundet.

## Zusatz: Was aendert sich bei ungenauer Grundmode?

Diese Rechnung ist eine Gegenprobe zur **exakten Gleichheit**, kein
zweites Erfolgskriterium. Falls $\beta\le0.01$ und
$0<\varepsilon<7\cdot10^{-6}$, veraendere nur das letzte Paar.
Halte die Richtung von $S$ fest und verkuerze $s=|S|$ um
$h=3\varepsilon/4$. Alle vorigen geraden Reads sind identisch;
am letzten ist der Unterschied $\alpha h<\rho_1$.

Der Betrag $s$ erfuellt $s^2=1+r^2+2r\cos\theta$. Auch nach
Verkuerzung gilt $s>1.99$ und $|\theta|<0.02$, denn
$1-\cos\theta\le0.01^2/2+p h/r<0.000061$ entlang der Aenderung.
In einem um das Doppelte des Arguments von $S$ zurueckgedrehten
Koordinatensystem ist der Realteil von $T$ in beiden Spiegelungen

$$
A(s)=p-2rp\frac{\sin^2\theta}{s^2},\qquad
A'(s)=\frac{4p\cos\theta}{s}+\frac{4rp\sin^2\theta}{s^3}>3.8 .
$$

Damit liegt die zweite Differenz ueber $3.8\alpha h>\rho_2$.
Dieses Beispiel ist aber dynamisch teuer: $|ds/d\theta|<0.011$
und die Ableitung des ersten Phasenwinkels relativ zu $S$ nach
$\theta$ ist $(1+r\cos\theta)/s^2>0.49$. Selbst auf der
naechstliegenden Spiegelung aendert sich der erste Ort in
x-Richtung um mehr als $0.49h/0.011>33\varepsilon$.
Bei identischer Vorgeschichte unterscheiden sich folglich die
erforderlichen standardisierten ersten Innovationen um mehr als
33. Kein Kostenbeweis gegen Aenderungen ueber viele Paare.

## Feste Entscheidung

- [Programm](../../../../experiments/current/reference/fifo_pair_readout_alias.py)
  und [Nichtzieltests](../../../../tests/test_fifo_pair_readout_alias.py).
  Ein Archivaufruf, ein Thread, maximal 60 Sekunden, kein
  Modellschritt, keine Parametersuche oder Wiederholung.
- Zuerst muessen alle acht vorbereiteten Arme, dann alle acht
  Leerstartarme mit ihrer jeweiligen Obergrenze fuer alle Richtungen
  strikt unter der Unterkante von $\rho_2$ bleiben. Nur dann
  **two-step-alias-below-fresh-scale**. Andernfalls **inconclusive**
  und keine Auslegung einer grossen Obergrenze als Positivbefund.
  Bei unzureichender Kontrolle keine Auswertung der Leerstarts.
  Inkonsistente Eingaben oder verletzte Rechenvoraussetzungen
  fuehren zum technischen Stopp.
- Bei Erfolg kein weiterer Scan von Achse, Wellenzahl oder Takt.
  Entscheidend wird dann, ob kleine, ueber mehrere Updates
  verteilte Abweichungen die Folgerung bei endlicher Genauigkeit
  aendern. Das Gate belegt weder einen zweiten Traeger noch die
  Entstehung eines Feldes, von Quantenstatistik oder Gravitation.

## Ergebnis des registrierten Aufrufs

**two-step-alias-below-fresh-scale.** Ein Archivaufruf auf
[68875f0](https://github.com/MemoryDynamics/Knoten/commit/68875f09ceb0542e6e5b67b96691d0ec5d5e3366),
keine erneute Simulation. [Maschinenbericht](fifo_pair_readout_alias_2026-12-26.json)
und [Nachpruefung der Entscheidung](../../../../tests/test_fifo_pair_alias_archive.py).
Die beiden Startarten verwenden dieselben acht Seeds, nicht 16
unabhaengige Replikate.

| Start | Unter der Schranke | Huelle der Endintervalle in x | Obergrenze alle Richtungen und Zeiten |
|---|---:|---:|---:|
| Vorbereitet | 8/8 | 91267104 bis 143513968 | 527991038 |
| Leer | 8/8 | 90873721 bis 301897987 | 529643588 |

Die beiden letzten Spalten sind in Einheiten von $10^{-18}$
angegeben. Die Huelle reicht von der kleinsten Untergrenze bis
zur groessten Obergrenze; sie ist kein Konfidenzintervall.
Auch die groesste Obergrenze ist kleiner als **0.793 Prozent**
der Unterkante $66807859624\cdot10^{-18}$ von $\rho_2$.
Die Mehrdeutigkeit ist geometrisch nicht null, liegt aber bei
exakter Uebereinstimmung der Grundmode an allen 1500 geraden
Zeitpunkten weit unter der festgelegten Vergleichsskala.

Die Bedingungen der analytischen Gegenprobe sind in beiden Armen
erfuellt. Schon bei endlicher Toleranz kann das letzte Paar einen
groesseren Kontrast erzeugen. Die Differenz von mehr als 33
standardisierten Einheiten gilt nur fuer die erste Innovation
dieser Konstruktion, nicht fuer jede moegliche Gegenbahn.

**Gelernt:** Bei exakten Reads erklaert der groebere Takt hier
keinen Kontrast der Groesse eines frischen Writes; bei endlicher
Genauigkeit ist deshalb die Plausibilitaet zeitlich verteilter
Aenderungen zu pruefen, nicht die beste Messrichtung.
