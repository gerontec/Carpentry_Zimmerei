# Kapitel VII – Berechnung des Tragseils, Spleißen, Seilpflege, Allgemeines

*Übersetzung aus: A. J. Wallis-Tayler, *Aerial or Wire Rope-Ways* (1911), S. 201–228. Quelle:
<https://archive.org/details/aerialorwirerope00wallrich>. Siehe [QUELLEN.md](../QUELLEN.md).
Englische Maße mit metrischen Werten in Klammern; „tons“ sind englische Tonnen (1016 kg), als
Bruchkraft rund 10 kN je ton. Ein Faden (fathom) = 6 ft = 1,83 m; 1 lb/Faden ≈ 0,25 kg/m.*

Zurück: [Kapitel VI – Kabelkrane](06_kabelkrane.md) · Inhalt: [Vorwort und Inhaltsverzeichnis](00_vorwort.md)

## Berechnung der Spannung im Tragseil

Das folgende Verfahren stammt aus einem Aufsatz über Seilbahnen in der *Revue Mécanique* (Paris) von
**Thiéry und Cretin**, Professoren an der École des Eaux et Forêts (Forstakademie Nancy).

> **Anmerkung (Repo).** Die Formeln sind am Scan geprüft. Die Vorlage enthält mehrere offensichtliche
> Druckfehler (z. B. „ωt“ statt ωl, „n = …“ statt n − …, „e/i“ statt e/l); sie sind hier stillschweigend
> nach der Herleitung berichtigt. ω ist das Seilgewicht je Meter, μ eine Einzellast.

### (1) Seil nur unter Eigengewicht

![Abb. 144 – Berechnung der Spannung im Tragseil: Seil unter Eigengewicht](abb/fig-144.png)

In Abb. 144 sind A und B zwei feste Punkte in verschiedener Höhe, c die Länge der Sehne AB, l und h ihre
waagerechte und senkrechte Projektion, α der Neigungswinkel der Sehne, T die Spannung am höchsten Punkt A
mit dem Neigungswinkel β, t die Spannung am tiefsten Punkt B.

Nach üblicher Praxis nimmt man an, das Seilgewicht sei gleichmäßig über die Sehnenlänge c verteilt
(tatsächlich verteilt es sich über den Bogen AMB). ω sei das Seilgewicht je Meter, ω₁ der Wert bei
Verteilung über den Bogen, bei gleichem Gesamtgewicht.

Für einen beliebigen Punkt C mit den Koordinaten x und y (Achsen durch A) wendet man die
Gleichgewichtsbedingungen auf das Seilstück AC an; das untere Stück CB ersetzt man durch die in C
wirkende Seilkraft θ, die in Richtung der Tangente wirkt und mit der Waagerechten den Winkel γ bildet.
Die Projektionen auf die Achsen ergeben

θ · sin γ = T · sin β − ω₁ · Bogen AC
θ · cos γ = T · cos β

und durch Division

tg γ = tg β − ω x / (T · cos α · cos β).

Die Projektion auf die x-Achse zeigt: Die **waagerechte Komponente** ist an jeder Stelle des Seils
**gleich**, nämlich T · cos β. Die Seilkraft wächst also mit der Neigung der Tangente; diese nimmt nach der
letzten Gleichung mit x ab. **T ist daher die größte Spannung.** Um sie zu bestimmen, betrachtet man das
ganze Seil und setzt die Summe der Momente von T, t und ωc um den Punkt B gleich null (das Moment von t
ist null):

T · BD − ωc · BK = 0, also T · c · sin(β − α) − ωc · l/2 = 0,

daraus

**T = ω l / (2 sin(β − α)) = ω c · cos α / (2 sin(β − α))**  (1)

Ist die Sehne AB waagerecht, sind die Spannungen in A und B gleich und dort am größten.

### (2) Seil mit mehreren gleichen Lasten

![Abb. 145 – Berechnung der Spannung im Tragseil: Seil mit Einzellasten](abb/fig-145.png)

Ein Seil hängt an zwei Stützen und trägt n gleiche Lasten μ in gleichem waagerechtem Abstand e
(Abb. 145); z sei der waagerechte Abstand der ersten Last von A. Die Summe der Momente um den Punkt E
ist null; mit T₁ als Spannung in A und β₁ als ihrem Neigungswinkel gilt

T₁ · c · sin(β₁ − α) − ωcl/2 − μ(l − z) − μ(l − e − z) − μ(l − 2e − z) − … = 0,

daraus

T₁ = [ωc + 2μ(n − n(n−1)/2 · i − n k)] · cos α / (2 sin(β₁ − α)),

wobei **i = e/l** und **k = z/l**. T₁ hängt von der Stellung der Lasten ab. Der Zähler wird für k = 0 am
größten. Da dabei aber auch β₁ wächst, scheint die größte Spannung nicht unbedingt bei einer Last in A zu
liegen; aus der Form der Seilkurve ergibt sich aber, dass es doch so ist. Mit k = 0, T als größter
Spannung und β als ihrem Winkel setzt man

**A = ωc + 2μ [n − n(n−1)/2 · i]**  (2)

und erhält

**T = A · cos α / (2 sin(β − α))**  (3)

### (3) Zwischenstützen

![Abb. 146 – Berechnung der Spannung im Tragseil: Seil über Zwischenstützen](abb/fig-146.png)

Jedes Tragseil (Abb. 146) ist an einem Ende fest verankert und am anderen durch ein **Spanngewicht**
gespannt. Auf jeder Stütze liegt es in einem gefetteten Metallschuh oder auf Rillenrollen und kann sich
ohne nennenswerte Reibung in Längsrichtung bewegen; die Spannung ist daher an einer Zwischenstütze von
beiden Seiten etwa gleich.

**Größte Spannung.** Ist die Bruchkraft Q des Seils bekannt, richtet sich die zulässige Spannung nach Q
und dem Sicherheitsbeiwert, gewöhnlich **⅕**: Das Seil soll also nicht stärker als **Q/5** beansprucht
werden. e sei der Abstand zweier Lasten, i das Verhältnis von e zur waagerechten Projektion des oberen
Feldes; daraus ergibt sich die Zahl der Lasten in diesem Feld, und nach Formel (2) berechnet man den
Faktor A, den **Lastbeiwert**. Dann misst man den Winkel β und entnimmt der Tafel den Wert
cos α / sin(β − α), den **Neigungsbeiwert**. Das halbe Produkt beider Werte ist die Spannung T am
höchsten Punkt, also die größte Seilspannung. Liegt sie unter Q/5, kann man sie bis zu diesem Grenzwert
erhöhen. Ändert man das Spanngewicht – und damit den Winkel β – oder den Lastabstand, muss neu gerechnet
werden.

### Messen des Winkels β

![Abb. 147 – Berechnung der Spannung im Tragseil: Messen des Winkels β](abb/fig-147.png)

