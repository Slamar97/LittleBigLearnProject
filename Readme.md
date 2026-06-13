# Cel projektu.
Celem tego projektu jest nauka, zrozumienie i pokazanie mojej drogi nauki algorytmów wyszukiwania drogi pomiędzy punktami A i B. Dodatkowo jezeli wystarczy motywacji, chce porównać wydajność w róznych językach programowania, - opcje ktore biore pod uwage to: python3, Rust, Go, C#, C++ - aby znaleść najefektywniejszy język dla zadań określonych w ponizszej specyfikacji pod dwoma wzgledami:
1. Czas wykonania operacji. 
2. Ilość konsumowanej pamięci RAM.

# Motywacja
Chęć nauczenia się czegoś, w pełni a nie bazowanie ciągle na wiedzy AI, co samo w sobie nie wyklucza korzystania z tych narzędzi podczas tej drogi. Dla mnie motywacją jest zrozumienie czegos w pełnii, tak ze gdy ktoś mnie zapyta będę w stanie mu odpowiedzieć. +1 cel opisany pod koniec genezy.

# Geneza powstania projektu.
W przeszłości napisałem bota do gry https://transporttycoon.pl który wykonywał dla mnie podstawowe czynności (Mam nadzieje ze tworcy tej gry tego nie czytają). Gra ta polega na zarządzaniu firmą transportową. Mam w pracy kolegę (Cześć Stefan 👋), lubi on dzielić się swoją wiedzą programistyczną, doświadczeniem projektowym i zacheca ludzi do próbowania nowych rzeczy. Podczas rozmowy z nim połączył on następujące kropki: chęć zrobienia czegoś nowgo + wiedział o moim poprzednim bocie do gry, rozmawiając z nim ostatnio podrzucił mi on pomysł aby rozwinąć tego bota o szukanie optymalnej drogii z pomocą algorytmu A*, stąd wziął się ten wątek/projekt. Ja jestem osobą, która nie lubi robić rzeczy bez realnego zastosowania. Np Zrób skrypt wyświetlający Hello world! na ekranie, kto z tego skorzysta? Co nie. Moim dodatkowym celem bedzie dowiezienie tego projektu na platformie GIT (github, codeberg), a moze i rowniez w formie video na platformie youtube. Dzięki czemu ten projekt zyska dodatkowy cel, jakim będzie dzielenie się wiedzą, nigdy tego nie robiłem ale kiedyś musi być ten pierwszy raz.

# Etapy projektu
## 1. Liczenie trasy na tablicy ASCII z wykorzystaniem algorytmu `Dijkstry`
bez kosztów lub z kosztem rownym 1 dla wszystkich ruchów. Pierwszy krok do tematu, zmapowanie kodu ASCII do dwu wymiarowej tablicy, próby zastosowania algorytmu, obliiczenie ile jest mozliwych sciezek i ktora/ktore są najlepsze. Powtórzenie tego na kilku większych lub bardziej skoplikowanych przykładach niz ten ponizszy:
```
S . . . #
# # . . #
. . . # .
. # . . E
```

## 2. Powtórzenie zadań z punktu pierwszego, ale z dodaniem wag/kosztów poruszania się z algorytmem `A*`

## 3. Level up praca z OpenStreetMap w postaci pliku .osm.pbf `Dijkstry + A*`

# Wymagania/Specyfikacja
Wszystkie wymagania dotyczące specyfikacji, np hardware lub software będą podane później gdy pierwsze kroki zostaną poczynione.