# Zufall fuer wen? Verdeckte Koordinaten und ein gemeinsames Feld

Stand: 2026-12-24. Analytische Entwurfspruefung mit vier
konstruierten Softwarekontrollen. Kein neues Lauf-Gate, keine
Hinwendung zu einer anderen Grundgleichung.

**Frage.** Braucht der Knoten bei jedem Schritt einen neuen Wurf?
Wenn verschiedene Gesamtzustaende fuer den Knoten gleich aussehen,
kann seine naechste Bewegung unbestimmt erscheinen. Damit ist noch
nicht erklaert, wie haeufig diese Zustaende auftreten. Auch die
Annahme, es gebe kein absolutes Nichts, verlangt weder fortgesetzte
Entstehung noch bestimmte Orte, Raten oder Energien. Eine einzige
unveraenderliche, nichtleere Konfiguration erfuellt sie ebenfalls.

## Ein Schritt nach links oder rechts

Im [nativen Update](../../src/emergenz_knoten/core.py) sei
$\varepsilon=0$, die Historie gefuellt, der erste Eintrag der
aktuelle Ort. Beobachtet wird nur $x$ von $(x,z)$. Verwendet
werden reine Gaussrepulsion, Punktablage, Breite, Amplitude,
Memory-Masse und Schrittstaerke jeweils eins, $\alpha=1/2$.
Die beiden aelteren Eintraege haben Gewichte $1/4$ und $1/8$.
Bei sichtbarer Folge $+1,-1,0$ (alt nach neu) und verborgenem
aktuellem Ort null ist der naechste sichtbare Schritt

$$
\Delta x=e^{-1/2}\left(\tfrac14 e^{-z_{-1}^2/2}
                       -\tfrac18 e^{-z_{-2}^2/2}\right).
$$

Fuer $a=\sqrt{2\log 2}$ folgen damit:

| Verborgen, alt nach neu | Sichtbar, alt nach neu | Naechster sichtbarer Schritt |
| --- | --- | ---: |
| $(a,a,0)$ | $(1,-1,0)$ | $+e^{-1/2}/16$ |
| $(0,\sqrt{2}a,0)$ | $(1,-1,0)$ | $-e^{-1/2}/16$ |

Die andere Richtung folgt aus den veraenderten Abstaenden zur Spur.
Kein Muenzwurf, keine hergeleitete 50:50-Verteilung. Das sind
**praeparierte** Zustaende, keine aus leerem Speicher entstandenen
Bahnen. Bei konstantem sichtbarem Startverlauf sind saemtliche
sichtbaren Differenzen null. Dann bleibt die sichtbare Position
trotz verborgener Bewegung konstant.