Den Winkel β kann man auf mehrere Arten bestimmen. **Fotografisch**: Eine Platte wird parallel zur
senkrechten Ebene des Seils aufgestellt, die optische Achse senkrecht zu dieser Ebene. Oder nach
Abb. 147, in der A der höchste Punkt des Seils ist: Man nimmt ein Bogenstück AD und hängt bei D ein
**Lot** an, dessen Gewicht in einem Rohr hängt, damit es nicht pendelt. Die Lotschnur ist bei I mit einer
Teilung versehen. Ist l die feste Länge, h die Höhe des Rohrs, e der Wert eines Teilstrichs und fällt
zum Beispiel der Teilstrich n mit dem oberen Rohrende zusammen, so ist die Höhe DE = (l + h) + n e. Da
die Höhe BE bekannt ist, folgt BD; AD wird gemessen und der Winkel β aus seinem Sinus berechnet.

> **Anmerkung (Repo) – Rechenbeispiel.** Tragseil ω = 15 N/m, Sehne c = 300 m, α = 20°.
> *Leeres Seil*, gemessen β − α = 5°: Neigungsbeiwert (Tafel) 10,8; T = ωc · 10,8 / 2 = 4500 N · 5,4 ≈
> **24 kN**. *Mit Lasten*: n = 3 Wagen zu μ = 5 kN, Abstand e = 0,25 l (i = 0,25):
> A = 4500 + 2 · 5000 · (3 − 3 · 0,25) = 27 000 N. Mit Lasten hängt das Seil stärker durch; gemessen sei
> β − α = 12°, Beiwert 4,5: T = 27 000 · 4,5 / 2 ≈ **61 kN**. Bei Sicherheit 5 bräuchte das Seil
> mindestens 305 kN Bruchkraft. Wichtig: β **mit den Lasten in der ungünstigsten Stellung** messen,
> sonst rechnet man zu niedrig. Heute geben Norm und Seilhersteller die Sicherheitsbeiwerte vor.

### Tafel der Neigungsbeiwerte cos α / sin(β − α)

> **Anmerkung (Repo).** Die Tafel ist hier aus der Formel neu berechnet und mit dem Scan verglichen. Die
> Vorlage stimmt bis auf die letzte Stelle überein; nur in der Spalte 1° liegen ihre Werte um 0,1–0,2
> höher (offenbar mit sin 1° ≈ 0,0174 gerechnet; z. B. α = 30°: Vorlage 49,8, genau 49,6).

**β − α = 1° bis 10°**

| α \ β−α | 1° | 2° | 3° | 4° | 5° | 6° | 7° | 8° | 9° | 10° |
|---|---|---|---|---|---|---|---|---|---|---|
| 1° | 57,3 | 28,6 | 19,1 | 14,3 | 11,5 | 9,6 | 8,2 | 7,2 | 6,4 | 5,8 |
| 2° | 57,3 | 28,6 | 19,1 | 14,3 | 11,5 | 9,6 | 8,2 | 7,2 | 6,4 | 5,8 |
| 3° | 57,2 | 28,6 | 19,1 | 14,3 | 11,5 | 9,6 | 8,2 | 7,2 | 6,4 | 5,8 |
| 4° | 57,2 | 28,6 | 19,1 | 14,3 | 11,4 | 9,5 | 8,2 | 7,2 | 6,4 | 5,7 |
| 5° | 57,1 | 28,5 | 19,0 | 14,3 | 11,4 | 9,5 | 8,2 | 7,2 | 6,4 | 5,7 |
| 6° | 57,0 | 28,5 | 19,0 | 14,3 | 11,4 | 9,5 | 8,2 | 7,1 | 6,4 | 5,7 |
| 7° | 56,9 | 28,4 | 19,0 | 14,2 | 11,4 | 9,5 | 8,1 | 7,1 | 6,3 | 5,7 |
| 8° | 56,7 | 28,4 | 18,9 | 14,2 | 11,4 | 9,5 | 8,1 | 7,1 | 6,3 | 5,7 |
| 9° | 56,6 | 28,3 | 18,9 | 14,2 | 11,3 | 9,4 | 8,1 | 7,1 | 6,3 | 5,7 |
| 10° | 56,4 | 28,2 | 18,8 | 14,1 | 11,3 | 9,4 | 8,1 | 7,1 | 6,3 | 5,7 |
| 11° | 56,2 | 28,1 | 18,8 | 14,1 | 11,3 | 9,4 | 8,1 | 7,1 | 6,3 | 5,7 |
| 12° | 56,0 | 28,0 | 18,7 | 14,0 | 11,2 | 9,4 | 8,0 | 7,0 | 6,3 | 5,6 |
| 13° | 55,8 | 27,9 | 18,6 | 14,0 | 11,2 | 9,3 | 8,0 | 7,0 | 6,2 | 5,6 |
| 14° | 55,6 | 27,8 | 18,5 | 13,9 | 11,1 | 9,3 | 8,0 | 7,0 | 6,2 | 5,6 |
| 15° | 55,3 | 27,7 | 18,5 | 13,8 | 11,1 | 9,2 | 7,9 | 6,9 | 6,2 | 5,6 |
| 16° | 55,1 | 27,5 | 18,4 | 13,8 | 11,0 | 9,2 | 7,9 | 6,9 | 6,1 | 5,5 |
| 17° | 54,8 | 27,4 | 18,3 | 13,7 | 11,0 | 9,1 | 7,8 | 6,9 | 6,1 | 5,5 |
| 18° | 54,5 | 27,3 | 18,2 | 13,6 | 10,9 | 9,1 | 7,8 | 6,8 | 6,1 | 5,5 |
| 19° | 54,2 | 27,1 | 18,1 | 13,6 | 10,8 | 9,0 | 7,8 | 6,8 | 6,0 | 5,4 |
| 20° | 53,8 | 26,9 | 18,0 | 13,5 | 10,8 | 9,0 | 7,7 | 6,8 | 6,0 | 5,4 |
| 21° | 53,5 | 26,8 | 17,8 | 13,4 | 10,7 | 8,9 | 7,7 | 6,7 | 6,0 | 5,4 |
| 22° | 53,1 | 26,6 | 17,7 | 13,3 | 10,6 | 8,9 | 7,6 | 6,7 | 5,9 | 5,3 |
| 23° | 52,7 | 26,4 | 17,6 | 13,2 | 10,6 | 8,8 | 7,6 | 6,6 | 5,9 | 5,3 |
| 24° | 52,3 | 26,2 | 17,5 | 13,1 | 10,5 | 8,7 | 7,5 | 6,6 | 5,8 | 5,3 |
| 25° | 51,9 | 26,0 | 17,3 | 13,0 | 10,4 | 8,7 | 7,4 | 6,5 | 5,8 | 5,2 |
| 26° | 51,5 | 25,8 | 17,2 | 12,9 | 10,3 | 8,6 | 7,4 | 6,5 | 5,7 | 5,2 |
| 27° | 51,1 | 25,5 | 17,0 | 12,8 | 10,2 | 8,5 | 7,3 | 6,4 | 5,7 | 5,1 |
| 28° | 50,6 | 25,3 | 16,9 | 12,7 | 10,1 | 8,4 | 7,2 | 6,3 | 5,6 | 5,1 |
| 29° | 50,1 | 25,1 | 16,7 | 12,5 | 10,0 | 8,4 | 7,2 | 6,3 | 5,6 | 5,0 |
| 30° | 49,6 | 24,8 | 16,5 | 12,4 | 9,9 | 8,3 | 7,1 | 6,2 | 5,5 | 5,0 |

