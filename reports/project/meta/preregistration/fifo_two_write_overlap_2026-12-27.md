# Gate FIFO-OVERLAP-01: Zwei kleine Aenderungen statt einer grossen

Praeregistrierung 2026-12-27. Anschluss an
[FIFO-ALIAS-01](fifo_pair_readout_alias_2026-12-26.md#ergebnis-des-registrierten-aufrufs).
Der einzige Wechsel ist **endliche Toleranz statt exakter Gleichheit**.
Wir suchen ein Gegenbeispiel zur Interpretation einer zweiten Linie
als unabhaengiger Zustand. Keine Schaetzung einer Formationsrate.

**Claim.** Zwei zeitlich getrennte kleine Verschiebungen einer
einzigen L3-Spur koennen den Rohkontrast bei $2k$ ueber die
Schwankung eines frischen Eintrags bringen, waehrend er bei $k$
sogar bei jedem Schritt darunter bleibt. Die Gegenbahnen sollen
auch nach Beruecksichtigung der gesamten Rueckwirkung unter der
nativen Gaussregel noch vergleichbares Dichtegewicht haben.

## Ein festes Paar von Zeiten

Dieselben [Archivbahnen und Parameter](fifo_native_empty_formation_gate_2026-12-14.md),
Hashwerte, Startarten und je zwei Viererpanels wie in FIFO-ALIAS-01.
Kein unabhaengiger Holdout. Fuer $k=(1,0)$ bezeichne $x_t$ die
erste Koordinate. Erstes gerades $t$ von 9000 bis 9398 mit
$(x_t-x_{t-2})(x_{t-2}-x_{t-4})\le0$. Der Ausloeser benutzt nur
die bereits bekannte Spur; keine Wahl nach der folgenden Bewegung.
Ohne Ausloeser kein Treffer, kein zweiter Versuch.

An den Schritten $a=t+2$ und $b=a+200$ verschieben wir die
x-Koordinate um $s\varepsilon(-3/4,1)$, **beide** $s=\pm1$.
Alle anderen Orte bleiben gleich. Die 200 Schritte entsprechen
$1/\alpha$ und etwa einem Viertel der bekannten L3-Periode.
Bei der idealen Kreisbewegung liegen die projizierten Phasen dann
um etwa einen Radiant auseinander. Die Aenderungen koennen sich
bei einfacher Frequenz teilweise aufheben, bei doppelter aber
verstaerken. Gegenprobe: gleichgerichtet $s\varepsilon(3/4,1)$,
nur die erste Verschiebung wechselt ihr Vorzeichen.

## Kontrast und Kosten

Bei $j=1,2$ sei $u_l=e^{-ijx_l}(e^{-ij h_l}-1)$ fuer die
vorgegebene Verschiebung $h_l$, $l=a,b$. In der Einheit
$\rho_j=\alpha\sqrt{1-\exp[-(j\varepsilon)^2]}$ liefert der Write
bei $b$ den Kontrast $\alpha|r^{200}u_a+u_b|/\rho_j$.
Der maximale Kontrast ueber **alle** Zeiten ist das Maximum dieses
Wertes und der beiden Werte $\alpha|u_a|/\rho_j$ und
$\alpha r^{H-200}|u_b|/\rho_j$. Dazwischen fallen die Betraege
geometrisch; nach dem zweiten Austritt sind sie null. Wir verwenden
das Maximum bei $k$ und den Wert bei $b$ fuer $2k$. Ein Niveau
von eins ist die bedingte RMS-Skala eines einzelnen neuen Eintrags,
kein aus Daten abgeleiteter Detektionsfehler.

Bei verschobenen Orten sind auch die nachfolgenden Innovationen
neu zu berechnen. Fuer eine zweidimensionale Bahn $X$ mit
deterministischem Inkrement $B_n(X)$ des
[unveraenderten Kerns](../../../../src/emergenz_knoten/core.py)
ist die erforderliche standardisierte Innovation

$$
z_n(X)=\frac{X_n-X_{n-1}-B_{n-1}(X)}{\varepsilon}.
$$

Die gesamte Aenderung der Logdichte bei festem Start ist

$$
\ell_s=\log\frac{p(X+h_s)}{p(X)}
=-\frac12\sum_{n=a}^{b+H}
\left(\|z_n(X+h_s)\|^2-\|z_n(X)\|^2\right).
$$

Die letzte beeinflusste Transition nutzt den zweiten Write noch
im aeltesten Slot. Vor und nach dieser Summe heben sich alle
Faktoren weg. Dichten beziehen sich auf die kontinuierliche
Gaussregel, nicht auf die Verteilung einzelner PRNG-Bitfolgen.
Die Rechnung verwendet die gespeicherten Orte und das native
bedingte Mittel in doppelter Genauigkeit, keine Intervallarithmetik.

Als Plausibilitaetskontrolle gilt mit $L=0.075(1+3.5/9)=5/48$

$$
\|z(X+h_s)-z(X)\|_2
\le (\sqrt{2}+2L)\|h_s\|_2/\varepsilon
=1.25(\sqrt{2}+2L)<2.029.
$$

Dazu begrenzt $|A|/\sigma^2$ die Hessennorm jedes Gausskerns
(radial $|1-u|e^{-u/2}\le1$ fuer $u\ge0$, transversal
$e^{-u/2}\le1$). Die Driftaenderung ist somit durch $L$ mal
die aktuelle Verschiebung plus $L$ mal deren gewichtete Historie
in Betraegen begrenzt. Die Gewichtssumme ist kleiner als eins;
die Dreiecksungleichung ueber Zeitverschiebungen liefert $2L$.
Die diskrete erste Differenz zweier isolierter Verschiebungen
hat Norm $\sqrt2\|h_s\|_2$. Dies begrenzt die Innovationsaenderung,
nicht allein die Dichte.

Wir mitteln beide Akzeptanzgewichte:
$A(X)=\tfrac12\sum_{s=\pm1}\min(1,e^{\ell_s})$.
Das ist die bedingte Annahmewahrscheinlichkeit eines symmetrischen
[Metropolis-Vorschlags](https://doi.org/10.1093/biomet/57.1.97)
auf dem Bahnraum. Die bedingte Translation hat Jacobi-Betrag eins:
Das erste Ausloeseereignis bleibt bei beiden Verschiebungen gleich,
die inverse Translation ist der Vorschlag mit Gegenzeichen.
Der Fluss zwischen $X$ und $Y=X+h_s$ ist je Richtung
$\min(p(X),p(Y))/2$. Mit Ablehnung als Verbleib und ohne Ausloeser
als Identitaet erhaelt der Schritt daher das native Bahngesetz.
Das ist eine mathematische Kopplung, keine zusaetzliche Dynamik.
Wir berechnen nur $A(X)$, ziehen keine Vorschlaege. Weder $A(X)$
noch das Dichteverhaeltnis ist die Haeufigkeit des Kontrasts bei
unabhaengigen Wiederholungen.

## Entscheidung vor Auswertung

- Treffer nur bei $A(X)\ge0.10$ und fuer **beide** Vorzeichen
  Maximum bei $k$ hoechstens 0.95, Kontrast bei $2k$ mindestens
  1.05. Bei gleichgerichteter Kontrolle jeweils Maximum bei $k$
  mindestens 1.05, Kontrast bei $2k$ hoechstens eins.
  Diese Abstaende und eine Annahme pro zehn Vorschlaegen sind
  operative Mindestanforderungen, keine Signifikanzniveaus.
- Zuerst 8/8 vorbereitete Kontrollen, nur danach 8/8 Leerstarts.
  Alles erfuellt: **finite-tolerance-mimic**. Sonst **inconclusive**
  fuer diese Konstruktion, kein Beweis der Unmoeglichkeit.
  Unerwartete Daten, nichtendliche Werte oder Verletzung der
  Normschranke um mehr als $10^{-6}$: technischer Abbruch.
- [Programm](../../../../experiments/current/reference/fifo_two_write_overlap.py)
  und [synthetische Tests](../../../../tests/test_fifo_two_write_overlap.py).
  Ein Archivaufruf, ein Thread, maximal 240 Sekunden, hoechstens
  $16\cdot3\cdot2601=124848$ bedingte Mittelwerte. Keine freie
  Fortsetzung, keine Wiederholung, keine Aenderung der Achsen,
  Schwellen, Zeiten oder Anregungen nach dem Ergebnis.
- Bei Erfolg scheidet der blosse Schwellenvergleich als Beleg
  eines zweiten Freiheitsgrades aus. Andernfalls bleibt seine
  Eignung offen. In beiden Faellen Kuration nach vier Gates vor
  jedem weiteren Lauf. Kein Beleg fuer Quanten, eine autonome
  Rauschquelle oder zwei wechselwirkende Knoten.

## Ergebnis des registrierten Aufrufs

**finite-tolerance-mimic.** Ein regulaerer Archivaufruf auf
[2f151d8](https://github.com/MemoryDynamics/Knoten/commit/2f151d8f7eb601df8aba749a6c83baaa21486668),
zuerst 8/8 vorbereitete Kontrollen, dann 8/8 Leerstarts. Pro
Startart zwei Panels mit je vier Treffern. Keine neue Simulation.
[Maschinenbericht](fifo_two_write_overlap_2026-12-27.json) und
[Entscheidungspruefung](../../../../tests/test_fifo_two_write_archive.py).

| Groesse | Vorbereitet | Leer |
|---|---:|---:|
| Groesstes Maximum bei $k$ | 0.87701 | 0.87946 |
| Kleinster Kontrast bei $2k$ | 1.13281 | 1.13279 |
| Kontrolle: kleinstes Maximum bei $k$ | 1.17573 | 1.17390 |
| Kontrolle: groesster Kontrast bei $2k$ | 0.93179 | 0.93182 |
| Groesste Norm der Innovationsdifferenz | 1.77179 | 1.77179 |
| Kleinstes $A(X)$ | 0.21134 | 0.21952 |

Gerundete Extremwerte ueber beide Vorzeichen und alle acht Bahnen
je Startart, $A(X)$ bereits ueber beide Vorzeichen gemittelt.
Die ersten vier Zeilen sind in der jeweiligen frischen RMS-Skala
angegeben. Einzelne Logdichteverhaeltnisse reichen von etwa
$-5.819$ bis $+2.680$. Die Entscheidung verlangt **nicht**,
dass jede der beiden Gegenbahnen einzeln ein hohes Gewicht hat.

Zwei Verschiebungen der Groesse $0.75\varepsilon$ und $\varepsilon$
genuegen hier. Bei der Grundmode schwaechen sich ihre Beitraege
teilweise ab, bei der zweiten Harmonischen verstaerken sie sich.
Mit dem anderen relativen Vorzeichen kehrt sich der Effekt um.
Nach dem zweiten Write fallen beide Kontraste bis zum ersten
Austritt mit demselben Faktor $r$ je Schritt; nach beiden Austritten
ist der Unterschied exakt fort. Das ist keine autonome Schwingung.

**Gelernt:** Selbst ein unter dem nativen Bahngesetz plausibler
Schwellenkontrast kann durch eine einzelne Spur entstehen; um
einen zweiten Beitrag zu identifizieren, muessen die Orte und
Zeitpunkte des Informationszugangs kontrolliert werden.
