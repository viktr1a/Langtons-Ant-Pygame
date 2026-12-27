# Langtons-Ant-Pygame
Symulacja automatu komórkowego **Mrówka Langtona** napisana w języku **Python** z wykorzystaniem biblioteki **pygame**. Program wyświetla planszę oraz ruch mrówki, która porusza się według prostych reguł i tworzy złożone wzory.

## Zasady symulacji
Na dwuwymiarowej siatce pól w dwóch kolorach (`0` — białe, `1` — czarne) porusza się mrówka posiadająca pozycję `(x, y)` oraz kierunek (`0` — góra, `1` — prawo, `2` — dół, `3` — lewo). W każdym kroku:

1. **Sprawdza kolor pola**, na którym aktualnie stoi.
2. **Obraca się**:
   - na polu białym (`0`) — w prawo (o 90 stopni),
   - na polu czarnym (`1`) — w lewo (o 90 stopni).
3. **Odwraca kolor pola** (`0` ↔ `1`).
4. **Przesuwa się o jedno pole** w nowym kierunku.

Po dłuższym czasie pozornie chaotycznego ruchu mrówka zaczyna budować powtarzalną, skośną strukturę zwaną **autostradą**.


## Technologie
* **Python 3**
* **pygame**