Die [vier Kontrollen](../../tests/test_fifo_hidden_projection.py)
pruefen beide Vorzeichen, einen erst ab Schritt zwei sichtbaren
Unterschied, gleiche Geometrie in zwei bzw. vier verborgenen
Dimensionen ueber sechs Updates sowie die konstante sichtbare
Historie. Der vorhandene [Paarvergleich](../../docs/reference/hydrogen_pair_audit.md#innere-dimension-beobachtung-braucht-eine-abschlussregel)
zeigte bereits, dass die Projektion nicht allgemein geschlossen ist.

## Wie viel kann ein isolierter FIFO verbergen?

Fuer den glatten skalaren Gauss-Doppelkern und feste Parameter
haengt die gesamte sichtbare Zukunft bei fester sichtbarer Historie
nur von hoechstens $m=H(H-1)/2$ verborgenen reellen Zahlen ab.
Die Zahl der zusaetzlichen Raumrichtungen aendert diese Schranke nicht.

**Herleitung.** Schreibe die $H-1$ verborgenen Differenzen
$z_{-j}-z_0$ als Zeilen von $Z$ und setze $G=ZZ^\mathsf{T}$.
Die Diagonale von $G$ und die sichtbaren Abstaende bestimmen alle
skalaren Kraftkoeffizienten $c_j$, mit dem Vorzeichen so gewaehlt,
dass $\Delta z=-c^\mathsf{T} Z$. Dieselben Koeffizienten bestimmen
$\Delta x$. Beim naechsten Write wird die alte aktuelle Position
zum ersten Altort, alle anderen rutschen um eins. Mit der Matrix
$S$ mit Einsen direkt unter der Diagonalen und sonst Nullen gilt

$$
Z'=(S+\mathbf{1}c^\mathsf{T})Z,\qquad
G'=(S+\mathbf{1}c^\mathsf{T})G(S+\mathbf{1}c^\mathsf{T})^\mathsf{T}.
$$

Damit genuegen die sichtbare Historie und die oberen Dreieckseintraege
von $G$ bei jedem Folgeschritt. Fuer $H=3$ sind dies aequivalent
die drei paarweisen quadrierten verborgenen Abstaende.

**Konsequenz fuer frische Innovationen.** Fuer $d$ sichtbare
Koordinaten ist ein Block von $T$ kuenftigen Positionen das glatte
Bild dieser $m$ Zahlen. Fuer $dT>m$ hat dieses Bild Lebesgue-Mass
null: Auf jedem beschraenkten Wuerfel ist die Abbildung Lipschitz;
die Ueberdeckung durch Wuerfel der Kantenlaenge $h$ kostet im Bild
hoechstens $O(h^{dT-m})$ Volumen. Eine abzaehlbare Vereinigung
deckt alle endlichen Eingangsdaten. Das gilt fuer jede Verteilung
der verborgenen Startdaten. Unabhaengige, nichtentartete additive
Gaussinnovationen im sichtbaren Modell liefern dagegen eine Dichte
als Produkt der bedingten Schrittdichten. Bei $H=3,d=1$ genuegen
also schon vier Folgeschritte, um **exakte Gleichheit der Gesetze**
auszuschliessen. Das ist kein statistischer Test an vier Messwerten.
Eine kleine Zahl von Parametern begrenzt nicht die Zahl der darin
codierbaren Bits. Endliche Messaufloesung, naeherungsweise weisses
Rauschen, weitere Quellen und Feldgrenzwerte sind nicht ausgeschlossen.

## Was ein gemeinsames Feld zusaetzlich erklaeren koennte

Eine einzelne klassische Mode als **Referenz, kein FIFO-Befund**:
Bei einer Wechselwirkungsenergie $-q(g_A X_A+g_B X_B)$ gilt fuer
Einheitsmasse $\ddot q+\omega^2q=g_A X_A+g_B X_B$ und
$F_i=g_i q$. Halte beide Sonden bei null. Fuer die ungestoerte
Bahn $q(t)=a\cos(\omega t+\phi)$ mit $a,\omega>0$ liefert das
Zeitmittel ueber eine volle Periode ohne Zufallszahl

$$
C_{BA}(\tau)=\overline{F_B(t+\tau)F_A(t)}
 =\tfrac12 a^2 g_Ag_B\cos(\omega\tau).
$$

Veraendere jetzt die vorgegebene Position $X_A$ mit einem kleinen
Impuls der Flaeche eins bei weiterhin festem B (Antwort pro
Impulsflaeche). Aus der Geschwindigkeitserhoehung von $q$ folgt
fuer $\tau>0$ bei anfangs gleicher Phase

$$
R_{BA}(\tau)=g_Ag_B\sin(\omega\tau)/\omega
            =-C'_{BA}(\tau)/E,\qquad E=a^2\omega^2/2 .
$$

**Entscheidender Vergleich:** Bei unabhaengig bekannter
Modenenergie muss der passive Verlauf die aktive Antwort ohne
Nachfit vorhersagen. Eine beiden Sonden vorgespielte Aufzeichnung
kann dieselbe Korrelation liefern, reagiert aber nicht auf A.
Die Arbeit der externen Sonde ist beim Eingriff mitzubilanzieren.
Eine einzelne verdeckte Periode ist vorhersehbar und kein weisses
Rauschen. Die Formel ist keine allgemeine Beziehung fuer beliebige
Felder mit verschiedenen Modenenergien oder fuer den nativen FIFO.
Zur allgemeinen Methode siehe [Zwanzig (1973)](https://doi.org/10.1007/BF01008729);
die [passive Vergleichsdynamik](distributed_passive_oscillator_limit_2026-12-11.md)
ist keine Herleitung eines selbsterregten Knotens.

## Was damit noch keine Quantentheorie ist

Eine Resonanz waehlt eine Frequenz aus. Die Amplitude $a$ und
damit $E$ bleiben hier kontinuierlich. Weder diskrete Besetzung
noch Born-Regel folgen. Ein spaeterer, spezifischer Vergleich
waere Licht am Strahlteiler: Unter klassischer proportionaler
Intensitaetsteilung und idealer linearer Detektion gilt
$g^{(2)}(0)=\langle I^2\rangle/\langle I\rangle^2\ge1$ bei
positivem Mittelwert. Ein idealer Einphotonenzustand ergibt null
([Beck, Abschnitt 2](https://people.reed.edu/~beckm/papers/beck_Josa_b_g2.pdf#page=2)).
Das begrenzt dieses Feld- und Messmodell, nicht jeden Determinismus.
Ein Klickverbot im Detektor waere keine Herleitung. Auch die
[stochastische Quantenluecke](stochastic_quantum_bridge_2026-11-06.md)
bleibt offen.