**β − α = 11° bis 20°**

| α \ β−α | 11° | 12° | 13° | 14° | 15° | 16° | 17° | 18° | 19° | 20° |
|---|---|---|---|---|---|---|---|---|---|---|
| 1° | 5,2 | 4,8 | 4,4 | 4,1 | 3,9 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 2° | 5,2 | 4,8 | 4,4 | 4,1 | 3,9 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 3° | 5,2 | 4,8 | 4,4 | 4,1 | 3,9 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 4° | 5,2 | 4,8 | 4,4 | 4,1 | 3,9 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 5° | 5,2 | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 6° | 5,2 | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,1 | 2,9 |
| 7° | 5,2 | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 |
| 8° | 5,2 | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 |
| 9° | 5,2 | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 |
| 10° | 5,2 | 4,7 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 |
| 11° | 5,1 | 4,7 | 4,4 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 |
| 12° | 5,1 | 4,7 | 4,3 | 4,0 | 3,8 | 3,5 | 3,3 | 3,2 | 3,0 | 2,9 |
| 13° | 5,1 | 4,7 | 4,3 | 4,0 | 3,8 | 3,5 | 3,3 | 3,2 | 3,0 | 2,8 |
| 14° | 5,1 | 4,7 | 4,3 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 3,0 | 2,8 |
| 15° | 5,1 | 4,6 | 4,3 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 3,0 | 2,8 |
| 16° | 5,0 | 4,6 | 4,3 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 3,0 | 2,8 |
| 17° | 5,0 | 4,6 | 4,3 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 2,9 | 2,8 |
| 18° | 5,0 | 4,6 | 4,2 | 3,9 | 3,7 | 3,5 | 3,3 | 3,1 | 2,9 | 2,8 |
| 19° | 5,0 | 4,5 | 4,2 | 3,9 | 3,7 | 3,4 | 3,2 | 3,1 | 2,9 | 2,8 |
| 20° | 4,9 | 4,5 | 4,2 | 3,9 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 | 2,7 |
| 21° | 4,9 | 4,5 | 4,2 | 3,9 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 | 2,7 |
| 22° | 4,9 | 4,5 | 4,1 | 3,8 | 3,6 | 3,4 | 3,2 | 3,0 | 2,8 | 2,7 |
| 23° | 4,8 | 4,4 | 4,1 | 3,8 | 3,6 | 3,3 | 3,1 | 3,0 | 2,8 | 2,7 |
| 24° | 4,8 | 4,4 | 4,1 | 3,8 | 3,5 | 3,3 | 3,1 | 3,0 | 2,8 | 2,7 |
| 25° | 4,7 | 4,4 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 2,9 | 2,8 | 2,6 |
| 26° | 4,7 | 4,3 | 4,0 | 3,7 | 3,5 | 3,3 | 3,1 | 2,9 | 2,8 | 2,6 |
| 27° | 4,7 | 4,3 | 4,0 | 3,7 | 3,4 | 3,2 | 3,0 | 2,9 | 2,7 | 2,6 |
| 28° | 4,6 | 4,2 | 3,9 | 3,6 | 3,4 | 3,2 | 3,0 | 2,9 | 2,7 | 2,6 |
| 29° | 4,6 | 4,2 | 3,9 | 3,6 | 3,4 | 3,2 | 3,0 | 2,8 | 2,7 | 2,6 |
| 30° | 4,5 | 4,2 | 3,8 | 3,6 | 3,3 | 3,1 | 3,0 | 2,8 | 2,7 | 2,5 |

## Spleißen von Drahtseilen

Das Spleißen oder sonstige Verbinden von Seilenden und das Befestigen von Endstücken ist bei Seilbahnen
von großer Bedeutung.

Ein **sechslitziges Seil** erlaubt den vollkommensten und saubersten Spleiß, weil die Litzen genau so
dick sind wie die **Seele** (Einlage) des Seils und an deren Stelle treten können, nachdem man sie
herausgenommen hat. Ein **fünflitziges Seil** gibt zwar einen sehr festen Spleiß, weil die Litzen etwas
dicker sind als die Seele, die äußeren Litzen im fertigen Spleiß also die eingelegten fest umklammern
und das Herausziehen verhindern. Nachteil: Beim Biegen über eine Scheibe treten die Litzen oft heraus.

Beim Spleißen ist darauf zu achten, dass **keine Enden abstehen** und **keine Verdickungen** entstehen.

![Abb. 148 – Spleißen von Drahtseilen: erster Arbeitsgang](abb/fig-148.png)

Zuerst werden die beiden Seilenden mit einem **Flaschenzug** straff gezogen, so dass sie sich etwa
**20 ft (6 m)** überlappen. Dann öffnet man an jedem Ende etwa **10 ft (3 m)** die Litzen, schneidet die
Seele dicht ab und bringt die beiden Litzenbündel so gegeneinander, dass die Litzen regelmäßig
ineinandergreifen (Abb. 148).

![Abb. 149 – Spleißen von Drahtseilen: zweiter Arbeitsgang](abb/fig-149.png)

Nun schlägt man die Litze **a** des einen Endes aus und legt die Litze **1** des anderen Endes straff in
die frei gewordene Rille, wobei ihr Drall genau dem Schlag der Rille folgen muss, bis Litze 1 bis auf etwa
**6 in (15 cm)** eingelegt ist und Litze a 20 ft (6 m) lang geworden ist. Dann schneidet man a etwa 6 in
vom Seil ab; es bleiben zwei kurze Enden (Abb. 149), die man vorläufig festbindet.

![Abb. 150 – Spleißen von Drahtseilen: dritter Arbeitsgang](abb/fig-150.png)

Jetzt schlägt man die Litze **4** des anderen Endes aus, legt Litze **f** in die offene Rille und
verfährt ebenso; dann ebenso mit den Litzen **b** und **2**, hört aber **4 ft (1,2 m)** vor dem ersten Paar
auf; dann mit **e** und **5**, **c** und **3**, **d** und **6**. Danach liegen alle Litzen an Stelle der
anderen, und ihre Enden begegnen sich an Stellen, die **4 ft (1,2 m)** auseinander liegen (Abb. 150).

