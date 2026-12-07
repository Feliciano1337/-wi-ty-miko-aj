import random
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="Święty Mikołaj — Streamlit", page_icon="🎅", layout="centered"
)
st.title("🎅 Interaktywny Święty Mikołaj")
st.write("Użyj panelu po lewej stronie, aby zmienić scenę świąteczną.")

# --- PANEL BOCZNY (INTERAKTYWNOŚĆ) ---
st.sidebar.header("Ustawienia sceny")
kolor_nieba = st.sidebar.color_picker("Kolor nieba", "#1a365d")
kolor_stroju = st.sidebar.color_picker("Kolor stroju i czapki", "#c0392b")
liczba_sniegu = st.sidebar.slider(
    "Liczba płatków śniegu", min_value=0, max_value=300, value=100, step=10
)
ziarno_sniegu = st.sidebar.slider(
    "Układ płatków śniegu (seed)", min_value=1, max_value=100, value=42
)
pokaz_worek = st.sidebar.checkbox("Pokaż worek z prezentami", value=True)
pokaz_prezenty = st.sidebar.checkbox("Pokaż prezenty pod choinką", value=True)
napis = st.sidebar.text_input("Napis na obrazku", value="Wesołych Świąt!")

# Ustawienie ziarna losowości
random.seed(ziarno_sniegu)

# Tworzenie wykresu
fig, ax = plt.subplots(figsize=(10, 8), facecolor=kolor_nieba)
ax.set_facecolor(kolor_nieba)

tlo_nieba = patches.Rectangle((-3, -1.5), 6, 4, color=kolor_nieba, zorder=0)
ax.add_patch(tlo_nieba)

# --- PADAJĄCY ŚNIEG ---
for _ in range(liczba_sniegu):
  x_snow = random.uniform(-3, 3)
  y_snow = random.uniform(-1.5, 2.5)
  size = random.uniform(0.01, 0.04)
  platek = patches.Circle(
      (x_snow, y_snow),
      size,
      color="white",
      alpha=random.uniform(0.5, 1.0),
      zorder=1,
  )
  ax.add_patch(platek)

# --- CHOINKA ---
x_tree = -1.8
pien = patches.Rectangle((x_tree - 0.1, -1.2), 0.2, 0.4, color="#5c4033", zorder=2)
ax.add_patch(pien)

galaz1 = patches.Polygon(
    [[x_tree - 0.8, -0.8], [x_tree + 0.8, -0.8], [x_tree, 0.0]],
    color="#1e4620",
    zorder=3,
)
galaz2 = patches.Polygon(
    [[x_tree - 0.6, -0.2], [x_tree + 0.6, -0.2], [x_tree, 0.5]],
    color="#245826",
    zorder=3,
)
galaz3 = patches.Polygon(
    [[x_tree - 0.4, 0.3], [x_tree + 0.4, 0.3], [x_tree, 0.9]],
    color="#2a6b2e",
    zorder=3,
)
ax.add_patch(galaz1)
ax.add_patch(galaz2)
ax.add_patch(galaz3)

gwiazda = patches.RegularPolygon(
    (x_tree, 0.95), numVertices=5, radius=0.1, color="#f1c40f", zorder=4
)
ax.add_patch(gwiazda)

bombki_koordynaty = [
    (x_tree - 0.4, -0.6, "#e74c3c"),
    (x_tree + 0.3, -0.5, "#f1c40f"),
    (x_tree - 0.2, -0.3, "#3498db"),
    (x_tree + 0.2, -0.1, "#e74c3c"),
    (x_tree - 0.1, 0.1, "#f1c40f"),
    (x_tree + 0.1, 0.4, "#e67e22"),
    (x_tree, -0.2, "#9b59b6"),
]
for bx, by, kolor in bombki_koordynaty:
  bombka = patches.Circle((bx, by), 0.06, color=kolor, zorder=4)
  ax.add_patch(bombka)

# --- PREZENTY POD CHOINKĄ ---
if pokaz_prezenty:
  prezent1 = patches.Rectangle(
      (x_tree - 0.6, -1.2), 0.3, 0.3, color="#e74c3c", zorder=4
  )
  wstazka1_v = patches.Rectangle(
      (x_tree - 0.48, -1.2), 0.06, 0.3, color="#f1c40f", zorder=5
  )
  wstazka1_h = patches.Rectangle(
      (x_tree - 0.6, -1.08), 0.3, 0.06, color="#f1c40f", zorder=5
  )
  ax.add_patch(prezent1)
  ax.add_patch(wstazka1_v)
  ax.add_patch(wstazka1_h)

  prezent2 = patches.Rectangle(
      (x_tree + 0.2, -1.2), 0.25, 0.25, color="#3498db", zorder=4
  )
  wstazka2_v = patches.Rectangle(
      (x_tree + 0.3, -1.2), 0.05, 0.25, color="white", zorder=5
  )
  wstazka2_h = patches.Rectangle(
      (x_tree + 0.2, -1.1), 0.25, 0.05, color="white", zorder=5
  )
  ax.add_patch(prezent2)
  ax.add_patch(wstazka2_v)
  ax.add_patch(wstazka2_h)

# --- ŚWIĘTY MIKOŁAJ ---
x_santa = 0.8

if pokaz_worek:
  worek = patches.Ellipse(
      (x_santa + 0.7, -0.9), 0.7, 0.8, color="#8b5a2b", zorder=2
  )
  wiazanie = patches.Circle(
      (x_santa + 0.55, -0.55), 0.1, color="#8b5a2b", zorder=3
  )
  sznurek = patches.Wedge(
      (x_santa + 0.55, -0.55), 0.15, 45, 135, color="#f1c40f", width=0.03, zorder=4
  )
  ax.add_patch(worek)
  ax.add_patch(wiazanie)
  ax.add_patch(sznurek)

