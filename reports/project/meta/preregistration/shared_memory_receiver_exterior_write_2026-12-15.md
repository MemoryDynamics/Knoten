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
