# Eine Anregung auf zwei Wegen: Was muss gemeinsam erklaert werden?

Stand 2026-12-28. **Analytisches Vergleichskriterium**, kein
weiterer Ziellauf. Die [Zweipunktkontrolle](../project/meta/preregistration/fifo_l3_two_reads_2026-12-28.md#ergebnis-des-registrierten-aufrufs)
zeigt, wie ein einziger Umlauf zwei Auslesewerte antikorreliert.
Das reicht nicht, selbst wenn ein Messwert null waere.
Der [fruehere Zugriffstest](fifo_local_setting_access_2026-12-27.md)
fragt dagegen, wer zwei nachtraegliche Einstellungen lesen kann.
Wir brauchen beide Anforderungen an dieselbe Praeparation.

## Die Frage in zwei Messungen

Ein einzelner Schreibkopf kann links **oder** rechts erscheinen.
Eine ausgedehnte Amplitude kann dagegen beide Wege durchlaufen.
Im Ein-Quanten-Vergleich muss dieselbe Quelle beides ermoeglichen:

1. Direkt an den Armen A und B: beide Einzelmittel positiv,
   gemeinsames Besetzungsprodukt klein.
2. Nach kontrollierter Zusammenfuehrung: Die relative Phase ist
   im mittleren Ausgangssignal sichtbar.

Die Messanordnungen sind Alternativen, keine gleichzeitige
Beobachtung von Weg und Interferenz in einem Versuch. Vor der Wahl
dieselbe Praeparation und dieselbe Verteilung der Vorgaenge inklusive
Speicher sicherstellen. Bei Wiederverwendung des Speichers die
aktuelle Wahl von seiner Vorgeschichte unabhaengig treffen. Kein
Aussortieren nach Antwort. [Grangier, Roger und Aspect (1986)](https://doi.org/10.1209/0295-5075/1/4/004)
sind eine experimentelle Motivation, nicht die Datenquelle fuer
den folgenden Test. Kein Umrechnen von Klicks in Besetzungen ohne
Detektormodell.

## Gemeinsame Grenze fuer klassische Amplituden

Seien $u,v$ die beiden ankommenden klassischen Amplituden vor der
Wahl der Auslese. Sie duerfen raeumlich ausgedehnt, mehrkomponentig,
korreliert, verborgen und von der gesamten Vorgeschichte abhaengig
sein. Reelle Quadraturen genuegen. Definiere $A=\|u\|^2$,
$B=\|v\|^2$ und $J=\mathbb E[AB]$ bei endlichen Momenten.
Bei linearer, gleichgewichteter Ueberlagerung ohne Rueckwirkung
auf die Quelle und quadratischer Auslese in denselben Einheiten:

$$
D_\phi=\tfrac12\mathbb E\|u+e^{i\phi}v\|^2,\qquad
C=\frac{D_0-D_\pi}{2}+i\frac{D_{3\pi/2}-D_{\pi/2}}{2}
=\mathbb E\langle u,v\rangle .
$$

Das Skalarprodukt ist im zweiten Argument linear. Die vier
Einstellungen sind relativ zu einer unabhaengig festgelegten Phase
zu verstehen; eine nachtraegliche Phasenwahl pro Versuch ist nicht
zulaessig. Ueberpruefbare notwendige Kontrollen sind
$D_0+D_\pi=D_{\pi/2}+D_{3\pi/2}=\mathbb E[A+B]$ sowie bei
blockiertem Gegenarm jeweils das halbe Einzelmittel. Sie sind
nicht hinreichend fuer die angenommene Messregel.

Die Identitaet

$$
J-|C|^2 =
\mathbb E[\|u\|^2\|v\|^2-|\langle u,v\rangle|^2]
+\mathbb E|\langle u,v\rangle-C|^2 \ge 0
$$

folgt aus Cauchy-Schwarz und der Definition der Varianz. Sie gilt
fuer jede Knotenzahl und auch fuer eine endliche gewichtete Liste,
wenn in der Rechnung alle Messarten auf **dieselben** Eingaben
angewandt werden. Bei getrennten Stichproben muessen Fehler und
zeitliche Abhaengigkeiten eigens behandelt werden. Exklusive
Belegung $AB=0$ erzwingt $C=0$. Auch ein zusaetzliches Feld
mit komplexen oder reellen Phasen hilft nicht, wenn genau diese
klassische Auslese erhalten bleibt. Ein anderes Messgesetz ist
eine zu begruendende Aenderung, keine automatische Widerlegung
der klassischen Wahrscheinlichkeitstheorie.

**Robuste Fassung.** Sind $\epsilon_C,\epsilon_J$ schon unabhaengig
von den Zieldaten als Gesamtfehler fuer den komplexen Kontrast
bzw. das Produkt begruendet, ist

$$
\max(0,|\widehat C|-\epsilon_C)^2>\widehat J+\epsilon_J
$$

ein Widerspruch zu diesem Vergleich. Wenn pro Phasenmittel ein
absoluter Fehler $\epsilon$ garantiert ist, traegt das hoechstens
$\sqrt2\epsilon$ zu $\epsilon_C$ bei. Ein unbekannter, mit der
Messwahl wechselnder Eingang ist kein kleiner Messfehler.

## Getrennte Quantenreferenz

Fuer zwei fest definierte bosonische Moden werden die entsprechenden
Groessen $C=\langle a^\dagger b\rangle$ und
$J=\langle n_a n_b\rangle$ aus der Besetzungsmessung und der
linearen Modenmischung gebildet. Die Verletzung $|C|^2>J$ ist das
bekannte hinreichende Verschraenkungskriterium von
[Hillery und Zubairy, Gl. (8)](https://arxiv.org/abs/quant-ph/0507168).
Keine Neuheitsbehauptung, kein Bell-Test und kein notwendiges
Merkmal aller Quantenzustaende. Die Interpretation als
Modenverschraenkung setzt diese Quantenbeschreibung bereits voraus.

| Praeparation | Einzelmittel A, B | $J$ | $\lvert C\rvert^2$ |
|---|---|---:|---:|
| Klassisch, ein einziger zufaellig gewaehlter Arm, Gesamtnormquadrat eins | 1/2, 1/2 | 0 | 0 |
| Klassisch, zwei gleiche phasenstarre Amplituden | 1/2, 1/2 | 1/4 | 1/4 |
| Inkohaerente Mischung der beiden Ein-Quanten-Wege | 1/2, 1/2 | 0 | 0 |
| Kohaerente symmetrische Ein-Quanten-Anregung | 1/2, 1/2 | 0 | 1/4 |

Die beiden letzten Zeilen haben **genau dieselbe direkte
Zaehlstatistik**. Fuer $p$ Gewicht des symmetrischen Ein-Quanten-
Zustands, $r$ Gewicht von $\lvert 1,1\rangle$ und Rest Vakuum
ergibt sich $|C|^2-J=p^2/4-r$. Ein Verschwinden der Verletzung
beweist daher weder Klassizitaet noch fehlende Verschraenkung.
[Algebraische Kontrollen](../../tests/test_fifo_coherence_coincidence.py)
rechnen die vier Ausgangsmittel aus Leiteroperatoren nach.

## Was die Kontrollen noch nicht sichern

Ein klassischer Schalter kann in der direkten Messung exklusiv
einen Arm waehlen und in der gemischten Messung auf eine
vorgegebene Welle mit gleichen Amplituden umschalten. Er besteht
die Summen- und Einzelarmkontrollen und imitiert die letzte
Tabellenzeile. Er hat dabei **verschiedene** Eingaben verwendet.
Ebenso waere es falsch, die Schreibortindikatoren fuer $J$ und
das ausgedehnte Potential fuer $C$ zu benutzen.

Im nativen Modell ist $\Phi$ ein reelles, additiv gelesenes
Potential. Weder das Quadrat einer transportierten Amplitude
noch ein besetzungszaehlender Detektor ist daraus abgeleitet.
Aus zwei reinen Ortszeitreihen ist $C$ nicht gemessen. Aus den
archivierten Zahlen wird deshalb kein Wert fuer $|C|^2-J$
ausgegeben. Eine Simulation, die nur klassische Amplituden mit
der obigen Formel kombiniert, koennte die Grenze per Konstruktion
nie verletzen.

**Entscheidung vor weiterem Aufwand:** Pruefen, ob eine einzige
native Kopplung einen nichtnegativen, bilanzierten Uebertrag an
zwei getrennte Empfaenger definiert. Dieselbe Groesse muss auch
bei Zusammenfuehrung lesbar bleiben. Als erstes den vorhandenen
Arbeits- und Energienachweis auf diese Voraussetzung pruefen:
Ist die ankommende Menge Eigenschaft der Quelle oder stammt sie
aus der eingesetzten Sonde bzw. aus dem Schreiben und Loeschen?
Kein Ausweichen auf eine zweite Ausleseregel oder zusaetzliche
Freiheitsgrade ohne Herleitung.