Zuletzt sind die Enden zu versorgen, ohne den Seildurchmesser zu vergrößern: Man richtet sie gut gerade
und umwickelt sie mit feinem Hanfgarn (Bändsel). Dann sticht man einen **Marlspieker** mitten durch das
Seil, schneidet **6 in (15 cm)** der Seele heraus, legt das Ende von 1 unter a und steckt es in den Raum,
den die Seele eingenommen hat; auf der anderen Seite schneidet man ebenfalls 6 in Seele heraus und steckt
das Ende von a ebenso hinein. Die übrigen Enden werden genauso versorgt, abwechselnd von der einen und der
anderen Seite.

Zum Schluss wird das Seil gut geschlossen und jede Unebenheit mit einem **Holzhammer** ausgeklopft.

Zusätzliche Festigkeit erreicht man, wenn man das Ende der Litze 1 über Litze a und Litze b über Litze 1
führt; das gibt einen sehr festen Griff, und der Spleiß hält dann sehr hohe Belastungen aus.

> **Anmerkung (Repo).** Das ist der **Langspleiß**, mit dem man bis heute endlose Zug- und Förderseile
> schließt. Spleißlänge, Abstand der Knoten und Einsteckart sind heute vom Seilhersteller und von den
> Seilbahnnormen festgelegt und viel länger als hier; Seilbahnspleiße dürfen nur geschulte Spleißer
> ausführen. Beim Ausschlagen der Litzen stehen Drahtenden unter Spannung – Schutzbrille und Handschuhe.

## Befestigen von Drahtseilen in Hülsen usw.

Für das Verbinden von Seilenden mit Hülsen und das Befestigen an Anschlussteilen gibt es viele
Verfahren; einige sind bei einzelnen Anlagen schon erwähnt. Hier noch einige weitere.

**Newall (1840).** R. S. Newall steckte schon 1840 jedes Seilende durch eine **kegelige Hülse**, bog die
Litzenenden um und zog das Seil zurück, bis der umgebogene Teil in der Hülse saß; dann goss er
**geschmolzenes Messing** zwischen die Litzenenden, so dass sie nicht mehr herausgezogen werden konnten.
Die beiden Hülsen wurden mit einem Zwischenstück mit **Rechts- und Linksgewinde** verschraubt und mit
Stiften gesichert. Ebenso lässt sich ein Haken oder eine Öse befestigen.

**Hülse mit Weichmetallfutter.** Eine recht befriedigende Hülse besteht aus einer kegeligen Kappe aus
Eisen oder Stahl mit einem Futter aus Weichmetall, die um das Seilende gelegt wird. Das Seilende wird
in Stellung gebracht und kräftig nach außen gegen das Futter getrieben; ein kegeliger Stopfen oder Keil
aus demselben Weichmetall hält die Drahtenden auseinander. Ein Bolzen durch ein Doppelauge trägt die
Last oder verbindet mit einer anderen Hülse. Vorteil: Das Einbinden geht leicht und schnell.

**Keilhülse.** Eine weitere gute Hülse ist ein kegeliges Stück aus Eisen, Stahl oder anderem Metall,
dessen kleineres Ende innen etwas weiter ist als der Umfang des Seils [sinngemäß: als der Seildurchmesser].
Um das Seilende legt man kegelige **Keilstücke**, so bemessen, dass sie nach dem Festziehen des Seils
noch ein Stück vom engen Ende der Hülse entfernt sitzen. Je stärker man am Seil zieht, desto fester
klemmen die Keile. Ihre Innenseiten können geriffelt sein; zwischen ihnen muss genug Spiel bleiben, damit
sie nachziehen können, wenn sich das Seil unter dem Druck zusammendrückt.

Ähnlich ist eine Bauart mit **zweiteiligen Keilen**, einer im anderen; die Außenseite des inneren Teils
hat runde Erhebungen, die in Vertiefungen der Innenseite des äußeren Teils passen. Die Drähte werden über
das Ende des inneren Teils gebogen und beim Festklemmen zwischen beiden Teilen gefasst.

Weiter sind zu nennen:

- **Gezahnte Keilklemmen** zu beiden Seiten des Seils in einem Ring; darin ein Bügel mit Schultern, die
  gegen den Ring drücken; der Zug am Bügel zieht die Keile fest.
- Die Drähte durch einen **Kegel** stecken, umbiegen, um die parallelen Lagen wickeln und die Enden am
  Seil befestigen; den Kegel in eine Hülse setzen und Ring oder Haken einschrauben; das Kegelende wird
  durch eine Lederscheibe geschützt.
- Die Seilenden zwischen **Rillenplatten** mit Schraubbolzen durch die Plattenränder klemmen, oder mit
  einem einzigen, längs geschlitzten Bolzen; bei der ersten Art legt man am besten einen kegeligen
  Rillenklotz zwischen eine Platte und die Seile.
- Das Seilende ein kurzes Stück freilegen, eine innen kegelige, außen mit Gewinde versehene **Zwinge**
  darüberschieben, einen **Spreizdorn** ins Seilende treiben und eine Kappe auf die Zwinge schrauben.

**Bleichert** befestigt einen Schäkel am Seilende, indem er das vorher **verzinnte** Ende in eine kegelige
Buchse steckt, die Drähte spreizt und den Zwischenraum mit einer **Hartzinnlegierung** füllt; der
Schäkel wird außen auf die Buchse geschraubt. Zum **Verbinden** zweier Seile werden beide Enden verzinnt,
in kegelige Buchsen gesteckt, die Drähte aufgebogen, das Ganze in **rotglühenden Zangen** erwärmt und die
Enden mit Hartzinn ausgegossen; dann werden die Buchsen auf ein Mittelstück geschraubt. Das ist praktisch
dasselbe Verfahren, das Newall vor fast sechzig Jahren erdacht hat.

> **Anmerkung (Repo).** Heute sind Seilendverbindungen genormt (Reihe EN 13411: Kauschen, Spleiße,
> Pressklemmen, Verguss mit Metall oder Kunstharz, Drahtseilklemmen, Keilendklemmen). Vergießen mit
> geschmolzenem Metall braucht Übung und Schutzausrüstung; Cadmium-, Blei- oder Zinnlegierungen nur mit
> Absaugung verarbeiten. Selbstgebaute Klemm- und Keilverbindungen nach alten Beschreibungen gehören
> nicht in eine Anlage, die Lasten über Menschen oder Wege trägt.

## Gebräuchliche Seilbefestigungen

![Abb. 151 – Gebräuchliche Formen von Seilbefestigungen](abb/fig-151.png)

