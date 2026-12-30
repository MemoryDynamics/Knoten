# Gate REF-PAIR-INERTIA-01: Eine gemeinsame Einheit fuer zwei Speicher?

Praeregistrierung 2026-12-30. **Gesetzte Paarreferenz**, kein
Entstehen eines zweiten Knotens. Die Einzelprobe
[FIFO-INERTIA-01](fifo_critical_impulse_work_2026-12-30.md)
liefert eine Traegheit nur relativ zum Anschluss. Wir testen jetzt
die [langsame reziproke Bilanz](../../../reference/fifo_critical_collective_limit_2026-12-30.md)
fuer die vorhandene unveraenderte synchrone Paarregel. Einzige
Variation am festen ungleichen Paar ist die Richtung des
Fremdlesens (aus, nur B liest A, gegenseitig). Zwei Aufloesungen
derselben langsamen Bewegung, kein Fit und kein Scan.

## Vorhersage

Bei $H=3$ ist erstmals auch der kritische Altersfaktor $B_i$
typabhaengig. Verwende die 2D-Doppelkernform von L3 mit
$K(r)=e^{-r^2/2}-3.5 e^{-r^2/18}$, Delta-Ablage,
$w_{i\ell}=\alpha_i(1-\alpha_i)^\ell$, Alter $\ell=0,1,2$,
$\mu_{ki}=\sum_\ell w_{i\ell}\ell^k$ fuer $k=1,2$,
$W_i=\sum_\ell w_{i\ell}$ und $B_i=(\mu_{2i}+\mu_{1i})/(2\mu_{1i})$.
Jeweils $\eta_i=1/((11/18)\mu_{1i})$ fuer kritische Selbstantwort.
Kein frischer Zufall, keine Seeds, keine Bremse.

| Kopf | $\alpha_i$ | $W_i$ | $B_i$ | $m_i=B_i W_i$ |
|---|---:|---:|---:|---:|
| A | 1/2 | 7/8 | 5/4 | 35/32 |
| B | 1/4 | 37/64 | 13/10 | 481/640 |

Bei $n=256,1024$ Updates ist $\delta=1/n$, Endzeit $T=1$,
Kreuzparameter $\delta^2$. Beide Historien: Ort null und
alte Punkte $-\ell\delta V_0$, $V_0=(0,1/8)$, dann starre
Zentrenplatzierung gemaess API mit Abstand $(1,0)$. Damit sind
die geforderten Radien positiv und beide Koepfe bewegen sich
anfaenglich quer zur Verbindungsachse. Die API platziert **Zentren**,
nicht Koepfe; der kleine vertikale Kopfversatz wird nicht korrigiert.

Im langsamen Grenzfall sollten sich die horizontalen Geschwindigkeiten
entgegengesetzt entwickeln mit $-V_{Bx}/V_{Ax}\to700/481$.
Diese Zahl folgt aus den Gewichten, nicht aus gemessenen Bahnen.
Alternativen: Die Quellstaerke allein ($W_i$) entspraeche gleicher
Beschleunigung im gleichen Feld bei geforderter Gegenkraft;
die Einzelprobe $a_i=\alpha_i$ ergaebe $B_i/\alpha_i$.
Eine absolute Masseneinheit liefert das Paar nicht.

## Messung und Entscheidung

Alle Schritte speichern. Ausschliesslich aus den Kopfwerten:
$V_s=(x_s-x_{s-1})/\delta$ fuer $1\le s\le n$, Start $V_0$ wie oben.
Bei nicht endlichen Werten oder Komponentenfehler ueber $10^{-10}$
in einer der folgenden Kontrollen technischer Abbruch: identische
Startorte ueber die Arme, konstantes x beider Koepfe bei Kanal aus,
identische A-Bahn bei Kanal aus und einseitigem Lesen.

Fuer jede Gewichtung $m$ sei der Impulsfehler

$$
D(m)=\frac{\max_s\|\sum_i m_i(V_{i,s}-V_0)\|}
{\max_s\sum_i m_i|V_{ix,s}|}.
$$

Im gegenseitigen Arm bezeichne $D_*=D(BW)$, $D_W=D(W)$,
$D_\alpha=D(B/\alpha)$. Im einseitigen Arm $D_1=D(BW)$.
Im gegenseitigen Arm ausserdem $U_s=W_AW_B K(\|x_{A,s}-x_{B,s}\|)$,
$E_s=U_s+\sum_i B_iW_i\|V_{i,s}\|^2/2$ und
$D_E=\max_s|E_s-E_0|/\max_s|U_s-U_0|$.
Dies prueft die angenaeherte Erhaltung der **Grenzenergie** am
endlichen Update, nicht eine exakte Energiefunktion des Speichers.

Entscheidung in Reihenfolge, Erwartung **separated**:

1. Bei einer Aufloesung am Ende $-V_{Ax}$ oder $V_{Bx}$ im
   gegenseitigen Arm oder $V_{Bx}$ im einseitigen Arm unter 0.03:
   **weak-transfer**. Ohne Potentialvariation bei sonst gueltigem
   Signal technische Unauswertbarkeit.
2. Fein $D_*>0.005$ oder $D_E>0.02$: **balance-miss**.
3. Fein $D_\alpha<0.35$, $D_W<0.012$ oder $D_1<0.95$:
   **not-separated**. Bei idealem Grenzausgleich erwarten wir
   $D_W=|B_A-B_B|/(B_A+B_B)\simeq0.0196$ und
   $D_\alpha=|\alpha_AW_A-\alpha_BW_B|/(\alpha_AW_A+\alpha_BW_B)
   \simeq0.503$. Der Unterschied der Altersfaktoren ist klein,
   deshalb die schaerfere Kontrolle gegen $W$.
4. Fuer $D_*,D_E$ jeweils grober Fehler ueber $10^{-10}$ und
   feiner Fehler hoechstens halb so gross, sonst **inconclusive**.
5. Sonst **separated**. Dann den Einfluss unterschiedlich vieler
   Quellen getrennt von einer blossen Aenderung der Gesamtstaerke
   untersuchen. Bei Abweichung zuerst endliche Alters- und
   Schrittfehler der Paarregel isolieren, keine neuen Gewichte suchen.

[Programm](../../../../experiments/current/reference/fifo_critical_pair_balance.py),
[Vorabtests](../../../../tests/test_fifo_critical_pair_balance.py).
Kernbasis `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, lokales
[Paarsystem](../../../../src/emergenz_knoten/reciprocal_nodes.py)
ohne JIT, ein Aufruf, ein CPU-Thread, maximal 60 Sekunden,
$3(256+1024)=3840$ Paarupdates, keine Wiederholung.
JSON mit Kennzahlen, NPY mit Bloecken 256 und 1024:
Zeit inklusive Anfang, Arm (aus, einseitig, gegenseitig),
Kopf (A, B), Koordinate (x, y).
