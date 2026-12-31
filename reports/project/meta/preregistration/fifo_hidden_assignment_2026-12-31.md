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
