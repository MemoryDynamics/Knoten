# Gate REF-CARRIER-HANDOFF-01: Zwei B-Writes mit bilanziertem Traeger

Praeregistrierung vom 2026-12-23. **Klassische Positivkontrolle**
zum [Bilanzvertrag](../../../reference/fifo_pair_translation_balance_2026-12-23.md).
Zwei vorhandene ideale Schreibkarten werden mit dem vorhandenen
[relativen Federflug](../../../reference/fifo_carrier_clock_cycle_2026-11-24.md)
und je einem frei laufenden Rotor zusammengesetzt. Das ist eine
explizite Referenzarchitektur, keine Wahl einer Grundregel.
Der Test variiert nur den A-seitig eingehenden Impuls und dessen
lokalen Gegenanteil. B startet identisch. Seine alten zwei
Register sollen ersetzt sein, wenn eine B-eigene Antwort bei
geschlossener Energie- und Impulsbilanz gelesen wird.

## Refokussierung ohne Fehler beim Write

Ein freier ballistischer Traeger mit gleichem Startort hat bei
fester Flugzeit $T>0$ den Ortskontrast $T\,\Delta p/m$.
Ein solcher direkter Impulskontrast verfehlt daher den gleichen
exakten B-Write. Fuer den vorhandenen Federflug kann man
dagegen bei gleichem Gesamtimpuls des bewegten Paars einen
**relativen** Impuls variieren. Nach einer halben Periode ist
der Faktor des relativen Impulses in der Ortsantwort null.
Kopf A und Traeger tauschen ihre Orte bis auf die gemeinsame
Drift; dabei tauschen sie auch ihre Impulse. Der Traeger kann
somit an einem gemeinsamen Ort mit verschiedenem Impuls
eintreffen. Der analytische Vergleich mit einem freien Paket
ist keine neue Dynamik des Referenzflugs.

