# Gate FIFO-INERTIA-01: Stimmen Impuls und Arbeit am selben Kopf ueberein?

Praeregistrierung 2026-12-30. **Kontrollierter Einzelkopf, keine
Teilchenmasse.** Bevor eine gemeinsame Mode verschiedener Koepfe
eine bilanzierbare Anregung sein kann, muessen Bewegung und Arbeit
in denselben Krafteinheiten verglichen werden. Wir pruefen die
[kritische Antwort](../../../reference/fifo_critical_head_inertia_2026-12-30.md)
am nichtlinearen FIFO. Einmal messen wir die spaete Kopfbewegung
nach einem Stoss, getrennt davon die externe Arbeit zweier Rampen.
Keine Altersprojektion und kein theoretischer Vorrat als Messwert.

## Hypothese und eine Variation

Wie bei [FIFO-BRAKE-02](fifo_l3_critical_brake_2026-12-30.md):
$H=2400$, $m=H-1$, $\alpha=0.005$, $w_j=\alpha(1-\alpha)^j$,
$\mu_k=\sum_{j=1}^m j^k w_j$, $\kappa=11/18$, $\eta=0.075$,
$c(r)=\exp(-r^2/2)-(7/18)\exp(-r^2/18)$, zwei Dimensionen,
Delta-Ablage, neuester Ort gleich Kopf, voller Speicher, kein
frischer Zufall. Eine Zeiteinheit ist ein Schreibschritt.
Setze $g=\eta\kappa\mu_1$, $B=(\mu_2+\mu_1)/(2\mu_1)$.

Einziger Vergleich: **Anschluss der Probe** bei gleicher freier
Regel. Sei $b$ der vom unveraenderten Kern berechnete freie
Schritt vor Last. Fuer $v=x_{n+1}-x_n$ gilt
$v=(b+\alpha f)/(1+\alpha\gamma)$.

| Variante | Kopplung im Kern | interne Bremse $\gamma$ | Kraftfaktor $a$ | Prognose $M=B/a$ |
|---|---:|---:|---:|---:|
| A | $\eta/g$ | 0 | $\alpha$ | 39982.75 |
| B | $\eta$ | $(g-1)/\alpha$ | $\alpha/g$ | 364647.59 |

$g\simeq9.12012$. Ohne Probe wird in beiden Varianten derselbe
Schritt ausgefuehrt. Bei vorgegebener Bewegung ist der Quotient
der erforderlichen Kraefte bereits algebraisch festgelegt:
A und B sind keine unabhaengigen Replikate. Bei gleichem Impuls
sind die Bewegungen verschieden. Die Pruefung ist der Vergleich
**innerhalb** jedes Anschlusses. B betrachtet den Verbund aus
aktivem Kopf und Bremse von aussen; die interne Lastarbeit
ist keine zweite externe Zufuhr.

## Ablauf

1. **Nullkontrolle.** Fuer A und B die letzten $H$ Orte der
   ersten archivierten Bahn (Seed 403000) aus
   [FIFO-BRAKE-02](fifo_l3_critical_brake_2026-12-30.json) als
   bewegte Historie verwenden. SHA256 des NPY:
   `aa6fa4a358505c7123eddaabc0d455044ce21f2fbbc33d4203ffd5dba3d54d76`.
   $H$ Schritte ohne Probe; maximaler Komponentenabstand
   hoechstens $10^{-10}$, sonst Abbruch.
2. **Impuls.** Jeweils neu aus vollstaendiger Ruhe am Ursprung:
   einmal $f_0=J e_x$, $J=0.02$, dann $2H-1$ freie Updates.
   Schaetzer $M_I=J H/(x_{2H}-x_H)$ mit den echten Kopfwerten
   in x-Richtung. Positive mittlere Geschwindigkeit erforderlich.
   Die zweite Speicherlaenge blendet den direkten Sprung aus;
   keine Behauptung konstanter Geschwindigkeit fuer alle Zeit.
