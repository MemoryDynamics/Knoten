# Gate ARCH-RECEIVER-BOUND-01: Gebundene Moden der festen Kernvorlage

Praeregistrierung vom 2026-12-23. Die [gescheiterte Aussenpraeparation](shared_memory_receiver_core_write_2026-12-23.md#ergebnis-des-registrierten-laufs)
liess rueckwaerts einen Innenrest. Geprueft wird, ob ein vorab
messbarer Teil derselben Terminalvorlage in der breiten gemeinsamen
Fernfeldluecke gebunden ist. Das unterscheidet einen diskreten
Anteil von langsamer Strahlung, zerlegt aber nicht den gesamten
Innenrest. Keine neue Frequenz- oder Laufzeitsuche zur Praeparation.

## Zaehlen und projizieren

In der Schwingungsform $a=A\cos(\sigma t)$,
$b=B\sin(\sigma t)$ ist die volle raeumliche Gleichung
symmetrisch, mit Diagonalbloecken $L_\pm-\sigma^2$ und
Nebendiagonalen $-2\omega_B\sigma$. Die lokalen Speicherbloecke
haben Eigenwerte $1-(\omega_B\pm\sigma)^2$ und werden nur fuer
die Nullstellensuche eliminiert. Es bleibt derselbe
[radiale Schur-Operator](shared_memory_receiver_scattering_2026-12-15.md#zwei-tatsaechliche-streugleichungen)
wie im Streutest, hier mit abklingenden statt einlaufenden
Fernkanaelen. Dass Q-Baelle innere Moden haben koennen, ist bekannt
([Kovtun, Nugaev und Shkerin](https://arxiv.org/abs/1805.03518));
geprueft wird der Ueberlapp im hiesigen Modell, nicht diese allgemeine
Existenzmoeglichkeit.

Eine nichtneutrale periodische Mode liegt auf der linearen
Festladungsflaeche. Auf dem koerziven Zweig ist ihre mitrotierende
quadratische Energie $E_2$ positiv. Die Ableitung des vollen
Pencils in Richtung der Mode ist $-4E_2/\sigma$; dies folgt
aus $L_+A=\sigma^2A+2\omega_B\sigma B$ und
$2E_2=\sigma^2\|B\|^2+\langle A,L_+A\rangle$.
Der negative Durchgang bleibt bei Schur-Elimination eines
invertierbaren Speicherblocks erhalten. Die Zunahme der
negativen Inertie liefert daher die Suchlogik fuers diskrete
Problem. Nichtmonotone Abtastwerte und Mehrfachdurchgaenge
werden nicht als einfache Moden gewertet.

Schreibe $Y_c=(A,0,0,\sigma B)$ und $Y_s=(0,B,-\sigma A,0)$
im realen Phase-Raum. Die Energieform hat Matrix
$M=\operatorname{diag}(L_+,L_-,I,I)$, ohne Faktor $1/2$.
Ist $T$ die alte Terminalvorlage, hat sie nur parallele
Speicherverschiebung und $\|\eta\|=1$. Ihr normierter Anteil
in einer Mode ist

$$
F_j=\frac{|\langle (L_+A)_m,\eta\rangle|^2}
{\langle Y_c,MY_c\rangle(1-z_B)}.
$$

Die Sinusprojektion ist hier null. Die Summe ist nur ein Anteil
der **quadratischen Terminalenergie**, nicht der $L^2$-Norm des
Innenrests. Die Energieorthogonalitaet wird numerisch kontrolliert.

## Feste Rechnung und Klassifikation

- Ein vorab festes Inset $[0.325,1.000]$ in der breiten Luecke
  $1-\omega_B<\sigma<\sqrt3-\omega_B$. Es vermeidet Pol und
  Laufkante und deckt weder die Randausschnitte noch die kleine
  Luecke ab. Unveraendertes Profil, Tail und Terminalvorlage.
  Die archivierten Profilwerte werden per SHA-256 abgeglichen.
- Zwei radiale Dirichletgitter $(R,h)=(144,1/4),(168,1/8)$
  mit zentrierter zweiter Differenz. Block-Inertie an den Enden;
  ganzzahliges Bisektieren nur der Inertiespruenge, Breite bis
  $4\cdot10^{-11}$, hoechstens 64 Durchgaenge pro Gitter.
  Die Eigenwerte sind Modenkoordinaten, keine Kandidaten fuer
  ein nachtraegliches Pulsband. Ein Thread, ein Aufruf, maximal
  90 Sekunden, keine Wiederholung. [Runner](../../../../experiments/current/reference/shared_memory_receiver_bound_modes.py)
  und [Vorabtests](../../../../tests/test_shared_memory_receiver_bound_modes.py).
- Wiederaufbau des Speicheranteils aus der vollen Gleichung.
  Normrelatives Residuum in beiden Feldern bis $2\cdot10^{-7}$,
  relativer $L^2$-Tail bei $r\ge120$ bis $10^{-4}$ und positive
  Modenenergie. Die auf Einheitsenergie normierte Kosinus-Gram-Matrix
  muss bis $10^{-4}$ betragsweise der Einheitsmatrix entsprechen.
  Vakuum-Nullkontrolle: Inertie an beiden Enden null.
- Dieselbe Zahl auf beiden Gittern, geordnete Modenfrequenzen
  bis $0.003$ Abweichung, Summe der Energieanteile hoechstens
  $1.001$ und zwischen den Gittern bis $0.025$ Abweichung.
  Nur mit diesen Kontrollen und in beiden Gittern mindestens
  $0.05$ Summenanteil und $0.005$ fuer mindestens eine Mode
  gilt `resolved-bound-overlap`. Wenn beide Gitter die
  Anteilsanforderung verfehlen und sonst gueltig sind,
  `no-resolved-bound-overlap-in-inset`. Gemischte oder ungueltige
  Ergebnisse bleiben `inconclusive`. Das sind numerische
  Profilbefunde, keine Intervallzertifikate fuer den Kontinuumsoperator.

Die Zahl der Moden und der Anteil entscheiden nicht, ob die
uebrige Strahlung hinreichend schnell ablaeuft oder ob sich
ein Kern von aussen erfolgreich beschreiben laesst. Kein
Puls-, Kernpaar- oder nativer FIFO-Lauf in diesem Gate.

## Ergebnis des registrierten Laufs

**`no-resolved-bound-overlap-in-inset`.** Der einmalige Lauf vom
2026-12-23 verwendete den vorab gepushten Stand
`809f06fbbfe107321ef526558b9a0fe458e93e4b`. Beide Gitter und
beide Vakuumkontrollen liefern Inertie $(0,0)$ an den Enden.
Der [Maschinenbericht](../../../dynamics/rotation/shared_memory_receiver_bound_modes_2026-12-23/summary.json)
und die [Gitter und Modenarrays](../../../dynamics/rotation/shared_memory_receiver_bound_modes_2026-12-23/modes.npz)
wurden separat auf korrekte Zuordnung und leere Modenarrays
geprueft. Es gibt keine Kandidaten, fuer die Randresiduum,
Eigenfrequenz oder tatsaechlicher Modenueberlapp zu berichten
waeren. Kein erneuter Ziellauf.

## Analytische Gegenpruefung der gesamten breiten Luecke

Die leere numerische Liste motiviert einen getrennten Beweis, der
auch die ausgesparten Randbereiche abdeckt. Er gilt fuer das
spezifizierte Vollmodell bei $0.69\le\omega_B\le0.70$ und fuer
$1-\omega_B<\sigma<\sqrt3-\omega_B$. Setze
$s=f^2$, $x_\pm=(\omega_B\pm\sigma)^2$ und sei $R$ die orthogonale
Plus/Minus-Transformation. Dann ist $1<x_+<3$ und
$0\le x_-\le4/25$. Die Speicherelimination liefert

$$
V=H(s)-R\operatorname{diag}(x_+,x_-)R^\top
-T R\operatorname{diag}\big((1-x_+)^{-1},(1-x_-)^{-1}\big)R^\top T,
\qquad T=I+s\operatorname{diag}(3,1),
$$

wobei $H(s)$ die Feld-Diagonalen **vor** Abzug der Frequenzen
enthaelt, also $5/2+21s+40s^2-6s(1+s)/(1-z_B)$ und
$5/2+7s+8s^2-2s(1+s)/(1-z_B)$. Da $x$ und $(1-x)^{-1}$
auf jedem der beiden hier verwendeten Intervalle wachsen, ist
der Ersatz $(x_+,x_-)\mapsto(3,4/25)$ eine untere Schranke fuer
$V$ in quadratischer Form. Auch der Ersatz $(1-z_B)^{-1}\mapsto100/51$
in $H$ gibt wegen der negativen Vorfaktoren eine untere Schranke.
Damit gilt $V\succeq C_0+s C_1+s^2 C_2$. $C_0$ hat die Eigenwerte
$0,1207/1050$. Fuer die beiden anderen symmetrischen Matrizen
lauten die Sylvester-Daten:

| Matrix | Erster Diagonaleintrag | Determinante |
| --- | ---: | ---: |
| $C_1$ | $1705/238$ | $2893679/509796$ |
| $C_2$ | $11961/476$ | $353533/4046$ |

Beide sind positiv definit; die Bruche stehen im
[separaten exakten Test](../../../../tests/test_shared_memory_receiver_bound_modes.py).
Fuer einen quadratintegrablen radialen Nullmodus $Y$ mit $Y(0)=0$
waere somit $0=\|Y'\|^2+\langle Y,VY\rangle\ge\|Y'\|^2$.
Eine konstante quadratintegrable Loesung ist null, und die
invertierbaren Speicherbloecke erzwingen dann auch null im
Speicher. Also gibt es **keinen gebundenen radialen Modus im
offenen breiten Frequenzspalt**. Das ist eine analytische
Erweiterung nach dem registrierten Lauf, kein zusaetzlicher
numerischer Testpunkt oder weiteres Gate.

**Lernpunkt:** Diese breite Luecke kann den Innenrest nicht als
gebundene Mode erklaeren. Langsame Strahlung, die kleine Luecke,
Bandkanten und der Speicherpol bleiben durch diesen Beweis offen.
Kein Schluss, welcher dieser Beitraege den Rest tatsaechlich
erzeugt, und kein Nachweis einer von aussen praeparierten Kernspur.
