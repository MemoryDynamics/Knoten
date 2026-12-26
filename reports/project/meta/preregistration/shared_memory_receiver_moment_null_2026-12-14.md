# Gate ARCH-RECEIVER-MOMENT-01: Wann bleibt eine Phase zurueck?

Praeregistrierung vom 2026-12-14. Anschluss an den
[Flussabgleich](shared_memory_receiver_calibration_2026-12-14.md#ergebnis-des-freigegebenen-abgleichs)
und die [bekannte lineare Phasenspur](../../../reference/shared_memory_receiver_phase_record_2026-12-06.md).
Kein neuer Feldterm, keine Aenderung des nativen FIFO und kein Lauf
mit zwei Traegern. Die neue Unterscheidung ist zwischen einem
Anfangsimpuls, der die neutrale Mode direkt vorlaedt, und einem
einlaufenden Puls, der ihre relevanten Zeitmomente nicht traegt.

## Exakte lineare Antwort des isolierten Empfaengers

Sei $\psi$ ein isolierter rotierender Kern im energetisch koerziven
Intervall $Q'(\omega_B)<0$ der
[bestehenden Feldreferenz](../../../reference/shared_memory_rotating_carrier_stability_2026-12-06.md).
Es wird kein numerischer Traeger am frueheren Vakuum-Referenzpunkt
$z_0$ als stabil vorausgesetzt. Schreibe $a,b$ fuer die parallele
und die Phasenstoerung im mitrotierenden System und $F_a,F_b$
fuer eine kleine additive Quelle in denselben Komponenten. Dann
gilt

$$
\ddot a-2\omega_B\dot b+L_+a=F_a,\qquad
\ddot b+2\omega_B\dot a+L_-b=F_b.
$$

Aus $L_-\psi=0$, $L_+\psi_\omega=2\omega_B\psi$ und den
[neutralen Projektionsvariablen](../../../reference/shared_memory_receiver_phase_record_2026-12-06.md#was-im-linearen-zeitmittel-bleibt)
folgt fuer die Ladungsvariation $C$ und die Phasenprojektion $\Theta$

$$
\dot C=\langle\psi,F_b\rangle,\qquad
\dot\Theta=C-\langle\psi_\omega,F_a\rangle.
$$

Fuer anfangs ungestoerten Empfaenger und integrablen Puls
mit erstem Zeitmoment sind daher der spaete Wert von $C$ und
der Achsenabschnitt von $\Theta$ nach Abzug einer linearen Drift

$$
C_\infty=\int\langle\psi,F_b\rangle dt,\qquad
\Theta_\infty^{\rm Achse}=-\int
\big(t\langle\psi,F_b\rangle+\langle\psi_\omega,F_a\rangle\big)dt.
$$

Ein Puls mit Nettoflaeche null kann also ueber das erste
Zeitmoment weiterhin eine Phasenspur schreiben. Fuer die
Translationen $\phi_j=\partial_j\psi$ und $r_j=L_-^{-1}\phi_j$
folgt analog aus den vorhandenen Projektionsgleichungen

$$
\dot J_j=\langle\phi_j,F_a\rangle,\qquad
\dot Z_j=J_j+2\omega_B\langle r_j,F_b\rangle.
$$

Wenn beide Quellenkomponenten ihre nullten **und** ersten
Zeitmomente verlieren, bleiben also weder lineare Drift noch
neutrale Phasen-/Ortsprojektion. Im koerziven Intervall ergibt
das dieselbe lokale Cesaro-Auslese wie zuvor, hier jedoch mit
Wert null. Die neutrale Phase ist $\Theta/Q'(\omega_B)$ bei
$C=0$; Translation wird ueber die positive Gram-Matrix der
Lageprojektionen bestimmt. Fuer kompakte Pulse gilt der
ungetriebene Zeitmittelsatz nach Pulsende. Fuer Schwartz-Quellen
gilt dasselbe asymptotisch: Die [polynomiell begrenzte lineare Evolution](../../../reference/shared_memory_two_carrier_arrival_2026-12-06.md#warum-die-laufzeit-nicht-aus-dem-fehlerbudget-faellt)
erlaubt $\int T(-t)F(t)dt$ als asymptotische freie Anfangsdaten;
der ausstehende Integralrest geht gegen null. Das ist kein
punktweiser Zerfall aller Formmoden. Als Literaturkontext zu
nichtoszillierenden Moden siehe [Smolyakov, PRD 100, 045002](https://doi.org/10.1103/PhysRevD.100.045002).

## Was der Flussabgleich fuer die Testwahl bedeutet

Ein glatt bandbegrenztes einlaufendes Laborsignal, dessen
Frequenzen von $\pm\omega_B$ getrennt sind, hat im mitrotierenden
System eine Luecke um Frequenz null. Beim Abzug der Sender-allein-Welle
ist die verbleibende Quelle im linearisierten, im mitrotierenden
Rahmen stationaeren Empfaengerproblem eine zeitunabhaengige
Operator-Differenz angewandt auf diese Welle. Die Zeitfrequenzen
werden dabei nicht gemischt. Unter den obigen Regularitaetsannahmen
verschwinden folglich alle geforderten Momente. Das gemeinsame
Ausbreitungsband aus dem Vakuumabgleich liegt oberhalb der
Empfaengerrotation. Die Flussnormierung multipliziert Spektren im
Band, ohne Frequenz null im mitrotierenden System zu erzeugen.

Alternativ kann ein kompakter Labor-Testpuls mit
$(\partial_t^2+\omega_B^2)^2 J_0$ einen doppelten Nullpunkt bei
$\pm\omega_B$ erhalten. Kompaktheit und exakte Bandbegrenzung
werden nicht gleichzeitig beansprucht; nach dem Filter ist der
tatsaechliche Fluss neu zu kalibrieren. Der alte entfernte
Speicherimpuls hat dagegen schon zu Beginn eine nichtverschwindende
globale Projektion im Profil-Tail und ist kein Gegenbeispiel.

**Entscheidung:** Kein Paarlauf mit einer bleibenden, linearen
Einzelkernphase als Zielgroesse dieses bandbegrenzten Pulses.
Ankunft, transientes Nachschwingen, endliche Fenster, innere
gebundene Moden, nichtlineare Effekte oder eine Zeitabhaengigkeit
des wirklichen Zweikerns sind durch diese Rechnung nicht
ausgeschlossen. Beim naechsten Nachlaufvergleich eine konkrete
andere Groesse waehlen: etwa den geraden quadratischen Anteil
einer lokalen Ladungs-/Energiebilanz nach Abzug des Sender-allein-
Signals. Der reine Plus-Minus-Kontrast eliminiert einen solchen
geraden Anteil und darf nicht das einzige Readout sein.

## Feste Rechenkontrolle vor einem Feldlauf

Der [Runner](../../../../experiments/current/reference/shared_memory_receiver_moment_null.py)
prueft den algebraischen Phasentest am dimensionslosen linearen
Kontrollblock $\omega_B=1,L_+=-2,L_-=0,\psi=1,\psi_\omega=-1$.
Dies ist kein 3D-Traeger, keine Dispersionsmessung und kein
flussabgeglichener Paarlauf. Beide Arme haben $F_a=h''$ mit
$h=t^3(1-t)^3$ auf $[0,1]$ und null sonst. Im Nullarm $F_b=h''$;
in der Positivkontrolle $F_b=h'$, zwar mit Nettoflaeche null,
aber erstem Moment $-1/140$. Beide muessen sichtbar transient
reagieren ($\max|a|>10^{-4}$ an den Messpunkten
0.25, 0.5, 0.75, 1, 1.5, 2 und 3). Bei $t\ge1$ soll $C=0$ in
beiden, $\Theta=0$ bzw. $1/140$ bis auf $10^{-10}$ gelten.
Ein Aufruf mit maximal 30 Sekunden, kein Fit, keine Wiederholung.
`phase-moment-null-pass` bei gueltigem Vergleich; andernfalls
`inconclusive`. Die [Vorabtests](../../../../tests/test_shared_memory_receiver_moment_null.py)
verifizieren die exakten Pulsmomente und deren Zeitstuetze.

## Ergebnis des freigegebenen Abgleichs

**`phase-moment-null-pass`.** Beide dimensionslosen Kontrollen
reagieren vor Pulsende. Danach bleibt die Ladungsvariation
in beiden unter $3.40\times10^{-13}$. Im Doppelnullarm liegt
$|\Theta|$ an allen spaeten Messpunkten unter $1.02\times10^{-12}$,
waehrend die Kontrolle mit nichtverschwindendem erstem Moment
die vorhergesagte Phasenprojektion $1/140$ behaelt. Das ist
die Projektion $\Theta$, nicht der unnormierte Wert von $b$.
Der [Maschinenbericht](shared_memory_receiver_moment_null_2026-12-14.json)
enthaelt alle Messpunkte. Eine getrennte Rechnung mit exakten
Polynomprimitiven und dem retardierten Sinuskern stimmt an
allen 14 Kontrollpunkten absolut bis $1.19\times10^{-12}$
mit der integrierten Rechnung ueberein. Kein weiterer Aufruf.

**Gelernt:** Die lineare Vorhersage des abgeglichenen Pulses
ist fuer die neutrale Einzelkernphase eine Nullkontrolle, keine
Zielgroesse fuer einen bleibenden Paarclaim. Die bestehende
Referenzdynamik bleibt unveraendert. Ein enger naechster
Kandidat fuer den Nachlauf ist die lokale interne Ladung in
einem festen B-Volumen, solange B dort separat identifizierbar
bleibt. Mit $q_Q=u\wedge u_t+m\wedge m_t$ und
$j_Q=-c^2u\wedge\nabla u$ gilt dort ohne externe Quelle
$\partial_t q_Q+\nabla\cdot j_Q=0$: Die Speicher- und Feldterme
heben sich in der gemeinsamen Rotationsbilanz auf. Gegen den
Sender-ohne-B-Vergleich kann der gerade Anteil der lokalen
Antwort auf $+\epsilon$ und $-\epsilon$ nach Abzug des Nullarms
gemessen **und** gegen den Randfluss geprueft werden. Ein
nichtverschwindender dauerhafter Kernanteil wird hier nicht
vorhergesagt. Diese Ladung ist keine elektrische Ladung.
