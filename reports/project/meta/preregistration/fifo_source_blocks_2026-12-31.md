# Gate REF-BLOCK-01: Wie viele unabhaengige Quellen sieht ein Leser?

Praeregistrierung 2026-12-31. **Gesetzte Mehrschreiberreferenz.**
Wir erweitern das [ungleiche Paar](fifo_critical_pair_balance_2026-12-30.md)
gemaess der [Vielquellenrechnung](../../../reference/fifo_critical_collective_limit_2026-12-30.md).
Ein markierter Leser A und $N$ Schreiber vom Typ B, **alle** lesen und
schreiben synchron. Einzige Variation im Hauptvergleich bei $N=64$:
wie viele B-Schreiber sich eine Startentscheidung teilen.
Jeder B hat dieselbe Randverteilung. Gesamtlesekoeffizient,
Zeitfenster, Einzelgewichte, Eigenregel und Anfang von A bleiben
fest. $N=4,16$ sind vorab feste Groessenkontrollen, $N=1$ dient
dem Anschluss an die Paar-API.

**Claim.** Die Streuung der horizontalen Endgeschwindigkeit von
A folgt naeherungsweise der Zahl unabhaengiger Startbloecke,
nicht der Kopfzahl. Sie ist hier keine fortlaufende Innovation.
Keine Modellwahl fuer eine fundamentale Quelle von Zufall.

## Anordnung und exakte Reduktion

Wie im groben Paarvergleich: $n=256$ Updates, $\delta=1/n$,
$H=3$, $\alpha_A=1/2,\alpha_B=1/4$,
$w_{i\ell}=\alpha_i(1-\alpha_i)^\ell$ fuer $\ell=0,1,2$,
$\eta_A=36/11,\eta_B=192/55$, Delta-Ablage,
$K(r)=e^{-r^2/2}-3.5 e^{-r^2/18}$. Kein frisches Rauschen.
Gemeinsame Anfangsschritte $\delta(0,1/8)$, y-Zentren wie im
archivierten Paar. A-Zentrum bei $x=-1/2$, jedes B-Zentrum
entweder bei $-3/2$ (links) oder $+1/2$ (rechts).

Alle $N$ Fremdgeschichten eines Lesers tragen je $\delta^2/N$.
Bei $k$ rechten Schreibern bleiben durch Permutationssymmetrie
hoechstens drei verschiedene Geschichten: A, links, rechts mit
$C=(1,N-k,k)$. Gleiche anfaengliche Geschichten erhalten exakt
dieselben Summen, also bleiben sie gleich. Fuer jede besetzte
Gruppe $i$ betraegt der Faktor vor dem **negativen** Gradienten
der Quelle $j$ inklusive Selbstterm

$$
D_{ij}=\eta_i\,1_{i=j}+\frac{\delta^2}N(C_j-1_{i=j}).
$$

Die Originalgewichte $w_{j\ell}$ multiplizieren diesen Faktor.
Ausschluss nur des jeweiligen Lesers. Auch B reagiert auf B und A.
Der unveraenderte Kern rechnet mit den zusammengesetzten Gewichten
und Gesamtfaktor eins; erst nach allen Reads erfolgt das Schreiben.
Leere Gruppen werden nicht entwickelt und im Archiv mit null belegt.

Bilde $b$ gleich grosse B-Bloecke mit je einem unabhaengigen
fairen Vorzeichen. Fuer $r$ rechte Bloecke ist $k=rN/b$ mit
Wahrscheinlichkeit $\binom br 2^{-b}$. Wir berechnen **jede**
Belegung $k=0,\ldots,N$ genau einmal pro Groesse, keine Seeds,
keine Sortierung nach Wirkung. Auswertungen $b=1,N$ fuer
$N=4,16$ und $b=1,4,16,64$ fuer $N=64$. Gemeinsame Bahnen sind
keine unabhaengigen Wiederholungen.

## Vorhersage ohne Anpassung

