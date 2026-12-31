# Gate REF-DENSITY-01: Wie weit tragen die vorhandenen Speicherorte?

Praeregistrierung 2026-12-31. [Herleitung und Abschaetzung fuer jede Kopienzahl](../../../reference/fifo_three_time_density_2026-12-31.md).
Ein Vergleich am unveraenderten [nativen Einzelschritt](../../../../src/emergenz_knoten/core.py)
in einer **vorgegebenen** synchronen Mehrschreiber-Referenz.
Getestet wird die endliche Untergrenze der Ortskruemmung.
Gegenueber einer festen geometrischen Dichteauslese lassen wir
als einzige Variation **alle** positiven massentreuen Auslesen
pro Kopf und Zeit zu, auf exakt derselben Bahn. Kein Fit, keine
Annahme ueber einen Gesamtstrom. Wir erwarten, dass auch die
guenstigste Auslese den Referenzwert verfehlt.

## Vorbereitung und Nullkontrolle

Typ A wie bei [REF-FLUX-01](fifo_transverse_momentum_2026-12-31.md):
$H=3$, $w=(1/2,1/4,1/8)$, $W=7/8$, $B=5/4$, $\eta=36/11$,
$K(r)=e^{-r^2/2}-3.5e^{-r^2/18}$, Delta-Ablage.
Hier $\delta=1/128$, $P=200$, Eigengewichte $\eta w$,
Kreuzgewichte $\delta^2w/(P-1)$, Vorfaktor eins.
Keine Innovation, keine Seeds. Immer alle alten Marken lesen,
dann alle Koepfe gleichzeitig schreiben. Drei identische
Startmarken pro Kopf, also auch kein verborgener Gegenstrom.

Acht gleichwahrscheinliche Intervalle der Laengsdichte
$(1+s^2)^2\varphi(s)/6$, mit Standardnormaldichte $\varphi$.
Bedingte Mittelwerte als Laengsorte, mit Verteilungsfunktion
$\Phi(s)-(s^3+5s)\varphi(s)/6$ und Stammfunktion des ersten
Moments $-(s^4+6s^2+13)\varphi(s)/6$. Querachsen jeweils
die fuenf Mittelpunktsquantile der Normalverteilung mit
Standardabweichung 16. Jeder Produktort einmal. Null ist eine
Laengsgrenze. Deshalb ist das Startmoment der freien Referenz
exakt getroffen, nicht ihre gesamte Dichte.

Technischer Abbruch bei falscher Form, nichtendlichen Daten,
falschem Startgitter, Inversionsfehler ueber $10^{-9}$,
Startmomentfehler oder Fehler der Verschiebungsidentitaet
$Y_{n+1}-Y_n=\delta U_{n+1}$ ueber $10^{-12}$, komponentenweise.
$Y_n=(4x_n+x_{n-1})/5$, $U_n=(Y_n-Y_{n-1})/\delta$
aus den beiden Rohschritten. Vorab nur Kleinfallschritte,
statische und synthetische Kontrollen.

## Messung und Vorhersage

An den Schritten $0,32,64$ messe das Mittel $D$ von $|s|/2$
und $\mathcal D=(D_{64}-2D_{32}+D_0)/(1/4)^2$.

- Korrigierter Ort $Y$ und separat alle Marken mit $w/W$.
- Extremwahl: kleinster Wert je Kopf am Start und Ende,
  groesster in der Mitte. Exaktes Minimum von $\mathcal D$
  ueber alle erlaubten Auslesen, auch nach Kenntnis der Bahn.
- Freie Welle bei $t=0,1/4,1/2$ mit
  $D_Q(t)=(13+5t^2/4)/(6\sqrt{2\pi}\sqrt{1+t^2/4})$.
  Vergleichswert $Q=-0.04175189437\ldots$ fuer $\mathcal D$,
  **keine** Zeitableitung oder Wellensimulation.

Mit $V$ der groessten Norm eines skalierten Rohschritts setze
$F_Y=-\max_{1\le n<64} A_n-\delta C(V)$ gemaess Abschnitt 2
der Herleitung. Setze $e_n$ gleich dem Mittel ueber Koepfe der
jeweils groessten absoluten Abweichung von $|Y_s|/2$ unter den
drei Markenwerten. Dann gilt fuer alle Altersauslesen die
Grenze $F=F_Y-16(e_0+2e_{32}+e_{64})$. Unabhaengig von der
Bahnprotokollierung liefert Abschnitt 5 ausserdem $F_*=-0.018772$
fuer jede gleiche Kopienzahl pro Ort, hier eine.