A bis E in Abb. 151 zeigen die gebräuchlichsten Seilbefestigungen. **A** ist ein **Seilschloss mit
Klemmen**: Das Seilende ist einfach um einen Ring oder eine Kausche gebogen und mit Klemmen gefasst.
**B** ist eine **eingespleißte Öse**. **C** ist eine Hülse mit **Ringen**, die heiß aufgezogen werden und
beim Erkalten schrumpfen und festziehen. **D** ist eine **genietete Hülse**, **E** eine **kegelige
Hülse**. Bei den drei letzten muss das Seilende kegelförmig verdickt werden; dazu biegt man die Drähte
Lage für Lage zurück und bindet sie mit **Kupferdraht** ab. Da die ersten Lagen am längsten sind und die
folgenden immer kürzer, entsteht von selbst die Kegelform. Bei der kegeligen Hülse E wird das Seil
zuerst durch die Bohrung im Kopf gesteckt, wie beschrieben verdickt und zurückgezogen, bis die Verdickung
im kegeligen Teil der Bohrung sitzt.

> **Anmerkung (Repo).** Bei Drahtseilklemmen (A) gilt bis heute: Der **Klemmbügel liegt auf dem kurzen,
> unbelasteten Ende**, der Klemmkörper auf dem tragenden Seil; Anzahl und Anzugsmoment nach Hersteller,
> nach der ersten Belastung nachziehen. Genietete und warm aufgeschrumpfte Hülsen (C, D) sind nicht mehr
> gebräuchlich.

## Erhaltung der Drahtseile

Ein wichtiger Punkt im Betrieb von Seilbahnen ist das **Schmieren** und alles, was den vorzeitigen
Verfall der Seile verhindert. Für Lauf- und andere Seile lässt sich das in wenigen Worten sagen:
**reichlich schmieren**, mit einem geeigneten Öl, Fett oder anderen Mittel, **häufig und regelmäßig**.

Ein großer Teil des Verschleißes kommt vom **Schneiden der Drähte aneinander**; dagegen hilft nur
ein Öl, das ins Seil eindringt. Versuche haben gezeigt, dass ein geöltes Seil **zwei- bis fünfmal so viele
Biegungen** aushält wie dasselbe Seil ungeölt.

Über das beste Mittel gehen die Meinungen auseinander. Ein Fachmann* hat nach mehrjähriger Erfahrung an
einer Seilbahn **schwarzes West-Virginia-Öl** (dunkles Roh-Schmieröl) als bestes Mittel gefunden, über
selbsttätige Schmierer aufgebracht; auf einer etwa **2 Meilen (3,2 km)** langen Bahn verbrauchte man
rund **3 Gallonen (13,6 l) im Monat**. Am Anfang hatte man **Holzteer mit gekochtem Leinöl** versucht, in
jeder Hinsicht schlechter. Auch **Leinöl allein** wird empfohlen.

*\* Siehe Kapitel IV (S. 110–111 der Vorlage).*

Weiter wurden zur Erhaltung der Seile verwendet oder empfohlen:

- Ein heiß aufgetragener Anstrich aus **6 Teilen Teer, 2 Teilen Leinöl und 2 Teilen Talg**, zusammen
  geschmolzen.
- Ein Anstrich aus **Kautschuk, gelöst in Kautschuköl** (caoutchoucine).
- Litzen und fertiges Seil durch Behälter mit **Glimmerfett**, „Glissantoline“ usw. ziehen, um Seele und
  Litzen gegen Rost zu schützen.
- Einen **Zinkdraht** zwischen die Stahldrähte wickeln, damit diese nicht rosten.
- Elektrolytisch **Cadmium** auf dem Seil abscheiden, in einem Bad aus Ammoniumsulfat oder aus dem
  Doppelsalz von Cadmiumcyanid und Kaliumcyanid, mit Anoden aus gewalztem Cadmium; manchmal erst Zink,
  dann Cadmium, oder umgekehrt.

> **Anmerkung (Repo).** Cadmium und Cyanidbäder sind hochgiftig; Cadmium ist als Korrosionsschutz in
> der EU weitgehend verboten. Heute nimmt man **verzinkte Drähte** und die vom Seilhersteller genannten
> Seilschmierstoffe. Teer- und Talgmischungen ziehen Schmutz an und verdecken Drahtbrüche.

Für das **Reinigen und Schmieren** von Laufseilen gibt es eine Reihe von Maschinen, und ihr Gebrauch ist
sehr zu empfehlen: Frisches Schmiermittel auf das ungereinigte Seil und über das alte Öl zu geben ist
nicht nur verschwenderisch, sondern auch **gefährlich**, weil es Schäden am Seil verdeckt.

Eine Bauart hat runde oder walzenförmige **Draht- oder Haarbürsten** auf Achsen in einem senkrechten
Rahmen und zwei glatte Rollen mit Zahnrädern, die in Zahnräder an den Bürsten greifen. Die Lager sind
verstellbar, damit man das Seil zwischen die Bürsten einlegen kann; Schrauben regeln den Bürsten- und
Rollendruck. Die Reibung der Rollen am Seil dreht die Bürsten. Ist das Seil sauber, ersetzt man die
Drahtbürsten durch Haarbürsten oder diese durch Walzen mit schwammigem Belag, die aus einem Ölbehälter
gespeist werden; Bürsten und Schmieren können auch gleichzeitig geschehen.

Ein anderer Reiniger und Schmierer, der sehr gut sein soll, ist der sogenannte **„Vacuum“**. Er ist
äußerst einfach: ein **kugelförmiger Ölkasten** aus zwei Hälften, darauf ein Kranz, der auf kleinen
Rollen auf einer Laufbahn am Ölkasten läuft. Der Kranz trägt **radial verstellbare Drahtbürsten**, deren
Spitzen zwischen die Litzen gedrückt werden. Der Ölkasten hat Bohrungen in der Achse für das Seil, ein
Scharnier auf der einen und einen Schraubverschluss auf der anderen Seite. Läuft das Seil durch, dreht
sich der Kranz und kratzt Schmutz und verharztes Öl ab, das außerhalb des Kastens herunterfällt. Die
Austritte haben Stopfbuchsen mit geschlitzten Gummiringen, die eine passende Menge Öl mit dem Seil
hinauslassen. Das Öl wird durch Öffnungen mit Schraubstopfen eingefüllt; die Hälften schließen
flüssigkeitsdicht.

## Allgemeines

### Abwickeln von Drahtseilen

![Abb. 152–155 – Abwickeln von Drahtseilen](abb/fig-152.png)

Dünne Seile werden in **Ringen** geliefert, in Sackleinen gewickelt; schwere Seile auf **Trommeln**
mit Holzlatten verschalt.

Um ein Seil von der Trommel abzuwickeln, lagert man diese in einem Gestell **A** (Abb. 152) und wickelt
das Seil vorsichtig auf die Trommel der Bahn um. Mit großer Sorgfalt ist eine **Klanke** (Kink) wie bei
**B** (Abb. 153) zu vermeiden; sie ist bei einem Drahtseil eine ernste Sache und bleibt meist für die ganze
Lebensdauer eine Schwachstelle.

