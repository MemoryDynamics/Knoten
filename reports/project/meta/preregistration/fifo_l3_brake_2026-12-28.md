# Gate FIFO-BRAKE-01: Bleibt unter Last der Umlauf oder nur der Antrieb?

Praeregistrierung 2026-12-28. **Klassische Lastreferenz**, keine
Herleitung eines Empfaengers. Anschluss an die
[Arbeitsbilanz](fifo_l3_cyclic_work_2026-12-28.md#gegenprobe-ohne-wegvorgabe).
Die dortige Gerade war vorbereitet. Hier starten alle Vergleiche
mit den tatsaechlich gebildeten, danach rauschfrei fortgesetzten
L3-Umlaeufen. Nur die Staerke der Bremse wird geaendert.

**Claim.** Knapp oberhalb der Bewegungsschwelle gelangen die
acht Umlaeufe ohne Wegvorgabe in einen Bereich, in dem das Modell
dauerhaft Arbeit an die Bremse abgibt und seine Geschwindigkeit
gegen einen konstanten, nichtverschwindenden Vektor geht.
Damit waere die Bewegung persistent, die raeumliche Schleife
aber nicht erhalten. Ein endliches positives Arbeitsintegral
allein genuegt nicht. Bei staerkerer Last erwarten wir Abklingen.

## Anschluss und Vergleich

Mit $v_n=x_{n+1}-x_n$, $H=2400$, $\alpha=0.005$, $w_a=\alpha(1-\alpha)^a$,
$\eta=0.075$, $\kappa=11/18$, $c(r)=e^{-r^2/2}-(7/18)e^{-r^2/18}$
und $\mu_j=\sum_{a=1}^{H-1}a^j w_a$ ist $g=\eta\kappa\mu_1$.
Die Bremse $f_n=-\gamma v_n$ im Kraftanschluss $\alpha f_n$
wirkt auf den **aktuellen** Schritt. Ohne frischen Zufall ist
das exakt der native Schritt mit geaendertem Gain:

$$
v_n=\eta_*\sum_{a=1}^{H-1}w_a c(\|d_a\|)d_a,\qquad
d_a=\sum_{j=1}^a v_{n-j},\qquad
\eta_*=\frac{\eta}{1+\alpha\gamma}=\frac{G}{\kappa\mu_1}.
$$

Zielwert $G$ bestimmt $\gamma=(g/G-1)/\alpha$ vorab. Die Last
nimmt $\gamma\|v_n\|^2$ je Schritt auf, nie negativ.
Bei $G=1/2$ ist der naechste Schritt hoechstens halb so lang
wie der groesste der letzten $H-1$ Schritte, da $|c|\le\kappa$.
Induktiv ist jeder neue Block von $H$ Schritten durch
$2^{-k}$ mal das Startmaximum begrenzt, mit Blocknummer $k$
ab eins. Das kontrolliert die Vorzeichen- und Gainkonvention.

## Vorwaertsinvarianter Bereich bei G = 1.01

Seien $l=0.30/H$, $u=0.68/H$, $s=1.01$. Wir verlangen fuer
**alle** letzten $H-1$ Schritte und **eine** gemeinsame Einheitsachse
$e$ mit Laengskomponente $p=e\cdot v$

$$
p\ge l,\qquad \|v\|\le u,\qquad \|v-pe\|\le0.1p .
$$

Die Summen $d_a$ bleiben im selben Richtungskegel. Bis
$r\le suH=0.6868$ ist $c$ positiv und fallend und $r c(r)$
streng wachsend: dessen Ableitung ist mindestens
$(1-r^2)(1-r^2/2)-7/18>0$. Setze

$$
F(b)=\eta_*\sum_{a=1}^{H-1} a w_a c(ab).
$$

Es gilt $F(sl)>1.006$ und $F(u)<0.996$. Die
[exakte rationale Kontrolle](../../../../tests/test_fifo_l3_brake.py)
nutzt $0.041<\mu_3/(H^2\mu_1)<0.042$,
$\mu_5/(H^4\mu_1)<0.006$ und

$$
\kappa-r^2/2\le c(r)\le
\kappa-(1-7/162)r^2/2+r^4/8.
$$

Mit $P_a=e\cdot d_a$ ist $al\le P_a\le au$ und
$\|d_a\|\le s P_a$. Also ist der Laengsanteil jedes Beitrags
mindestens $P_a c(sP_a)\ge al c(sal)$, seine Laenge hoechstens
$au c(au)$. Der neue Schritt bleibt damit im Kegel, hat
Laengsanteil mindestens $l F(sl)>l$ und Laenge hoechstens
$u F(u)<u$. Verschieben der Historie bewahrt alle Bedingungen.
Die Aufnahme der Last ist nun mindestens $\gamma l^2$ pro
Schritt. Insbesondere kann die Bahn nicht mehr raeumlich
beschraenkt bleiben.

### Grenzgeschwindigkeit

Die folgende Verschaerfung braucht feste positive Altersgewichte
und festes endliches $H$. Nach Aufloesen der Lag-Summen ist
$j$-ter Schritt von hinten mit
$b_j=\eta_*\sum_{a=j}^{H-1}w_a c(\|d_a\|)>0$ gewichtet.
Die Steigungen $(v-pe)/p$ werden daher konvex gemittelt mit
Gewichten $b_j p_{n-j}/p_n$. Alle sind mindestens
$\eta_*w_{H-1} c(Hu)l/u>0$. Nach $H-1$ Updates haben alle
verbliebenen Steigungen mindestens diesen Anteil der ersten
neu erzeugten Steigung (jede spaetere Mischung sieht diese noch).
Ihr Durchmesser schrumpft um einen festen Faktor kleiner eins.
Die geschachtelten konvexen Huellen liefern eine einzige
Grenzrichtung. Dies ist ein Konvexitaetsargument wie bei
[Moreau (2005)](https://biblio.ugent.be/publication/309693);
die Abschaetzung ist keine praktische Konvergenzrate.

Fuer $\lambda=\liminf\|v_n\|$ und $\Lambda=\limsup\|v_n\|$
gilt daher $\lambda\ge\lambda F(\lambda)$ und
$\Lambda\le\Lambda F(\Lambda)$: Waehle jeweils eine Teilfolge
fuer den neuen Schritt und konvergente Teilfolgen seiner endlich
vielen Vorgaenger. Im Grenzwert sind alle parallel, die Summen
liegen zwischen $a\lambda$ und $a\Lambda$. Verwende die
Monotonie von $r c(r)$. Da $F$ streng faellt und beide Grenzen
positiv sind, muessen sie mit der einzigen Loesung von $F(b)=1$
in $[l,u]$ uebereinstimmen. Eine Gerade im Sinne konstanter
Grenzgeschwindigkeit bedeutet nicht, dass die Bahn nach endlich
vielen Schritten exakt gerade ist. Zu geradliniger Eigenbewegung
bei anderer, einzelner Verzoegerung siehe
[Phys. Rev. E 107, 024611](https://doi.org/10.1103/PhysRevE.107.024611).

## Entscheidung vor dem Lauf

- [Programm](../../../../experiments/current/reference/fifo_l3_brake.py),
  [synthetische Tests und Momentenschranken](../../../../tests/test_fifo_l3_brake.py),
  Stand Praeregistrierungscommit; src unveraendert gegen
  9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef. Wie
  [FIFO-CLOCK-01](fifo_l3_switch_off_2026-12-27.md) in zwei Dimensionen
  mit delta-Ablage, Masse eins, Breiten 1 und 3, Amplituden 1 und
  3.5. [Quellarchiv](fifo_l3_switch_off_2026-12-27.npy), SHA-256
  68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938,
  stiller Arm, Zeilen 2400 bis 4799 inklusive in Archivfolge
  403000 bis 403003 und 607000 bis 607003. Keine Zufallszuege.
- Erst $G=0.5$ fuer zwei volle Fenster je Seed. Ueberschreiten
  der obigen Blockgrenze um mehr als $10^{-13}$: Abbruch vor dem
  zweiten Arm. Dann $G=1.01$ fuer zehn volle Fenster je Seed,
  vom selben Archivzustand. Die Abstaende zur Schwelle sind
  feste technische Vergleiche, keine Naturkonstanten.
- Nur das letzte volle Fenster des zweiten Arms entscheidet.
  Achse: normierte Sehne von dessen erstem zum letzten Ort.
  Nullsehne verfehlt das Kriterium. **directed** nur, wenn alle
  acht Endhistorien die drei strikten inneren Kegelbedingungen
  erfuellen. Dann Arbeitsabgabe von raeumlicher Bindung trennen.
  **decayed-window** nur, wenn alle acht Maximalschritte des
  letzten Blocks hoechstens 0.001 des jeweiligen Startmaximums
  betragen. Dann Erreichbarkeit trotz Existenz offen. Sonst
  **inconclusive**; keine Behauptung einer Kreisbahn allein aus
  einem verfehlten hinreichenden Kriterium.
- Ein CPU-Thread, ein Aufruf, maximal 300 Sekunden und 230400
  native Schritte. Keine Suche oder automatische Wiederholung.
  Technische Fehler ohne physikalisches Urteil. Rohdatenfelder
  control und near jeweils mit Achsen Seed, neuer Schritt, x/y.
  Die Endhistorien werden numerisch erreicht. Ein exakter
  Nachweis der Bereichszugehoerigkeit gespeicherter Zahlen waere
  kein Intervallbeweis der gesamten vorangehenden Integration.

## Ergebnis des registrierten Aufrufs

**directed.** Ein regulaerer Aufruf auf
[b933755](https://github.com/MemoryDynamics/Knoten/commit/b933755b9af473e10683e47ba1f65fb47cfd577a).
[Maschinenbericht](fifo_l3_brake_2026-12-28.json),
[alle Positionen](fifo_l3_brake_2026-12-28.npy),
[unabhaengige Kontrolle von Kraft, Arbeit und Endzustand](../../../../tests/test_fifo_l3_brake_archive.py).

| Groesse | Staerkere Last | Nahe der Schwelle |
|---|---:|---:|
| Wirksamer Gain $G$ | 0.5 | 1.01 |
| Bremse $\gamma$ | 3448.0493 | 1605.9650 |
| Beobachtete Fenster | 2 | 10 |
| Groesster Schritt im jeweils letzten Fenster | unter $6.32\cdot10^{-7}$ | unter $2.39\cdot10^{-4}$ |
| Aufgenommene Arbeit im jeweils letzten Fenster, gerundet | $2.743\cdot10^{-7}$ | 0.217138 |

Die letzten Fenster liegen zu verschiedenen Zeiten. Alle acht
Kontrollen erfuellen die Blockgrenzen. Bei $G=1.01$ liegen
die mit $H$ multiplizierten Schrittlaengen im letzten Fenster
zwischen 0.5679 und 0.5715. Der gerichtete Bereich wird in
beiden Gruppen je 4/4 erreicht. Die acht Verlaeufe haben eine
gemeinsame Kreisgeometrie; sie sind keine acht unabhaengigen
Tests verschiedener Attraktoren.

Fuer jedes der acht gespeicherten Endfenster wurden die 2399
Schritte als exakte dyadische Differenzen pruefbar gemacht.
Mit Sehne $z$ und Schritt $v$ prueft man ohne Winkelbestimmung
$v\cdot z>10|\det(v,z)|$,
$(10H v\cdot z)^2>9\|z\|^2$ und
$(25H)^2\|v\|^2<17^2$. Alle bestehen. Fuer die mathematisch
exakte Fortsetzung **ab diesen Zustaenden** garantiert der Satz
mindestens $H\gamma l^2>0.0602$ Modellarbeit in jedem weiteren
Fenster und den Verlust raeumlicher Bindung. Der Weg vom
Leerstart bis zu den Endfenstern ist numerisch, nicht zertifiziert.

**Gelernt:** Lastabgabe setzt hier keinen erhaltenen Kreis voraus.
Ein gerichteter Lauf ersetzt keine gebundene Struktur. Offen ist
der Grenzfall $G=1$: Folgt aus verschwindender Leistung auch
endliche gesamte Bremsarbeit?
