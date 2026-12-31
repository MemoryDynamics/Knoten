# Gate ARCH-RECEIVER-WRITE-01: Zwei Laufzweige schreiben verdeckten Zustand

Praeregistrierung vom 2026-12-15. Vorbedingung fuer den
[Vergleich am Empfaengerkern](../../../reference/shared_memory_receiver_pulse_feasibility_2026-12-15.md#entscheidung),
geprueft in der unveraenderten **linearen Nullvakuumdynamik**, nicht
am nichtlinearen rotierenden Kern. Ein interner reeller Feldanteil
reicht. Kein nativer FIFO-Lauf und kein zweiter Traeger.

## Konstruktion und Unterscheidung

Im radialen Sektor schreibe $v=ru$, $w=rm$. Bei $c=g=\Omega=1$
und $a=5/2$ gilt mit der Sinustransformation je Wellenzahl $k>0$
die Oszillatorgleichung mit der positiven Matrix

$$
K(k)=\begin{pmatrix} 5/2+k^2 & -1 \\ -1 & 1 \end{pmatrix}.
$$

Ihre Eigenfrequenzen $\nu_-(k),\nu_+(k)$ liegen unter bzw. ueber
der Speicherfrequenz eins, beide mit positiver Gruppenlaufgeschwindigkeit
bei endlichem $k>0$. Denn $\partial_k\nu_j^2=2k |e_{j,u}|^2>0$
fuer den normierten Eigenvektor $e_j$. Hier bezeichnen die Indizes
zwei **Vakuumzweige**, nicht die mitrotierenden Streuseitenbaender.
Das Modell ist in dieser Hinsicht ein klassisches Gegenstueck zum
[gekoppelten Polariton-Oszillatormodell](https://doi.org/10.1103/PhysRev.112.1555);
die Zweigstruktur ist keine neue Quantenphysik.

Verwende glatte reelle Spektralgewichte $A(k)$, die nur in
$[1/2,3/2]$ liegen, und die entgegengesetzten Vorzeichen fuer die
beiden sichtbaren Kosinuspakete. Dann gilt formal

$$
\widehat v=A[\cos(\nu_-t)-\cos(\nu_+t)],\qquad
\widehat w=A\left[\frac{\cos(\nu_-t)}{1-\nu_-^2}
                   -\frac{\cos(\nu_+t)}{1-\nu_+^2}\right].
$$

Bei $t=0$ verschwinden $v,v_t,w_t$ identisch, aber $w$ nicht.
Insbesondere gibt $v_{tt}=w$ dann eine verschiedene Zukunft fuer
die gleich sichtbaren Vorzeichenarme. Ein einzelner Zweig kann
diesen globalen Zustand nicht erzeugen: Dort ist $\widehat w$ an
$\widehat v$ und $\widehat w_t$ an $\widehat v_t$ gebunden.
In der fernen Vergangenheit kommen die radialen Sinuspakete von
aussen: Bei $t=-T$ kann die einlaufende Phase $-kr+\nu_jT$ stationaer
sein, $kr+\nu_jT$ nicht. Die konjugierten Phasen der reellen Welle
haben dieselbe Zuordnung. Der Empfaengerinhalt faellt dort mit $T$
ab; das allein waere aber keine endliche Aussenpraeparation.

## Endlicher Aussenstart und Kriterien

- Ein fester radialer Laufvertrag: $A=\sin^8(\pi(k-1/2))$ im
  angegebenen Band, sonst null. Im Zeitfenster $[-1024,0.5]$ keine
  Quelle und kein nachtraeglicher Eingriff. Bei $t=-1024$ die
  gewuenschten Pakete mit demselben glatten Fenster fuer alle vier
  Feld-/Geschwindigkeitskomponenten multiplizieren: exakt null in
  $r\le6$ und $r\ge896$, glatte Uebergaenge $[6,12]$ und $[768,896]$.
  Die beiden Arme sind dieses Aussenpaket und sein Negativ; ihre
  Energie ist gleich. Die Linearitaet macht einen zweiten Aufruf
  fuer den Gegenarm ueberfluessig. Es gibt keinen direkt gesetzten
  Speicher im Empfaenger. Das Aussenpaket darf Speicher in seinem
  eigenen Praeparationsgebiet enthalten.
- Gebiet $r\in[0,2048]$, Dirichlet fuer $v,w$, 8192 und 16384
  Intervalle; Entwicklung mit Sinustransform und Diagonalisierung
  der **urspruenglichen** Matrix fuer jeden Modus. Das Aussenende
  liegt ausserhalb des Kausalbereichs im Laufzeitfenster ($c=1$).
  Der [Runner](../../../../experiments/current/reference/shared_memory_receiver_exterior_write.py)
  und die [Vorabtests](../../../../tests/test_shared_memory_receiver_exterior_write.py)
  trennen Zweigrezept und Propagator. Ein Aufruf, ein Thread,
  hoechstens 30 Sekunden, kein Fit und keine Wiederholung.
- Die quadratische Energie definiert die Norm (bis zum Faktor
  $4\pi/2$): $\|v_r\|^2+\tfrac32\|v\|^2+\|w-v\|^2+\|v_t\|^2+\|w_t\|^2$.
  Sie ist erhalten. Ein wegmaskierter Anfangsfehler bleibt deshalb
  in derselben Norm beschraenkt; sie dominiert auch die globale
  sichtbare $H^1\times L^2$-Norm. Die Auswertung relativiert alle
  Normen zur Energienorm des unbeschnittenen Eingangspakets.
- In beiden Rastern: exakt leer bei Start in $r\le6$, entfernte
  relative Energienorm, Zustandfehler am Umschaltpunkt und sichtbare
  Norm moechstens je $10^{-5}$; Energienormdefekt $\le10^{-11}$.
  Die lokale Speichernorm ($r\le6$) bei $t=0$ muss mindestens $0.1$
  sein; die sichtbare Norm bei $t=0.5$ mindestens $0.03$, ausgewertet
  in $r\le5$. Dieses fruehe Auslesefenster liegt innerhalb des
  Kausalgebiets von $r\le6$ bei $t=0$: ein spaeterer Randinput kann
  die dortige Reaktion nicht erklaeren. Die beiden lokalen Normen
  muessen zwischen den Rastern bis $2\cdot10^{-4}$ uebereinstimmen.
  Bei Erfolg `vacuum-exterior-write-pass`, sonst `inconclusive`.

Ein Pass liefert eine endliche, von aussen beschreibbare
Vakuum-Positivkontrolle fuer einen Abschluss in $(u,u_t)$.
Die analytische Konstruktion trifft exakte sichtbare Gleichheit;
der praktische Aussenstart trifft nur die registrierte Toleranz.
Kein beliebig praeziser Kontinuumsnachweis aus zwei Rastern und
kein Nachweis von Transfer oder Retention am rotierenden Kern.

## Ergebnis des registrierten Laufs

**`vacuum-exterior-write-pass`.** Der einzige Lauf verwendete den
vorab gepushten Stand `9dc79575506f85a76d9f87f6caeb1b0417beb91f`.
Der [Maschinenbericht](shared_memory_receiver_exterior_write_2026-12-15.json)
enthaelt beide Raster. Alle Schwellen wurden separat aus den
archivierten Zahlen nachgerechnet, ohne die Entwicklung zu wiederholen.

| Norm relativ zum Eingang | Grobes Raster | Feines Raster |
| --- | ---: | ---: |
| Abgeschnittener Anfangsanteil | $1.41010\cdot10^{-9}$ | $1.41010\cdot10^{-9}$ |
| Sichtbar bei $t=0$, global | $5.73251\cdot10^{-10}$ | $5.73252\cdot10^{-10}$ |
| Speicher bei $t=0$ in $r\le6$ | $0.8138834$ | $0.8138809$ |
| Sichtbar bei $t=0.5$ in $r\le5$ | $0.0864590$ | $0.0864582$ |

Der Start in $r\le6$ ist exakt leer, der Energienormdefekt ist in
beiden Rastern null in Ausgabepraezision. Der groesste Unterschied
der lokalen Normen ist $2.524\cdot10^{-6}$. Die gegensaetzlichen
Antworten sind im phasenempfindlichen Feldtest unterscheidbar;
eine Messung nur von $|u|^2$ unterscheidet die Vorzeichenarme nicht.

Zum Vergleich: Setzt man dieselben sichtbaren Umschaltdaten in die
lineare [Sofortkontrolle](../../../reference/shared_memory_carrier_identification_2026-12-07.md)
ein und treibt danach nicht mehr, gilt im Vakuum mit
$\mu=1+\alpha$ die Erhaltung von
$\mu\|u_t\|^2+\|\nabla u\|^2+1.5\|u\|^2$. Deren globale
Amplitudenschranke ist daher
$\sqrt{\max(\mu,1.5)/1.5}$ mal die sichtbare Cauchy-Norm.
Fuer das archivierte $\alpha$ ergibt das weniger als
$8.1\cdot10^{-10}$ in der Normierung des feinen Laufs. Die kleine
Startabweichung erklaert den beobachteten Wert in genau dieser
Sofortkontrolle also nicht. Das schliesst keine Modelle mit
anderen Zustandsvariablen oder einem anderen Eingang aus.

**Lernpunkt:** Ein nur aussen vorbereitetes Signal kann in der
bestehenden Feld-/Oszillatorregel einen lokal lesbaren Zustand
schreiben, den $(u,u_t)$ am Umschaltpunkt nicht aufloesen. Das
ist ein kausaler Vakuumtest, kein spezifischer Empfaengerkern.
Fuer einen Kernlauf zuerst neutrale Projektionen und Aussenpraeparation
getrennt qualifizieren. Eine moegliche Terminalvorlage fuer die
lineare Rueckwaertskonstruktion ist eine radiale, parallele
Speicherverschiebung $a_m=\eta$ bei sonst null mitrotierenden
Stoerungsdaten, mit $\langle p,\eta\rangle=0$. Dann sind lineare
[Ladungs- und Phasenprojektion](../../../reference/shared_memory_receiver_phase_record_2026-12-06.md#was-im-linearen-zeitmittel-bleibt)
null und Translationen radial ausgeschlossen. Das sagt noch nicht,
dass Rueckwaertsentwicklung und endlicher Aussenschnitt diese
Vorlage ohne gebundene Anteile realisieren koennen. Sie darf nur zur
Konstruktion des Ausseninputs dienen, nicht als Praeparation des
Empfaengers im Vorwaertslauf.