Seilringe dürfen **nie von Hand abgezogen** werden wie bei **C** (Abb. 154); man legt sie auf eine
**Drehscheibe** wie bei **D** (Abb. 155), so dass sich der ganze Ring beim Abwickeln mitdreht.

### Entfernen einer Klanke

Beim Transport von Drahtseilen im Gebirge, besonders auf **Maultieren** (siehe Kapitel IV), entstehen
leicht Klanken.

Eine kurze Klanke entfernt man am besten so: Zwei Klemmen werden zu beiden Seiten der Klanke ans Seil
gesetzt, mit gerade so viel Abstand, dass man den Holzhammer frei schwingen kann. Dann biegt man die
Klanke in der Richtung auf, in der sie entstanden ist, dreht gleichzeitig das Seil mit den Klemmen in die
richtige Form und klopft es mit dem Hammer nach. So lässt sich die schlimmste Klanke so entfernen, dass man
sie nicht mehr bemerkt. Wer eine Klanke herausziehen oder -hämmern will, macht sie nur schlimmer und
schwächt das Seil mehr, als wenn man sie gelassen hätte.

> **Anmerkung (Repo).** Nach heutigen Ablegekriterien (z. B. ISO 4309 für Kranseile) ist ein Seil mit
> einer **Klanke abzulegen** – auch wenn man sie „unsichtbar“ ausrichten kann, sind Drähte und Litzen
> bleibend verformt. Das Rezept der Vorlage taugt höchstens für Hilfsseile ohne Lastaufgabe.

### Angaben für einen Kostenvoranschlag

Für einen verbindlichen Kostenvoranschlag empfiehlt **Carrington**, folgende Angaben einzusenden:

- Länge der Bahn von Ende zu Ende.
- Verläuft die Bahn gerade? Wenn nicht, Zahl und Größe der Winkel.¹
- Ungefährer Geländeschnitt.²
- Stündliche Fördermenge und Art des Gutes.
- Ist Dampf- oder Wasserkraft vorhanden, und wie viel?
- Ist an Ort und Stelle Holz für Endgestelle und Stützen vorhanden?³

¹ Wo immer möglich, soll eine Seilbahn gerade von Ende zu Ende laufen (siehe Kapitel I).
² Möglichst ein genauer Schnitt; oft genügt aber eine Federskizze mit den Hauptmaßen.
³ Diese Teile werden zum Bau in Holz empfohlen, können aber auch in Eisen oder Stahl geliefert werden.

Zur Anleitung: Jede Abweichung von der Geraden soll als **Winkel**, nicht als Kurve ausgeführt werden;
ist am Knickpunkt Antriebskraft vorhanden, kostet der Winkel nichts extra. Der Antrieb sitzt am
liebsten an der **Abgabestation**, doch ist das nicht zwingend.

Die günstigste Lastgröße ist:

| Bahn (tons in 10 h) | Last je Gefäß |
|---|---|
| 50 | 100–120 lb (45–54 kg) |
| 100 | 120–170 lb (54–77 kg) |
| 200 | 170–250 lb (77–113 kg) |
| 300 | 400–440 lb (181–200 kg) |

Diese Lasten sind nicht zwingend, ermöglichen aber die billigste Bauart.

### Ungefähre Preisliste für Seilbahnen nach Carringtons Umlaufsystem

Die Liste gibt einen Anhalt für die Kosten; da der Preis stark von Gelände und Gut abhängt, sind die
Beträge nur ungefähr.

| Posten | 50 tons/10 h | 100 tons/10 h | 200 tons/10 h |
|---|---|---|---|
| 1. Seil, Rollen und Wagen, Bahn bis 1 Meile, je Meile | £ 310 | £ 460 | £ 580 |
| 2. Antriebs- und Spanngetriebe mit Weichenschienen, Bahn bis 1 Meile | £ 60 | £ 130 | £ 170 |
| 3. Seil, Rollen und Wagen, Bahn über 1 bis 3 Meilen, je Meile | £ 340 | £ 490 | £ 620 |
| 4. Antriebs- und Spanngetriebe mit Weichenschienen, Bahn über 1 bis 3 Meilen | £ 120 | £ 250 | £ 300 |
| 5. Winkelstation, beliebige Ablenkung, je Stück | £ 25 | £ 35 | £ 45 |
| 6. Verpackung usw., etwa | £ 20–30 | £ 30–40 | £ 40–50 |

Hinzu kommen die **Holzstützen** und die **Antriebsmaschine**. Man rechnet im Mittel etwa **dreißig
Stützen je Meile** (also alle rund 54 m), im Flachland etwa **15 ft (4,6 m)** hoch, zu **£ 4 bis £ 5**
das Stück; Unebenheiten ändern die Höhe entsprechend. Der Kraftbedarf ist von Fall zu Fall verschieden;
die Beschreibungen ausgeführter Anlagen geben einen Anhalt. Die Holzgestelle für Endgetriebe und
Weichenschienen sind nicht enthalten. Sonst liegen die Preise meist eher über dem endgültigen Angebot
nach Eingang aller Angaben. Bahnen unter einer halben Meile werden gesondert berechnet.

Beispiele:

1. Bahn von **¾ Meile (1,2 km)** für **50 tons in 10 Stunden** mit einem Winkel: Seil, Rollen und Wagen
   nach Nr. 1, £ 310 je Meile, für ¾ Meile £ 232.10s.; Endgetriebe nach Nr. 2 £ 60; Winkel nach Nr. 5
   £ 25. Zusammen **£ 317.10s.**
2. Bahn von **2 Meilen (3,2 km)** für **100 tons in 10 Stunden**: Seil, Rollen und Wagen nach Nr. 3
   £ 980, Antrieb usw. nach Nr. 4 £ 250. Zusammen **£ 1230.**

Verpackung ist nur bei Ausfuhr nötig. Bei mehreren Anlagen der früheren Kapitel sind Bau- und
Betriebskosten genannt; sie helfen bei einer groben Schätzung und zeigen, wie viel eine Seilbahn
gegenüber anderen Beförderungsarten sparen kann.

> **Historische Anmerkung (Repo).** £ 1 von 1911 entspricht nach Kaufkraft grob £ 100–150 heute.
> Viele der im Buch beschriebenen Bahnen standen in Bergbau- und Plantagengebieten der Kolonien, wo Bau
> und Betrieb von schlecht bezahlten einheimischen oder angeworbenen Arbeitern geleistet wurden; die
> niedrigen Betriebskosten, die frühere Kapitel nennen, beruhen auch darauf.

### Leistungsbedarf für 1000 lb bei verschiedenen Geschwindigkeiten und Steigungen

*(Consolidated Telpherage Company)*

Die Tafel nimmt einen Fahrwiderstand von **10 lb je 1000 lb** (1 %) an. Auf weniger guten Schienen ist er
größer, und die Werte sind entsprechend zu erhöhen. Ist der Fahrwiderstand genau 10 lb, rollt ein Wagen
auf **1 % Gefälle** gerade ohne Beschleunigung hinab; ein solcher Versuch zeigt also ungefähr, wie groß der
Fahrwiderstand ist.