lewy_but = patches.Ellipse(
    (x_santa - 0.25, -1.25), 0.25, 0.15, color="#1a1a1a", zorder=1
)
prawy_but = patches.Ellipse(
    (x_santa + 0.25, -1.25), 0.25, 0.15, color="#1a1a1a", zorder=1
)
ax.add_patch(lewy_but)
ax.add_patch(prawy_but)

tulow = patches.Polygon(
    [
        [x_santa - 0.6, -1.2],
        [x_santa + 0.6, -1.2],
        [x_santa + 0.35, -0.1],
        [x_santa - 0.35, -0.1],
    ],
    color=kolor_stroju,
    zorder=2,
)
ax.add_patch(tulow)

lewa_reka = patches.Polygon(
    [
        [x_santa - 0.45, -0.3],
        [x_santa - 0.75, -0.7],
        [x_santa - 0.65, -0.8],
        [x_santa - 0.35, -0.4],
    ],
    color=kolor_stroju,
    zorder=3,
)
prawa_reka = patches.Polygon(
    [
        [x_santa + 0.45, -0.3],
        [x_santa + 0.75, -0.7],
        [x_santa + 0.65, -0.8],
        [x_santa + 0.35, -0.4],
    ],
    color=kolor_stroju,
    zorder=3,
)
lewa_rekawica = patches.Circle(
    (x_santa - 0.72, -0.78), 0.09, color="white", zorder=4
)
prawa_rekawica = patches.Circle(
    (x_santa + 0.72, -0.78), 0.09, color="white", zorder=4
)
ax.add_patch(lewa_reka)
ax.add_patch(prawa_reka)
ax.add_patch(lewa_rekawica)
ax.add_patch(prawa_rekawica)

pas = patches.Rectangle(
    (x_santa - 0.52, -0.7), 1.04, 0.15, color="#2c3e50", zorder=3
)
ax.add_patch(pas)

klamra_zew = patches.Rectangle(
    (x_santa - 0.13, -0.75), 0.26, 0.25, color="#f1c40f", zorder=4
)
klamra_wew = patches.Rectangle(
    (x_santa - 0.07, -0.69), 0.14, 0.13, color="#2c3e50", zorder=5
)
ax.add_patch(klamra_zew)
ax.add_patch(klamra_wew)

futerko_pionowe = patches.Rectangle(
    (x_santa - 0.06, -1.2), 0.12, 1.1, color="white", zorder=3
)
ax.add_patch(futerko_pionowe)

twarz = patches.Circle((x_santa, 0.5), 0.4, color="#fcd5b5", zorder=3)
ax.add_patch(twarz)

broda = patches.Wedge((x_santa, 0.35), 0.4, 180, 360, color="#f5f5f5", zorder=4)
ax.add_patch(broda)

lewy_policzek = patches.Circle(
    (x_santa - 0.18, 0.45), 0.08, color="#f1948a", alpha=0.6, zorder=5
)
prawy_policzek = patches.Circle(
    (x_santa + 0.18, 0.45), 0.08, color="#f1948a", alpha=0.6, zorder=5
)
ax.add_patch(lewy_policzek)
ax.add_patch(prawy_policzek)

lewe_oko = patches.Circle((x_santa - 0.12, 0.58), 0.04, color="black", zorder=5)
prawe_oko = patches.Circle((x_santa + 0.12, 0.58), 0.04, color="black", zorder=5)
ax.add_patch(lewe_oko)
ax.add_patch(prawe_oko)

lewy_blysk = patches.Circle(
    (x_santa - 0.10, 0.60), 0.01, color="white", zorder=6
)
prawy_blysk = patches.Circle(
    (x_santa + 0.14, 0.60), 0.01, color="white", zorder=6
)
ax.add_patch(lewy_blysk)
ax.add_patch(prawy_blysk)

lewa_brew = patches.Wedge(
    (x_santa - 0.12, 0.64), 0.06, 0, 180, color="white", zorder=5
)
prawa_brew = patches.Wedge(
    (x_santa + 0.12, 0.64), 0.06, 0, 180, color="white", zorder=5
)
ax.add_patch(lewa_brew)
ax.add_patch(prawa_brew)

os_nos = patches.Circle((x_santa, 0.46), 0.06, color="#e74c3c", zorder=6)
ax.add_patch(os_nos)

lewy_was = patches.Wedge(
    (x_santa - 0.09, 0.41), 0.14, 0, 180, color="white", zorder=5
)
prawy_was = patches.Wedge(
    (x_santa + 0.09, 0.41), 0.14, 0, 180, color="white", zorder=5
)
ax.add_patch(lewy_was)
ax.add_patch(prawy_was)

czapka_punkty = [
    [x_santa - 0.4, 0.75],
    [x_santa + 0.4, 0.75],
    [x_santa + 0.1, 1.55],
]
czapka = patches.Polygon(czapka_punkty, closed=True, color=kolor_stroju, zorder=5)
ax.add_patch(czapka)

futerko_czapki = patches.Rectangle(
    (x_santa - 0.42, 0.71), 0.84, 0.1, color="white", zorder=6
)
ax.add_patch(futerko_czapki)

pompon = patches.Circle((x_santa + 0.1, 1.55), 0.09, color="white", zorder=6)
ax.add_patch(pompon)

# --- WIDOK I WYŚWIETLENIE W STREAMLIT ---
ax.set_xlim(-3, 3)
ax.set_ylim(-1.5, 2.5)
ax.set_aspect("equal")
plt.axis("off")
plt.title(napis, fontsize=18, color="white", weight="bold", pad=-20)

st.pyplot(fig)
