# Mehr verborgene Richtungen: mehr Zufall?

Stand 2026-12-27. Analytische Auswertung **nach**
[FIFO-ANGLE-01](../project/meta/preregistration/fifo_hidden_angle_2026-12-27.md#ergebnis-des-registrierten-aufrufs).
Die Verteilungsannahme ist neu. Kein weiteres Gate und keine
Schaetzung von Haeufigkeiten aus den ausgewaehlten Winkelproben.

## Gleiche Bereiche, andere Mittelwerte

Die vier moeglichen Wertebereiche koennen bei frei veraenderlichem
Winkel von einer gemeinsamen additiven Darstellung nachgebildet
werden. Deren vier Mittelwerte muessen aber weiterhin
$E[U_{00}]-E[U_{01}]-E[U_{10}]+E[U_{11}]=0$ erfuellen, sofern
die Eingaben unabhaengig vom Hintergrund gesetzt werden.

Wir untersuchen dieselbe native Praeparation mit genau zwei
verborgenen Einheitsvektoren in $m$ verborgenen Dimensionen.
Sei $t$ ihr Skalarprodukt. Nehme fuer alle vier Einstellungen
dasselbe symmetrische Winkelkosinusgesetz mit $E[t^2]=1/m$ an.
Unabhaengige isotrope Richtungen erfuellen beides: Nach Drehung
des ersten Vektors auf die erste Achse haben alle Komponenten
des zweiten denselben quadratischen Mittelwert, die Summe ist
eins. Das ist eine **Annahme ueber die Praeparation**, kein
hergeleitetes Rauschgesetz. Die Rechnung braucht keine gemeinsamen
Zufallsziehungen zwischen den Einstellungen.

Schreibe $W(t)=U_{00}(t)-U_{01}(t)-U_{10}(t)+U_{11}(t)$ und
$H(t)=[W(t)+W(-t)]/2$. Aus den archivierten Intervallen der
direkten Formel folgt nach aussen gerundet:

| Kontext | $H(0)$ | $H(1)$ |
|---|---:|---:|
| 0 | $[429529,429533]$ | $[-3026,-3021]$ |
| 1 | $[292859,292863]$ | $[-1883,-1878]$ |

Einheit $10^{-15}$. Die drei Exponentialraten je Einstellung sind
kleiner als $0.01$, da $p\le e^{-1/2}/64$ und $q\le e^{-1/2}/128$.
Die Summe der vier archivierten Kruemmungsgrenzen ist in beiden
Kontexten kleiner als $2.24\cdot10^{-7}$. Zweimaliges weiteres
Ableiten bringt daher $\sup |H^{(4)}|<2.24\cdot10^{-11}$.

Das Polynom $H(0)+(H(1)-H(0))t^2$ stimmt mit $H$ an $-1,0,1$
und mit der Ableitung bei null ueberein. Der Hermite-Rest hat
als Faktor $t^2(t^2-1)/24$, im Betrag hoechstens $1/96$.
Damit gilt fuer beide Kontexte

$$
\left|E[W]-(1-1/m)H(0)-H(1)/m\right|<2.34\cdot10^{-13}.
$$

Fuer jedes $m\ge2$ folgt **$E[W]>1.45\cdot10^{-10}$**.
Das exakte Mittel passt also nicht zur gemeinsamen additiven
Darstellung. Diese Feststellung ist keine robuste Identifikation
bei beliebiger Genauigkeit. Die fruehere Toleranz von $10^{-10}$
pro Wert erlaubt einen Fehler von $4\cdot10^{-10}$ in der
Differenz. Schon im zweiten Kontext bleibt der Mittelwert fuer
alle $m\ge2$ darunter. Keine nachtraegliche Senkung der Schwelle.

Im Gegensatz dazu sinkt die Streuung einer einzelnen Antwort:
Sei $B_i=\sum_j |A_{ij}| B_{ij}e^{B_{ij}}$ fuer die Koeffizienten
der Winkelformel $U_i=\sum_j A_{ij}e^{-B_{ij}t}$. Dann ist

$$
\operatorname{Var}(U_i)\le E[(U_i(t)-U_i(0))^2]\le B_i^2/m.
$$

Der Winkel konzentriert sich nahe der Orthogonalitaet. Dies gilt
bei **festen Laengen und zwei Richtungen**, nicht fuer beliebig
viele aktive Quellen oder eine mit der Dimension wachsende Energie.

## Liefert der kleine FIFO eine dauerhafte Quelle?

Nein, in diesem Regime klingt sogar die gesamte Bewegung ab.
Sei $v_n=x_n-x_{n-1}$ der volle Vektor. Die reine Repulsion
ohne Anregung liefert mit $g\le1$ fuer jede gefuellte Historie

$$
\|v_{n+1}\|\le\eta\sum_{j=1}^3w_j
   \sum_{l=0}^{j-1}\|v_{n-l}\|
\le \frac{11}{256}\max_{0\le l\le2}\|v_{n-l}\|.
$$

Hier ist $\eta=1/16$ und $\sum j w_j=11/16$. Nach jeweils drei
weiteren Schritten betraegt das Maximum hoechstens $11/256$ des
vorherigen Werts. Die Summe aller kuenftigen Schrittlaengen ist endlich;
die Position konvergiert. Fuer beliebige verborgene Dimension
liefert dieses kleine System also vorbereitungsabhaengige kurze
Antworten, keine stationaere Quelle neuer sichtbarer Fluktuationen.
Kein Schluss auf den gemischten L3-Kernel mit langem Gedaechtnis.

## Naechste entscheidbare Frage

Bei den [archivierten L3-Leerstarts](../project/meta/preregistration/fifo_native_empty_formation_gate_2026-12-14.md)
nach abgeschlossener Formation allein die frischen Innovationen
abschalten. Fuer eine sichtbare Projektion der Inkremente sei

$$
R_n=v_n-2\cos(\theta)v_{n-1}+v_{n-2}.
$$

Beim idealen Umlauf verschwindet $R_n$ unabhaengig von Mittelpunkt,
Phase und Drehsinn. Die Frequenz ist vorgegeben, nicht neu zu fitten.
Bleibt die Bewegung erhalten, waehrend $R_n$ gegen null geht, ist
das mit einer verborgenen Uhr vertraeglich, nicht schon eine Quelle
frischer Innovationen. Stillstand muss gesondert erkannt werden.

Mit unabhaengigem additivem Gaussinput der Staerke $\varepsilon$
ist $R_n$ bedingt auf die gesamte Vergangenheit normal mit beliebigem
Mittel und Varianz $\varepsilon^2$ (feste Einheitsprojektion).
Daher ist $E[\exp(-sR_n^2/\varepsilon^2)\mid\mathrm{Vergangenheit}]
\le(1+2s)^{-1/2}$ fuer $s>0$. Iteration ueber $N$ vorab feste
aufeinanderfolgende Schritte und Markovs Ungleichung mit
$s=(1/a-1)/2$ geben fuer $0<a<1$

$$
\Pr\left[\sum R_n^2\le Na\varepsilon^2\right]
\le(ae^{1-a})^{N/2}.
$$

Die Residuen muessen dafuer nicht unabhaengig sein. Die Schranke
gilt fuer ein vorab festes Fenster ohne Auswahl nach dessen
Ergebnis. Sie ist kein nachtraeglicher p-Wert fuer die alten
Archive. Der [registrierte Abschaltvergleich](../project/meta/preregistration/fifo_l3_switch_off_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
testet zusaetzlich die offene Vorhersage ueber ein ganzes
Speicherfenster an acht gebildeten L3-Umlaeufen. Ein verbleibendes Residuum
koennte auch von einer zweiten Frequenz oder einem Transienten
stammen; es beweist keinen fundamentalen Zufall.