**Pferdestärken (HP) je 1000 lb (454 kg) Last; Geschwindigkeit in Meilen je Stunde**

| Steigung % | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0,027 | 0,053 | 0,080 | 0,107 | 0,133 | 0,160 | 0,187 | 0,213 | 0,240 | 0,267 | 0,320 | 0,400 | 0,533 | 0,667 |
| 1 | 0,053 | 0,107 | 0,160 | 0,213 | 0,267 | 0,320 | 0,373 | 0,427 | 0,480 | 0,533 | 0,640 | 0,800 | 1,07 | 1,33 |
| 2 | 0,080 | 0,160 | 0,240 | 0,320 | 0,400 | 0,480 | 0,560 | 0,640 | 0,720 | 0,800 | 0,960 | 1,20 | 1,60 | 2,00 |
| 3 | 0,107 | 0,213 | 0,320 | 0,427 | 0,533 | 0,640 | 0,747 | 0,853 | 0,960 | 1,07 | 1,28 | 1,60 | 2,13 | 2,67 |
| 4 | 0,133 | 0,267 | 0,400 | 0,533 | 0,667 | 0,800 | 0,933 | 1,07 | 1,20 | 1,33 | 1,60 | 2,00 | 2,67 | 3,33 |
| 5 | 0,160 | 0,320 | 0,480 | 0,640 | 0,800 | 0,960 | 1,12 | 1,28 | 1,44 | 1,60 | 1,92 | 2,40 | 3,20 | 4,00 |
| 6 | 0,187 | 0,373 | 0,560 | 0,747 | 0,933 | 1,12 | 1,31 | 1,49 | 1,68 | 1,87 | 2,24 | 2,80 | 3,73 | 4,67 |
| 7 | 0,213 | 0,427 | 0,640 | 0,853 | 1,07 | 1,28 | 1,49 | 1,71 | 1,92 | 2,13 | 2,56 | 3,20 | 4,27 | 5,33 |
| 8 | 0,240 | 0,480 | 0,720 | 0,960 | 1,20 | 1,44 | 1,68 | 1,92 | 2,16 | 2,40 | 2,88 | 3,60 | 4,80 | 6,00 |
| 9 | 0,267 | 0,533 | 0,800 | 1,07 | 1,33 | 1,60 | 1,87 | 2,13 | 2,40 | 2,67 | 3,20 | 4,00 | 5,33 | 6,67 |
| 10 | 0,293 | 0,587 | 0,880 | 1,17 | 1,47 | 1,76 | 2,05 | 2,35 | 2,64 | 2,93 | 3,52 | 4,40 | 5,87 | 7,33 |
| 11 | 0,320 | 0,640 | 0,960 | 1,28 | 1,60 | 1,92 | 2,24 | 2,56 | 2,88 | 3,20 | 3,84 | 4,80 | 6,40 | 8,00 |
| 12 | 0,347 | 0,693 | 1,04 | 1,39 | 1,73 | 2,08 | 2,43 | 2,77 | 3,12 | 3,47 | 4,16 | 5,20 | 6,93 | 8,67 |

> **Anmerkung (Repo).** Die Tafel folgt genau der Formel HP = (1 + Steigung in %) · v [mph] / 37,5 und ist
> hier daraus berechnet; sie stimmt mit dem Scan überein (zwei Werte der Vorlage weichen in der letzten
> Stelle ab: 0,215 und 0,241 statt 0,213 und 0,240). Metrisch: **P = m · g · (f + s) · v** mit Fahrwiderstand
> f ≈ 0,01 und Steigung s; für 1000 kg, 1 % Steigung und 2 m/s also 9,81 · 0,02 · 2 ≈ **0,39 kW**
> (1 HP = 0,746 kW, 1 mph = 0,447 m/s). Antriebsverluste kommen hinzu.

## Biegsame Stahldrahtseile (Bullivant)

Gewicht in lb je Faden; Bruchkraft garantiert, in tons. Die Seilgröße ist, wie damals in Großbritannien
üblich, der **Umfang**; der Durchmesser in mm ist hier ergänzt (Umfang / π).

**6 Litzen zu 12 Drähten (biegsam)**

| Umfang in | ≈ Ø mm | Gewicht lb/Faden | Trommel/Scheibe Ø in (langsamer Lauf) | Bruchkraft tons |
|---|---|---|---|---|
| 1 | 8 | 0,63 | 6 | 1¾ |
| 1¼ | 10 | 1,06 | 7½ | 2½ |
| 1½ | 12 | 1,44 | 9 | 4 |
| 1¾ | 14 | 2,0 | 10½ | 5½ |
| 2 | 16 | 2,44 | 12 | 7 |
| 2¼ | 18 | 3,37 | 13½ | 9 |
| 2½ | 20 | 4,19 | 15 | 12 |
| 2¾ | 22 | 5,25 | 16½ | 15 |
| 3 | 24 | 6,25 | 18 | 18 |
| 3¼ | 26 | 7,06 | 19½ | 22 |
| 3½ | 28 | 8,25 | 21 | 26 |
| 3¾ | 30 | 9,87 | 22½ | 29 |
| 4 | 32 | 11,25 | 24 | 33 |
| 4¼ | 34 | 12,35 | 25½ | 36 |
| 4½ | 36 | 13,44 | 27 | 39 |

**6 Litzen zu 24 Drähten (besonders biegsam) und 6 Litzen zu 37 Drähten (sonderbiegsam)**

| Umfang in | ≈ Ø mm | 6×24: Gewicht lb/Faden | 6×24: Bruchkraft tons | 6×37: Gewicht lb/Faden | 6×37: Bruchkraft tons |
|---|---|---|---|---|---|
| 1 | 8 | 0,88 | 3¼ | — | — |
| 1¼ | 10 | 1,55 | 5 | — | — |
| 1½ | 12 | 1,88 | 7½ | 2,0 | 8 |
| 1¾ | 14 | 2,68 | 9¾ | 2,88 | 11 |
| 2 | 16 | 3,78 | 13 | 4,0 | 14½ |
| 2¼ | 18 | 4,75 | 16¼ | 5,2 | 17½ |
| 2½ | 20 | 5,31 | 20½ | 6,3 | 22 |
| 2¾ | 22 | 6,12 | 24 | 6,81 | 26½ |
| 3 | 24 | 8,0 | 28½ | 8,81 | 32¼ |
| 3¼ | 26 | 9,37 | 34 | 10,38 | 36½ |
| 3½ | 28 | 10,75 | 39 | 11,9 | 43 |
| 3¾ | 30 | 12,19 | 45½ | 13,5 | 50 |
| 4 | 32 | 13,62 | 51½ | 15,3 | 56½ |
| 4¼ | 34 | 15,69 | 59 | 17,12 | 65 |
| 4½ | 36 | 17,75 | 65 | 19,0 | 70½ |
| 4¾ | 38 | 19,88 | 74 | 21,69 | 79 |
| 5 | 40 | 22,5 | 82½ | 24,38 | 88 |

