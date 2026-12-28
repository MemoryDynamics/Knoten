# Gate FIFO-RETURN-01: Wie viel Rueckwirkung erzeugt ein einziger Umlauf?

Praeregistrierung 2026-12-28. [FIFO-CLOCK-01](fifo_l3_switch_off_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
lieferte vorhersagbare, aus leerem Speicher gebildete L3-Umlaeufe
nach Abschalten der Innovationen. Hier dient ein einzelner
Schreiber als Kontrolle fuer Aussagen ueber kollektive Dynamik.
Anschluss an die [kurze Projektionskontrolle](fifo_hidden_feedback_2026-12-26.md):
Dort andere Dimension, anderer Kernel und vorbereitete Punkte.

**Claim.** Zwei sichtbare x-Inkremente und der bekannte Einzelkernel
sagen die verzoegerte Antwort auf einen lokalen Eingriff am Kopf
voraus. Eine passiv identische Aufzeichnung der y-Bewegung trifft
die direkte Antwort, aber nicht diese Rueckwirkung. Einziger
Armwechsel ist die Herkunft des ersten neuen y-Werts. Das ist
ein Vergleich der Koordinaten eines Kopfes, kein Knotenpaar.

## Ein Eingriff, zwei Schritte

Sei $b_n$ der deterministische Ortszuwachs. Der aktuelle Ort
steht auch im juengsten Slot und wird in beiden Rollen gemeinsam
um $h$ in x geaendert. Die aelteren Slots bleiben unberuehrt.
Schreibe $B_n$ fuer die Ableitung von $b_n$ nach diesem gemeinsamen
Ort beim ungestoerten Verlauf. Der Selbstterm entfaellt exakt.
Mit $d_j=X_n-X_{n-j}$, $w_j=\alpha(1-\alpha)^j$ gilt wegen
der radialen Kraft fuer beide gemischten Eintraege

$$
B_{n,xy}=B_{n,yx}=\eta\sum_{j=1}^{H-1} w_j d_{j,x}d_{j,y}
\left(\frac{A_a}{\sigma_a^4}e^{-\|d_j\|^2/(2\sigma_a^2)}
-\frac{A_r}{\sigma_r^4}e^{-\|d_j\|^2/(2\sigma_r^2)}\right).
$$

Nach Schritt eins wird im Kontrollarm allein der neue y-Wert
in Kopf und juengstem Eintrag durch den aus dem passiven Archiv
ersetzt. Der erste neue x-Wert ist identisch. Beim zweiten Schritt
sind alle alten Slots in beiden Armen gleich, einschliesslich
der ersten Auslenkung. Nur der neue y-Wert wirkt verschieden.
Fuer den Abstand $G_n(h)=x_{n+2}^{\rm aktiv}-x_{n+2}^{\rm Wiedergabe}$
liefert die Kettenregel auf der passiven Bahn

$$
G_n'(0)=B_{n+1,xy} B_{n,yx}.
$$

Das ist eine exakte erste Variation. Der symmetrische Quotient
$[G_n(h)-G_n(-h)]/(2h)$ hat einen Fehler der Ordnung $h^2$
bei fester Historie. Keine exakte Fehlerkonstante fuer endliches $h$
vorausgesetzt. Die absolute Uebereinstimmung wird nativ geprueft.

## Prognose ohne verdeckte Koordinaten

Fuer die Vorhersage in der Kreisnaeherung sind nur
$v_n=x_n-x_{n-1}$, $v_{n-q}$ mit $q=199$ sowie die bekannte
Frequenz und der Kernel zugaenglich. Fuer positiven Drehsinn ist
der zentrierte Kopf in komplexer Schreibweise

$$
z=\frac{v_n+i[v_{n-q}-v_n\cos(q\theta)]/\sin(q\theta)}
         {1-e^{-i\theta}} .
$$

Bei umgekehrtem Drehsinn ergibt das den gespiegelten Verlauf.
Mit $d_j=z(1-e^{-ij\theta})$ folgt $B_{n,xy}$; fuer den
naechsten Read $z$ durch $ze^{i\theta}$ ersetzen. Spiegelung
kehrt beide gemischten Vorzeichen um und laesst das Produkt
gleich. Kein y-Wert, Drehsinn oder neuer Write im Praediktor.

Als analytische Skala am idealen L3-Kreis: Rotation der symmetrischen
Matrix ergibt $B_{xy}(\phi)=c\cos(2\phi)+s\sin(2\phi)$ mit
$c=B_{xy}(0)$ und $s=[B_{xx}(0)-B_{yy}(0)]/2$.
Die feste Kernelsumme bei $z=r_*$ liefert naeherungsweise
$c=-0.00792654$, $s=-0.00018537$. Damit ist der Phasen-RMS des
Produkts $(c^2+s^2)\sqrt{(1+2\cos^2(2\theta))/8}$,
also etwa $3.8493\cdot10^{-5}$. Das ist die erwartete Skala
einer Einzelspur, nicht ein zusaetzlicher Kopplungsparameter.

## Eingaben und Entscheidung

- Alle acht Abschaltspuren aus dem [Positionsarchiv](fifo_l3_switch_off_2026-12-27.npy)
  mit festem Hash im [Programm](../../../../experiments/current/reference/fifo_l3_projected_return.py).
  Dieselbe native Regel: $H=2400,\alpha=0.005,\eta=0.075$,
  Massenfaktor eins, Punktablage, Breiten 1 und 3, Amplituden
  1 und 3.5, keine Innovationen. $\theta=0.007906661462435524$,
  $r_*=0.9448058117057436$, $h=r_*/4096$. Kein Parameterfit.
- 16 Zeitpunkte je Bahn, $n=4000+\mathrm{round}(2\pi j/(16\theta))$,
  $j=0,\ldots,15$, gezaehlt seit Abschaltung. Volle Historie am
  jeweiligen Zeitpunkt. Jedes Experiment startet separat. Bekannte
  passive Bahnen, keine unabhaengigen Replikate pro Zeitpunkt.
- Vor den Eingriffen zuerst alle passiven Werte: Beide Arme muessen
  beide x-Writes im Archiv bis $10^{-13}$ reproduzieren. Auch mit
  Eingriff beim ersten x-Write hoechstens $10^{-13}$ Unterschied.
  Falsche Daten, anderer Kern, nichtendliche Werte oder verletzte
  Kontrolle: technischer Abbruch.
- Pro Bahn muss der RMS der 16 gemessenen Quotienten zwischen
  $3.7\cdot10^{-5}$ und $4.0\cdot10^{-5}$ liegen. Maximale
  Abweichung vom jeweils projizierten Produkt hoechstens $10^{-8}$.
  8/8: **projected-return**, sonst **inconclusive**. Falls bestaetigt,
  vor einem Mehrknotenclaim eine Antwort fordern, die nicht von
  der verdeckten Koordinate eines einzelnen Schreibers stammt.
  Sonst zuerst Kreisnaeherung und Finite-Differenz-Fehler pruefen.
- [Nichtzieltests](../../../../tests/test_fifo_l3_projected_return.py).
  Ein Aufruf, ein CPU-Thread, maximal 60 Sekunden, $8\cdot16\cdot3\cdot2\cdot2=1536$ native Updates, keine Wiederholung.
  Rohdatenachsen: Seed in Archivfolge, Zeitpunkt, Auslenkung
  $(0,-h,+h)$ und x-Werte (aktiv 1, aktiv 2, Wiedergabe 1, Wiedergabe 2).
  Kein Nachweis einer zweiten Quelle, von Fernwirkung oder Quantisierung.

## Ergebnis des registrierten Aufrufs

**projected-return.** Ein regulaerer Aufruf auf
[51fce17](https://github.com/MemoryDynamics/Knoten/commit/51fce1752a8f025272e82199c20d60e8ccbf4e27),
1536 native Updates. Alle passiven x-Werte wurden exakt reproduziert.
Der erste sichtbare Write stimmte auch mit Auslenkung in beiden
Armen exakt ueberein. Im zweiten Write trennten sich die Antworten.
[Maschinenbericht](fifo_l3_projected_return_2026-12-28.json),
[Rohwerte](fifo_l3_projected_return_2026-12-28.npy) und
[Nachrechnung mit reeller Kreisrekonstruktion und Hesse-Matrix](../../../../tests/test_fifo_l3_projected_return_archive.py).

| Groesse | Befund |
|---|---:|
| Bestandene Umlaeufe | 4/4 und 4/4 |
| RMS des Antwortquotienten, Bereich ueber die acht Umlaeufe | 0.0000384729 bis 0.0000385263 |
| Groesster absoluter Fehler der 128 Prognosen | kleiner als $9.32\cdot10^{-12}$ |
| RMS der rohen Abstaende, beide Auslenkungen je Umlauf | $8.87\cdot10^{-9}$ bis $8.89\cdot10^{-9}$ |

Der Effekt ist klein: Die Ableitung des direkten ersten Writes
lag zwischen 0.996 und 1.013. Die hohe Vorhersagegenauigkeit
setzt bekannte Frequenz, Kernel und praezise Eingangsdaten voraus.
Ein einzelner deterministischer Umlauf kann also zugleich passiv
wie eine Uhr aussehen und auf Eingriffe anders reagieren als eine
Aufzeichnung. Die verdeckte Richtung ist hier Teil desselben Ortes.

**Gelernt:** Selbst eine korrekt vorhergesagte Rueckwirkung
belegt noch keinen zweiten Knoten. Im Mehrschreibervergleich
zuerst gemeinsame und relative Bewegung getrennt behandeln.
