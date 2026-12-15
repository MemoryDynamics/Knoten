# Gate FIFO-PAIR-ECHO-01: Scheineffekt nach ganzer FIFO-Erneuerung

Praeregistrierung vom 2026-12-14. Der Paarweg braucht eine Antwort in B,
die nicht allein durch den gemeinsamen Kopf oder eine gemeinsame
Musterkoordinate erklaert wird. Hier wird eine **Gegenkontrolle** am
bereits nativ gebildeten L3-Einzelumlauf geprueft: Kann eine reine
Orts- oder Phasenantwort auch dann noch vorhanden sein, wenn alle
alten B-Ablagen ersetzt wurden und die Besuchszeiten gleich sind?
Weder wird ein zweiter Traeger eingesetzt noch ein Paarlauf geoeffnet.

## Exakter Impuls mit Ablaufdatum

Nimm Update 9000 aus den beiden festen [archivierten Leerstarts](fifo_native_empty_formation_gate_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
`403000` und `607000` (die ersten Seeds der beiden Panels, entgegengesetzte
Drehsinne). Fortsetzung mit dem unveraenderten nativen L3-Update,
denselben Parametern, gespeicherten Anfangshistorien und dem
reproduzierten weiteren Innovationsstrom des jeweiligen Seeds.
Jeweils zwei Arme unterscheiden sich nur in der **aeltesten** Marke,
einem synthetischen Eingriff, nicht in der vorangehenden Modellbahn.

Sei $x$ der Kopf, $t$ seine letzte Einheitsrichtung und $n$ die um
90 Grad gedrehte Richtung. In beide Arme kommt als alte Marke
$y_\pm=x+4n\pm t$. Region A ist die Kugel um $x+4n$ mit Radius 1.1,
B die Kugel um $x$ mit Radius 2.2. Beide Praeparationen haben dieselbe
B-Historie und genau eine alte Marke in A. Sie faellt unmittelbar
nach dem ersten Schritt heraus. Bei identischer frischer Innovation
ist der erste Plus-Minus-Kontrast exakt

$$
x_1^+-x_1^-=2\eta w_{H-1}\phi(\sqrt{17})\,t,
\qquad \nabla K(d)=\phi(\|d\|)d.
$$

Der Impuls ist hier kein durchgesetztes Update. Er ist der Unterschied
der beiden nativen Kraft-Reads. Jede spaetere Differenz muss durch
den einen Kopf und seine neuen Ablagen getragen werden. Ein B-Besuch
ist in diesem Test ein Write in B; alle nachfolgenden Writes muessen
in beiden Armen in B liegen, kein einziger darf A erneuern.

## Feste Messung und Entscheidung

- Je Seed genau zwei Fortsetzungen zu 3000 Updates; ein Aufruf, ein
  CPU-Thread, hoechstens 90 Sekunden und 12,000 native Updates. Kein
  Parameterfit, keine Wahl von Zeit, Ort, Seed oder Eingriffsstaerke
  nach Ergebnis. `src` und Rohdaten sind versions- und hashgeprueft.
- Gueltigkeitsbedingungen: gleicher Besuchsplan, vorgeschriebene
  Anfangsregionen, der erste Kontrast innerhalb $10^{-13}$ in
  Positionsnorm, und $D_0/R\le0.10$ zum jeweiligen festen L3-Ziel
  an allen vier Checkpoints in jedem Arm. Abweichung ist technisch,
  kein fachlicher Negativbefund.
- Auslese nach 2400, 2600, 2800 und 3000 Updates; kein alter Slot ist
  dann uebrig. Roher Abstand der beiden B-Historien mit den festen
  D0-Metrikgewichten (neuester Slot Gewicht 1, Rest normierte
  Altersgewichte). Daneben Abstand nach derselben zentrierten
  Translation und optimaler eigentlicher Rotation, die das native
  D0-Readout benutzt. Die Quotientierung trennt Form von gemeinsamer
  Lage/Drehung; sie entfernt keine nachgewiesene relative Phase
  zweier Traeger. Als Methodenvergleich siehe [Budanur et al.,
  Chaos 25, 073112 (2015)](https://arxiv.org/abs/1411.3303).
- `rigid-echo-counterexample-pass` falls an **allen** acht
  Auslesepunkten der rohe Abstand mindestens 10 Prozent des ersten
  Kontrastbetrags und der Quotientenabstand hoechstens 10 Prozent
  des rohen Abstands betraegt. Bei hoechstens 2 Prozent rohem Abstand
  relativ zum Impuls an allen acht Auslesepunkten:
  `no-resolved-echo-in-window`. Sonst `inconclusive`. Vier Zeitpunkte
  pro Seed sind keine unabhaengigen Replikate.

[Runner](../../../../experiments/current/reference/fifo_l3_expired_mark_echo.py)
und [Festkontrollen](../../../../tests/test_fifo_l3_expired_mark_echo.py).
Ein Pass verwirft **gleiche Besuche + volle Erneuerung + Rohantwort**
als hinreichenden Paarindikator. Fuer den eigentlichen Wiederkehrtest
sind deshalb die Erneuerung **beider** lokalen Traeger und eine
gemeinsam bewegungsbereinigte relative Phase oder Form notwendig.
Ein Negativ- oder unklarer Befund entscheidet nur diese Gegenkontrolle.

## Ergebnis des freigegebenen Aufrufs

**`rigid-echo-counterexample-pass`.** Beide Seed-Paare und alle acht
Auslesepunkte bestehen. Die Arme schreiben nach dem Eingriff
ausschliesslich in B; A wird nie erneuert. Der erste Kontrast hat
Betrag $6.7874\times10^{-10}$ in nativen Positionseinheiten, mit
maximal $2.02\times10^{-16}$ Abweichung von der Vorhersage. Zum
fruehesten Auslesepunkt nach 2400 Updates ist jeder alte Slot ersetzt.

Der rohe B-Abstand betraegt ueber die acht Auslesepunkte 88.26 bis
134.06 Prozent des Impulsbetrags. Nach Abzug von Translation und
eigentlich starrer Rotation bleiben **0.015 bis 0.149 Prozent** des
rohen Abstands. Das ist eine ueberwiegend starre Lage- und
Phasenverschiebung desselben Umlaufs, kein nachgewiesener zweiter
Formmodus. Die Absolutamplitude ist klein; der Befund beansprucht
keine grosse oder dauerhaft messbare physikalische Antwort.

[Maschinenbericht](../../../dynamics/rotation/native_expired_mark_echo_2026-12-14/summary.json)
und [vollstaendige Positionen](../../../dynamics/rotation/native_expired_mark_echo_2026-12-14/positions.npy)
sind archiviert. Eine getrennte Rechnung aus den Positionsarrays
rekonstruierte alle acht Entscheidungen, mit einer reellen
Rotationsanpassung und direkter Doppelgauss-Auswertung. An 20
Stichproben nachgerechnete Writes weichen absolut um weniger als
$4.45\times10^{-16}$ ab. Kein weiterer Aufruf.

**Gelernt:** Selbst dieselben B-Besuche und volle FIFO-Erneuerung
koennen eine reine Lage-/Phasenantwort als vermeintliche Paarkopplung
erscheinen lassen. Im Paarvergleich muss es eine gemeinsame
Bewegungsreferenz geben; getrenntes Ausrichten jeder Region
koennte echte relative Phasen loeschen. Ein gemeinsamer Rest allein
belegt auch noch kein A-auf-B-Signal: Die B-eigene Antwort bei fixer
B-Praeparation muss gesondert sichtbar sein, und beide Traeger muessen
sich weiterhin lokal erneuern.
