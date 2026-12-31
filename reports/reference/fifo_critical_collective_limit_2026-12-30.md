# Welche Knotenzahl zaehlt fuer ein gemeinsames Feld?

Stand 2026-12-30. **Analytische Referenz, kein neuer Modelllauf.**
[Impuls und Arbeit](../project/meta/preregistration/fifo_critical_impulse_work_2026-12-30.md#ergebnis-des-registrierten-aufrufs)
fixieren die Traegheit nur bei vorgegebenem Kraftanschluss.
Welche relative Normierung laesst das gegenseitige Lesen zu?
Und kann eine wachsende Zahl von Quellen bei fester Gesamtstaerke
frische Fluktuationen endlicher Groesse erklaeren?

- Beim vorhandenen Paar gibt es im langsamen kritischen Grenzfall
  eine reziproke Normierung bis auf eine gemeinsame Konstante.
  Sie muss nicht mit der am Einzelkopf angesetzten uebereinstimmen.
- In einer **gesetzten** Erweiterung auf $P$ gleich gewichtete
  Leser wirken $k$ veraenderte Quellen auf einen anderen Leser
  hoechstens wie $k/(P-1)$ auf festen Zeitintervallen. Das gilt
  auch mit Rueckwirkung und ohne statistische Unabhaengigkeit.
- Fuer unabhaengig gleich verteilte Startdaten ist der typische
  Fehler eines Lesers gegen das entsprechende mittlere Feld
  hoechstens von Ordnung $1/\sqrt{P-1}$. Die beiden Schranken
  gelten schon **vor** dem langsamen Grenzuebergang.

Das ist weder eine Mindestzahl fuer Quantisierung noch eine
Ableitung mehrerer Schreiber aus einer Einzelspur.

## 1. Was gesetzt ist

Fuer $P=2$ verwenden wir den reziproken Arm der vorhandenen
[Paarregel](../../src/emergenz_knoten/reciprocal_nodes.py), ohne
Bremse und frischen Zufall. Fuer $P>2$ ist das arithmetische Mittel
der **anderen** Geschichten eine zusaetzliche Modellannahme. Anders
als bei [REF-L3-SYNC-01](../project/meta/preregistration/fifo_l3_shared_mean_2026-12-28.md)
bleibt der eigene kritische Term separat erhalten.

Alle haben dieselbe endliche Laenge $H=m+1\ge2$ und den gleichen
Delta-deponierten Doppelkern
$K(d)=\exp(-\|d\|^2/2)-(7/2)\exp(-\|d\|^2/18)$.
Schreibe $g=\nabla K$, $-g(d)=c(\|d\|)d$,
$\kappa=c(0)=11/18$. Fuer die nichtnegativen Gewichte des Typs $i$
sei $W_i=\sum_{\ell=0}^m w_{i\ell}$,
$\mu_{ri}=\sum_{\ell=1}^m \ell^r w_{i\ell}$ mit $\mu_{1i}>0$,
$B_i=(\mu_{2i}+\mu_{1i})/(2\mu_{1i})$.
Endlich viele moegliche Typen mit $W_i\le W_*$. Setze die
Selbstkopplung je Typ auf $1/(\kappa\mu_{1i})$.
Gleicher gemeinsamer Kreuzparameter $\delta^2\chi$, $\chi>0$.
Mit $v_{i,n}=x_{i,n+1}-x_{i,n}$ gilt synchron

$$
\begin{aligned}
v_{i,n}
 &= -\frac{\sum_{\ell=1}^m w_{i\ell}g(x_{i,n}-x_{i,n-\ell})}
             {\kappa\mu_{1i}}-\delta^2\chi A_{i,n},\\
A_{i,n}
 &=\frac{1}{P-1}\sum_{j\ne i} h_{j,n}(x_{i,n}),\qquad
h_{j,n}(x)=\sum_{\ell=0}^m w_{j\ell}g(x-x_{j,n-\ell}).
\end{aligned}
$$

Beim Fremdlesen zaehlt Alter null mit. Keine Renormierung der
FIFO-Gewichte. Die Skalierung ist eine schwache Wechselwirkung
bei festem $H$, keine Verfeinerung bei fester physischer
Speicherdauer. Keine stationaeren Innenverteilungen erforderlich.
Fuer den Beweis genuegt die Gleichung auch bei zusammenfallenden
Positionen; die Paar-API verlangt anfangs positiven Radius und
Zentrenabstand.

## 2. Zwei Schranken am endlichen FIFO

Es gelten $\|g\|\le G=(1+7/6)e^{-1/2}$ und
$\|Dg\|\le L=1+7/18$ global, siehe auch die
[Gauss-Schranken](../../docs/reference/memory_pair_finite_separation.md).
Auf der Einheitskugel gilt sogar $\|Dg\|\le\kappa$.
Denn $c(r)$ faellt dort von $\kappa$ aus und bleibt positiv.
Der radiale Eigenwert von $-Dg$ ist
$(1-r^2)e^{-r^2/2}-(7/18)(1-r^2/9)e^{-r^2/18}$,
also mindestens $-7/18$ und hoechstens $c(r)$.
Alle tangentialen Eigenwerte sind $c(r)$.

Fixiere $T>0$, $n\delta\le T$, Anfangsschritte von Norm
hoechstens $\delta R_0$ und verlange

$$
R=R_0+\chi W_*GT,\qquad m\delta R\le1 .
$$

Dann bleiben alle Schrittweiten bis zur Zeit $T$ bei hoechstens
$\delta R$: Der Eigenanteil ist durch die groesste bisherige
Schrittweite beschraenkt, der Zuwachs pro Update durch
$\delta^2\chi W_*G$. Induktion schliesst die Kugelbedingung.
Dieselbe Aussage gilt bei Ersatz des Fremdmittels durch dessen
Erwartungswert. Alle folgenden Konstanten sind unabhaengig von $P$.

**Eingriff.** Veraendere beliebig die Startgeschichten und ggf.
Typen von $k<P$ Schreibern innerhalb dieser Annahmen. Vergleiche
die beiden voll rueckgekoppelten Entwicklungen. Fuer alle
unveraendert gestarteten Koepfe gilt mit
$C_T=\chi W_*GT\exp(\chi W_*LT^2)$

$$
\max_{0\le s<n}\frac{\|v_{i,s}-v'_{i,s}\|}{\delta}
\le 2 C_T\frac{k}{P-1},\qquad
\|x_{i,n}-x'_{i,n}\|\le 2T C_T\frac{k}{P-1}.
$$

Zum Beweis sei $D_n$ das Maximum links ueber alle nicht
intervenierten Leser, $D_0=0$. Der Eigenanteil an der Differenz
ist hoechstens $\delta D_n$, weil ein Abstand zum Alter $\ell$
eine Summe von $\ell$ Schritten ist und die lokale
Lipschitzkonstante genau zur kritischen Normierung passt.
Jeder nicht intervenierte Quellort und der Leser weichen um
hoechstens $n\delta D_n$ ab. Fuer eine veraenderte Quelle genuegt
die grobe Schranke $2W_*G$, unabhaengig von ihrer Lage. Damit

$$
D_{n+1}\le(1+2\delta\chi W_*L\,n\delta)D_n
         +2\delta\chi W_*G\,k/(P-1).
$$

Aufsummieren und $1+u\le e^u$ liefern die Behauptung.
Fuer einen vorgegebenen Ausschlag $d>0$ der skalierten
Schrittweite ist also $k\ge d(P-1)/(2C_T)$ **notwendig**,
nicht hinreichend. Das ist eine Schranke fuer die Zahl der
geaenderten Quellen, nicht fuer die Zahl nachgewiesener Teilchen.

**Fluktuation.** Nur jetzt seien Startgeschichten einschliesslich
Typen unabhaengig und identisch verteilt. Kopple jeden Kopf an
eine Vergleichsbahn mit exakt seinem Start. In jeder Vergleichsbahn
ersetze $A_{i,n}$ durch $\bar h_n(\bar x_{i,n})$ mit
$\bar h_n(x)=\mathbb E[\bar h_{j,n}(x)]$, wobei rechts eine
unabhaengige Vergleichsquelle nach derselben Rekursion gelesen wird.
Die Gesetze werden schrittweise aus den alten Gesetzen bestimmt;
die Vergleichsbahnen sind unabhaengig. Bedingt auf den Vergleichsleser
sind die $P-1$ anderen Vergleichsbeitraege unabhaengig, von Norm
hoechstens $W_*G$ und haben genau den geforderten Mittelwert.
Der RMS-Fehler ihres Mittels ist also hoechstens
$W_*G/\sqrt{P-1}$, auch wenn jeder einzelne zeitlich korreliert ist.

Setze jetzt $D_n$ gleich der $L^2$-Norm des zeitlichen Maximums
der skalierten Schrittdifferenz **eines** gekoppelten Lesers.
Im Fremdterm Vergleichsquellen addieren und subtrahieren.
Die Ortsfehler des Lesers und die gemittelten Quellortfehler
kosten nach Dreiecksungleichung in $L^2$ und Austauschbarkeit
wieder hoechstens $2W_*L\,n\delta D_n$. Damit gilt dieselbe
Rekursion mit $2k/(P-1)$ ersetzt durch $1/\sqrt{P-1}$. Folglich

$$
\left(\mathbb E\max_{0\le s<n}
  \frac{\|v_{i,s}-\bar v_{i,s}\|^2}{\delta^2}\right)^{1/2}
 \le\frac{C_T}{\sqrt{P-1}} .
$$

Die RMS-Ortsabweichung bis $T$ ist hoechstens das $T$-Fache.
Die Schranke ist nicht simultan fuer das Maximum ueber alle
Leser. Sie trennt den Zufall im **eigenen Start** von der
Streuung um das mittlere Feld. Mit gemeinsam zufaelliger
Praeparation und bedingt unabhaengigen, gleich verteilten Starts
bleibt das **bedingte** mittlere Feld selbst zufaellig.
Nichts hiervon erzeugt oder widerlegt fundamentalen Zufall.

## 3. Langsame Bewegung und reziproke Bilanz

Jetzt zusaetzlich anfangs gleichfoermige Schritte $\delta V_i^0$,
$\delta\downarrow0$, $T$ fest. Mit
[derselben Projektion](fifo_critical_head_inertia_2026-12-30.md#1-antwort-auf-einen-einzelnen-kraftimpuls)
$Z_{i,n}$ und $U_{i,n}=Z_{i,n}/\delta$ gilt fuer die Grenzbahnen

$$
\dot X_i=V_i,\qquad
B_i\dot V_i=-\frac{\chi}{P-1}\sum_{j\ne i}W_j g(X_i-X_j).
$$

**Fehler gleichmaessig in $P$.** Das Einfrieren der fremden
Historie am momentanen Quellkopf kostet in $A_{i,n}$ hoechstens
$L\delta R\max_j\mu_{1j}$. Der nichtlineare Selbstrest ist
$O(\delta^3)$, denn alle Selbstabstaende sind hoechstens
$m\delta R$ und $\kappa-c(r)=O(r^2)$. Somit ist der Schritt
von $U$ ein Euler-Schritt mit Rest $O(\delta^2)$. Fuer den
Ort braucht man keinen schnellen Zerfall aller Altersmoden:
$Z_{i,n}$ ist ein konvexes Mittel vergangener Schritte. Fuer
jede Verschiebung um $j\le m$ stimmen die summierten Schritte
bis auf zwei Randstuecke ueberein. Also

$$
\left\|x_{i,n}-x_{i,0}-\delta\sum_{s=0}^{n-1} U_{i,s}\right\|
\le 2m\delta R .
$$

Die rechte Seite der Grenzgleichung ist im Maximum ueber die
Koepfe gleichmaessig Lipschitz (Fremdmittel statt Fremdsumme).
Vergleich der **summierten** Gleichungen mit der integrierten
Grenzgleichung und diskretes Gronwall ergeben bei gleichen
Anfangswerten $\max_{i,n\delta\le T}(\|x_{i,n}-X_i(n\delta)\|+
\|U_{i,n}-V_i(n\delta)\|)=O_T(\delta)$. Kein kumulierter
Randfehler pro Schritt. Das ist keine Kontrolle beliebig langer
Zeiten bei festem $\delta$.

**Kraftnormierung.** Sollen die mit der Einzelprobe gemessenen
$M_i=B_i/a_i$ im Grenzsystem einen abgeschlossenen mechanischen
Impuls und paarweise konservative Arbeit liefern, muessen fuer
beliebige Konfigurationen die Vorfaktoren $W_j/a_i$ und
$W_i/a_j$ uebereinstimmen. Notwendig ist dies schon bei einem
Paar mit $g\ne0$ (weitere Quellen paarweise ins Unendliche
ruecken). Hinreichend ist also dieselbe Bedingung wie im
[frueheren linearen Vergleich](../../docs/reference/memory_pair_reduction.md#3-kontinuierlicher-lokaler-vergleich),
diesmal bei endlichem $H$ und ohne Taylorentwicklung des
Kreuzkerns am Ursprung:

$$
a_i W_i=\lambda>0,\quad M_i=B_i W_i/\lambda,\quad
\mathcal E=\sum_i\frac{M_i}2\|V_i\|^2+
\frac{\chi}{\lambda(P-1)}\sum_{i<j}W_iW_j K(X_i-X_j).
$$

Ableiten gibt $\dot{\mathcal E}=0$ und
$\sum_i M_i\dot V_i=0$. Das liefert nur Verhaeltnisse bei
**geforderter** Bilanz. Die Paar-API schreibt einen gemeinsamen
Kreuzschritt, keine externe Krafteinheit vor. Bei $a_i=\alpha_i$
ist $\alpha_i W_i$ nicht automatisch konstant. Die Beschleunigung
im gleichen Fremdfeld haengt ausserdem von $1/B_i$ ab.
Reziprozitaet garantiert also keine universelle Fallbewegung.
Der Doppelkern hat auch keinen Newtonschen Fernbereich.

Die exakte Bilanz ist eine Eigenschaft des **Grenzsystems**.
Bei festem Schritt sehen auch gemeinsam bewegte Leser bereits
die Verschiebung ihrer alten Quellen. Beispielsweise sind bei
gleichem momentanen Ort und identischen gleichfoermigen Schritten
$\delta V$ die beiden Fremdgradienten
$-\kappa\delta\mu_{1j} V+O(\delta^3)$ gleichgerichtet, nicht
entgegengesetzt. Das ist ein algebraisches Beispiel zur Leseregel,
kein zugelassener Nullabstandsstart der Paar-API. Siehe die
[exakte Translationspruefung](fifo_pair_translation_balance_2026-12-23.md).
Ein nicht bilanzierter Anteil koennte zu weiteren Freiheitsgraden
gehoeren; diese sind damit nicht hergeleitet.

## 4. Konsequenz fuer die Feldhypothese

Die Gesamtteilchenzahl des Universums bestimmt weder $P$ noch
die Zahl wirksamer Quellen eines einzelnen Schreibers. Unter der
gesetzten dichten Mittelung verschwindet die Streuung durch die
endliche Stichprobe bei festem $T$. Bei unabhaengigen Quellen
mit **festen** normierten Gewichten $p_j$ statt Gleichgewichtung
enthaelt schon die elementare Varianz des Mittelwerts den Faktor
$\sum_j p_j^2$. Dessen Kehrwert zaehlt effektiv beteiligte Quellen
in dieser einen Messung. Fuer korrelierte Quellen kommen
Kovarianzen hinzu; das ist kein dynamischer Satz fuer andere
Kopplungsgraphen. Lokale Wechselwirkung, gemeinsame verborgene
Zustaende, wachsende Zeiten und die Skala der mit $\sqrt P$
verstaerkten Fluktuationen sind hier nicht erledigt.

Im mechanischen Grenzsystem kann man bei identischen Orten und
ruhenden Koepfen zwei gleiche Massen mit entgegengesetzten
beliebig kleinen Geschwindigkeiten versehen. Der Gesamtimpuls
bleibt null und die Energieaenderung ist $M\|V\|^2$. Das
Grenzsystem besitzt daher keine kleinste positive **klassische
Energieaenderung** dieser Praeparationen. Das ist keine Aussage
ueber das Spektrum eines Quantenoperators. Diskrete Frequenzen
oder diskrete Schreibvorgaenge liefern allein keine quantisierte
Energieuebertragung. Es fehlt eine abgeleitete Auslese, siehe den
[Vergleich mit einer einzelnen Anregung](fifo_coherence_coincidence_2026-12-28.md).

**Literatureinordnung.** Die Kopplung an unabhaengige
Vergleichsbahnen ist eine Standardmethode, siehe
[Chaintron und Diez, Abschnitt 2.3.1](https://arxiv.org/abs/2106.14812).
[Pinasco, Rodriguez Cartabia und Saintier](https://arxiv.org/abs/2006.08856)
studieren Mittelwertgrenzen bei Verzoegerung und unterscheiden
individuelle Geschichten von der Spur einer Wolke.
[Golse, Mouhot und Ricci](https://arxiv.org/abs/1309.0222)
behandeln Lipschitz-Wechselwirkungen und empirische Masse.
Die Anwendung oben nutzt eigens den kritischen FIFO, die lokale
Schaerfe der Kernschranke und eine feste langsame Beobachtungszeit;
keine allgemeine Neuheitsbehauptung zum mittleren Feld.

[Algebraische Kontrollen](../../tests/test_fifo_critical_collective_limit.py)
pruefen die Summen, die Normalisierung und die Stichprobenvarianz
an synthetischen Eingaben. Der spaetere
[Abgleich am ungleichen Paar](../project/meta/preregistration/fifo_critical_pair_balance_2026-12-30.md#ergebnis-des-registrierten-aufrufs)
stuetzt die Gewichtung $B_i W_i$ gegen $W_i$ und $B_i/\alpha_i$
im untersuchten langsamen Bereich. Kein Widerspruch zum
[frequenzabhaengigen Paartransfer](memory_pair_dynamic_reciprocity_2026-11-21.md):
bei ungleichen Filtern erzeugt eine konstante Normierung keine
exakte Symmetrie der Kopfantwort bei beliebiger Frequenz.
Der [Blockvergleich](../project/meta/preregistration/fifo_source_blocks_2026-12-31.md#ergebnis-des-registrierten-aufrufs)
prueft eine diskrete Startfamilie mit festem Leser und zufaelligen
B-Quellen. Er stuetzt dort die Abnahme mit der Zahl unabhaengiger
Startbloecke, nicht die Allgemeinheit der beiden Schranken.
