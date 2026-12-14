# Gate FIFO-PAIR-BUDGET-01: Altersplaetze fuer zwei L3-Umlaeufe

Praeregistrierung vom 2026-12-14. Fester Ruecktest auf dem
[Leerstartarchiv](fifo_native_empty_formation_gate_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs),
keine neue Trajektorie, kein Modellwechsel. Die Frage ist, ob zwei
unveraenderte L3-Templates auf **derselben Update-Uhr** je ihre lokale
Antriebsantwort behalten koennen, wenn sie sich die FIFO-Slots teilen.
Zwei getrennte volle FIFO-Historien sind der Referenzfall.

## Die einzelne Aenderung und die notwendige Bedingung

Pro Traeger $i=A,B$ sei $x_i$ die aktuelle Position aus seinem Archiv,
$y_{ij}$ der Slot mit Alter $j$ und $u_i$ der Einheitsvektor des
letzten Schritts. Die erste Position und die Richtung koennen pro
Template starr versetzt bzw. gedreht werden, ohne diese Antwort zu
aendern. Definiere die **lokale** tangentiale Drift je Slot

$$
a_{ij}=-\eta w_j\,u_i\cdot\nabla K(x_i-y_{ij}),\qquad
D_i=\sum_j a_{ij}>0 .
$$

Die Vollhistorien liefern $D_A,D_B$. Geaendert wird nur die Zahl der
verfuegbaren Writes pro Alter: Je Alter darf die A-Marke, die B-Marke
oder keine von beiden vorliegen. Positionen und Alter der uebrigen
Marken, Leseregel, Gain und verlangte Tangentialantwort bleiben fest.
Keine Nachnormierung der Restgewichte. Fuer jede Zuteilung gilt

$$
D_A^{\rm lokal}+D_B^{\rm lokal}
\le U=\sum_j\max(0,a_{Aj},a_{Bj}).
$$

Denn jeder Summand kann nur genau einen der beiden Beitraege liefern.
Das Maximum ist erreichbar, wenn man jeden Slot frei an den besten
Empfaenger vergeben darf. Es ist damit eine Obergrenze selbst dann,
wenn Reisezeit und tatsaechliche Erreichbarkeit ignoriert werden und
man alle hinderlichen Beitraege weglassen darf. Waere $U<D_A+D_B$,
muesste bei unveraendertem Takt mindestens ein Traeger lokalen Antrieb
verlieren. Anders als bei der [Reichweitengrenze](../../../reference/fifo_mobile_pair_separation_2026-12-12.md)
kommt die Schranke nicht aus der Lage der Zentren oder aus dem
Hin- und Rueckweg des Schreibers.

Es handelt sich nicht um zwei tatsaechlich angeschaltete Kopfupdates
im Ein-Schreiber-Modell: Verglichen werden ihre hypothetischen
lokalen Readouts. Fremde Marken oder Reise-Writes koennen auf beide
wirken. Diese Komponente ist in $U$ nicht enthalten. Ist die Summe
ihrer tangentialen Driftbeitraege kleiner als $D_A+D_B-U$, schliesst
die gleiche Schranke auch diesen begrenzten Zusatz aus. Sie sagt
nichts gegen anders getaktete, gegenseitig gestuetzte oder nichtlokale
Traeger. Insbesondere belegt ein hoher Gesamtdriftwert keine
beobachtete Wechselwirkung oder unabhaengige Praeparation.

## Feste Auswertung

- Je vier Leerstartbahnen aus beiden Panels, nach Index gepaart:
  $(403000+i,607000+i)$ fuer $i=0,1,2,3$. Checkpoints 9000, 10500 und
  11999; keine Auswahl nach Form, Richtung oder beobachtetem Abstand.
  Zwoelf eingefrorene Paarmessungen, **keine** zwoelf unabhaengigen
  Replikate. Definierte Einheiten sind Driftverschiebungen pro Update.
- Die [Auswertung](../../../../experiments/current/reference/fifo_l3_shared_age_budget.py)
  verifiziert die Archiv-Hashes. Vor der Zuteilung muss die volle
  Drift sowohl mit dem nativen Einzelschritt bei $\varepsilon=0$
  als auch mit der archivierten Verschiebung minus frischer
  Innovation in Vektornorm innerhalb $10^{-12}$ uebereinstimmen.
  Beide vollen Tangentialdriften muessen positiv sein.
- `allocation-obstruction-pass` falls $U/(D_A+D_B)\le0.65$ an allen
  zwoelf Paarmessungen. Andernfalls `inconclusive` fuer den deklarierten
  Abstand zur Grenze. Archiv-, Replay- oder Positivkontrollfehler ist
  technisch. Ein Auswertungsaufruf auf einem CPU-Thread, hoechstens
  30 Sekunden, kein neuer Modelllauf und keine Aenderung der Messzeiten.

**Entscheidung:** Ein Pass verwirft die blosse Aufteilung der
unveraenderten L3-Ablagen als Zwei-Traeger-Konstruktion. Ein Kandidat
braucht dann eine konkrete andere Zeitordnung, eine neue nativ
entstehende Form oder ausreichenden Fremdantrieb; keine dieser
Moeglichkeiten wird durch dieses Gate gesetzt. Als externer
Vergleich zeigt [Arbelaiz, Oza und Bush (2018)](https://doi.org/10.1103/PhysRevFluids.3.013604)
ein gebundenes Paar mit zwei physisch vorhandenen Schreibern im selben
Wellenmedium und angepasster Stossphase. Das ist kein Paarbeweis fuer
einen einzigen FIFO-Schreibkopf.

## Ergebnis des freigegebenen Archivabgleichs

**`allocation-obstruction-pass`.** Alle 24 Vollhistorien-Reads bestehen
die Positivkontrolle; groesster Abgleichfehler unter $3.70\times10^{-16}$.
Der theoretisch beste gemeinsame lokale Antrieb erreicht in den
zwoelf Paarmessungen nur **57.65 bis 57.69 Prozent** der Summe der zwei
Referenzantriebe. Mindestens eines der beiden Templates verliert
damit an jedem dieser Messpunkte mehr als 42 Prozent seines lokalen
Antriebs. Der zusammen fehlende Anteil betraegt je Update zwischen
0.0063214 und 0.0063274 in den nativen Verschiebungseinheiten. Ein
unveraendertes Paar muesste ihn mindestens ueber fremde oder andere
Writes ergaenzen; gemessen wurde ein solcher Zusatz nicht.

Der [Maschinenbericht](fifo_l3_shared_age_budget_2026-12-14.json)
enthaelt alle zwoelf Zeilen. Eine getrennte Rechnung aus den rohen
Positionen verwendete den radialen Doppelgaussfaktor direkt und
konstruierte die maximierende Zuteilung. Sie reproduzierte alle
Zeilen bis auf weniger als $10^{-14}$. Kein neuer Bahnlauf und keine
Auswahl auf Basis der beobachteten Paarantwort.

**Gelernt:** Selbst ohne Reisezeit scheitert die einfachste Paaridee,
zwei unmodifizierte L3-Umlaeufe auf derselben Uhr. Die naechste native
Moeglichkeit ist ein wirklich anders getakteter Wiederbesuchszyklus.
Er muss einen lokalen Rueckkehrzustand angeben, der nach vollstaendiger
Erneuerung der alten Ablagen noch praeparationsspezifisch bleibt.
Allein ein Ortswechsel oder ein in den Simulator eingesetzter
zweiter Schreiber waere kein Test dieser Moeglichkeit.
