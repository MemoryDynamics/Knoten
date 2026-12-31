# Die kritische Kopfantwort: Wann passen Impuls und Arbeit zusammen?

Stand 2026-12-30. Analytischer Anschluss nach Kuration der vier
Auslese- und Lasttests. **Keine neue Zielsimulation.** Die
[Bewegung ohne aeussere Kraft](../project/meta/preregistration/fifo_l3_critical_brake_2026-12-30.md)
identifiziert keinen Massenwert. Bei einem **festgelegten**
Anschluss sehen dagegen zwei getrennte Versuche denselben
Traegheitsfaktor: ein Impuls und der Arbeitsbedarf fuer eine
kleine gleichfoermige Anfangsgeschwindigkeit. Der zweite Befund
ist in fuehrender Ordnung unabhaengig von der Wahl eines passiven
Zustandsvorrats.

## Regel und Einheiten

Endliches $H\ge2$, gefuellte konsistente Historie, kein frischer
Zufall, Altersmomente $\mu_k=\sum_{j=1}^{H-1} j^k w_j$ mit
nichtnegativen Gewichten und $\mu_1>0$. Wie im
[Passivitaetstest](../project/meta/preregistration/fifo_l3_cyclic_work_2026-12-28.md)
gilt $|c(r)|\le\kappa=c(0)>0$, zusaetzlich
$c(r)=\kappa+O(r^2)$ nahe null. Die Probe $f_n$ erzeuge den
Schrittbeitrag $a f_n$, $a>0$, mit zugefuehrter Arbeit
$f_n\cdot v_n$. Ein Zeitschritt ist die Zeiteinheit. Bei
kritischem Gain ist die von aussen angesprochene Regel

$$
v_n=x_{n+1}-x_n=\frac{1}{\kappa\mu_1}
\sum_{j=1}^{H-1} w_j c(\|d_{j,n}\|)d_{j,n}+a f_n,\qquad
d_{j,n}=x_n-x_{n-j}.
$$

Zwei **alternative** Realisierungen haben exakt dieselbe
kraftfreie Bahn bei gleicher Anfangshistorie:

- A: Kritische Memory-Kopplung direkt einstellen, $a_A=\alpha$.
- B: Die urspruengliche L3-Kopplung behalten, die kritische
  Bremse und die Probe gemeinsam anschliessen. Durch Aufloesen
  von $v_n=v_n^{\rm aktiv}+\alpha(f_n-\gamma_c v_n)$ erhaelt
  man $a_B=\alpha/(1+\alpha\gamma_c)$. Im Folgenden wird B als
  **Gesamtsystem aus aktivem Kopf und Bremse** an der zusaetzlichen
  Probe betrachtet. Seine Passivitaet an dieser Probe bilanziert
  nicht die interne Versorgung der Bremse.

## 1. Antwort auf einen einzelnen Kraftimpuls

Setze $m=H-1$ und wie in der
[kritischen Projektion](../../paper/paper_i/research/critical_memory_cutoff_2026-12-07.md)

$$
q_j=\frac{\sum_{k=j}^m w_k}{\mu_1},\quad
b_j=\sum_{k=j}^m q_k,\quad B=\sum_{j=1}^m b_j
=\frac{\mu_2+\mu_1}{2\mu_1},\qquad
Z_n=\frac{1}{B}\sum_{j=1}^m b_j v_{n-j}.
$$

$Z$ ist eine normierte Projektion alter Schritte, nicht die
momentane Kopfgeschwindigkeit. Schreibe
$E_n=\sum_{j=1}^m w_j[\kappa-c(\|d_{j,n}\|)]d_{j,n}/(\kappa\mu_1)$.
Einsetzen in die Schieberegel liefert exakt

$$
v_n=\sum_j q_j v_{n-j}-E_n+a f_n,\qquad
M(Z_{n+1}-Z_n)=f_n-E_n/a,\qquad M=B/a.
$$

