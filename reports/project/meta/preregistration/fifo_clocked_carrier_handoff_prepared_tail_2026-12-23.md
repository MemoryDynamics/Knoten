# Gate REF-CARRIER-HANDOFF-02: Eindeutig vorbereiteter B-Endimpuls

Praeregistrierung vom 2026-12-23. Der [erste Vertrag](fifo_clocked_carrier_handoff_2026-12-23.md#technischer-abschluss-des-ersten-aufrufs)
ist technisch unentschieden archiviert; er wird nicht wiederholt.
Dieser neue Vertrag aendert **genau eine Praeparationsgroesse**:
den aeltesten B-Slotimpuls von null auf $p_o=1/2$, in beiden
Armen gleich. Kein anderer Ortswert, Impuls, Rotor, Kopierport,
Flug, Messwert, Fehlergrenze oder Entscheidungszeitpunkt aendert sich.

Die A-seitigen Traegerimpulse bei B liegen bei $3/4$ und $5/4$.
Mit dem alten B-Kopfimpuls $p_B=3/2$ ist die Kostendifferenz
beider erster B-Writes
$(3/4-5/4)(1+p_o-p_B)$. Genau $p_o=1/2$ nullt sie. Beide
Kosten betragen dann $-11/32$, was mit dem schon vorher
festgelegten Rotorumfang und $E_{\rm Rotor,B}^+=27/32$
die Zeit bis zum zweiten B-Write exakt auf $\pi$ setzt.
Der alte Slot zaehlt zum Gesamtimpuls, besitzt aber in dieser
gesetzten Referenz keinen Kinetikterm. Daher gilt jetzt in
beiden Armen $P_{\rm ges}=4$ bei unveraendertem $E_{\rm ges}=165/32$.
Die A-Variation und die Gleichheit der beiden B-Praeparationen
bleiben erhalten. Das ist eine vorbereitete Refokussierung,
keine Folge, die aus den nativen Speicherdaten allgemein entsteht.

Die [urspruenglichen Kriterien](fifo_clocked_carrier_handoff_2026-12-23.md#entscheidung-vor-dem-aufruf)
gelten mitsamt dem korrigierten gemeinsamen Impuls. Insbesondere
muessen die Rotoren selbst die Ereigniszeiten $0,\pi,2\pi$
liefern, die drei Writes exakt sein, der interne B-Kontrast
nach Austausch beider alten B-Slots $\pi/2$ und der zur
A-Rueckkehr verfolgte Mehrimpuls $1/2$ betragen. Der
[Vorabtest](../../../../tests/test_fifo_clocked_carrier_handoff.py)
rechnet beide ersten B-Kosten mit exakten Bruechen nach, ohne
den Ereignislauf zu starten. Der vorhandene
[Runner](../../../../experiments/current/reference/fifo_clocked_carrier_handoff.py)
benoetigt fuer dieses Gate ausdruecklich `--prepared-tail`.
Ein Aufruf mit neuem Archiv, hoechstens 30 Sekunden, ein
Thread, keine nachtraegliche Neuabstimmung und keine Wiederholung.

Ein Pass liefert eine endliche, bilanzierte Positivkontrolle
fuer vollstaendig erneuertes B. Er ist **kein** Nachweis fuer
robuste Taktung, dauerhaft erneuertes A, ein selbstgebundenes
Paar, einen nativen FIFO-Knoten oder eine spaetere Quantisierung.

## Ergebnis des registrierten Aufrufs

**`balanced-reference-two-b-writes`.** Der einmalige Aufruf
vom 2026-12-23 verwendete den vorab gepushten Stand
`df58074c669a5c95aad8c02451a555345a031245`. Der
[Maschinenbericht](fifo_clocked_carrier_handoff_prepared_tail_2026-12-23.json)
enthaelt die Orts-, Impuls- und Rotorwerte aller Ereignisse.
Die Entscheidung wurde aus den gespeicherten Werten separat
rekonstruiert, ohne die Entwicklung zu wiederholen.

| Kontrolle | A-Variante $+$ | A-Variante $-$ |
| --- | ---: | ---: |
| Traegerimpuls beim ersten B-Write | $3/4$ | $5/4$ |
| Kosten des ersten B-Writes | $-11/32$ | $-11/32$ |
| Kosten des zweiten B-Writes | $-5/32$ | $3/32$ |
| B-Impuls nach dem zweiten Write | $-1/2$ | $-1/2$ |
| Abstand der zwei neuen B-Slots | $3\pi/4$ | $\pi/4$ |
| Mehrimpuls von A bei der Rueckkehr | $1/2$ | $1/2$ |

Die B-Anfangs- und Ankunftsdaten sind in den beiden Armen gleich,
einschliesslich Rotor. Ereigniszeiten $0,\pi,2\pi$ folgen ohne
Reset aus der Rotorentwicklung. Die Ortskopierfehler betragen
hoechstens $1.78\cdot10^{-15}$. Der archivierte maximale
Defekt der Gesamtenergie und des Gesamtimpulses ist jeweils
null in Ausgabepraezision. Beide alten B-Slots sind durch neue
Kopfpositionen ersetzt; der Kontrast $\pi/2$ liegt in ihrer
inneren Trennung, nicht in einer gemeinsamen Translation oder
einem verschiedenen abschliessenden B-Kopfimpuls.

**Lernpunkt:** Ein gemeinsamer Traeger kann in der gesetzten
Referenz einen A-Kontrast durch zwei korrekte B-Writes tragen
und einen Gegenanteil nach A zurueckfuehren. Ein gemeinsames
Write-/Impuls-/Energiebudget ist damit fuer einen endlichen
Fall nicht bloss behauptet, sondern geschlossen. Die
Vorbereitung der Rotor- und Federphasen sowie der passive
Impulsspeicher sind wesentliche Annahmen. A hat nur einmal
geschrieben. Bevor eine Paarbindung behauptet werden koennte,
muesste die Rueckkehr **beider** lokalen Schreibzustaende ohne
externe Nachpraeparation in einem offenen Fehlerfenster gezeigt
werden. Keine Folgerung fuer den nativen FIFO oder Gravitation/QM.