Schreibe $z=2k/N-1$ und $F_N(z)=n(x_{A,n}-x_{A,n-1})$ fuer
die horizontale Endgeschwindigkeit. Spiegelung ueber $x=-1/2$
macht $F_N$ ungerade. Durch stetiges Fortsetzen der Anzahlen
in der Gruppenformel ist die Bahn im endlichen Fenster glatt in
$z,1/N$. Eine Gruppe mit Anzahl null wirkt auf keine besetzte
Gruppe; ihre formale Fortsetzung am Rand ist unerheblich.
Negative formale Gewichte zwischen Gitterpunkten sind **keine**
zusaetzlichen physikalischen Schreiber. Auf dem kompakten
Rechteck $[-1,1]\times[0,1]$ sind alle benoetigten Ableitungen
bei festem $n$ beschraenkt. Also

$$
F_N(z)=\beta_N z+O(z^3),\quad \beta_N=F'_N(0),\qquad
\left|\sigma_{N,b}-|\beta_N|/\sqrt b\right|
\le R_{N,b}=O(b^{-3/2}),
$$

mit $\sigma_{N,b}=\sqrt{\mathbb E F_N(z)^2}$ und
$R_{N,b}=\sqrt{\mathbb E(F_N(z)-\beta_N z)^2}$.
Denn $\mathbb E z^2=1/b$ und $\mathbb E z^6=(15b^2-30b+16)/b^5$
durch Auszaehlen der geraden Multiplizitaeten. Das ist staerker
als die reine obere Schranke, aber kein garantierter kleiner
relativer Fehler bei endlichem $b$. A hat festen Start und anderen
Typ; der iid-Satz fuer alle Leser wird hier nicht einfach vorausgesetzt.

$\beta_N$ wird ausschliesslich an der ausgeglichenen Geschichte
berechnet. Leite jeden Kraftterm $D_{ij}w_{j\ell}c(\|d\|)d$
nach $z$ ab, mit $d=x_i-x_{j,-\ell}$,
$c(r)=e^{-r^2/2}-(7/18)e^{-r^2/18}$ und
$D'_{ij}=\delta^2(0,-1/2,1/2)_j$.
Die Tangente der anfaenglichen Orte ist null. Beide Ortsableitungen,
auch die alten Quellorte, werden mitgefuehrt. Keine Regression
auf unausgeglichene Belegungen.

**Identifizierbarkeit.** Schon die erste horizontale Verschiebung
ist exakt $z$ mal die Verschiebung bei nur rechten Quellen: A hat
noch keine horizontale Selbstbewegung, links und rechts sind
Spiegelbilder. Ist dieser Faktor ungleich null, bestimmt die
erste Messung bei bekannter Vorbereitung, bekanntem $N$ und exakter
Aufloesung $k$ und damit die ganze kuenftige A-Bahn. Daraus folgt
keine Erkennung der Einzelidentitaeten oder des benutzten Blockgesetzes.
Selbst eine gaussfoermige Grenzverteilung einer skalierten
Schwankung waere keine Folge unabhaengiger zeitlicher Ziehungen.

## Entscheidung und Budget

1. **Zuerst** $N=1,k=1$ gegen alle A- und B-Orte des archivierten
   gegenseitigen Arms mit $n=256$ aus
   [REF-PAIR-INERTIA-01](fifo_critical_pair_balance_2026-12-30.json),
   SHA256 des NPY
   `2c29d0fd4969290ebc2001cf8d1352075a7119a91412c27a2dc7d0737c1ca42f`.
   Maximal $10^{-9}$ pro Komponente, sonst Abbruch vor Mehrquellenarmen.
2. Je $N=4,16,64$ Spiegelabweichung der Leserorte hoechstens
   $10^{-9}$, erster x-Schritt bei $k=N$ unter $-10^{-8}$ und
   Fehler des daraus rekonstruierten $z$ hoechstens $10^{-8}$.
   Nicht endliche Bahnen, Kontroll- oder Archivfehler: technischer
   Abbruch, keine physikalische Aussage.
3. **weak**, falls irgendein $\beta_N\ge-0.03$ oder
   $\sigma_{N,b}<0.003$.