3. **Arbeit.** Fuer jeden Anschluss und jedes $N=8H,16H$
   wieder neu aus Ruhe. Setze $\delta=1/N$, $t_j=j/N$,
   $C_N=6N((N+1)/2+m)/(N^2-1)$. Lade mit den Schritten
   $v_j=\delta[t_j-C_N t_j(1-t_j)]e_x$ fuer $1\le j\le N$,
   dann $m$ mal $\delta e_x$. Entlade mit der gleichen Liste
   in umgekehrter Reihenfolge **ohne Vorzeichenwechsel**, dann
   $m$ Nullschritte. Die Probe erfordert die Kraft
   $f_x=(v_x^{\rm soll}-b_x)/\alpha+\gamma v_x^{\rm soll}$.
   Abbruch bei $|y|>10^{-14}$, Schrittfehler ueber $10^{-13}$
   oder Abweichung der $H$ Orte am Ladeende von $-j/N$ (Alter
   $j=0,\ldots,m$) bzw. am Ende von null um mehr als $10^{-11}$.

Mit der tatsaechlichen Verschiebung je Schritt gilt fuer Laden
und Entladen $W_\pm=\sum f_x\Delta x$. Berichte

$$
L=-2N^2 W_-,\qquad U=2N^2 W_+,\qquad
M_W=(L+U)/2=N^2(W_+-W_-).
$$

## Warum zwei Rampen?

