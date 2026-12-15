# Gate ARCH-RECEIVER-BAND-01: Offene Seitenbaender fuer B

Praeregistrierung vom 2026-12-15. Der
[Flussabgleich](shared_memory_receiver_calibration_2026-12-14.md)
und die [lineare Nachlauf-Nullkontrolle](shared_memory_receiver_moment_null_2026-12-14.md)
legen die Auswertung fest, noch nicht ein sinnvolles Frequenzband
fuer den quadratischen Ladungstest. Hier wird ausschliesslich das
Eingangsband in der vorhandenen klassischen Feldreferenz geprueft.
Keine Wahl einer Mikrodynamik und kein Empfaengerlauf.

## Offene und geschlossene Kanaele

Nimm die vorhandene Parameterwahl $a=5/2,\Omega^2=g=h=c=1,b=7,k=8$
aus der [Profilrechnung](../../../reference/shared_memory_rotating_carrier_2026-12-06.md).
Ein lokalisierter rotierender Kern dieser Klasse hat notwendig
$B_z=7-4/(1-z)<0$ und $A_z>0$, also $3/7<z_B=\omega_B^2<1/2$.
Das ueberdeckt das koerzive Teilintervall, waehlt aber noch kein
einzelnes stabiles Profil. Der rationale Einschluss
$13/20<\omega_B<71/100$ reicht fuer die folgenden Kanaele.

