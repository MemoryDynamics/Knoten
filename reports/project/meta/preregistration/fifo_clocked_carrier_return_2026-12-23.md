# Gate REF-CARRIER-RETURN-01: Naechster Schnitt ohne Reset

Praeregistrierung vom 2026-12-23. Die
[bilanzierte Uebergabe](fifo_clocked_carrier_handoff_prepared_tail_2026-12-23.md#ergebnis-des-registrierten-aufrufs)
hat B zweimal exakt erneuert. Jetzt wird genau der naechste
Rotorschnitt aus diesem Zustand geprueft, ohne einen Takt oder
einen alten Slot zu setzen. Getrennt davon wird die Ableitung
des zweiten Kopierfehlers bei einer kleinen gemeinsamen
Abweichung im alten B-Impuls kontrolliert. Beides bleibt in
derselben klassischen Referenz, ohne neue Kraft oder Paarregel.

## Nominale Rueckkehr

Der B-Rotor hat nach dem zweiten Write Energie
$7/8+s/8$ ($s=+1,-1$ fuer die beiden A-Praeparationen).
Der naechste B-Schnitt folgt daher nach
$\tau_s=(\pi\sqrt{27}/4)/\sqrt{7/4+s/4}$, der A-Schnitt
erst bei $128/\sqrt{47}$ gemessen vom Start. Beim weiteren
Federflug ist der aelteste B-Slot fest bei $1+3\pi/2$, dem
ersten in B geschriebenen Ort. Einsetzen der nominalen
Post-Write-Daten in den unveraenderten Federflug liefert fuer
Traegerort minus B-Altslot am naechsten B-Schnitt

$$
e_{B3}=3\pi/4-2+\tfrac54\tau_s-\cos\tau_s
       -\tfrac{1-s}{4}\sin\tau_s .
$$

Der Audit rekonstruiert den Zustand am zweiten B-Ereignis aus
dem SHA-256-geprueften [Ergebnis](fifo_clocked_carrier_handoff_prepared_tail_2026-12-23.json),
der bekannten Halbperiode und den drei archivierten Kontaktwerten.
Der folgende Schnitt wird **nur angeflogen**, nicht geschrieben.
Ein positiver Kopierfehler dort schliesst eine Fortsetzung der
nominalen exakt kopierenden Bahn aus, nicht die Ausfuehrung
eines weiteren, nun fehlerhaften Writes der Hamilton-Karte.

## Sensitivitaet des zweiten Writes

Vom archivierten B-Eingangszustand am ersten Schnitt aus
variiert ausschliesslich sein aeltester Impuls um $\delta$;
der erste Orts-Write bleibt exakt. Nach ihm gilt fuer den Rotor
$E_B^+=27/32$ am Nennpunkt. Die Ableitung seiner **Flugzeit**
bis zum naechsten Schnitt ist

$$
T'_s(0)=\pi\frac{3/2-s/4}{27/16}.
$$

Die Traegerortableitung bei festem Zeitpunkt $\pi$ ist $\pi/2$.
Zur tatsaechlichen Ankunft kommt die Ortsaenderung durch das
verschobene Ereignis mit Geschwindigkeit $1+s/4$ hinzu:

$$
e'_{B2,s}(0)=\pi/2+(1+s/4)T'_s(0)
=\begin{cases}77\pi/54&s=+1,\\23\pi/18&s=-1.\end{cases}
$$

Die Trennung von Karten- und Ereigniszeit-Ableitung ist auch
der Kern der [Saltationsmatrix fuer hybride Systeme](https://arxiv.org/abs/2306.06862);
hier folgt sie direkt aus Rotor und geschlossenem Federflug.
Ein nichtverschwindender Anstieg widerlegt exakte Kopien in
einer offenen Umgebung dieser Impulskomponente, nicht ein
beliebiges endliches Fehlerfenster oder eine andere Architektur.

## Feste Entscheidung

- Je A-Arm genau ein nominaler naechster Schnitt und je ein
  zweiter B-Schnitt bei $\delta=\pm1/1024$. In den letzten
  beiden Vergleichen bleibt die praezise gesetzte Geometrie
  am ersten B-Schnitt unveraendert. Kein erneuter Lauf der
  A-Uebergabe und kein fehlerhafter Write an der geprueften
  zweiten oder dritten Schnittflaeche.
- `fixed-return-misses-with-linear-detuning`, falls der
  dritte B-Kopierfehler in beiden Armen groesser als eins ist,
  die nominale Formel bis $10^{-12}$ stimmt und alle
  Fluege und ausgefuehrten Kontakte ihre Energie-/Impulswerte
  bis $10^{-12}$ halten. Die beiden detunierten Fehler je Arm
  muessen entgegengesetzte Vorzeichen und Betraege groesser
  als $10^{-3}$ besitzen, die zentrale Differenz muss bis
  $2\cdot10^{-4}$ zur analytischen Ableitung passen.
  Andernfalls `inconclusive` oder technischer Stopp.
- [Runner](../../../../experiments/current/reference/fifo_clocked_carrier_return.py)
  und [Vorabtests](../../../../tests/test_fifo_clocked_carrier_return.py).
  Ein Aufruf, maximal 30 Sekunden, ein Thread, keine
  Nachstimmung oder Wiederholung. Dies ist ein Test der
  vorbereiteten Rueckkehr, keine Parametersuche nach Paarbindung.

## Ergebnis des registrierten Aufrufs

[Maschinenbericht](fifo_clocked_carrier_return_2026-12-23.json) zu
[2be386a](https://github.com/MemoryDynamics/Knoten/commit/2be386af143586423477fad748b6c8e3d5fe1313):
**fixed-return-misses-with-linear-detuning**. Auswertung vom
2026-12-24, ohne Wiederholung. Der naechste Schnitt gehoert B,
lange vor dem naechsten A-Schnitt bei $t=18.670719$.

| A-Arm | Zeit B3 | Traegerort | benoetigter Altort | Differenz |
| --- | ---: | ---: | ---: | ---: |
| positiv | 9.168922 | 10.643202 | 5.712389 | 4.930813 |
| negativ | 9.615348 | 11.310392 | 5.712389 | 5.598003 |

Das Verfehlen folgt schon ohne Rundungswerte: $2.8<\tau_s<3.4$
in beiden Armen. Also ist $2\pi+\tau_s<128/\sqrt{47}$ und
$e_{B3}>3\pi/4-2+5(2.8)/4-1-1/2=3\pi/4>1$.
Die maximale Abweichung von der nominalen Formel war kleiner
als $5\cdot10^{-16}$, die groesste protokollierte Bilanzabweichung
kleiner als $2\cdot10^{-15}$. Am verfehlten Ort wurde nicht geschrieben.

| A-Arm | Fehler B2 bei negativem Offset | bei positivem Offset | Ableitung analytisch | zentral numerisch |
| --- | ---: | ---: | ---: | ---: |
| positiv | -0.004368 | 0.004381 | 4.479678 | 4.479692 |
| negativ | -0.003911 | 0.003930 | 4.014257 | 4.014287 |

Beide Ableitungsfehler liegen unter $2.98\cdot10^{-5}$.
Der Impuls des alten Eintrags ist selbst dann relevant, wenn
der erste Orts-Write exakt bleibt: Er aendert die Schreibkosten,
damit die Flugzeit und so den Ort am zweiten Schnitt.

**Lernpunkt:** Die vorbereitete Uebergabe bleibt eine positive
Kontrolle fuer zwei B-Writes, setzt sich aber ohne Reset nicht
exakt fort; weder Lyapunov-Instabilitaet noch das Scheitern eines
toleranzbehafteten Transfers oder anderer Paarmechanismen folgt daraus.