## Entscheidung und Budget

1. **balance-miss**, wenn ein skalierter Schritt bis Zeit
   $t=n\delta>0$ nach Division durch $t$ groesser als $0.060$
   ist, die korrigierte Kruemmung unter $F_Y$, die Extremwahl
   unter $F$ oder $F_*$ oder oberhalb der geometrischen
   Kruemmung liegt. Toleranz jeweils $10^{-8}$.
2. **unresolved**, wenn mindestens eine der beiden Untergrenzen
   $F,F_*$ nicht strikt groesser als $Q/2$ ist.
3. Sonst **separated**. Dann keine neuen Masken oder blossen
   Kopien testen. Eine Alternative muss eine auf der langsamen
   Zeitskala endliche Ortswirkung begruenden. Sonst zuerst
   die endliche Bilanz bzw. Schaerfe der Schranke klaeren.

[Programm](../../../../experiments/current/reference/fifo_three_time_density_gate.py),
[Kontrollen](../../../../tests/test_fifo_three_time_density_gate.py).
Kernbasis `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, genau ein Lauf,
64 synchrone Schritte (12800 Kopfupdates), ein CPU-Thread,
hoechstens 120 Sekunden, keine Suche oder Wiederholung. JSON
und NPY mit Achsen Zeit $-2,\ldots,64$, Kopf, Koordinate.
Die Verallgemeinerungen zu anderen Kopfzahlen und zum
Kontinuum bleiben analytisch.

## Ergebnis des registrierten Aufrufs

**separated**, einmaliger Lauf auf
[abda376](https://github.com/MemoryDynamics/Knoten/commit/abda3765d7662ed6aade2cf2b72a90a0cf963d32).
Kein Nachstellen der Auslese. Alle Werte in festen Modelleinheiten.

| Auslese | $D(0)$ | $D(1/4)$ | $D(1/2)$ | $\mathcal D$ |
|---|---:|---:|---:|---:|
| Korrigierter Ort | 0.864374941 | 0.864246892 | 0.863870519 | -0.003973199 |
| Geometrische Altersgewichte | 0.864374941 | 0.864249758 | 0.863876267 | -0.003972937 |
| Guenstigste Alterswahl fuer die Kruemmung | 0.864374941 | 0.864260706 | 0.863867405 | -0.004465055 |
| Freie Welle (analytisch) | 0.864374941 | 0.862854579 | 0.858724724 | -0.041751894 |

Der maximale skalierte Schritt hat Betrag $0.00464928$;
das Maximum des Betrags geteilt durch die jeweilige Endzeit
ist $0.0115868<0.060$. Der groesste transversale Ueberlapp
ist $0.04131042$. Die Anziehungsgrenze $0.01028263$, der
Altersrest $0.00003431$ und der Ausleseverlust $0.00088654$
geben zusammen $F=-0.01120347$. Damit gilt

$$
\mathcal D_{\min}>F>F_*=-0.018772>Q/2=-0.020875947\ldots
$$

Selbst die guenstigste Wahl erreicht auf dieser Bahn nur
$10.69$ Prozent des Betrags der Referenzkruemmung. Das ist
**kein** Anteil an einer hergeleiteten Quantentheorie. Die
Aussage fuer jede gleiche Kopienzahl beruht auf $F_*$ in
[Abschnitt 5](../../../reference/fifo_three_time_density_2026-12-31.md#5-endliches-beispiel-reicht-beliebig-haeufiges-kopieren),
nicht auf einer Extrapolation dieser Prozentzahl. Weder wurden
andere Kopfzahlen simuliert noch wurde die Kopplung mit der
Anzahl erhoeht.

[Kennzahlen](fifo_three_time_density_gate_2026-12-31.json),
[alle Orte](fifo_three_time_density_gate_2026-12-31.npy) und
[Archivkontrolle](../../../../tests/test_fifo_three_time_density_gate_archive.py)
mit unabhaengiger Quadratur der Startorte und alterweise
rekonstruierten 12800 Kopfupdates.

**Gelernt:** Selbst freie Altersgewichte reichen in diesem
Kaltstart nicht aus; vor weiteren Laeufen ist zu klaeren, ob
eine auf der Beobachtungszeitskala endliche Speicherdauer
die Ortswirkung ueberhaupt vergroessern kann.