Fuer zwei Eingaben bei gleicher Vorgeschichte faellt der
nichtlineare Rest aus der Differenz des ersten Schritts heraus.
Der Koeffizient in der **projizierten** Antwort ist also $1/M$.
Die unmittelbare Antwort des Kopfes ist dagegen $a$.
Die Normierung von $Z$ ist so gewaehlt, dass fuer gleichfoermige
Historien $Z$ deren Geschwindigkeit ist.

## 2. Wie viel Arbeit braucht dieselbe Bewegung?

Der [Vorrat aus dem Zyklustest](../project/meta/preregistration/fifo_l3_cyclic_work_2026-12-28.md#kraftanschluss-und-satz)
bei kritischem Gain und Kraftfaktor $a$ lautet

$$
S_n=\frac{1}{2a}\sum_j b_j\|v_{n-j}\|^2
=\frac M2\|Z_n\|^2+
\frac{1}{2a}\sum_j b_j\|v_{n-j}-Z_n\|^2 .
$$

Die zweite Summe ist die Abweichung von gleichfoermiger
Bewegung, nicht eine neue Teilcheneigenschaft. Direktes
Ausmultiplizieren liefert die **exakte** Differenz

$$
f_n\cdot v_n-\Delta S_n=
\frac1{2a}\sum_j q_j\|v_n-v_{n-j}\|^2+
\frac{E_n\cdot v_n}{a}.
$$

Das letzte Glied kann negativ sein; die **Summe** ist
nichtnegativ nach der Produktschranke des Passivitaetstests.

**Staerkere Aussage.** Sei $T$ irgendeine endliche Funktion
des vorhandenen Zustands, die fuer alle aufgepraegten Kraefte
$\Delta T\le f_n\cdot v_n$ erfuellt. Bezeichne mit $Y_0$ den
vollen Speicher in Ruhe und mit $Y_\delta$ den vollen Speicher
gleichfoermiger Schritte $\delta V$, **beide am gleichen Kopfpunkt**,
also mit Marken $x-j\delta V$. Fuer festes $V$, $H$ und
$\delta\downarrow0$ gilt

$$
T(Y_\delta)-T(Y_0)=\tfrac12 M\delta^2\|V\|^2+O(\delta^3).
$$

Die Idee ist die Einschliessung zwischen Aufwand und rueckgewinnbarer
Arbeit, vgl. [Willems (1972)](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/1972.1.pdf).
Hier genuegen zwei konkrete Bewegungen, keine Optimierung.

**Konstruktion.** Setze $N=\lceil1/\delta\rceil\ge2$,
$t_j=j/N$ und

$$
r_j=t_j-C_N t_j(1-t_j),\qquad
C_N=\frac{6N((N+1)/2+m)}{N^2-1},\qquad 1\le j\le N.
$$

Starte bei $Y_0$ und verlange nacheinander die Schritte
$\delta r_j V$, dann $m$ Schritte $\delta V$. Die Kraft ist
dazu durch die Regel eindeutig bestimmt. Wegen
$\sum_j t_j(1-t_j)=(N^2-1)/(6N)$ gilt $\sum r_j=-m$.
Der Kopf kehrt zum Startort zurueck und die Schlussmarken
sind genau $Y_\delta$. Zur Entladung von $Y_\delta$ aus
dieselbe Schrittliste in umgekehrter **Reihenfolge** anwenden
(nicht negieren), dann $m$ Nullschritte. Auch jetzt ist
die Gesamtsumme null und der Endzustand exakt $Y_0$.

Auf beiden Wegen sind alle Schritte $O(\delta)$, Differenzen
zwischen Nachbarn einschliesslich der Uebergaenge $O(\delta^2)$.
Somit $E_n=O(\delta^3)$ und beide Terme der Arbeitsdifferenz
sind einzeln $O(\delta^4)$ pro Schritt. Aufsummiert ist das
$O(\delta^3)$. Die zwei Arbeiten sind also
$\pm M\delta^2\|V\|^2/2+O(\delta^3)$. Die eine begrenzt
$T(Y_\delta)-T(Y_0)$ von oben, das Negative der anderen von
unten. Weder Glattheit noch Translationsinvarianz von $T$ ist
dafuer noetig. Die Annahme beliebiger kontrollierbarer
Kopfkraefte ist hingegen wesentlich.

## 3. Bewegt sich auch der Kopf wie eine traege Masse?

Nur als langsamer Grenzfall. Sei $f_n=\delta^2 F(n\delta,x_n)$
mit beschraenktem Lipschitz-stetigem $F$ und anfangs gleichfoermigen
Schritten $\delta V_0$. Dann konvergieren $x_n$ und $Z_n/\delta$
auf festen Intervallen der Zeit $t=n\delta$ gegen

$$
\dot X=V,\qquad M\dot V=F(t,X).
$$

Tatsaechlich wachsen die maximalen Schrittweiten pro Schritt
hoechstens um $a\delta^2\sup\|F\|$, da die lineare Gewichtsmasse
eins ist und $|c|\le\kappa$. Fuer $n\delta$ beschraenkt sind
alle Schritte also $O(\delta)$ und $E_n=O(\delta^3)$.
Die vergangene Schrittmenge hat Durchmesser $O(\delta^2)$:
Die lineare Mittelung mit $q_j$ und Verschiebung kontrahiert
ihn nach $m$ Schritten um einen festen Faktor kleiner eins,
waehrend die endlich vielen Zusatzterme $O(\delta^2)$ bleiben.
Denn jedes neue Mittel enthaelt mit fest positivem Anteil den
unmittelbaren Vorgaenger ($q_1>0$), also nach einem Block in
jeder Zeile mindestens $q_1^m$ des urspruenglich juengsten
Schritts. Der Startdurchmesser ist null. Damit ist
$v_n=Z_n+O(\delta^2)$. Die beiden Gleichungen in Abschnitt 1
sind jetzt Euler-Schritte fuer $(X,V)$ mit lokalem Rest
$O(\delta^2)$; die Lipschitz-Schranke gibt global $O(\delta)$
auf dem festen Zeitintervall bei gleichem Anfangsort.
Aus $S_n/\delta^2$ bleibt im Grenzwert $M\|V\|^2/2$.
Kein Widerspruch zur kritischen Langzeitdaempfung: Hier laufen
$O(1/\delta)$ Schritte bei kleinen Geschwindigkeiten, nicht
unendlich viele Schritte bei festem Start.

## Grenze der Interpretation

Fuer L3 ist $B\approx199.914$. Bei Zeiteinheit ein Write
sind $M_A\approx39982.75$ und $M_B\approx364647.59$.
Benutzt man stattdessen die Zeit $\tau=n\alpha$ bei gleicher
Kraft und Arbeit, multiplizieren sich beide Faktoren mit
$\alpha^2$. Ihr Verhaeltnis bleibt $1+\alpha\gamma_c\approx9.12012$.
Der Unterschied kommt **aus dem Anschluss**, nicht aus zwei
Teilchenarten. Insbesondere bestimmt die freie Bewegung allein
weder eine absolute Traegheit noch ein Massenverhaeltnis.
Die Kontrollenergie ist nicht als physikalisch vollstaendiger
Energiespeicher des ungebremsten L3-Modells identifiziert.

[Kurze algebraische Tests](../../tests/test_fifo_critical_head_inertia.py)
pruefen Rampe, exakte Energiedifferenz und Impulsantwort an
synthetischen Zustaenden. Der spaetere
[native Abgleich](../project/meta/preregistration/fifo_critical_impulse_work_2026-12-30.md#ergebnis-des-registrierten-aufrufs)
ohne $S$ als Messwert trifft die endlichen Prognosen fuer beide
Anschluesse. Es ist keine Wechselwirkungsquelle, kein universeller
freier Fall und keine Quantenphase hergeleitet.