Bei festem $H$ ist der Fehler von $M_W$ gegenueber $M$ hier
$O(N^{-2})$, obwohl die Einzelgrenzen nur $O(N^{-1})$ liefern.
Die [exakte Arbeitsdifferenz](../../../reference/fifo_critical_head_inertia_2026-12-30.md#2-wie-viel-arbeit-braucht-dieselbe-bewegung)
enthaelt neben der Vorratsaenderung einen linearen Verlust
$\sum_j q_j\|v_n-v_{n-j}\|^2/(2a)$ und den Rest $E_n\cdot v_n/a$.
Verlaengere die Ladefolge nach links durch null, nach rechts
durch $\delta e_x$. Die Entladung sieht die umgedrehte Folge.
Die konstanten Enden sind lang genug, dass alle nichtverschwindenden
linearen Verluste erfasst sind. Fuer jedes Alter ist ihre Summe
unter Umkehr invariant (Indexverschiebung). Sie faellt aus
$W_+-W_-$ heraus.

Im nichtlinearen Rest stehen an korrespondierenden Schritten
die Abstaende $d_j^\pm=\sum_{k=1}^j v_{n\pm k}$. Beide sind
$O(\delta)$, ihre Differenz ist $O(\delta^2)$, weil benachbarte
Schritte sich nur um $O(\delta^2)$ unterscheiden. Die Ableitung
von $d\mapsto[\kappa-c(\|d\|)]d$ ist hier $O(\delta^2)$.
Die Differenz der Restarbeiten pro Schritt ist deshalb
$O(\delta^5)$ inklusive Faktor $v_n$. Ausserhalb der Liste sind
die zusaetzlichen Entladeschritte null. Summieren und mit $N^2$
multiplizieren ergibt $O(\delta^2)$. Die Vorratsaenderungen
liefern genau $M$. Das erklaert die Erwartung eines Fehlerfaktors
nahe $1/4$, garantiert ihn aber weder bei endlichem $N$ noch
relativ zur endlichen Impulsmessung.

## Festgelegte Entscheidung

Je Anschluss in dieser Reihenfolge:

1. Bei $|M_I/M-1|>10^{-4}$: **impulse-miss**.
2. Falls nicht beide Intervalle $[L,U]$ den Wert $M_I$
   enthalten: **work-miss**. Einschluss des gemessenen Werts
   ist eine endliche Prognose, kein allgemeiner Satz.
3. **matched** nur wenn die feineren Grenzen je hoechstens
   9 Prozent von $M_I$ abweichen und fuer
   $e_N=|M_W/M_I-1|$ gilt: $e_{16H}\le0.001$,
   $e_{8H}>10^{-8}$ und $0.10\le e_{16H}/e_{8H}\le0.50$.
   Sonst **inconclusive**.

Bei Uneinigkeit **mixed**. Erwartung: beide matched. Bei Abweichung
zuerst Einheiten, Impulsfenster und Endlichkeitsfehler untersuchen,
nicht nachjustieren. Bei Uebereinstimmung muss als Naechstes eine
Wechselwirkung die Kraftnormierung liefern. Kein Schluss auf
Gravitation, Quanten oder die Anzahl benoetigter Knoten.

## Ausfuehrung und Archiv

[Programm](../../../../experiments/current/reference/fifo_critical_impulse_work.py),
[synthetische Kontrollen](../../../../tests/test_fifo_critical_impulse_work.py).
Kernbasis `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, lokaler
unveraenderter Kern. Ein Aufruf, ein CPU-Thread, maximal 300 s,
273588 Updates, keine Suche oder automatische Wiederholung.
Technische Fehler einschliesslich ungueltiger Kontrollen sind
kein wissenschaftliches Ergebnis. JSON mit Entscheidung, NPY
mit Bloecken free, impulse, 19200, 38400, jeweils A dann B,
je Schritt $(x,y,f_x)$ nach dem Update.

## Ergebnis des registrierten Aufrufs

**matched** fuer A und B, ein Durchlauf auf
[d08523c](https://github.com/MemoryDynamics/Knoten/commit/d08523c2dc2433a275d28b0ad308a1cb340efec0).
Der groesste Komponentenabstand der beiden freien Bahnen war
$4.09\cdot10^{-14}$. Aus den Ortsdifferenzen nach dem Stoss:
$M_I=39982.78207$ (A) und $364647.59835$ (B). Relative Abweichung
vom jeweiligen $B/a$: $8.29\cdot10^{-7}$ bzw. $1.36\cdot10^{-8}$.

| Anschluss | $N$ | $L$ | $U$ | $M_W$ | $M_W/M_I-1$ |
|---|---:|---:|---:|---:|---:|
| A | 19200 | 34608.54 | 45236.41 | 39922.47 | -0.15083 % |
| A | 38400 | 37772.51 | 42162.83 | 39967.67 | -0.03780 % |
| B | 19200 | 315634.15 | 412561.62 | 364097.89 | -0.15075 % |
| B | 38400 | 344489.94 | 384530.20 | 364510.07 | -0.03771 % |

Alle vier Intervalle enthalten den jeweiligen Impulswert. Beim
Verdoppeln von $N$ faellt der absolute relative Mittelpunktsfehler
auf den Faktor 0.25058 bzw. 0.25018. Die feinen Einzelgrenzen
liegen noch bis zu 5.53 Prozent vom Impulswert entfernt: Die
Genauigkeit des symmetrischen Schaetzers ist **nicht** die Breite
der Einschliessung. Zwei Skalen pruefen die endliche Prognose,
beweisen keine asymptotische Ordnung.

[Messwerte](fifo_critical_impulse_work_2026-12-30.json),
[alle Orts- und Kraftwerte](fifo_critical_impulse_work_2026-12-30.npy),
[Archivpruefung](../../../../tests/test_fifo_critical_impulse_work_archive.py)
mit unabhaengiger Summation und direkter Kontrolle der beiden
Gaussterme an ausgewaehlten Schritten, ohne neue Trajektorien.

**Gelernt:** Am vorgegebenen Anschluss stimmen Impuls und Arbeit
im geprueften Bereich zusammen, aber die freie Bahn waehlt keinen
Anschluss aus; als Naechstes ist die Normierung am gegenseitigen
Lesen zweier Speicher zu pruefen.
