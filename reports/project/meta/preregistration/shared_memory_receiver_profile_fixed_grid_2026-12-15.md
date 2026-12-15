# Gate ARCH-RECEIVER-PROFILE-02: derselbe Kern auf festem Sensitivitaetsgitter

Praeregistrierung vom 2026-12-15. Der
[erste Aufruf](shared_memory_receiver_profile_2026-12-15.md#technischer-abschluss-des-ersten-aufrufs)
scheiterte technisch an der feineren adaptiven Sensitivitaet.
Der Abbruch bleibt offen dokumentiert und wird nicht noch einmal
ausgefuehrt. In diesem getrennten Vergleich aendert sich
**nur die lineare Sensitivitaetsdiskretisierung**. Zentralfrequenz
($\nu_M(z_0)=7/40$), gemeinsame nichtlineare Profilgleichung,
Rechengebiete, Randbedingungen, Sofortabgleich, die vier
Ladungs-Stencilwerte $z_0\pm10^{-6}$ und das
[Festladungs-Kriterium](shared_memory_receiver_profile_2026-12-15.md#zwei-ableitungswege)
bleiben gleich. Kein Lauf zweier Traeger und kein Frequenzscan.

## Festgelegte Alternative und Kontrollen

Der [Runner](../../../../experiments/current/reference/shared_memory_receiver_profile_fixed_grid.py)
liest die nichtlineare Profil- und Ladungsrechnung unveraendert
aus dem eingefrorenen ersten Runner ein. Fuer $y=s f_z$ wird der
[an Testloesungen gepruefte direkte Robin-Loeser](../../../../experiments/current/reference/receiver_radial_linear.py)
verwendet. Auf dem kuerzeren Gebiet: genau 32000 gleichmaessige
Intervalle; auf dem laengeren: 64000. Ursprungsauslese per
einseitiger zweiter Ordnung; der lineare Residualcheck erfolgt
an der mit Gitterweite zum Quadrat skalierten Matrix und muss
unter $10^{-8}$ bleiben. Beide Dateien des ersten Profil- bzw.
Robin-Loesers werden gegen `4cd79a39821a08fcd0ff750e1bf129162ae99100`
geprueft. Es wird keine Kandidatenalternative an den Zielwerten
nachgestellt.

Wie zuvor: normiertes Zentrum zwischen 0.7 und 1, Ableitung
hoechstens $10^{-7}$, Randwert unter $10^{-5}$, viriales
Residuum unter $10^{-6}$ und transformiertes ODE-Residuum unter
$10^{-5}$. Relative Abweichung von $Q,Q'$ zwischen den
beiden Stufen hoechstens $2\cdot10^{-4}$ und zwischen
Sensitivitaet und Stencil hoechstens $10^{-3}$. Die beiden Stufen
pruefen gemeinsam Gebiet und Diskretisierung, nicht einzeln
deren Fehleranteile. `both-negative-slope` nur bei gueltigen
Kontrollen und $Q'/Q<-10$ in beiden Modellen; bei gueltiger Rechnung,
aber verfehlter Marge `slope-margin-not-met`. Andernfalls
`profile-comparison-inconclusive` oder technisch abgebrochen.
Das Kriterium nominiert einen numerischen Referenzkern, kein
Intervallzertifikat des unendlichen Raums.

Ein Aufruf, ein CPU-Thread, maximal 90 Sekunden, sechs
nichtlineare Profilrechnungen und vier direkte lineare Loesungen.
Keine Nachjustierung oder Wiederholung. Die unverdichteten
radialen Profilwerte der feineren Stufe werden reproduzierbar
archiviert. Dieser Vergleich ist noch kein Streuversuch.

## Ergebnis des freigegebenen Abgleichs

**`both-negative-slope`.** Am unveraendert definierten Profilpunkt
$z_0=0.488685181412086$, $\omega_0=0.699060213008927$,
erfuellen beide Modelle die vorab festgelegten Bilanz-, Rand-
und Vorzeichenkontrollen. Die profilabgeglichene Sofortkontrolle
hat dasselbe $u$-Profil, aber wegen ihres anderen kinetischen
Terms eine andere interne Ladung und Ableitung.

| Modell | $Q$ | $Q'/Q$ | Relativer Unterschied zum Ladungsstencil |
| --- | ---: | ---: | ---: |
| Memory | 1532219.892 | -7501.240 | $1.43\times10^{-5}$ |
| Sofortkontrolle | 887667.610 | -4341.045 | $6.86\times10^{-6}$ |

Beide Gitter-/Gebietsvergleiche liegen unter $5.16\times10^{-6}$.
Der groesste lineare Residualbetrag der feineren Rechnung liegt
unter $1.02\times10^{-9}$. Der erste adaptive Versuch bleibt
als technischer Abbruch getrennt erfasst. Eine getrennte
Trapezquadratur der archivierten physikalischen Radialdaten
rekonstruierte $Q$ und $Q'$ in beiden Modellen bis auf
weniger als $10^{-8}$ relativ. Der Halbamplitudenradius
ist 64.46 in Modelleinheiten; der feinere Archivrand liegt
bei 138.58 mit $u$-Amplitude unter $3.80\times10^{-9}$.

[Maschinenbericht](../../../dynamics/rotation/shared_memory_receiver_profile_fixed_grid_2026-12-15/summary.json)
und [radiale Profilwerte](../../../dynamics/rotation/shared_memory_receiver_profile_fixed_grid_2026-12-15/radial_profile.npz)
sind archiviert. Die Vorzeichen stuetzen das Festladungs-
Kriterium numerisch und nominieren **denselben isolierten
Kern** als Ausgangspunkt fuer den kontrollierten Vergleich.
Keine Intervalleinschliessung, keine Stoerungsevolution, keine
Paarstabilitaet und kein Konversionssignal wurden gezeigt.