Alle drei bewegten Massen sind eins. Nur A und der geteilte
Traeger sind durch eine relative Feder mit $k=1/2$ verbunden;
B bewegt sich dazwischen frei. Die vier alten Registerplaetze
sind wie in der Referenz passive kanonische Speicher ohne
Kinetikterm. Sie speichern trotzdem Impuls. Auf jeder
Schreibflaeche gilt dieselbe [reversible Orts- und Impulskarte](../../../reference/fifo_reversible_carrier_2026-11-24.md).
Der lokale Rotor bezahlt die Aenderung des **ganzen** internen
Hamiltonians, einschliesslich der Feder und des Traegers.
Die idealisierte Brechung am Energiesprung folgt dem bekannten
[Schnittprinzip](https://papers.neurips.cc/paper/5801-reflection-refraction-and-hamiltonian-monte-carlo.pdf),
nicht einer postulierten glatten Mikromechanik.

## Festes Rechenbeispiel

In der Reihenfolge $(x_A,y_{A0},y_{A1},x_B,y_{B0},y_{B1},b)$
seien die Orte am Start
$(0,0,-2,1,9\pi/4-2,\pi,-2)$ und die Impulse
$(1,-s/4,1,3/2,0,0,s/4)$ fuer $s=+1,-1$. Der eingehende
Traeger an A und ein passives A-Register tragen entgegengesetzte
Vorzeichen. Beide Arme haben anfangs dieselbe Gesamtenergie
$165/32$ und denselben Gesamtimpuls $7/2$. Die A-Praeparation
umfasst den Traeger an der A-Schnittflaeche, nicht einen
Eingriff in einen bereits in B liegenden Zustand.

Die Rotormassen sind eins, ihre eingehenden Impulse $(2,1)$,
die Abstaende zum naechsten Schnitt $(0,\pi)$ und die Umfaenge
$(32,\pi\sqrt{27}/4)$. Das Ueberschreiten eines Schnitts ist
eine Rotorwicklung, kein Reset des Taktimpulses. Ereigniszeit
und Reihenfolge folgen jeweils aus Abstand geteilt durch den
aktuellen Impuls. Erwartet sind genau die ersten drei Schnitte
$A,B,B$ bei $0,\pi,2\pi$. Kein nachtraegliches Anpassen eines
Flugs zwischen diesen Ereignissen.

- A schreibt exakt und der Traeger nimmt den alten A-Slot mit.
  Nach A sind $(p_A,p_b)=(1-s/4,1+s/4)$; bei $t=\pi$ kommt
  der Traeger bei $b=\pi=y_{B1}$ mit $p_b=1-s/4$ an.
- B schreibt exakt und macht aus dem eingehenden Impuls die
  lokale B-Geschwindigkeit $u+s/4$, $u=1/2$. Gleichzeitig
  uebernimmt der Traeger den alten B-Impuls $u$ und damit einen
  Rueckanteil. Der B-Rotor hat jetzt Impuls $\sqrt{27}/4$,
  so dass der naechste Schnitt wieder nach $\pi$ kommt.
- Am zweiten B-Schnitt ist $b=9\pi/4-2$, genau der nun
  aelteste B-Eintrag. Der **interne** Abstand der zwei neuen
  B-Slots ist $(u+s/4)\pi$: Beide sind neu, der Abstand ist bei
  gemeinsamer Translation unveraendert. Der Unterschied der
  beiden Betraege ist $\pi/2$. Ohne den ersten B-Kick an den
  Traeger haette A am Rueckkehrpunkt Impuls $1-s/4$; sein
  Mehrimpuls $u$ ist die Rueckwirkung in diesem Referenzmodell.

## Entscheidung vor dem Aufruf

Ein Aufruf, maximal 30 Sekunden, ein Thread, keine Suche,
kein weiteres Ereignis. [Runner](../../../../experiments/current/reference/fifo_clocked_carrier_handoff.py)
und [Vorabtests](../../../../tests/test_fifo_clocked_carrier_handoff.py)
verwenden die vorhandenen Schnitt- und Flugfunktionen. Der
Vergleich beendet sich nach zwei B-Writes, ohne Register oder
Rotoren neu vorzubereiten. `balanced-reference-two-b-writes`
nur wenn alle Groessen bis $10^{-12}$ absolut stimmen:

- B-Zustand und B-Rotor unmittelbar vor erster Ankunft gleich,
  Zeitfolge $0,\pi,2\pi$, alle drei Writes transmittieren;
- Schreibfehler null, alter Slot im Traegerausgang einschliesslich
  additivem Impuls, Rotordifferenz gleich den Schreibkosten
  $(17/32,-11/32,-s/8-1/32)$; Gesamtenergie und Gesamtimpuls
  in jedem Arm auch vor den Schnittflaechen erhalten;
- Nach dem zweiten B-Write besteht B aus den beiden neu
  geschriebenen Kopfpositionen und hat den vorhergesagten
  internen Kontrast $\pi/2$. Der zur A-Rueckkehr verfolgte
  Mehrimpuls ist $1/2$.

Fehlt eine Kontrolle, `inconclusive` oder technischer Stopp
ohne Wiederholung. Dies prueft einen **endlichen** Transfer
bei vollstaendig erneuertem B und bilanziertem Traeger. A
durchlaeuft nur einen lokalen Write. Die Rotor- und Federphasen
sind vorbereitet; keine robuste oder wiederkehrende Paarbindung,
kein nativer FIFO-Knoten und kein relativistischer Feldkanal
werden damit behauptet.

## Technischer Abschluss des ersten Aufrufs

**`inconclusive`.** Der einmalige Aufruf vom 2026-12-23
verwendete den vorab gepushten Stand
`7da552dc0b155d9d7b820a53ca6d76ca1feb228d`.
Der [unveraenderte Maschinenbericht](fifo_clocked_carrier_handoff_2026-12-23.json)
zeigt identisches B bei der ersten Ankunft, exakte erste Writes
und geschlossene Gesamtenergie und Gesamtimpuls. Der zweite
B-Write tritt dagegen nicht bei $2\pi$ ein und verfehlt in
beiden Armen die Kopierbedingung. Die berechnete Abstands-
differenz ist deshalb **kein** Nachweis fuer zwei korrekte
B-Erneuerungen. Kein erneuter Aufruf dieses Vertrags.

Der Grund ist eine Inkonsistenz zwischen dem praeregistrierten
Startimpuls des aeltesten B-Slots (null, so auch im Code) und der
Vorhersage seiner Taktkosten. Bei festem B-Kopfimpuls $p_B=3/2$,
altem Slotimpuls $p_o$ und Traegerimpuls $p$ gilt beim exakten
ersten B-Write aus den drei Kinetiktermen

$$
\Delta E_B(p)=\tfrac12 p^2+(p_o-p_B)p+\tfrac12 p_o^2.
$$

Fuer $p_o=0$ ergeben sich an den beiden eingeplanten
Eingangsimpulsen $3/4,5/4$ die Kosten $-27/32,-35/32$,
genau wie im Archiv, statt des gemeinsamen $-11/32$.
Damit laufen die beiden B-Rotoren nach der ersten Ankunft
verschieden schnell. Fuer zwei verschiedene Impulse um den
Mittelwert eins sind die Kosten genau dann gleich, wenn
$p_o=p_B-1=1/2$. Das ist eine eindeutige Korrektur der
Praeparation, keine Optimierung eines Ergebniswerts. Bei
sonst gleichen Daten wuerde sie den **gemeinsamen** Startimpuls
auf $4$ aendern, nicht die Energien, da die alten Slots in
dieser Referenz keinen Kinetikterm haben. Dieser Aufruf zaehlt
nicht als fachlich abgeschlossenes Gate.
