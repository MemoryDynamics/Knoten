# Gate REF-SHIFT-01: Bleibt bei gleichen projizierten Geschwindigkeiten ein Unterschied?

Praeregistrierung 2026-12-31. **Gesetzte Mehrschreiberreferenz.**
Die [Gegenprobe nach REF-ASSIGN-01](fifo_hidden_assignment_2026-12-31.md#gegenprobe-fuer-die-naechste-runde)
vergleicht zwei Zuordnungen aeltester Punkte. Identisch sind
alle Alterswolken, die letzten Rohschritte und die Verteilung
der projizierten Geschwindigkeit je aktuellem Ort und Typ.
Verschieden ist, **welcher letzte Rohschritt mit welcher
projizierten Geschwindigkeit zusammengehoert**.

**Claim.** Die zeitlich versetzte Leserantwort ist vorhersagbar.
Sie unterscheidet sich nach zwei Schritten in Ordnung $\delta^5$,
auf einem festen langsamen Zeitintervall aber bereits in Ordnung
$\delta$. Die zweite Aussage testen wir durch eine unabhaengige
klassische Vorhersage des ganzen Kontrasts an vier Zeitpunkten.
Keine Annahme eines neuen Feldes. Vorbild fuer die Frage nach
dem korrekten Start einer langsamen Gleichung ist das Problem
der Initialisierung bei [Cox und Roberts](https://arxiv.org/abs/nlin/0303011);
deren Modell und Resultate werden hier nicht uebernommen.

## Eingaben und eine Variation

Die synchrone [Mehrschreiberregel](fifo_source_blocks_2026-12-31.md)
bleibt unveraendert. Ein A bei $x=0$, drei B bei $x=1$,
zwei Dimensionen, $H=3$, $n=128,256,512$, $\delta=1/n$,
keine Innovation, kein Seed. Wie beim [Paar](fifo_critical_pair_balance_2026-12-30.md)
haben alle y-Schritte den Wert $\delta/8$ vor dem Start und alle
y-Zentren denselben Wert. Selbstkopplungen $36/11,192/55$,
$\alpha_A=1/2,\alpha_B=1/4$, $w_{i\ell}=\alpha_i(1-\alpha_i)^\ell$.
Jede andere Historie traegt $\delta^2/3$. Der negative Gradient
ist $c(\|r\|)r$ mit $c(s)=e^{-s^2/2}-(7/18)e^{-s^2/18}$.

A hat keine alten x-Verschiebungen. Fuer die drei B sind die
x-Abweichungen von 1 im Alter eins bzw. zwei mit $d=\delta/8$

$$
a=(-3,0,3)d,\quad b^{\rm I}=(0,7,-7)d,\quad
b^{\rm II}=(7,-7,0)d .
$$

Nur die Zuordnung im Alter zwei wechselt. Zusaetzlich bei $n=512$
ein Kontrollarm: alle B-Historien von I **vollstaendig** in der
Reihenfolge 2,3,1 umnummerieren. Rueckvergleich aller Ortskomponenten
mit I nach derselben Permutation. Eine reine Umnummerierung aendert
die mathematische Antwort nicht.

## Zwei verschiedene Grenzfragen

Fuer eine Groesse $f$ bezeichne $[f]=(f^{\rm I}-f^{\rm II})/2$
die halbe Differenz. Vor dem Vergleich individueller B werden die
B von II in der Reihenfolge 2,3,1 angeordnet; bei A ist dies egal.

### Zweiter Read

Der erste Schritt von A ist gleich. Die drei neuen B-Orte haben
in x einen gemeinsamen Mittelpunkt $1+O(\delta^2)$, weil der
gemeinsame Feldanteil derselbe und die Summe der privaten
Horizontalkraefte je Alter null ist. Ihre Abweichungen sind in I

$$
-0.4 a-0.3 b^{\rm I}+O(\delta^3)=d(1.2,-2.1,0.9)+O(\delta^3)
$$

und in II bis auf eine Permutation die exakten Negativen. Das
folgt aus der Aufteilung in gemeinsamen und privaten Anteil wie
bei [REF-ASSIGN-01](fifo_hidden_assignment_2026-12-31.md#zweiter-schritt-ohne-freie-anpassung).
Die y-Abweichungen innerhalb der Gruppe sind $O(\delta^3)$
und unter derselben Spiegelpaarung gleich; ihre Differenz zum
A-y-Ort ist $O(\delta)$. In der halben Differenz der horizontalen
Kraefte verschwinden die geraden Terme der x-Abweichung. Der
lineare Term mit einheitlichem y verschwindet durch Zentrierung;
die gemischte Korrektur ist $O(\delta^5)$ vor dem Kreuzfaktor,
da die Ableitung nach y der horizontalen Steigung bei y null
verschwindet. Es bleibt die dritte Potenz mit Summe $-6.804d^3$
in I. Setze $f(s)=s c(|s|)$. Nur die drei neuesten B-Marken
unterscheiden den zweiten A-Read. Wegen $w_{B0}=1/4$ folgt

$$
n^5[x_{A,2}]=C_5+O(\delta^2),\qquad C_5=\frac{6.804 f'''(1)}{72\cdot8^3},
$$

$$
f'''(1)=2e^{-1/2}-(7/18)(-1/729+6/81-1/3)e^{-1/18}.
$$

### Feste langsame Zeit

Schreibe $v_j=x_{j+1}-x_j$, $q=B-1$, mit
$B_A=5/4,B_B=13/10$. Die [kritische Projektion](../../../reference/fifo_critical_head_inertia_2026-12-30.md)
und eine zugehoerige Ortskoordinate lauten fuer jeden Kopf

$$
U_j=\frac{v_{j-1}+q v_{j-2}}{B\delta},\qquad
Y_j=x_j-\frac{q}{B}v_{j-1},\qquad
Y_{j+1}-Y_j=\delta U_{j+1}.
$$

Die letzte Gleichung ist eine **exakte** Identitaet unabhaengig
von den Kraeften. Anfangs stimmen nach der Zuordnung die $U_0$
ueberein, denn $U_{B,0x}=-(7a+3b)/(13\delta)$. Auch die Mengen
von $Y_0$ stimmen ueberein. Aber das Paar $(Y_0,U_0)$ unterscheidet
sich: $[Y_{B,0x}]/\delta=(-9,-9,18)/208$.
Das ist die von der schnellen Anfangsbewegung hinterlassene
Ortsverschiebung. Sie ist nicht aus spaeteren Messungen geschaetzt.

Vergleiche mit der [langsamen Paar- und Vielquellengleichung](../../../reference/fifo_critical_collective_limit_2026-12-30.md#3-langsame-bewegung-und-reziproke-bilanz)
und ihrer ersten Variation. Nur x ist noetig, weil im Limes
alle y-Geschwindigkeiten gleich sind und die Bewegung nach Abzug
der Translation horizontal bleibt. $W_A=7/8,W_B=37/64$.

$$
\ddot X_i=F_i(X)=\frac{1}{3B_i}\sum_{l\ne i}W_l f(X_i-X_l),
\qquad \ddot R=DF(X)R.
$$

$$
X(0)=(0,1,1,1),\quad \dot X(0)=(0,21,-21,0)/104,\qquad
R(0)=(0,-9,-9,18)/208,\quad\dot R(0)=0 .
$$

**Schaetzung.** Bei $t=j\delta\le1$ gilt
$[Y_j]/\delta=R(t)+O(\delta)$ und
$[U_j]/\delta=\dot R(t)+O(\delta)$ fuer die horizontale
Komponente. Fuer A gilt auch $[x_{A,j}]/\delta=R_A(t)+O(\delta)$.

1. Nach der [Schaetzung fuer nichtgleichfoermige Starts](fifo_hidden_assignment_2026-12-31.md#einordnung-nach-dem-lauf-was-ist-verborgen)
   liegen beide Bahnen in Ort und $U$ innerhalb $O(\delta)$
   derselben Grenzbahn. Die Rohschritte sind
   $v_{j-1}=\delta U_j+O(\delta^2+\delta\rho^j)$, $\rho=0.3$,
   aus der geometrischen Rekursion fuer die Schrittdifferenz.
   Das gilt auch fuer den zweiten zurueckliegenden Schritt bei
   groesserer Konstante. Fuer A entfaellt der geometrische Anteil
   wegen gleichfoermigem Start.
2. Deshalb sind die halben Differenzen der alten Schritte
   $O(\delta^2+\delta\rho^j)$. Der nichtlineare Selbstrest
   hat bei Selbstabstaenden $O(\delta)$ eine Ableitung
   $O(\delta^2)$, seine halbe Differenz ist also
   $O(\delta^4+\delta^3\rho^j)$. Die halbe Differenz jedes
   Quellortes bis Alter zwei ist $[Y_j]+O(\delta^2+\delta\rho^j)$.
3. Setze $r_j=[Y_j]/\delta$, $s_j=[U_j]/\delta$.
   In der exakten Projektion traegt ein Zusatzschritt zu
   $s_{j+1}-s_j$ mit Faktor $1/(B\delta^2)$ bei. Taylorentwicklung
   der Kreuzgradienten um dieselben Grenzorte liefert daher
   $s_{j+1}=s_j+\delta DF(X(t))r_j+O(\delta^2+\delta\rho^j)$.
   Die gemischte Ableitung in y verschwindet auf der horizontalen
   Geraden. Zugleich $r_{j+1}=r_j+\delta s_{j+1}$. Die Summe
   aller Restnormen ist $O(\delta)$, auch fuer die geometrische
   Anfangsphase. Der diskrete Gronwall-Vergleich mit der linearen
   Variation beweist die Schaetzung. Fuer A ist $[x_j-Y_j]$
   schon $O(\delta^2)$ gleichmaessig bis zum Start.

Dies ist ein Vergleich zweier Praeparationen, **keine**
Approximation jeder einzelnen Bahn mit Fehler $O(\delta^2)$.
Die gemeinsamen Fehler erster Ordnung fallen im Kontrast weg.

## Entscheidung und Budget

Vor den Bahnen: obige Vorhersage durch DOP853 mit relativer
Toleranz $10^{-11}$ und absoluter Toleranz $10^{-14}$ fuer
$t=1/4,1/2,3/4,1$. Kein Ziellauf geht in die Referenz ein.
Sei $S=\max_t|R_A(t)|$ an diesen Zeiten,
$e_n=\max_t|n[x_{A,nt}]-R_A(t)|$.
Technischer Abbruch bei fehlerhafter Referenz, nicht endlichen
Daten, verschiedenen Ortswolken, fehlerhaften projizierten
Anfangswerten ($10^{-13}$ fuer $U$, $10^{-12}$ fuer $[Y]/\delta$
in x), Komponentenabweichung beim ersten A-Schritt ueber
$10^{-16}$ oder Umnummerierungsfehler $D$ ueber $10^{-9}$.

Entscheidung der Reihe nach:

1. **unresolved** bei $S<10^{-6}$ oder $512D/2>0.01 S$.
2. **early-miss** wenn fuer eine Aufloesung
   $|n^5[x_{A,2}]/C_5-1|>0.03$.
3. **late-miss** bei $e_{512}>0.10 S$.
4. **inconclusive** bei $e_{512}>\max(0.001 S,0.5e_{128})$.
5. Sonst **shift** (erwartet). Dann die Anfangsverschiebung als
   klassische Kontrolle beibehalten, nicht weitere Umordnungen
   bei $H=3$ durchsuchen. Bei Abweichung zuerst fruehe Ausloeschung
   und endliche Zeitskala trennen, nicht nachjustieren.

[Programm](../../../../experiments/current/reference/fifo_critical_initial_shift.py),
[statische Tests](../../../../tests/test_fifo_critical_initial_shift.py).
Unveraenderter Kern `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`,
ein CPU-Thread, ein Aufruf einschliesslich Referenz, 60 Sekunden,
9216 Kopfupdates, keine Wiederholung oder Parametersuche.
JSON mit Referenz und Kennzahlen, NPY mit Bloecken 128, 256, 512:
Arme I, II und nur bei 512 Kontrolle, Zeit einschliesslich Start,
Kopf A/B1/B2/B3, Koordinaten x/y.

## Ergebnis des registrierten Aufrufs

**shift**, ein Aufruf auf
[e7465f6](https://github.com/MemoryDynamics/Knoten/commit/e7465f60a595afd2fc8407913426599b35e7c8d9).
Die erste Leserantwort unterscheidet sich um hoechstens
$1.28\cdot10^{-21}$ je Komponente. Vollstaendiges Umnummerieren
liefert $D=1.28\cdot10^{-15}$ oder weniger. Die unabhaengig
festgelegte lineare Variation hat $S=3.466900\cdot10^{-5}$.

| $n$ | $n^5[x_{A,2}]$ | $n[x_{A,n/4}]$ | $n[x_{A,n/2}]$ | $n[x_{A,3n/4}]$ | $n[x_{A,n}]$ | $e_n/S$ |
|---|---:|---:|---:|---:|---:|---:|
| 128 | 0.000241564 | 9.7801e-8 | 1.7661e-6 | 9.6748e-6 | 3.3071e-5 | 4.609 % |
| 256 | 0.000241586 | 1.0708e-7 | 1.8484e-6 | 9.9774e-6 | 3.3864e-5 | 2.321 % |
| 512 | 0.000241585 | 1.1201e-7 | 1.8907e-6 | 1.0131e-5 | 3.4265e-5 | 1.165 % |
| Prognose | 0.000241592 | 1.1714e-7 | 1.9337e-6 | 1.0287e-5 | 3.4669e-5 | |

Der Fehler bezieht sich auf das **Maximum** der Vorhersage.
Der punktweise relative Fehler beim ersten Viertel betraegt
fein noch 4.38 Prozent. Der unskalierte Abstand am Ende sinkt
von $5.17\cdot10^{-7}$ auf $1.34\cdot10^{-7}$.
Die fruehe rohe Differenz ist fein nur $1.37\cdot10^{-17}$.
Eine Neusummation des unterscheidenden ersten B-Writes mit
60 Dezimalstellen **aus den gespeicherten Orten** bestaetigt
alle fruehen Kontraste relativ besser als $2.0\cdot10^{-5}$.
Das gewinnt keine verlorenen Stellen der Orte zurueck; die
Abweichung vom fruehen Koeffizienten nimmt in den Rohdaten
nicht durchgehend monoton ab.

[Kennzahlen](fifo_critical_initial_shift_2026-12-31.json),
[alle Positionen](fifo_critical_initial_shift_2026-12-31.npy)
und [Archivpruefung](../../../../tests/test_fifo_critical_initial_shift_archive.py)
einschliesslich der 9216 aktiven Schritte. Kein zweiter Ziellauf.

**Gelernt:** Die Zuordnung von Startortkorrektur und Geschwindigkeit
erklaert den fuehrenden Rest der beiden Praeparationen klassisch;
statt weitere $H=3$-Umordnungen zu suchen, die kollektive
Impulsbilanz mit der benoetigten Quanten- und Gravitationsantwort
vergleichen.
