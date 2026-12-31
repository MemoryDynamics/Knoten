# Gate FIFO-CLOCK-01: Bleibt nach dem Abschalten mehr als ein Takt?

Praeregistrierung 2026-12-27. Anschluss an die
[Abklinggrenze und den Innovationstest](../../../reference/fifo_orientation_and_motion_2026-12-27.md#naechste-entscheidbare-frage).
Im kleinen rein repulsiven Vier-Platz-Vergleich klingt jede Bewegung
ab. Hier wird der schon bekannte gemischte L3-Umlauf getestet, kein
weiterer Scan. **Einzige Aenderung:** nach der Formation die
frischen Innovationen abschalten.

**Claim.** Die acht schon gebildeten L3-Umlaeufe bleiben nach
Abschalten im Testfenster in Bewegung. Nach einem vollen
Speicheraustausch laesst sich ihre sichtbare x-Bewegung fuer einen
weiteren Austausch aus zwei frueheren x-Inkrementen mit der
vorgegebenen Kreisfrequenz vorhersagen. Nicht geprueft werden die
Bildung aus absoluter Ruhe ohne Anregung oder unendliche Stabilitaet.

## Gleiche Vergangenheit

Alle acht [Leerstarts aus FIFO-FORMATION-01](fifo_native_empty_formation_gate_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
in [Archivfolge](../../../../paper/paper_i/evidence/native_empty_formation_gate_2026-12-14/summary.json):
403000 bis 403003 und 607000 bis 607003. Alle archivierten
Drehsinne bleiben fest. Die [alten Positionen](../../../../paper/paper_i/evidence/native_empty_formation_gate_2026-12-14/empty_positions.npy)
enden bei 12000. Alle drei Eingabe-Hashes werden wie in
[FIFO-ALIAS-01](../../../../experiments/current/reference/fifo_pair_readout_alias.py)
geprueft. Bekannte Formationsdaten, aber keine Auswertung der
neuen Fortsetzungen vor Festlegung der Regeln.

In jedem Arm neuester Slot und Kopf bei Schritt 12000 identisch,
Historie 9601 bis 12000. $d=2,H=2400,\alpha=0.005,\eta=0.075$,
Masse eins, Punktablage, Breiten 1 und 3, Amplituden 1 und 3.5,
$r_*=0.9448058117057436$, $\theta=0.007906661462435524$,
$\varepsilon_*=6.680785963615917\cdot10^{-6}$.
[Natives Update](../../../../src/emergenz_knoten/core.py) bei
unveraendertem Quellstand 9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef.

1. Kontrolle **driven**: unabhaengige Standardnormalinnovationen
   wie bisher, $\varepsilon=\varepsilon_*$. Je Seed NumPy 2.3.5,
   default_rng nach 11999 zweidimensionalen Innovationen, dann den
   letzten alten Write als Kontrolle reproduzieren (maximaler
   koordinatenweiser Fehler $10^{-13}$). Von den alten Positionen
   aus mit der naechsten Innovation fortsetzen. Alle acht muessen
   die Klasse **residual** erreichen, sonst **control-unresolved**
   und keine Auswertung des Abschaltarms.
2. **silent**: gleicher gespeicherter Zustand, $\varepsilon=0$
   mit Nullen am Eingang, kein Zufallszug. Die fruehere zufaellige
   Praeparation wird nicht rueckgaengig gemacht.

Pro Arm und Seed $2H=4800$ neue Writes. Die folgenden Indizes
zaehlen **ab** der Verzweigung. $v_n=x_n-x_{n-1}$ ist die
erste Koordinate des Inkrements. Keine Achsenwahl, Drehung oder
nachtraegliche Phasenanpassung. Der erste Block ersetzt die
gesamte Vorgeschichte. Die Wertung betrifft **nur** $H+1$ bis $2H$.

## Zwei verschiedene Fehler und eine Bewegungskontrolle

1. Lokale Rekurrenz $R_n=v_n-2\cos(\theta)v_{n-1}+v_{n-2}$.
   Die ersten zwei benoetigten Inkremente fuer das Wertungsfenster
   stammen noch aus Block eins. Dessen eigener RMS ab Schritt
   drei wird rein beschreibend protokolliert.
2. Offene Vorhersage: $q=199$ ist die gerundete Viertelperiode.
   Fuer einen beliebig projizierten Kreis ist $v_n$ eine Linearkombination
   von Sinus und Kosinus. Aus genau zwei Inkrementen vor Beginn
   der Wertung folgt fuer $j=1,\ldots,H$:

$$
\widehat v_{H+j}=
\frac{\sin((q+j)\theta)v_H-\sin(j\theta)v_{H-q}}{\sin(q\theta)}.
$$

Die beiden Fehlerwerte sind RMS von $R_n$ bzw. $v_n-\widehat v_n$
im Wertungsfenster, jeweils geteilt durch $\varepsilon_*$ auch im
Abschaltarm. Die zweite Vorhersage wird nicht mit spaeteren Daten
aktualisiert. Bei frischem Gaussinput gilt die oben verlinkte
untere Flankenschranke fuer beide Fehler einzeln: Auch der Fehler
der offenen Vorhersage hat bedingt auf die Vergangenheit Varianz
$\varepsilon_*^2$. Bei RMS unter $\sqrt{1/2}$ der Referenzstaerke
ist die Wahrscheinlichkeit im idealen Gaussmodell fuer einen
festen Block hoechstens $(e^{1/2}/2)^{1200}$. Die Fehler sind
nicht unabhaengig. Kein Rueckschluss von einem grossen Fehler auf
Zufall, kein p-Wert fuer eine nachtraegliche Auswahl.

**Bewegung zuerst.** Nominale Schrittlaenge $s=2r_*\sin(\theta/2)$.
Alle zweidimensionalen Schrittlaengen im Wertungsfenster geteilt
durch $s$, der x-RMS geteilt durch $s/\sqrt{2}$ und die mittlere
orientierte Drehung zwischen aufeinanderfolgenden Inkrementen
geteilt durch die vorzeichenrichtige Sollrate muessen in $[0.9,1.1]$
liegen. Zusaetzlich am Ende das [Formmass](../../../../src/emergenz_knoten/rotating_wave_stability.py)
$D_0/r_*\le0.10$ wie im Formationstest mit festem Drehsinn.
Nur dieses Formmass erlaubt Translation und eigentliche Rotation.

## Entscheidung und Budget

- **motion-lost** bei maximaler Schrittlaenge bis $0.01s$,
  sonst **off-orbit** bei verfehlter Bewegungskontrolle.
- Bei bestandener Bewegung **clock** nur wenn beide normierten
  Fehler hoechstens 0.10 betragen. **residual** nur wenn beide
  mindestens $\sqrt{1/2}$ betragen, sonst **inconclusive**.
  Nur einstimmige Klassen in beiden Viererpanels uebernehmen,
  gemischte Befunde bleiben **inconclusive**.
- Bei **clock** den Einzelumlauf als vorhersagbare Referenz
  behalten. Erst eine Antwort, die nicht auf diese gemeinsame
  Uhr reduziert werden kann, waere ein neuer Kandidat. Bei
  **residual** zuerst einen Transienten oder weitere Frequenzen
  pruefen. Bei Verlust der Bewegung die Persistenzgrenze vor
  jedem Wechselwirkungsanspruch klaeren.
- [Programm](../../../../experiments/current/reference/fifo_l3_switch_off.py)
  und [Vorabtests](../../../../tests/test_fifo_l3_switch_off.py).
  Ein Aufruf, ein CPU-Thread, maximal 180 Sekunden, hoechstens
  $8+2\cdot8\cdot4800=76808$ native Schritte. Keine Wiederholung,
  kein Nachfit. Technischer Stopp bei abweichenden Quellen,
  Daten, Wiederanlauf oder nichtendlichen Werten. Vollstaendige
  neue Positionen speichern, Achsen: Arm (zuerst driven), Seed
  in Archivfolge, Schritt 1 bis 4800, Koordinate x und y.

## Ergebnis des registrierten Aufrufs

**clock.** Ein regulaerer Aufruf auf
[3bde93b](https://github.com/MemoryDynamics/Knoten/commit/3bde93b28e936d6240fea938edc675d2b1cd6862).
Alle acht letzten Archivwrites reproduziert, alle acht
weiter angeregten Kontrollen **residual**, alle acht
Abschaltarme **clock**. Je 4/4 in beiden Panels, darunter
zusammen drei positive und fuenf negative Drehsinne. 76808
native Updates einschliesslich Wiederanlaufkontrolle.
[Maschinenbericht](fifo_l3_switch_off_2026-12-27.json),
[alle neuen Positionen](fifo_l3_switch_off_2026-12-27.npy) und
[unabhaengige Nachrechnung](../../../../tests/test_fifo_l3_switch_off_archive.py).

| Groesse, Bereich ueber die acht Starts | Weiter angeregt | Abgeschaltet |
|---|---:|---:|
| Rekurrenzfehler im ersten Block | 2.402 bis 2.490 | $3.15\cdot10^{-6}$ bis $1.81\cdot10^{-5}$ |
| Rekurrenzfehler im zweiten Block | 2.370 bis 2.509 | $3.92\cdot10^{-10}$ bis $1.80\cdot10^{-9}$ |
| Offene Vorhersage im zweiten Block | 1.030 bis 2.154 | $2.83\cdot10^{-6}$ bis $2.40\cdot10^{-5}$ |
| Kleinste bis groesste relative Schrittlaenge | 0.99672 bis 1.00348 | 0.999999983 bis 1.000000017 |
| Groesstes $D_0/r_*$ am Ende | 0.000134 | $2.15\cdot10^{-11}$ oder kleiner |

Die Fehler sind RMS in Einheiten der frueheren Anregungsstaerke,
nicht relative Positionsfehler. Der zweite Block umfasst gut drei
Umlaeufe. Die zwei sichtbaren Inkremente 2201 und 2400 nach
Verzweigung genuegten mit bekanntem $\theta$ zur Vorhersage
der x-Inkremente 2401 bis 4800. Sehr kleine Rekurrenzfehler
liegen nahe der Rechengenauigkeit; daraus keine exakte Gleichheit
oder asymptotische Rate abschaetzen.

Die Bewegung bleibt erhalten, die Abweichung vom Takt nicht auf
der Skala eines neuen Gaussimpulses. Das unterscheidet Fortbestand
der Bewegung von Fortbestand des Rauschens. Acht bereits gebildete
Kreise, eine Frequenz und das feste Zeitfenster erlauben keinen
Schluss auf jeden Parameterpunkt oder auf Entstehung ohne Anregung.

**Gelernt:** Ein vorhersagbares Signal ist weder Stillstand noch
Nachweis einer neuen Fluktuationsquelle; als Naechstes bei
unveraenderter direkter Antwort die Rueckwirkung der verdeckten
Koordinate gegen eine passiv identische Aufzeichnung pruefen.

## Einordnung nach dem Lauf: Wie viele Umlaeufe?

Fuer die vorgeschriebene Rekurrenz ist eine Kontrolle fuer jede
endliche Anzahl $N$ moeglich. Bilden wir aus den sichtbaren
Inkrementen eine feste lineare Summe $V_n=\sum_i a_i v_{i,n}$,
so gilt bei gemeinsamer Frequenz

$$
R_n[V]=\sum_i a_i R_n[v_i],\qquad
\mathrm{RMS}(R[V])\le\sum_i |a_i|\,\mathrm{RMS}(R[v_i]).
$$

Der zweite Schritt ist die Dreiecksungleichung fuer gleich lange
Fenster. Bei idealen Kreisen verschwindet das Residuum exakt:
Selbst beliebige Phasen und Drehsinne ergeben zusammen nur eine
Schwingung derselben Frequenz oder Ausloeschung. Fuer konvexe
Mittel der acht Abschaltspuren gilt der groesste beobachtete
RMS-Fehler als Obergrenze fuer das Rekurrenzresiduum.

Das ist kein numerischer Mehrknotenlauf. Andere Frequenzen,
dynamische Kopplung oder nichtlineare Messung koennen die
Voraussetzungen aendern. Eine neue Frequenz oder gemeinsame
Schwingung waere aber noch kein Nachweis quantisierter Besetzung.
Die Zahl von Anregungen eines Feldes ist nicht automatisch die
Zahl mikroskopischer Traeger. Als Vergleich liefern
[Levin und Wen](https://arxiv.org/abs/cond-mat/0404617) in
Quantenmodellen kollektive Eichbosonen und Fermionen; die
Quantenstruktur ist dort bereits vorausgesetzt.
