# Pulsnachlauf: Was kann als Kernrest gelten?

Stand: 2026-12-15. Entwurfspruefung am eingefrorenen
[Einzelkern](../project/meta/preregistration/shared_memory_receiver_profile_fixed_grid_2026-12-15.md)
und am [registrierten Streuvergleich](../project/meta/preregistration/shared_memory_receiver_scattering_2026-12-15.md#ergebnis-des-registrierten-laufs).
Keine neue Frequenz, kein Puls- oder Paarlauf und kein fachlicher Gate-Abschluss.

## Zwei notwendige Bilanzen statt einer Nachlaufspur

In einer festen Kugel $B_R$ ohne externe Quelle sind die Bilanzreste
$\Delta Q_R+\int J_Q\,dt$ und $\Delta E_R+\int J_E\,dt$ null,
mit auswaertigen Flaechenfluessen. Fuer das Vollmodell ist die
Ladungsdichte $u\wedge u_t+m\wedge m_t$; fuer die Sofortkontrolle
$u\wedge u_t+\alpha F\wedge\partial_tF$. Die Gradientenenergie
ist in beiden Modellen dieselbe, also sind die radialen Stromdichten
$j_Q=-u\wedge\partial_r u$ und $j_E=-u_t\cdot\partial_r u$ ($c=1$).
Die Rohbilanzen muessen je Arm bestehen, bevor gerade Kontraste
ueber $+a,-a,0$ und Sender-ohne-B-Differenzen gebildet werden. Ein
gemeinsamer Fehler in zwei Armen darf nicht als Bilanzerfolg gelten.

Fuer einen reinen Wechsel entlang der globalen stationaeren Familie
gilt $dE/dQ=\omega(Q)$, da das Profil $E-\omega Q$ stationaer macht.
Bei $Q'(\omega_B)\ne 0$ hat der Zweig deshalb in der Umgebung von B
die Entwicklung

$$
\Delta E-\omega_B\Delta Q
=\frac{(\Delta Q)^2}{2Q'(\omega_B)}+O((\Delta Q)^3).
$$

Beginnt die Ladungsaenderung erst bei $a^2$, ist dieser Beitrag
von Ordnung $a^4$. Ein unkontrollierter ungerader Anteil
$\Delta Q_\pm=\pm aq_1+O(a^2)$ erzeugt **auch nach der geraden
Auswertung** einen Beitrag $a^2q_1^2/(2Q')$. Deshalb den ungeraden
Anteil vor dem Bilden des geraden Rests messen. Die Gleichung
liefert eine notwendige Konsistenzpruefung, keinen Beweis fuer
die Relaxation auf den Zweig. Form, Phase/Frequenz und auslaufender
Puls muessen die behauptete Zuordnung unabhaengig tragen.

In einer **endlichen Kugel** gilt entlang des glatten radialen
Zweigs bei $\omega_B$ stattdessen

$$
\partial_\omega E_R-\omega_B\partial_\omega Q_R
=4\pi R^2 f_r(R)\,\partial_\omega f(R).
$$

Die inneren Terme verschwinden durch die stationaere Gleichung;
der Ausdruck bleibt durch partielle Integration der Feldgradienten.
Der Speicher im Vollmodell und die induzierte kinetische Metrik
der Sofortkontrolle haben keine eigenen Raumgradienten.

## Was die archivierten Daten erlauben

Der [Nur-Lese-Audit](../../experiments/current/reference/shared_memory_receiver_pulse_budget.py)
rekonstruiert $Q,Q'(\omega)$ und den Randterm aus den gespeicherten
Profil- und Tangentenwerten. Er vergleicht die beiden schon im
Streutest benutzten Radien, ohne Loeseraufruf. Der
[Polynomtest](../../tests/test_shared_memory_receiver_pulse_budget.py)
prueft den Ladungs- und Randterm getrennt. Die so rekonstruierte
Gesamtladung und ihre Steigung stimmen mit der frueheren
Auswertung bis auf $2.3\cdot10^{-16}$ relativ ueberein. Das ist
Reproduzierbarkeit derselben Archivquadratur, keine solche Genauigkeit
der Kontinuumsloesung.

| Archivierte Groesse | Vollmodell | Sofortkontrolle |
| --- | ---: | ---: |
| $\partial_\omega E_R-\omega_B\partial_\omega Q_R$ bei $R=120$ | $2.10\cdot10^{-4}$ | $1.21\cdot10^{-4}$ |
| derselbe Randterm bei $R=136$ | $1.10\cdot10^{-7}$ | $6.36\cdot10^{-8}$ |
| $\Delta Q/E_{\rm in}$ aus der monochromatischen Bilanz ($\nu_+=2.225$) | $7.42\cdot10^{-8}$ | $2.16\cdot10^{-14}$ |
| dazu $\Delta\omega/E_{\rm in}$ bei reinem Zweigwechsel | $-6.46\cdot10^{-18}$ | $-5.61\cdot10^{-24}$ |

Die beiden letzten Zeilen sind **bedingte Groessenordnungen**, aus
$\Delta Q/E_{\rm in}=2C/\nu_+$ bei geschlossener Strahlungsbilanz
ohne weiteren Rest und aus $\Delta\omega=\Delta Q/Q'$. Sie sind
weder ein Pulsbefund noch Schranken ueber ein Frequenzintervall.
Die Zahlen gelten pro Einheit einlaufender **Gesamtenergie** im
gleichen Ladungs-/Energievertrag wie $Q'$ des ganzen Kerns.

Gleiche Gesamtenergie ist bei einem Bandpuls nicht genug: fuer
rein positive einlaufende Frequenzen gilt
$Q_{\rm in}=\int (dE_{\rm in}/d\nu)\,d\nu/\nu$.
Gleich energetische, immer schmalere Pakete an den beiden Kanten
des archivierten hohen Bands koennen sich um $E_{\rm in}/99$
in ihrer Eingangsladung unterscheiden. Das ist kein gemessener
Auswertungsfehler, sondern ein Gegenbeispiel zur Gleichsetzung
des Eingangs. Daher den spektralen Fluss im Sender-ohne-B-Arm
kalibrieren und relevante Leckage beziffern; gleicher Gesamtwert
ersetzt das nicht.

## Entscheidung

**Keinen endlichen Empfaengerlauf oeffnen.** Der einzige gemessene
Konversionskontrast ist zu klein, um allein eine belastbare
Zielgroesse zu liefern; ein vorhersagbares Signal eines anderen
Mechanismus und ein dazu passendes Fehlerbudget fehlen noch.
Ein mit einem Zweigwechsel kompatibler Rest nach einem Puls wurde
bereits fuer gewoehnliche Q-Baelle in $2{+}1$ Dimensionen in
nichtlinearen Zeitlaeufen berichtet ([Cardoso et al.,
PRL 131, 111602](https://doi.org/10.1103/PhysRevLett.131.111602)).
Auch ein positiver Rest allein wuerde also keine eigene
Speichervariable identifizieren.

Als naechstes die direktere Identifikationsfrage an der unveraenderten
Referenz stellen: Koennen zwei **von aussen geschriebene** Historien
nach Abschalten des Senders bis auf ein vorab begrenztes Fehlerbudget
dieselben sichtbaren Cauchy-Daten $(u,u_t)$ in B erreichen, aber
einen messbar unterschiedlichen spaeteren Verlauf? Der bekannte
direkte Eingriff in $m_t$ ist dafuer nur eine Positivkontrolle,
kein von A geschriebener Zustand. Ein solcher Unterschied wuerde
einen Markov-Abschluss in genau den beobachteten Variablen pruefen,
nicht alle Markov-Abschluesse ausschliessen. Kein Schluss auf einen
zweiten selbst erneuerten Traeger, native FIFO-Emergenz, QM oder Gravitation.
