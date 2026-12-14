# Gate FIFO-DIRECTION-01: Querantwort auf selbst geschriebene Historien

Praeregistrierung vom 2026-12-14. Ausgangspunkt ist das
[bestandene 2D-Gate](paper_i_critical_native_gate_2d_2026-12-12.md).
Hier wird nur $H=2$ gegen $H=3$ variiert. Der
[Ein-Schritt-Befund](../../../../docs/status/paper_claims.md#claim-register)
an vorbereiteten Geometrien soll auf nativ geschriebene Historien
unter Rauschen uebertragen werden. Kein Umlauf- oder Formationsclaim.

## Modell und Messgroesse

Unveraendertes natives `src` aus `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`,
dieselbe NumPy-API, $d=2$, leerer Start, $q=1/2$, Delta-Deposition,
Speichermasse eins, nur repulsiver Gausskernel mit Amplitude und $R$
gleich eins, $\varepsilon=1/64$, $\eta=4$. Beide Arme verwenden
`memory_factor=2`, sodass `max_memory=2` bzw. `3` den Horizont festlegt.
Der Gain wird bewusst nicht neu kritisch eingestellt: Die lineare
Gewichtssumme steigt durch den zusaetzlichen Eintrag von 1 auf 2.
Das ist kein Vergleich transportkritischer Regime.

Aus jedem Lauf werden nur $x_{30},\ldots,x_{33}$ gespeichert.
Schreibe $v_j=x_j-x_{j-1}$, und verwende ausschliesslich die Antwort
von $n=32$ nach $33$. Mit $w_2=1/8$ (im Zweiplatzarm nur als
rechnerischer Vergleich) ist

$$
b_n=\eta w_2 e^{-\|v_n+v_{n-1}\|^2/(2R^2)},\qquad
X=\frac{b_n\det(v_{n-1},v_n)}{\varepsilon\|v_n\|},\qquad
Z=\frac{\det(v_n,v_{n+1})}{\varepsilon\|v_n\|}.
$$

Aus dem nativen Update folgt $Z=\beta X+N$ mit $\beta=0$ fuer $H=2$
und $\beta=-1$ fuer $H=3$. Bedingt auf die bisherige Historie ist $N$
standardnormal, weil die neue Innovation unabhaengig und isotrop
ist. Der Vorzeichenwechsel gilt fuer die Drift, nicht fuer jeden
verrauschten Schritt. Kein Geschwindigkeitsfilter; exakt null oder
nichtfinite Daten fuehren zu technischem Abbruch.

## Replikate und Entscheidung vor dem Lauf

Zwei feste unabhaengige Seed-Gruppen mit je 8192 Laeufen:
`130000..138191` und `160000..168191`. Seeds sind zwischen Armen
gepaart, aber innerhalb eines Arms ist die Replikationseinheit die
ganze Bahn. Keine Auswahl nach Form, Richtung oder Geschwindigkeit.
Je Gruppe und Arm gilt $\hat\beta=\sum XZ/\sum X^2$ ohne Achsenabschnitt.
Das bedingte Normalintervall hat Halbbreite
$\Phi^{-1}(1-0.05/8)/\sqrt{\sum X^2}$ (Bonferroni fuer vier
zweiseitige Intervalle; Paarung erfordert keine Unabhaengigkeit
zwischen Armen).

1. **Nullkontrolle $H=2$ zuerst.** Beide Intervalle vollstaendig in
   `[-0.20, 0.20]`; sonst technischer Stopp vor dem dritten Speicherplatz.
2. **$H=3$.** Beide Intervalle vollstaendig in `[-1.35, -0.65]`: `pass`.
   Beide vollstaendig und in derselben Richtung ausserhalb des Bands:
   `fail` fuer den deklarierten Test. Andernfalls `inconclusive`.
3. **Budget.** Ein Aufruf, maximal 300 Sekunden und ein CPU-Thread,
   hoechstens 1,081,344 native Updates. Kein Nachlaufen, keine
   Nachjustierung, kein Folgegate im Runner. Unvollstaendige Ausgabe
   zaehlt nicht als fachlicher Abschluss. Ausgabepfad vorab pruefen.

Der [Runner](../../../../paper/paper_i/scripts/native_transverse_gate.py)
nutzt fuer beide Arme den vorhandenen Simulator. Ein Pass stuetzt
die Querantwort an real geschriebenen Historien, nicht die Entstehung
eines eigenstaendigen gleichsinnigen Umlaufs. Ein Fail ist zuerst als
Widerspruch zwischen Messung, Implementierung und Vorhersage zu
klaeren, nicht als Ausloeser fuer eine Parametersuche.