> **Anmerkung (Repo).** Das Tragseil von Lismore aus Kapitel VI („4-inch, 6 × 17, 45 tons“) passt zu dieser
> Tafel: 4 in **Umfang** ≈ 32 mm Durchmesser. 1 lb/Faden ≈ 0,25 kg/m; 1 ton Bruchkraft ≈ 10 kN.

## Runde Stahldrahtseile für Bergbau, Förderung, Schacht und ähnliche Zwecke (Bullivant)

Bruchkräfte verschiedener Drahtgüten bei **gleichem Gewicht je Faden** für alle Güten. Bruchkraft in
tons (B.S. = breaking strain).

| Umfang in | Ø in | ≈ Ø mm | „Crucible“ tons | verb. „Crucible“ tons | „Mild Plough“ tons | „Extra Plough“ tons | Gewicht lb/Faden |
|---|---|---|---|---|---|---|---|
| 1¼ | 13/32 | 10 | 4½ | 4¾ | 5¼ | 5¾ | 1¾ |
| 1½ | 1/2 | 12 | 6 | 6½ | 7¼ | 7¾ | 2½ |
| 1¾ | 9/16 | 14 | 8¼ | 8¾ | 9½ | 10½ | 3¼ |
| 2 [a] | 5/8 | 16 | 11 | 11¾ | 12¾ | 14¼ | 4 |
| 2¼ | 11/16 | 18 | 14¼ | 15 | 16½ | 18 | 5¼ |
| 2½ | 13/16 | 20 | 17½ | 18¼ | 20 | 22½ | 6¼ |
| 2¾ | 7/8 | 22 | 21¼ | 22½ | 24¾ | 27¼ | 7½ |
| 3 | 15/16 | 24 | 24¾ | 26½ | 29 | 31¾ | 9 |
| 3¼ | 1 | 26 | 29¾ | 31¾ | 35 | 38 | 10½ |
| 3½ | 1 1/16 | 28 | 34½ | 36¾ | 40¼ | 44¼ | 13 |
| 3¾ | 1 3/16 | 30 | 39½ | 42 | 46 | 50¾ | 14½ |
| 4 | 1¼ | 32 | 45½ | 48½ | 53 | 58 | 16½ |
| 4¼ | 1⅜ | 34 | 52½ | 56 | 61½ | 67 | 17¾ |
| 4½ | 1 7/16 | 36 | 57½ | 61 | 67 | 73 | 20 |
| 4¾ | 1½ | 38 | 65 | 69 | 76 | 83 | 22 |
| 5 | 1⅗ [b] | 40 | 72 | 76 | 83 | 92 | 25 |

[a] Die Vorlage druckt hier „2¾“; nach Reihenfolge und Durchmesser (⅝ in) ist 2 in gemeint.
[b] So in der Vorlage (1⅗ in); rechnerisch 5 / π ≈ 1,59 in.

Der Durchmesser von **Trommeln und Scheiben** soll etwa das **Dreißigfache des Seilumfangs** betragen
(also rund das 95-Fache des Durchmessers).

Für **Schachtförderung mit hoher Geschwindigkeit** nimmt man manchmal **ein Zehntel der Bruchkraft** als
angemessene Nutzlast. Bei **Bremsbergen** (geneigten Förderbahnen) richtet sich das Verhältnis von Last zu
Bruchkraft nach der Steigung; die Reibung ist zu berücksichtigen.

## Bruchkraft von Stahldraht (Ryland)

| S.W.G. | Ø mm [c] | geglüht lb | geglüht kN | blank lb | blank kN |
|---|---|---|---|---|---|
| 0000000 | 12,70 | 13.611 | 60,54 | 20.310 | 90,34 |
| 000000 | 11,79 | 11.722 | 52,14 | 17.583 | 78,21 |
| 00000 | 10,97 | 10.159 | 45,19 | 15.243 | 67,80 |
| 0000 | 10,16 | 8.712 | 38,75 | 13.067 | 58,12 |
| 000 | 9,45 | 7.534 | 33,51 | 11.302 | 50,27 |
| 00 | 8,84 | 6.593 | 29,33 | 9.891 | 44,00 |
| 0 | 8,23 | 5.726 | 25,47 | 8.573 | 38,13 |
| 1 | 7,62 | 4.901 | 21,80 | 7.351 | 32,70 |
| 2 | 7,01 | 4.127 | 18,36 | 6.221 | 27,67 |
| 3 | 6,40 | 3.458 | 15,38 | 5.187 | 23,07 |
| 4 | 5,89 | 2.930 | 13,03 | 4.395 | 19,55 |
| 5 | 5,38 | 2.447 | 10,88 | 3.672 | 16,33 |
| 6 | 4,88 | 2.007 | 8,93 | 3.011 | 13,39 |
| 7 | 4,47 | 1.668 | 7,42 | 2.530 | 11,25 |
| 8 | 4,06 | 1.393 | 6,20 | 2.091 | 9,30 |
| 9 | 3,66 | 1.130 | 5,03 | 1.694 | 7,54 |
| 10 | 3,25 | 893 | 3,97 | 1.339 | 5,96 |
| 11 | 2,95 | 734 | 3,26 | 1.099 | 4,89 |
| 12 | 2,64 | 590 | 2,62 | 884 | 3,93 |
| 13 | 2,34 | 461 | 2,05 | 691 | 3,07 |
| 14 | 2,03 | 349 | 1,55 | 523 | 2,33 |
| 15 | 1,83 | 284 | 1,26 | 424 | 1,89 |
| 16 | 1,63 | 223 | 0,99 | 334 | 1,49 |
| 17 | 1,42 | 170 | 0,76 | 256 | 1,14 |
| 18 | 1,22 | 128 | 0,57 | 188 | 0,84 |
| 19 | 1,02 | 87 | 0,39 | 130 | 0,58 |
| 20 | 0,91 | 72 | 0,32 | 106 | 0,47 |

[c] Durchmesser nach der britischen Drahtlehre (Standard Wire Gauge), hier ergänzt; die Bruchkräfte der
Tafel passen dazu (geglüht rund 480 N/mm², blank rund 720 N/mm²).

> **Anmerkung (Repo).** Heutige Seildrähte haben Nennfestigkeiten von 1770 bis 2160 N/mm², also ein
> Vielfaches der hier genannten Werte. Alte Tafeln eignen sich nur zum Verständnis, nicht zur Bemessung.

---

Ende des Buches. Zurück zum [Vorwort und Inhaltsverzeichnis](00_vorwort.md) · Vorheriges Kapitel:
[Kapitel VI – Kabelkrane](06_kabelkrane.md)
