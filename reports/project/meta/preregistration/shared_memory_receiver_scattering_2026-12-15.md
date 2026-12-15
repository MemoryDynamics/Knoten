# Gate ARCH-RECEIVER-SCATTER-01: Radialer Seitenbandfluss

Praeregistrierung vom 2026-12-15. Vergleich der bestehenden
Memory-Feldreferenz mit der **profilabgeglichenen Sofortkontrolle**
am [archivierten Einzelkern](shared_memory_receiver_profile_fixed_grid_2026-12-15.md#ergebnis-des-freigegebenen-abgleichs).
Einzige Modellvariation ist das unabhaengige Speicherfeld gegen
die bisherige Sofortkontrolle. Kein neues Potential, keine
Aenderung des nativen FIFO und keine Paar- oder Puls-Zeitentwicklung.
Geprueft wird radiale stationaere **lineare Streuung** mit
quadratischer Fernflussauslese; kein permanenter Kernwechsel.

## Zwei tatsaechliche Streugleichungen

Setze $z=\omega_B^2$ aus dem eingefrorenen Profil, $u=f(r)$ im
rotierenden System, $m=p=f(1+f^2)/(1-z)$ und $\sigma>0$.
Der parallele Fourieranteil sei $A$, der orthogonale $-iB$.
Schreibe $d_a=1+3f^2$, $d_b=1+f^2$,
$T=\operatorname{diag}(d_a,d_b)$ und $X$ fuer die Matrix mit
Null auf der Diagonalen und Eins ausserhalb. In den radialen
Variablen $y=r(A,B)$ lautet die Gleichung $y''=V y$ (hier $c=1$).
Im Vollmodell wird der lokale Speicher bei der **Streufrequenz**
eliminiert, nicht auf sein Profil eingefroren:

$$
V_M=\operatorname{diag}(5/2+21 f^2+40 f^4-6fp-z,
                        5/2+7 f^2+8 f^4-2fp-z)
 -\sigma^2 I-2\omega_B\sigma X
 -T[(1-z-\sigma^2)I-2\omega_B\sigma X]^{-1}T.
$$

Die Sofortkontrolle hat bei $\alpha=1/(1-z)$ die quadratische
Zeitmetrik $\operatorname{diag}(1+\alpha d_a^2,1+\alpha d_b^2)$
und den gyroskopischen Faktor $1+\alpha d_a d_b$. Letzterer kommt
aus dem mitrotierenden Term $\alpha\omega_B\partial_tF\cdot JF$;
der linearisierte Wechsel zweier Zeitkomponenten ergibt $\det DF$.
Ihre Matrix ist also der gemeinsame ruhende Profil-Hessian
(der Schur-Block $V_M$ bei $\sigma=0$), minus $\sigma^2$
mal der Zeitmetrik und minus $2\omega_B\sigma(1+\alpha d_a d_b)X$.
Damit stimmen die statischen rotierenden Operatoren ueberein,
die zeitabhaengigen Antworten jedoch nicht von vornherein.
Die [Vorabtests](../../../../tests/test_shared_memory_receiver_scattering.py)
pruefen beide Abgleiche im Vakuum bzw. am statischen Block.

Die Kombinationen $y_\pm=r(A\pm B)/\sqrt2$ entsprechen
$\nu_\pm=\omega_B\pm\sigma$; die physikalische Minus-Komponente
ist komplex konjugiert. Am hohen Punkt ist $\nu_-<0$, daher
haben beide **auslaufenden** $y$-Kanaele die radiale Konvention
$e^{-ikr}$. Ein geschlossener Kanal hat abklingenden Randwert.
Nur $\nu_+$ ist einlaufend. Einheits-Energiefluss pro Raumwinkel
setzt $|A_{\rm in}|^2=2/(\nu_+k_+)$. Der gemessene
Konversionsanteil ist $k_-|A_{-,\rm out}|^2/(k_+|A_{\rm in}|^2)$;
er misst den Betrag des konvertierten Ladungsflusses relativ
zum Eingang, nicht dessen Laborenergie. Die Summe mit dem
Plus-Ausfluss muss eins sein (Bilanz von $E-\omega_B Q$).
Die [bekannte Q-Ball-Streuung](https://doi.org/10.1103/PhysRevLett.131.111601)
ist Referenz fuer die Zweikanalstruktur, nicht eine Vorhersage
ihres Werts im Memory-Modell.

## Feste Rechnung und Grenzen

- Je ein festgelegter Eingangspunkt: $63/80$ im geschlossenen
  Partnerband, $89/40$ im offenen Partnerband. Profil und
  Metadaten muessen beide ihre registrierten SHA-256-Werte
  besitzen. Dieselbe Eingangsenergie in beiden Modellen.
- [Runner](../../../../experiments/current/reference/shared_memory_receiver_scattering.py):
  banded Numerov-Randwertgleichung mit $y(0)=0$ und auslaufender
  bzw. abklingender Randrelation im Vakuum. Feste Kombinationen
  aus Gebiet und Raster: $r_{\max}=120$ mit 6000 Intervallen und
  $r_{\max}=136$ mit 12000. Pro Modell und Frequenz beide
  Aufloesungen am Kern und die feine Aufloesung ohne Kern.
  Maximal zwoelf lineare Randwertrechnungen, hoechstens 90 Sekunden,
  ein Thread, kein Fit, keine Wiederholung.
- Kanalstatus vorgegeben (niedrig nur Plus, hoch beide offen),
  lineares Residuum bis $10^{-8}$ relativ, Randmischung bis
  $10^{-7}$. In allen Rechnungen Flussdefekt bis $5\cdot10^{-5}$,
  im Vakuum Partnerkonversion bis $10^{-8}$ und am Kern
  Refinementdifferenz der Konversion bis $5\cdot10^{-5}$.
  Radiale Feinloesungen werden fuer unabhaengige Auslese gespeichert.
- Die [separate Auslese](../../../../experiments/current/reference/shared_memory_receiver_scattering_readout.py)
  rekonstruiert ein- und auslaufende Anteile aus den letzten zwei
  Radialwerten und der Vakuumdispersion, ohne Solver-Import oder
  erneuten Modelllauf. Energiefluss, auslaufende Anteile und das
  Fehlen eines einlaufenden bzw. wachsenden Partners werden bis
  auf $10^{-10}$ absolut abgeglichen. Bekannte komplexe Amplituden
  und ein absichtlich falsch laufender bzw. wachsender Partner
  sind Vorabkontrollen. Uneinigkeit laesst das Gate unklar.
- Bei gueltigen Kontrollen: `resolved-model-contrast` falls
  der Betrag der Differenz der Konversionsanteile hoch mindestens
  $0.001$ ist; sonst `no-resolved-model-contrast` an diesem Punkt.
  Bei verletzten Kontrollen `scattering-control-inconclusive`
  oder technischer Stopp. Kein Schluss auf andere Frequenzen,
  lokale Ladungsretention, zwei stabil koexistierende Kerne
  oder die Herkunft eines Feldes aus FIFO.

## Ergebnis des registrierten Laufs

**`no-resolved-model-contrast`.** Der einmalige Lauf vom 2026-12-15
verwendete den vorab gepushten Stand `050b2954f445ecbb4c56ad9086a8e616a025c672`.
[Laufprotokoll](../../../dynamics/rotation/shared_memory_receiver_scattering_2026-12-15/summary.json)
und [radiale Feinloesungen](../../../dynamics/rotation/shared_memory_receiver_scattering_2026-12-15/radial_scattering.npz)
sind archiviert. Im niedrigen Band ist der Partner in beiden Modellen
geschlossen. Im hohen Band ist er offen und die feinen Konversionsanteile
sind $8.25478566\cdot10^{-8}$ (Memory) und $2.40669227\cdot10^{-14}$
(Sofortkontrolle). Ihre absolute Differenz $8.25478325\cdot10^{-8}$ liegt
deutlich unter der vorab gesetzten Schwelle $10^{-3}$. Das sind Anteile
am einlaufenden Ladungsflussbetrag, keine Anteile an der Laborenergie.

Alle zwoelf Rechnungen bestehen die Kontrollen. Maximales relatives
Residuum $1.51\cdot10^{-14}$, maximaler mitrotierender Flussdefekt
$7.33\cdot10^{-15}$, maximale Vakuum-Partnerkonversion $5.46\cdot10^{-33}$,
maximale Konversionsaenderung zwischen den beiden Gebiet/Raster-Paaren
$3.91\cdot10^{-11}$. Die separate Auslese aus den vier gespeicherten
Feinloesungen weicht maximal um $2.01\cdot10^{-14}$ in den auslaufenden
Anteilen ab; der Eingang liegt in allen vier Faellen bis auf
$2.05\cdot10^{-14}$ bei eins. Sie ist eine Gegenpruefung der Auslese,
keine unabhaengige Replikation des Differentialgleichungsloesers.

**Lernpunkt:** Ein offener Seitenkanal liefert an diesem Punkt keinen
Modellkontrast von der registrierten Groesse. Frequenz oder Profil nicht
nachtraeglich so waehlen, dass der Kontrast groesser wird. Ein endlicher
Puls mit lokaler Volumen-/Randbilanz wuerde eine andere Frage stellen:
ob nach dem Durchgang am Kern ein gerader Kontrast verbleibt. Dieser
Lauf misst weder einen solchen Rest noch Interaktion zwischen zwei
selbst erneuerten Traegern.
