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
