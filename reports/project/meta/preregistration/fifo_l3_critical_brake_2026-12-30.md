# Gate FIFO-BRAKE-02: Verschwindende Leistung, unendliche Bremsarbeit?

Praeregistrierung 2026-12-30. Weiterhin eine **klassische
Lastreferenz** ohne frischen Zufall. Gegenueber
[FIFO-BRAKE-01](fifo_l3_brake_2026-12-28.md) aendert sich nur die
Last. Wir starten wieder mit den acht urspruenglichen Kreisverlaeufen,
nicht mit den dort erreichten gerichteten Historien.

**Claim.** An der exakten Lastgrenze $G=1$ gibt es einen Bereich,
in dem die Geschwindigkeit gegen null geht, die Richtung sich
stabilisiert und die gesamte aufgenommene Arbeit trotzdem
logarithmisch divergiert. Das Entfernungsquadrat waechst dabei
asymptotisch linear, ohne Brownsche Bewegung. Die acht Bahnen
sollen diesen Bereich numerisch erreichen und eine Vorhersage
ueber das zweite halbe Beobachtungsfenster bestehen.

## Ausgangslage

Es gelten die Kopplung, Gewichte und Konventionen des
[Vorgaengers](fifo_l3_brake_2026-12-28.md#anschluss-und-vergleich):
$H=2400$, $\alpha=0.005$, $w_a=\alpha(1-\alpha)^a$, $\eta=0.075$,
$\mu_j=\sum_{a=1}^{H-1}a^j w_a$, $\kappa=11/18$,
$c(r)=\exp(-r^2/2)-(7/18)\exp(-r^2/18)$.
Die Last ist $f_n=-\gamma_c v_n$ mit
$\gamma_c=(\eta\kappa\mu_1-1)/\alpha>0$, also
$\eta_*=\eta/(1+\alpha\gamma_c)=1/(\kappa\mu_1)$.
Ohne neuen Zufall gilt exakt

$$
v_n=x_{n+1}-x_n=\eta_*\sum_{a=1}^{H-1}w_a c(\|d_{a,n}\|)d_{a,n},
\qquad d_{a,n}=\sum_{j=1}^a v_{n-j}.
$$

Zulaessiger Bereich: Alle $m=H-1$ vergangenen Schritte haben fuer
eine feste Einheitsachse $e$ positive Projektion $p=e\cdot v>0$,
$\|v-pe\|\le0.1p$ und $\|v\|\le0.68/H$. Es gibt **keine**
positive untere Geschwindigkeitsschwelle. Alle erreichten
Abstaende sind kleiner als 0.68, somit $c>0$ und die neuen
Schritte bleiben im Richtungskegel. Die Maximallaenge kann
wegen $G=1$ nicht zunehmen. Sie geht gegen null nach dem
[Restterm fuer Alter eins](fifo_l3_cyclic_work_2026-12-28.md#folgerung-fuer-gekoppelte-koepfe),
angewandt auf die effektive Regel **ohne** weitere Kraft.
Diese Aussage allein entscheidet die Summierbarkeit nicht.

## Langzeitsatz im angegebenen Bereich

Die Gewichtsprojektion stammt aus der
[kritischen Transportrechnung von Paper I](../../../../paper/paper_i/research/critical_memory_cutoff_2026-12-07.md).
Hier betrachten wir stattdessen einen festen endlichen FIFO,
den gemischten Kernel und einen deterministischen Grenzfall.
Setze

$$
q_j=\frac{\sum_{a=j}^m w_a}{\mu_1},\quad
b_j=\sum_{k=j}^m q_k,\quad B=\sum_{j=1}^m b_j
=\frac{\mu_2+\mu_1}{2\mu_1},\quad
Z_n=B^{-1}\sum_{j=1}^m b_j v_{n-j}.
$$

Mit $E_n=\eta_*\sum_a w_a(\kappa-c(\|d_{a,n}\|))d_{a,n}$
gilt durch Umsortieren und Teleskopieren

$$
v_n=\sum_{j=1}^m q_j v_{n-j}-E_n,\qquad
Z_{n+1}=Z_n-E_n/B.
$$

**1. Gemeinsamer langsamer Anteil.** Mit $r_n=\|Z_n\|$ gilt
$r_n>0$ und jede der $m$ Schrittlaengen ist $O(r_n)$:
alle Projektionen sind positiv und das kleinste der endlich
vielen Gewichte $b_j/B$ ist strikt positiv. Die Konstanten sind
nicht gleichmaessig in $H$. Da $r_n\to0$ und
$c(r)=\kappa-(155/324)r^2+O(r^4)$, ist $E_n=O(r_n^3)$
und $r_{n+1}/r_n\to1$.

Der lineare Teil auf den $m$ Schritten hat als erste Zeile
die positiven $q_j$ mit Summe eins, dahinter die Verschiebung.
Seine $m$-te Potenz hat nur positive Eintraege. Deshalb
kontrahiert sie den Durchmesser der Schrittmenge mit festem
Faktor $\rho<1$: Ziehe in jeder Zeile denselben positiven
Mindestanteil einer gemeinsamen Spalte ab. Die restliche
Masse bildet je eine skalierte konvexe Kombination.
Fuer den Durchmesser $D_n$ gilt daher

$$
D_{n+m}\le\rho D_n+O(r_n^3).
$$

Die endlich vielen Stoerungen bleiben wegen des Quotientenlimits
in dieser Ordnung. Division durch $r_{n+m}^3$ ergibt fuer jede
Restklasse schliesslich einen Kontraktionsfaktor kleiner eins
und ein beschraenktes Zusatzglied. Somit $D_n=O(r_n^3)$,
also $v_{n-j}=Z_n+O(r_n^3)$ fuer alle $j$, auch fuer den
neuen Schritt nach der obigen Rekursion.

**2. Koeffizient und Richtung.** Aus $d_{a,n}=aZ_n+O(r_n^3)$
und der kubischen Entwicklung folgt

$$
Z_{n+1}=Z_n-Kr_n^2 Z_n+O(r_n^5),\qquad
K=\frac{155}{324}\frac{\mu_3}{\kappa\mu_1 B}>0 .
$$

Also ist $r_{n+1}^{-2}-r_n^{-2}=2K+O(r_n^2)$, zuerst
$r_n^{-2}\sim2Kn$ und durch Summieren nochmals genauer
$r_n^{-2}=2Kn+O(\log n)$. Die normierte Richtung aendert
sich je Schritt nur um $O(r_n^4)$, da das kubische Glied
parallel ist. Sie konvergiert mit Rest $O(1/n)$ gegen einen
Einheitsvektor $e_\infty$. Damit

$$
v_n=\frac{e_\infty}{\sqrt{2Kn}}+
O\!\left(\frac{\log n}{n^{3/2}}\right),\qquad
x_n=\sqrt{\frac{2n}{K}}\,e_\infty+O(1).
$$

**3. Energiefrage.** Aufsummieren der quadratischen Schritte gibt

$$
W_N=\gamma_c\sum_{n=0}^{N-1}\|v_n\|^2
=\frac{\gamma_c}{2K}\log N+C+O((\log N)/N).
$$

Pro Verdopplung der Zeit bleibt asymptotisch ein konstanter
Betrag. Das widerspricht der Passivitaet der effektiven Regel
nicht: Der Arbeitsausgang ist die Last des urspruenglich
**aktiven** Kopfes. Aus dem effektiven Gain darf man nicht
nochmals dieselbe Last abziehen. Bei $G<1$ ist die Summe dagegen
endlich, da die Schrittmaxima blockweise geometrisch fallen.

**4. Zufallskontrolle.** Aus $\|x_n-x_0\|^2/n\to2/K$ folgt
kein Diffusionsgesetz. Sogar eine zufaellige gemeinsame Drehung
der ganzen Bahn erzeugt bei isotropem Winkel ein verschwindendes
Ensemblemittel der Verschiebung und dieselbe lineare mittlere
Quadratverschiebung. Aber die Chorden von $n$ bis $2n$ und
von $2n$ bis $3n$ werden parallel und in der zweiten Zeitspanne
kuerzer. Nichtueberlappende Brownsche Inkremente waeren unabhaengig.
Keine Identifikation einer Quantendynamik.

## Einmalige numerische Gegenprobe

- [Programm](../../../../experiments/current/reference/fifo_l3_critical_brake.py),
  [Vorabtests](../../../../tests/test_fifo_l3_critical_brake.py).
  Stand Praeregistrierungscommit; src unveraendert gegen
  9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef. [Archiv](fifo_l3_switch_off_2026-12-27.npy)
  SHA-256 68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938,
  stiller Arm, alle acht Fenster 2400 bis 4799 inklusive
  (403000 bis 403003 und 607000 bis 607003). Gleiche
  unveraenderte native Aktualisierung wie im Vergleich mit $G=1.01$,
  nur $G=1$; kein Weg, keine Nachregelung, keine Innovationen.
  Kontrolle des kritischen Gains gegen die geschlossene
  Momentenformel auf $10^{-13}$ vor der ersten Bewegung.
- Je Spur zehn Fenster, $T=5H=12000$. Schreibe $s_j$ fuer die
  Laenge des $j$-ten neuen Schritts, ab eins. Mit $K\approx933.079$
  und $\gamma_c\approx1624.025$ ergibt die fuehrende Ordnung,
  verankert an einem einzigen Messwert $s_T$, die Prognose

$$
Q=\frac{s_{2T}^{-2}-s_T^{-2}}{2KT}\approx1,\qquad
\widehat W_{T:2T}=\frac{\gamma_c}{2K}\log(1+2KT s_T^2).
$$

- **critical-tail** nur bei allen acht Endhistorien strikt im
  angegebenen Bereich (Achse: normierte Sehne ueber die letzten
  $H$ Orte), $0.90\le Q\le1.10$, relativer Fehler der
  vorausgesagten Arbeit fuer Schritte $T+1$ bis $2T$ hoechstens
  5 Prozent bezogen auf die Prognose und Kosinus der beiden
  Blockverschiebungen aus Fenster 5 und 10 mindestens 0.995.
  Keine angepasste Anfangszeit. Die Toleranzen sind operative
  Tests, keine aus dem asymptotischen Rest abgeleiteten Garantien.
- Bei nicht nachgewiesenem Eintritt mindestens einer Spur
  **entry-unresolved**. Bei vollstaendigem Eintritt, aber verfehlter
  Prognose **finite-window-miss**; dann die asymptotische Formel
  nicht als endliche quantitative Vorhersage verwenden. Bei
  Erfolg abklingende Leistung, Gesamtarbeit und Transport trennen.
- Ein Aufruf, maximal 300 Sekunden, ein CPU-Thread, 192000
  Schritte. Keine Wiederholung oder Parametersuche. Technische
  Fehler ohne Urteil. Rohachsen Seed, Schritt, x/y. Numerischer
  Eintritt ist kein Intervallbeweis der Integration. Der Satz
  verlangt exakte kritische Normierung; ein noch so kleiner
  konstanter Gainfehler darf fuer die unendliche Fortsetzung
  nicht stillschweigend ignoriert werden.

## Ergebnis des registrierten Aufrufs

**critical-tail.** Ein regulaerer Aufruf auf
[615e294](https://github.com/MemoryDynamics/Knoten/commit/615e294dd39c0c4ae48adf143ff7c74644f0182c).
Alle acht Verlaeufe bestehen Eintritt und Prognose (4/4 je
Startgruppe). [Maschinenbericht](fifo_l3_critical_brake_2026-12-30.json),
[alle Positionen](fifo_l3_critical_brake_2026-12-30.npy),
[unabhaengige Nachrechnung und exakte Kegelpruefung](../../../../tests/test_fifo_l3_brake_archive.py).

| Groesse | Vorgabe | Beobachtung auf allen acht Spuren |
|---|---:|---:|
| Inverse Geschwindigkeitsquadrate, normierte Steigung $Q$ | 0.90 bis 1.10 | 1.008485 gerundet |
| Lastarbeit der Schritte 12001 bis 24000 | Prognose 0.458558 | 0.457590 gerundet |
| Relativer Betrag des Prognosefehlers | bis 5 Prozent | unter 0.212 Prozent |
| Richtungskosinus der Fenster 5 und 10 | mindestens 0.995 | ueber 0.999999 |

![Drei Laststaerken ab derselben archivierten L3-Kreisbahn, Strecke und Bremsarbeit je Fenster](fifo_l3_brakes_2026-12-30.png)

Erste Archivspur (403000), nachtraegliche Darstellung beider
Lasttests aus den [gespeicherten Ortsreihen](../../../../experiments/current/reference/fifo_l3_brake_figure.py).
Der letzte Ort vor Lastbeginn ist der Ursprung, die letzte
eingehende Schrittsehne die horizontale Achse. Die vertikale
Achse ist zum Kreismittelpunkt orientiert. Die beiden langen
Bahnen liegen anfangs fast aufeinander. Bei $G=0.5$ enden die
Daten nach zwei Fenstern, es wurde nichts fortgeschrieben.

Die archivierten Endfenster bestehen dieselben ganzzahligen
Richtungs- und Obergrenzentests wie bei
[FIFO-BRAKE-01](fifo_l3_brake_2026-12-28.md#ergebnis-des-registrierten-aufrufs),
ohne dessen positive Mindestgeschwindigkeit. Bei Fortsetzung
mit der **exakt kritischen** Gleichung gilt ab diesen Zustaenden
$W_{2N}-W_N\to0.603212$ (gerundet). Dieser asymptotische Wert
ist nicht die Prognose fuer $N=12000$; dort wurde die endliche
Schrittweite beruecksichtigt. Die endlichen Daten beweisen keine
unendliche Arbeitsabgabe des Gleitkommaprogramms.

**Gelernt:** Selbst bei abklingender Bewegung ist eine endliche
Arbeitsquelle im ungebremsten FIFO nicht gesichert. Lineares
Wachstum des Entfernungsquadrats waere hier mit gerichteter,
deterministischer Bewegung vereinbar. Weder Brownscher Transport
noch eine Quantenregel noch eine physikalische Energiereserve
folgen daraus.
