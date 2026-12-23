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