Eine Stoerung mit mitrotierender Frequenz $\sigma>0$ erscheint im
Labor an $\nu_\pm=\omega_B\pm\sigma$. Diese Seitenbaender koennen
gekoppelt werden, weil die Amplituden- und Phasenlinearisierungen
um den rotierenden Kern verschieden sind. Im homogenen Vakuum
sind sie getrennte laufende oder evaneszente Loesungen. Als
Literaturvergleich zeigen [Saffin, Xie und Zhou, PRL 131, 111601](https://doi.org/10.1103/PhysRevLett.131.111601)
und [Energy Extraction from Q-balls and Other Fundamental Solitons](https://doi.org/10.1103/PhysRevLett.131.111602)
Modenkonversion bzw. Energieaustausch an klassischen Q-Baellen.
Die offene Kanalstruktur ist kein Memory-spezifischer Effekt.

Setze $z=\nu^2$. Im bisherigen Vollmodell
$k_M^2=(z-1/2)(3-z)/(1-z)$: Laufbaender sind $(1/2,1)$
und $(3,\infty)$. In der jeweils bei $z_B$ profilabgeglichenen
Sofortkontrolle liegt die untere Kante bei
$z_I=(3/2)(1-z_B)/(2-z_B)$, also zwischen $1/2$ und $6/11$;
oberhalb davon ist sie propagierend.

- **Niedriges Kontrollband:** $\nu_+\in[31/40,4/5]$, nahe der
  bisherigen Flussprobe. Der Partner $\nu_-=2\omega_B-\nu_+$
  liegt unterhalb beider Laufkanten. Nur der Eingangskanal
  (einschliesslich Reflexion und Transmission) traegt Fernfluss.
- **Hoeheres Kandidatenband:** $\nu_+\in[11/5,9/4]$. Der Partner
  ist negativ und $|\nu_-|\in[39/50,19/20]$. Er ist in beiden
  Medien offen, im Vollmodell unter dem Pol; der Eingang liegt
  im oberen Laufband. Keine Rand- oder Polfrequenz ist noetig.

## Bilanz, die der Empfaengertest pruefen muss

Praepariere fuer den Vergleich zirkulaere Polarisation in der
inneren Ebene und nur $\nu_+$ einlaufend. Ein im Fernfeld
auslaufender Anteil mit **signierter** Frequenz $\nu$ traegt
$j_E=\nu j_Q$; bei negativer Frequenz hat er negative interne
Ladung, nicht negative Laborenergie. Das folgt direkt aus
$j_E=-c^2u_t\cdot\partial_r u$ und $j_Q=-c^2u\wedge\partial_r u$.
Der mitrotierende quadratische Energiefluss ist der von
$E-\omega_B Q$. Seine Zeitmittelbilanz folgt auch aus der
symmetrischen mitrotierenden Linearisierung; die gyroskopischen
Kopplungen leisten gemeinsam keine Arbeit.

Seien $J_+,J_-$ die saldierten auswaertigen Ladungsfluesse
(auslaufend minus einlaufend) in einem Frequenzpaar. Unter
stationaerer linearer Streuung ohne gespeicherte mitrotierende
quadratische Energie gilt $\sigma(J_+-J_-)=0$. Ist das
Partnerband geschlossen, ist $J_-=0$ und der netto ueber
Strahlung bilanzierte quadratische Ladungswechsel null. Ist es
offen und konvertiert ein Teil in den negativfrequenten Partner
($J_-<0$), lautet der notwendige Kernabgleich

$$
\Delta Q_B^{(2)}=-(J_++J_-)=-2J_-,\qquad
\Delta E_B^{(2)}=\omega_B\Delta Q_B^{(2)}.
$$

Das gilt fuer den idealen Streuvergleich mit getrennten Paketen,
vernachlaessigbaren Kern-Tails am Messrand, keinen weiteren
Kanaelen auf dieser Ordnung und geschlossener Bilanz. Fuer ein
endliches Fenster muss auch die noch gespeicherte mitrotierende
Energie geprueft werden. Es ist **keine** Aussage, dass der
Hoeherband-Puls tatsaechlich konvertiert oder dass die Antwort
bleibt. Bei einem Bandpaket wird vor dem Integrieren frequenzweise
im jeweiligen Paar bilanziert. Keine elektrische Ladung gemeint.

## Feste Gegenrechnung

Der [Runner](../../../../experiments/current/reference/shared_memory_receiver_sidebands.py)
prueft rationale Intervalle fuer beide festgelegten Baender und
beide Medien, ohne ein Kernprofil auszuwerten oder Frequenzen zu
scannen. Der reine Bilanz-Kontrollpunkt verwendet $\omega_B=7/10$,
$\nu_+=11/5$ und eine vorgegebene negative auslaufende Ladung
von $-1/5$ bei einlaufender positiver Ladung eins. Das sind
Zahlen fuer die Bilanz, keine Konversionsmessung oder
Stabilitaetswahl. `sideband-bounds-pass` nur wenn der niedrige
Partner in beiden Medien geschlossen, der hohe Partner und
beide Eingangsbaender in beiden offen sind und die exakte
Kontrollbilanz stimmt. Ein Aufruf, maximal 30 Sekunden, kein PDE-Lauf.
Sonst `inconclusive`. Ein Pass liefert eine falsifizierbare
Bandwahl und Bilanz, noch keinen Nachlaufbefund.

## Ergebnis des freigegebenen Abgleichs

**`sideband-bounds-pass`.** Der
[Maschinenbericht](shared_memory_receiver_sidebands_2026-12-15.json)
gibt die exakten Intervalle. Die Zeichen der Dispersionsrelation
wurden separat aus der gekoppelten Fourier-Determinante geprueft.

| Eingangsfrequenz $\nu_+$ | Einschluss fuer $\nu_-$ | Vollmodell und profilabgeglichene Kontrolle |
| --- | --- | --- |
| 0.775 bis 0.800 | +0.500 bis +0.645 | Eingang offen, Partner geschlossen |
| 2.200 bis 2.250 | -0.950 bis -0.780 | Beide offen |

Die vorgegebene algebraische Gegenprobe schliesst mit
$\Delta Q_B^{(2)}=2/5$ und $\Delta E_B^{(2)}=7/25$. Diese
Zahlen zeigen das richtige Zusammenspiel der Vorzeichen,
nicht die Staerke einer realisierten Konversion. Kein weiterer
Aufruf und kein stabiler Empfaenger in der Rechnung.

**Gelernt:** Ein niedriger, flussabgeglichener Puls ist fuer
den idealen quadratischen Strahlungs-Ladungstest eine
Ein-Kanal-Nullkontrolle. Im hoeheren Band ist der gesuchte
Kanal in **beiden** Modellen offen: Seine blosse Existenz sagt
nichts ueber einen Memory-Vorteil. Der naechste sinnvolle
Schritt ist ein kontrolliert koerzives Referenzprofil und
eine konkrete Vorhersage des auslaufenden Seitenbandflusses,
nicht weitere Frequenzpunkte im homogenen Medium.