4. **not-separated**, falls $\sigma_{64,1}/\sigma_{64,64}<5$.
5. **nonlinear**, falls bei irgendeinem $b>1$ die volle
   RMS-Abweichung $R_{N,b}>0.10\sigma_{N,b}$ betraegt.
6. Sonst **block-scaling** (erwartet). Dann als Naechstes eine
   verborgene Zusammensetzung mit identischem erstem Read gegen
   spaetere Unterscheidbarkeit pruefen. Andernfalls die endliche
   Uebertragung der Startverteilung untersuchen, keine Suche.

[Programm](../../../../experiments/current/reference/fifo_source_blocks.py),
[synthetische Kontrollen](../../../../tests/test_fifo_source_blocks.py),
Kern `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`.
Ein Aufruf, ein CPU-Thread, hoechstens 120 Sekunden, 89 Belegungen,
66304 aktive Kopfupdates, drei Tangentenauswertungen, keine
Wiederholung. JSON und NPY, Felder 1, 4, 16, 64 mit Achsen $k$,
Zeit inklusive Start, A/links/rechts, x/y.

## Ergebnis des registrierten Aufrufs

**block-scaling**, ein Aufruf auf
[66462db](https://github.com/MemoryDynamics/Knoten/commit/66462dbef9f79d25a8088374b8f49e7cd599f210).
Groesste Abweichung vom archivierten Paar unter $5.66\cdot10^{-14}$,
Spiegelabweichung beim markierten Leser unter $2.13\cdot10^{-13}$.
Aus dem ersten horizontalen Schritt war die Zahl rechter Schreiber
in allen 87 Mehrquellenbelegungen bis auf weniger als $10^{-9}$
eines Schreibers rekonstruierbar. Bei $N=64$ liegen benachbarte
erste Schritte nur etwa $6.58\cdot10^{-8}$ auseinander; keine
Aussage ueber Detektoren mit unbekannter Aufloesung.

| Quellen $N$ | Bloecke $b$ | $\sigma_{N,b}$ | $\sqrt b\,\sigma_{N,b}$ | $R_{N,b}/\sigma_{N,b}$ |
|---:|---:|---:|---:|---:|
| 4 | 1 | 0.106421 | 0.106421 | 0.4081 % |
| 4 | 4 | 0.053292 | 0.106584 | 0.2970 % |
| 16 | 1 | 0.107259 | 0.107259 | 0.4119 % |
| 16 | 16 | 0.026905 | 0.107621 | 0.0933 % |
| 64 | 1 | 0.107466 | 0.107466 | 0.4128 % |
| 64 | 4 | 0.053816 | 0.107632 | 0.3004 % |
| 64 | 16 | 0.026957 | 0.107830 | 0.0935 % |
| 64 | 64 | 0.013486 | 0.107889 | 0.0245 % |

Die drei linearen Antworten sind $-0.106855$, $-0.107701$ und
$-0.107910$. Bei gleichbleibenden 64 Quellen ergibt ein einziges
gemeinsames Vorzeichen die 7.9686-fache Streuung gegenueber 64
unabhaengigen Vorzeichen. Dies sind gewichtete diskrete Gesetze,
keine Konfidenzintervalle. Die endlichen Abweichungen zwischen
verschiedenen $N$ zeigen auch: Die Zahl der Bloecke allein bestimmt
nicht die ganze Dynamik.

[Kennzahlen](fifo_source_blocks_2026-12-31.json),
[Ortsdaten](fifo_source_blocks_2026-12-31.npy),
[Archivkontrolle](../../../../tests/test_fifo_source_blocks_archive.py).
Alle 66304 aktiven Updates sind aus den alten Orten nachgeprueft.
Eine unabhaengige Differentiation mit imaginaerem Inkrement an
den archivierten Zustaenden bestaetigt die Steigungen.

**Gelernt:** Bei bekannter Vorbereitung verraet bereits der erste
Read die dynamisch relevante Belegung, daher als Naechstes die
Zuordnung alter Marken zu einzelnen Schreibern bei identischen
sichtbaren Altersverteilungen variieren.
