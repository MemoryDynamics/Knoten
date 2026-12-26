# Wer kann die beiden Einstellungen lesen?

Stand 2026-12-27. Analytische Kuration mit
[konstruierten Kontrollen](../../tests/test_fifo_local_setting_access.py).
Kein weiteres Lauf-Gate. Weder zwei Traeger noch Quantisierung
werden vorausgesetzt oder aus den folgenden Zahlen gefolgert.

**Warum vom Spektrum zur Intervention?**
[Zwei kleine Aenderungen derselben Spur](../project/meta/preregistration/fifo_two_write_overlap_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
koennen wie ein neuer Kanal aussehen. Auch ein zweiter Test allein
genuegt nicht: Ein einzelner Kopf kann nur an einem Ort schreiben,
sodass [frische Eintraege an zwei Orten](fifo_single_writer_subsystems_2026-12-01.md)
nie gleichzeitig auftreten. Das ist keine Herleitung des
[optischen Antikorrelationsexperiments](https://doi.org/10.1209/0295-5075/1/4/004).
Umgekehrt kann ein klassisches ausgedehntes Feld beide Arme eines
Interferometers durchlaufen. Welche Stellen hatten nach der Wahl
der Einstellungen tatsaechlich Zugang zu diesen Informationen?

## Ein Kontakt, zwei Kontakte

Die Idee eines Paritaetstests ist nicht neu. Siehe
[Horvat und Dakic, Abschnitt II](https://arxiv.org/abs/2003.12114)
und [Maisriml, Horvat und Dakic, PR Research 8, 013102](https://doi.org/10.1103/gw7g-s64f).
Hier geht es um die Zugriffsregel eines bewegten Schreibers mit
Historie, nicht um eine neue Klassifikation der Interferenz.

Zwei unabhaengige, gleichverteilte Bits $a,b$ werden erst **nach**
der Praeparation in disjunkten Regionen A und B gesetzt. Fuer einen
festen Ausgang $0\le Y\le1$ sei $P_{ab}=E[Y\mid a,b]$. Alle
Versuche zaehlen, keine Auswahl nach Ankunft oder Detektion. Setze

$$
V=\frac12|P_{00}-P_{01}-P_{10}+P_{11}|.
$$

Als Referenz liefert $P_{ab}=[1+\cos(\pi(a-b))]/2$ den Wert eins.
Diese Formel setzt die Addition der beiden Wellen und die
quadratische Auslese schon ein. Auch klassische Wellen koennen
sie erfuellen. Das ist weder ein Bell-Test noch ein Photonennachweis.

Nimmt nur der Kopf die Bits bei lokalem Aufenthalt auf und gibt
es keinen weiteren Zugriff, gilt sogar bei adaptiver Route

$$
V\le\Pr(\text{beide Einstellungen gelesen}).
$$

**Beweis.** Halte die gesamte gemeinsame, von den Bits unabhaengige
Zufallsquelle einschliesslich aller verborgenen Anfangszustaende fest.
Das setzt keinen neuen Zufall pro Schritt voraus. Vor dem ersten
Kontakt haengt die Route von keinem Bit ab. Ist A zuerst erreicht,
darf die Entscheidung, B zu lesen, vom Wert $a$ abhaengen, aber
nicht vom unbekannten $b$. Jede Tabellenzeile ohne B-Kontakt hat
Differenz null; jede andere hoechstens eins im Betrag. Die halbe
Anzahl dieser anderen Zeilen ist gerade die Wahrscheinlichkeit
des Doppelkontakts bei fairen Bits. Analog fuer B zuerst; ohne
Kontakt verschwinden alle Differenzen. Mitteln und Dreiecksungleichung
liefern die Schranke. Ein beliebig grosses Gedaechtnis der Zeit
**vor** der Wahl ersetzt also keinen Zugang zum zweiten Bit.

Nicht stillschweigend einen harten Signalkegel einsetzen: Der
verrauschte FIFO hat unbeschraenkte Spruenge. Ein ausgedehntes
aktives Medium, eine direkte Abfrage beider Orte oder eine von
den Bits abhaengige Anfangsspur verletzen die Ein-Kontakt-Annahme.

## Gegenprobe: Der Kopf muss nirgends hin

Die folgende **andere Praeparation** zeigt den Unterschied am
[Grundmodell](../../src/emergenz_knoten/core.py). Raumeinheit und
Staerke der reinen Gaussrepulsion, Speichermasse und $\eta$ eins,
$d=1,H=3,\alpha=1/2,\varepsilon=0$, Punktablage. Neu nach alt:
$(0,1+a,-1-b)$. Beide Bits stehen jetzt schon in alten Positionen.
Mit $f_0=e^{-1/2}$ und $f_1=2e^{-2}$ ist der naechste Ort

$$
x_1=-f_a/4+f_b/8.
$$

Er liegt strikt zwischen den beiden Regionen. Die gemischte
Differenz des Orts ist null. Doch um die feste Mitte
$m=-(f_0+f_1)/16$ hat $|x_1-m|$ bei gleichen Bits den Wert
$(f_0-f_1)/16$, bei ungleichen den dreifachen. Die Schwelle
$(f_0-f_1)/8$ trennt die Paritaet perfekt: $V=1$. Fixiert man
eine Adresse unabhaengig von ihrem Bit, ist $V=0$. Das ist die
Summe zweier direkt gelesener alter Kraefte mit nachgeschaltetem
Decoder. Kein neu erzeugtes lokales Signal, kein emergentes Feld.

## Was eine dritte Adresse unterscheiden kann

Fuer einen festen, linearen Transport separater Amplituden
$u=u_0+\sum_i u_i(a_i)$ ist die gemischte dritte Differenz von
$|u|^2$ null. Die Operation $\Delta_i$ bedeutet Wert bei Bit eins
minus Wert bei Bit null. Das ist eine algebraische Referenz, kein
Satz fuer beliebige Aenderungen eines Versuchsaufbaus. Zum
physikalischen Vergleich siehe [Sinha et al. (2010)](https://doi.org/10.1126/science.1192624).

Auch der FIFO erreicht diese Null beim ersten Schritt automatisch:
Ein additives Kraftprofil quadriert enthaelt nur Einzel- und
Paarterme. Bleibt es dabei, wenn der neue Ort die Kraefte liest?
Verwende als **Diagnose**, nicht als Detektionswahrscheinlichkeit,
$I_n=(x_n-x_{n-1})^2$ in der rauschfreien Regel. Wie zuvor, aber
$H=4$, variable positive Schrittstaerke $\eta$, Praeparation
$(0,Y_1,Y_2,Y_3)=(0,1+a,-3-b,-1-c)$. Fuer
$f(x)=x\exp(-x^2/2)$ und $w_j=2^{-j-1}$ gilt

$$
F=\sum_{j=1}^3 w_j f(-Y_j),\qquad
G(x)=w_1 f(x)+w_2 f(x-Y_1)+w_3 f(x-Y_2).
$$

Nach der ersten Ablage ist $Y_3$ bereits ausgeschieden, aber der
Kopf hat seinen Einfluss aufgenommen: $x_1=\eta F$ und
$I_2=\eta^2G(\eta F)^2$. Mit $G=G(0), J=G'(0)$ folgt

$$
\Delta_1\Delta_2\Delta_3 I_1=0,\qquad
\Delta_1\Delta_2\Delta_3 I_2=
2\eta^3(\Delta_3 F)
[(\Delta_1 G)(\Delta_2 J)+(\Delta_2 G)(\Delta_1 J)]
+O(\eta^4).
$$

Das Restglied ist gleichmaessig ueber die acht Eingaben, da die
Kraefte glatt sind. Mit $f'(x)=(1-x^2)e^{-x^2/2}$ haben
$\Delta_1G,\Delta_2J$ positives, $\Delta_2G,\Delta_1J,\Delta_3F$
negatives Vorzeichen. Der kubische Koeffizient ist strikt negativ.
Die paarweise Form ist damit **nicht strukturell geschuetzt**.
Das ist eine Klein-$\eta$-Vorhersage, noch kein numerischer Befund
am Vier-Slot-Modell und kein experimenteller Test der Born-Regel.

**Ein naechster Vergleich:** Fuer eine vorab begrenzte feste
Schrittstaerke die dritte Differenz beider Inkrementquadrate am
unveraenderten Update gegen eine Auswertung von $G$ am alten
Ort null pruefen. Letztere entfernt den Einfluss des Kopfwechsels
und muss in der dritten Differenz null liefern. Ist die native
Differenz getrennt, entfaellt die Identifikation dieses Quadrats
mit der geschlossenen paarweisen Regel. Keine Wahl anderer
Detektoren oder Positionen nach Ergebnis.
