# Was bleibt von einem Eingriff nach dem FIFO-Write beobachtbar?

Stand: 2026-12-23. Analytik und Nur-Lese-Audit am unveraenderten
nativen FIFO. Keine neuen Modelltrajektorien und kein fachlicher
Gate-Abschluss. Der [Echo-Test](../project/meta/preregistration/fifo_l3_expired_mark_echo_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
hatte nach Erneuerung eine messbare Spur bei **gepaart identischer**
Innovation. Hier geht es um eine andere Groesse: Wie gut kann ein
Beobachter die Praeparation aus einem Lauf mit frischer Innovation
erkennen, ohne die bearbeitete alte Marke direkt zu sehen?

## Exakte Schranke fuer eine auslaufende Marke

Sei der Kopf in zwei Praeparationen gleich und unterscheide sich
nur der aelteste Eintrag. Der erste neue Kopf $X_1$ hat die Gesetze
$N(m_+,\varepsilon^2 I)$ und $N(m_-,\varepsilon^2 I)$ bei
$\varepsilon>0$. Bedingt auf denselben Wert $X_1=x$ hat der
[native Write](../../src/emergenz_knoten/core.py) danach in beiden
Armen denselben Zustand: der verschiedene Eintrag ist aus dem
Fenster gefallen. Der Restpfad entsteht aus demselben stochastischen
Kern. Die Totalvariation der **gesamten Zukunft inklusive $X_1$**
ist damit exakt diejenige des ersten Writes: Anwenden eines
gemeinsamen Kerns kann die Distanz nicht erhoehen; Projektion des
Pfads zurueck auf $X_1$ gibt die Gegenrichtung. Jeder nur spaetere
oder lokal begrenzte Readout hat hoechstens dieselbe Distanz.

Der Likelihood-Quotient der zwei Gaussdichten trennt in der
Mittelebene senkrecht zu $m_+-m_-$. Mit $\delta=\|m_+-m_-\|$
gilt folglich

$$
\mathrm{TV}=2\Phi\!\left(\frac{\delta}{2\varepsilon}\right)-1,
\qquad
p_{\rm richtig}^{\rm best}=\frac{1+\mathrm{TV}}2
$$

bei gleich haeufigen Praeparationen. Siehe als Vergleich die
[Formel fuer gleiche Gauss-Kovarianzen](https://www.mdpi.com/2813-2203/2/1/12).
Gemeinsame Innovationen in einer Rechnung bleiben eine gute
Kontrolle fuer kleine dynamische Effekte, bilden aber keinen
einzelnen Beobachtungslauf ab. Direkte Einsicht in die manipulierte
Marke, Kenntnis der jeweiligen Innovation und auf erfolgreiche
Besuche beschraenkte Auswahl sind nicht dieser Messvertrag.

### Mehrere feste Alteingriffe

Im gleichen nativen Modell sei $L$ eine globale Hessian-Schranke
des Kernels und $d_j$ die Ortsverschiebung des Slots mit
Anfangsalter $j$, mit gleichem Kopf $d_0=0$. Auf einem gemeinsamen
hypothetischen Praefix bis Schritt $k$ heben sich alle neu
geschriebenen Eintraege exakt weg. Die Driftmittel unterscheiden
sich hoechstens um $g_k=|\eta|L\sum_{j+k<H}w_{j+k}d_j$.
Die Kettenregel fuer Gaussuebergaenge und
[Pinsker](https://arxiv.org/abs/cs/0603097) liefern

$$
D_{\rm KL}(P_+\Vert P_-)\le\frac{1}{2\varepsilon^2}
\sum_{k=0}^{H-1}g_k^2,\qquad
\mathrm{TV}(P_+,P_-)\le\min\!\left(1,\frac{\sqrt{\sum_k g_k^2}}{2\varepsilon}\right).
$$

Nach Ablauf der geaenderten Plaetze fallen keine weiteren Terme
an, auch wenn die ungekoppelten Bahnen auseinanderlaufen. Dies
ist eine altersspezifische Obergrenze, kein Nachweis fuer einen
Kanal bei grossen Werten. Anders als bei der
[Bell-Transportabschaetzung](fifo_bell_transport_budget_2026-12-06.md)
wird hier kein Fernzugriff abgeschnitten und kein Messkraftgesetz
eingefuehrt. Bei Delta-Deposition im Doppelkern kann man
$L=|A_r|/\sigma_r^2+|A_a|/\sigma_a^2$ verwenden, weil die Hessian-
Eigenwerte je Gauss-Term im Betrag nicht groesser sind als der
Wert des tangentialen Betrags im Zentrum. Keine einheitliche
Aussage fuer verschwindendes Rauschen.

## Archivabgleich am nativen L3-Kandidaten

Der [Nur-Lese-Audit](../../experiments/current/reference/fifo_native_write_visibility.py)
vergleicht die Archivfingerabdruecke und rekonstruiert den
ersten Kontrast separat aus der Doppelkernformel bei Abstand
$\sqrt{17}$. Die erste Positionsdifferenz der gepaarten
Archivlaeufe stimmt im Betrag auf $2.00\cdot10^{-16}$ absolut
mit der Formel ueberein. Die [Tests](../../tests/test_fifo_native_write_visibility.py)
pruefen auch das Fallenlassen des aeltesten Eintrags im nativen
Write und die altersspezifische Kettenrechnung.

| Groesse fuer die zwei Echo-Praeparationen | Wert |
| --- | ---: |
| Erster Mittelwertabstand $\delta$ | $6.78743715\cdot10^{-10}$ |
| Innovations-Standardabweichung $\varepsilon$ | $6.68078596\cdot10^{-6}$ |
| Totalvariation der ganzen Zukunft | $4.05310942\cdot10^{-5}$ |
| Bestmoegliche einzelne Zuordnung | $50.0020266$ Prozent |

Selbst der ideale Beobachter mit Zugriff auf den ersten Write
braeuchte fuer 75 Prozent richtige Zuordnung rund $1.76\cdot10^8$
unabhaengige Wiederholungen pro unbekannter, festgehaltener
Praeparation. Dann ist
der Abstand der Produktexperimente $\sqrt N\,\delta/\varepsilon$
in Einheiten ihrer Streuung. Diese Zahl ist eine theoretische
Untergrenze fuer nachgeschaltete Readouts, keine Empfehlung,
so viele Versuche auszufuehren. Ein spaetes Echo ist also kein
Hinweis auf eine betrieblich gut lesbare zweite Koordinate.

## Ein konkreter lokaler Readout fuer den naechsten Entwurf

Der signierte Kurvensinus $S=(v_1\wedge v_2)/(\|v_1\|\|v_2\|)$
kann als lokaler Drehsinn in der Ebene dienen. Verwendet werden
nur drei **global aufeinanderfolgende** Writes in derselben
Region; insbesondere werden zwei Besuche nach einem Weg durch
die andere Region nicht verbunden. Gemeinsame Translation und
eigentliche Rotation aendern $S$ nicht. Spiegelung wechselt
sein Vorzeichen; fuer den Vergleich zweier Regionen steht eine
gemeinsame Orientierung fest. Die Besuchszeitfolge allein legt
$S$ nicht fest.

Als retrospektive Einzelkontrolle dienen genau die letzten
$H=2400$ Writes der bereits gespeicherten Echo-Arme. B hat wie
zuvor Radius 2.2 um den Ausgangskopf. Kanten kuerzer als
$R|\theta|/2$ werden nicht zur Bildung eines Winkels benutzt.
Alle vier Spuren liefern je 2398 zulaessige Tripel. Saemtliche
Vorzeichen entsprechen dem archivierten Drehsinn des jeweiligen
Seeds. Die Mediane liegen bei $-0.00792373$ bzw. $+0.00790781$;
der Alteingriff wechselt in keinem Seed den Drehsinn. Die
Tripel sind stark ueberlappende Messwerte, keine Wiederholungen.
Die Kontrolle prueft **eine** ueber erneuerte Writes lesbare
Koordinate, weder einen zweiten Umlauf noch Wechselwirkung.

**Entscheidung:** Fuer einen nativen Paartest erst nachweisen,
dass der Drehsinn in zwei Regionen unabhaengig praeparierbar
ist und beide Regionen unter demselben nativen Update weiter
genug eigene lokale Tripel liefern. Die vier Kombinationen
der Anfangsvorzeichen sind dann Praeparationen, keine neu
gesetzten Kraftgesetze. Bei fester B-Praeparation muss eine
A-Variation eine B-eigene Antwort nach dem Austausch der alten
Writes liefern, gegen Besuchs-/Transportkontrollen und ohne
Auswahl nur erfolgreicher Laeufe. Die statistische Sichtbarkeit
muss vor einem Lauf zur benoetigten Entscheidungsgenauigkeit
passen. Die blosse Ueberlagerung zweier alter L3-Spuren bleibt
[durch das Altersbudget unzureichend](../project/meta/preregistration/fifo_l3_shared_age_budget_2026-12-14.md).
Kein zweiter nativer Traeger ist mit dieser Auswertung gefunden.
