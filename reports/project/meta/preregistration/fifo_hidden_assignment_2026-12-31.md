# Gate REF-ASSIGN-01: Genuegt die gemeinsame Speicherwolke?

Praeregistrierung 2026-12-31. In [REF-BLOCK-01](fifo_source_blocks_2026-12-31.md#ergebnis-des-registrierten-aufrufs)
war die Belegung sofort am ersten Read zu erkennen. Jetzt ist
**das gesamte aeussere Startfeld** einschliesslich aller seiner
Ortsableitungen identisch. Wir aendern nur, welche aelteste Marke
zu welchem Schreiber gehoert. Reicht das fuer eine spaetere
sichtbare Differenz nach vollstaendigem Ersatz der Anfangsmarken?

[Pinasco, Rodriguez Cartabia und Saintier](https://arxiv.org/abs/2006.08856)
unterscheiden in verzoegerten Systemen individuelle Pfade von
der zeitlichen Spur einer Wolke. Hier vergleichen wir unter
**derselben** diskreten Dynamik verschiedene Zuordnungen bei
gleichen Altersverteilungen. Keine Neuheitsbehauptung zum
allgemeinen Unterschied. Gesetzt bleiben mehrere Schreiber,
persoenliches Gedaechtnis und die gegenseitige Leseregel.

## Nur die aeltesten Marken tauschen

Genau die Regel von REF-BLOCK-01 fuer $N=4$ mit einzeln gefuehrten
B-Schreibern und $n=256$, $\delta=1/n$, $h=\delta/4$.
Gemeinsame Verschiebung der x-Koordinaten um $1/2$ zur Vermeidung
von Ausloeschung bei der kleinen zweiten Antwort. A startet bei
$x=0$, die beiden linken B bei $s=-1$, die beiden rechten B bei
$s=+1$. Gleiche y-Vorgeschichten wie im Blockvergleich, kein
frischer Zufall. Die horizontalen Positionen eines B-Schreibers
mit Index $p=\pm1$ auf Seite $s$ sind, juengste zuerst,

$$
(s,\ s+p h,\ s+2t_s p h).
$$

C bedeutet $t_s=+1$ (gleichfoermig), F bedeutet $t_s=-1$
(gefaltet). Die vier Anordnungen sind CC, FF, FC, CF in
Links-rechts-Reihenfolge. Der Wechsel C zu F vertauscht nur
die beiden aeltesten Punkte dieser Seite. Alle Ortssammlungen
je Alter bleiben exakt gleich; sogar die Zuordnung der letzten
beiden Orte je Kopf bleibt gleich. Die beiden asymmetrischen
Praeparationen sind Spiegelbilder. Verglichen werden zulaessige
vorgegebene Speicher, nicht nativ aus leerem Start erzeugte
Vergangenheiten.

## Zweiter Schritt ohne freie Anpassung

Schreibe $q=\delta^2/4$, $c(r)=e^{-r^2/2}-(7/18)e^{-r^2/18}$
und $w_\ell=(1/4)(3/4)^\ell$ fuer B. Jeder B-Read ist gleich
dem gemeinsamen Read $q$ mal der Summe ueber **alle** Schreiber
einschliesslich A und sich selbst, zuzueglich
$(\eta_B-q)$ mal dem eigenen Read, $\eta_B=192/55$.
Der gemeinsame Anteil kann zwischen C und F im ersten Schritt
nicht unterscheiden. Der private Anteil verschiebt die zwei B
einer Seite gegenueber ihrem gemeinsamen neuen Mittelpunkt um
$\mp d_t$, wobei

$$
d_t=(\eta_B-q)h[w_1 c(r_1)+2t w_2 c(r_2)],
\qquad r_\ell=\ell\sqrt{h^2+(\delta/8)^2}.
$$

Die y-Schritte sind auf beiden Seiten gleich und unabhaengig
von $t$. Die x-Mittelpunkte nach dem ersten Schritt sind
$\pm R$ mit $R=1+O(\delta^2)$. Es gilt $d_+=h+O(\delta^3)$
und $d_-=-h/5+O(\delta^3)$. A hat noch keinen x-Schritt.
Im zweiten Read unterscheiden sich fuer A nur die gerade neu
geschriebenen B-Punkte. Mit dem gemeinsamen y-Abstand
$y=O(\delta)$, $f_y(r)=r c(\sqrt{r^2+y^2})$ und
$P(d)=f_y(R+d)+f_y(R-d)$ gilt deshalb fuer FC

$$
x_{A,2}=q w_0[P(d_-)-P(d_+)]
=\delta^4 C_*+O(\delta^6),\qquad
C_*=\frac{1/25-1}{256}
\left[-2e^{-1/2}-\frac7{18}\left(\frac1{81}-\frac13\right)e^{-1/18}\right]>0.
$$

Hier verschwinden die linearen Terme beim paarweisen Summieren.
CF hat das entgegengesetzte Vorzeichen; CC und FF behalten
Spiegelsymmetrie fuer alle Zeiten. Die Vorhersage fuer den
zweiten Read folgt aus der lokalen Kruemmung. Die spaete Wirkung
ist eine getrennte endliche Prognose, kein Langzeitsatz.

**Kontrollargument.** Waere bei allen B die Eigenkopplung
gleich $q$, haette jeder B nur den gemeinsamen Read. Gleiche
Punktwolken je Alter und gleiche A-Historie genuegten dann per
Induktion: neue Orte haengen nur von der gemeinsamen Wolke und
dem eigenen aktuellen Ort ab, danach werden alle Alterswolken
gleich geschoben. Dies ist ein analytischer Vergleich, kein
zusaetzlicher Lauf. Die vorliegende Referenz setzt den Unterschied
zwischen Eigen- und Fremdlesen ausdruecklich voraus.

## Entscheidung und Budget

Vor dem ersten Update muessen alle vier A-Historien, alle
aktuellen und vorigen Kopfpositionen, die sortierten B-Orte
jedes Alters, die Gewichte und die Eigenkopplungen uebereinstimmen.
Technischer Abbruch bei ungueltigen Daten, erster A-Ortsstreuung
oder erstem absoluten A-x-Wert ueber $10^{-14}$, x-Drift der
symmetrischen Nullkontrollen oder Spiegelfehler der A-Orte von
FC und CF ueber $10^{-9}$ pro Komponente.

Definiere $D_j=(x_{A,j}^{FC}-x_{A,j}^{CF})/2$ und
$V=n(D_n-D_{n-1})$. Entscheidung der Reihe nach:

1. Bei $|n^4D_2/C_*-1|>0.01$: **second-miss**.
2. Bei $|V|\le10^{-5}$: **early-only**.
3. Sonst **retained** bei positivem $V$ (erwartet), andernfalls
   **reversed**.

Bei Abweichung die erste Weitergabe bzw. Vorzeichenumkehr
klaeren, nicht die Praeparation nachstellen. Bei Treffer in der
Kuration pruefen, welche sichtbar zusaetzliche Zustandsinformation
den Unterschied traegt. Weder Fluktuation aus dem Nichts noch
Quantisierung, Bindung oder spontane Knotenbildung folgt daraus.

[Programm](../../../../experiments/current/reference/fifo_hidden_assignment.py),
[statische und synthetische Tests](../../../../tests/test_fifo_hidden_assignment.py).
Kernbasis `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, unveraendertes
[Mehrschreiberprogramm](../../../../experiments/current/reference/fifo_source_blocks.py).
Ein CPU-Thread, ein Aufruf, maximal 45 Sekunden, 5120 aktive
Kopfupdates, keine Suche oder Wiederholung. NPY mit Achsen
CC/FF/FC/CF, Zeit einschliesslich Anfang, A/links minus/links
plus/rechts minus/rechts plus, x/y. JSON mit Prognose und Messungen.

## Ergebnis des registrierten Aufrufs

**retained**, ein Aufruf auf
[716e0d8](https://github.com/MemoryDynamics/Knoten/commit/716e0d8f1315b25e8be316638a2eebb557d08679).
Streuung der ersten A-Position unter $4.77\cdot10^{-22}$ je
Komponente, maximale horizontale Nullabweichung unter
$6.80\cdot10^{-19}$ und Spiegelfehler unter $2.44\cdot10^{-18}$.

| Groesse | FC | CF |
|---|---:|---:|
| x-Ort nach zwei Schritten | $+9.56036\cdot10^{-13}$ | $-9.56036\cdot10^{-13}$ |
| x-Ort nach 256 Schritten | $+0.000641902$ | $-0.000641902$ |
| horizontale Endgeschwindigkeit in langsamer Zeit | $+0.00254345$ | $-0.00254345$ |

Der skalierte zweite Kontrast ist 0.0041061441 statt der
fuehrenden 0.0041061697, relativ $-6.22\cdot10^{-6}$ gerundet.
Eine Schrittweite prueft keine Potenz. Die Endgeschwindigkeiten
belegen einen Unterschied nach Austausch der Startmarken, keine
dauerhafte Stabilitaet. [Kennzahlen](fifo_hidden_assignment_2026-12-31.json),
[alle Positionen](fifo_hidden_assignment_2026-12-31.npy) und
[unabhaengige Kontrolle](../../../../tests/test_fifo_hidden_assignment_archive.py)
der Startzuordnung, aller 5120 Updates und der zweiten Antwort
allein aus den vier neu geschriebenen B-Punkten.

**Gelernt:** Die sichtbare Wolke je Alter ist kein geschlossener
Zustand dieser Regel, aber eine klassische lokale
Geschwindigkeitsstreuung unterscheidet die Praeparationen;
als Naechstes auch diese Information konstant halten.

## Einordnung nach dem Lauf: Was ist verborgen?

Das folgende Argument ist eine **nachtraegliche** Einordnung,
kein zweites vorregistriertes Messergebnis. Fuer Typ B ist
$q_2=w_2/\mu_1=3/10$ in der
[kritischen Altersprojektion](../../../reference/fifo_critical_head_inertia_2026-12-30.md#1-antwort-auf-einen-einzelnen-kraftimpuls).
Mit $v_{-1}=x_0-x_{-1}$, $v_{-2}=x_{-1}-x_{-2}$ ist daher

$$
U_{0x}=\frac{v_{-1,x}+0.3v_{-2,x}}{1.3\delta}
=\begin{cases}
-p/4 & \text{C},\\
-p/52 & \text{F}.
\end{cases}
$$

Obwohl sogar die letzten Rohschritte uebereinstimmen, ist die
projizierte Geschwindigkeit verschieden. Auf beiden Seiten
verschwindet ihr lokaler x-Mittelwert. Die **zweiten Momente**
sind $1/16$ und $1/2704$, also im Verhaeltnis 169. FC und CF
haben denselben Gesamtimpuls und dieselbe Gesamtenergie des
langsamen Vergleichs, aber die beiden Streuungen sitzen an
verschiedenen Orten. Das entspricht keinem neuen Zufallszug.

**Warum die Projektion auch bei gefalteten Geschichten gilt.**
Der [langsame Grenzfall](../../../reference/fifo_critical_collective_limit_2026-12-30.md#3-langsame-bewegung-und-reziproke-bilanz)
war fuer gleichfoermige Starts formuliert. Fuer beliebige
Anfangsschritte von Norm hoechstens $\delta R_0$ gilt dieselbe
Abschaetzung fuer die Orte und $U=Z/\delta$, wenn der
Vergleich bei $V_i(0)=U_{i,0}$ startet. Die Schranke auf die
Schrittweiten braucht nur die groesste Anfangsschrittweite,
die Projektion bleibt exakt, der Eigenrest $O(\delta^3)$.
Auch die beiden Randstuecke der summierten Ortsgleichung sind
weiterhin zusammen hoechstens $2m\delta R$. Damit liefert
derselbe Gronwall-Vergleich $O_T(\delta)$ Fehler. Die
Rohgeschwindigkeit braucht am Anfang nicht nahe $U$ zu sein.
Fuer $H=3$ ist
$v_j-v_{j-1}=-q_2(v_{j-1}-v_{j-2})+O(\delta^2)$
aus der kritischen Schrittrekursion, mit $0\le q_2<1$.
Die Differenz der Rohschritte ist also
$O(\delta q_2^{j+1}+\delta^2)$; auf jedem festen Intervall
positiver langsamer Zeiten klingt die Anfangsabweichung ab.

**Eigenstaendige Prognose der langsamen Gleichung.** Im
Grenzsystem beginnen alle auf einer Geraden mit gleicher
y-Geschwindigkeit. Nach Abzug der Translation bleibt die
Bewegung horizontal. Am Anfang sind die Beschleunigungen
der beiden B auf jeder Seite gleich und die der Seiten
entgegengesetzt. A hat Beschleunigung und deren erste
Zeitableitung null. In der zweiten Ableitung der A-Beschleunigung
heben sich die Terme proportional zur B-Beschleunigung auf.
Fuer FC bleibt aus dem Kruemmungsterm

$$
V_{Ax}(t)=\frac{W_B}{12 B_A} f_0''(1)
\left(\frac{1}{52^2}-\frac{1}{4^2}\right)t^3+O(t^4),
\qquad W_B=37/64,\quad B_A=5/4 .
$$

Der Koeffizient ist positiv (etwa 0.002622). Das zeigt schon
im klassischen Grenzsystem eine Trennung bei kleinen positiven
Zeiten. **Keine** Fehlergarantie aus diesem Taylorpolynom bei
$t=1$. Den Grenzwert bei festem $t$ nicht mit der diskreten
Prognose fuer den zweiten Schritt verwechseln.

## Gegenprobe fuer die naechste Runde

Sogar die Verteilung von $(X_0,U_0,\mathrm{Typ})$ laesst
sich bei verschiedener Pfadzuordnung konstant halten.
Drei B am gleichen Ort: horizontale Abweichungen der alten
Punkte fuer Alter eins $a=(-3,0,3)d$, fuer Alter zwei
wahlweise $b=(0,7,-7)d$ oder $b'=(7,-7,0)d$, mit $d$
proportional zu $\delta$. Beide haben dieselben Altersmengen,
und $7a+3b$ sowie $7a+3b'$ sind Permutationen von
$(-21,0,21)d$. Damit stimmen die projizierten Startwolken
$U_{0x}=-(7a+3b)/(13\delta)$ als Mengen mit Vielfachheiten
ueberein. Bei identischen uebrigen Koepfen und y-Daten liefert
das langsame System nach Umnummerierung dieselben Bahnen.
Die Differenz der Leserorte muss auf festen Zeitintervallen
hoechstens $O_T(\delta)$ sein. Was ein endliches Gedaechtnis
zusaetzlich verraet, ist damit noch nicht numerisch bestimmt.
Kein weiterer Lauf in diesem Gate.
