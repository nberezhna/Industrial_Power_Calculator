
import tkinter as tk
from tkinter import ttk, messagebox
import random
import statistics
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# FARBY APLIKACIE
POZADIE = "#101827"
KARTA = "#1c293b"
ORANZOVA = "#ff9f43"
BIELA = "#f5f7fa"
SEDA = "#aab7c4"
MODRA = "#42a5f5"
ZELENA = "#2ecc71"


# HLAVNE OKNO
okno = tk.Tk()
okno.title("Priemyselna kalkulacka vykonu")
okno.geometry("1000x720")
okno.minsize(850, 650)
okno.configure(bg=POZADIE)


# STYL
styl = ttk.Style()
styl.theme_use("clam")
styl.configure(
    "TEntry",
    fieldbackground="#ffffff",
    foreground="#111827",
    padding=7
)


# NAZOV APLIKACIE
hlavicka = tk.Frame(okno, bg=POZADIE)
hlavicka.pack(fill="x", pady=(15, 8))

tk.Label(
    hlavicka,
    text="PRIEMYSELNA KALKULACKA VYKONU",
    font=("Arial", 19, "bold"),
    bg=POZADIE,
    fg=ORANZOVA
).pack()

tk.Label(
    hlavicka,
    text="System merania a analyzy elektrickeho vykonu",
    font=("Arial", 10),
    bg=POZADIE,
    fg=SEDA
).pack(pady=3)


# VSTUPNE PARAMETRE
vstup_karta = tk.Frame(okno, bg=KARTA, padx=18, pady=12)
vstup_karta.pack(fill="x", padx=35, pady=7)

tk.Label(
    vstup_karta,
    text="VSTUPNE PARAMETRE",
    font=("Arial", 12, "bold"),
    bg=KARTA,
    fg=ORANZOVA
).pack(anchor="w", pady=(0, 8))

vstupy = tk.Frame(vstup_karta, bg=KARTA)
vstupy.pack(fill="x")

tk.Label(
    vstupy,
    text="Elektricky prud I (A):",
    font=("Arial", 10),
    bg=KARTA,
    fg=BIELA
).grid(row=0, column=0, padx=8, pady=5)

vstup_prud = ttk.Entry(vstupy, width=15, font=("Arial", 11))
vstup_prud.grid(row=0, column=1, padx=8, pady=5)
vstup_prud.insert(0, "2")

tk.Label(
    vstupy,
    text="Napatie U (V):",
    font=("Arial", 10),
    bg=KARTA,
    fg=BIELA
).grid(row=0, column=2, padx=8, pady=5)

vstup_napatie = ttk.Entry(vstupy, width=15, font=("Arial", 11))
vstup_napatie.grid(row=0, column=3, padx=8, pady=5)
vstup_napatie.insert(0, "230")


# VYSLEDOK
vysledok_karta = tk.Frame(okno, bg=KARTA, padx=15, pady=9)
vysledok_karta.pack(fill="x", padx=35, pady=7)

tk.Label(
    vysledok_karta,
    text="VYPOCITANY ELEKTRICKY VYKON",
    font=("Arial", 10, "bold"),
    bg=KARTA,
    fg=SEDA
).pack()

vysledok_label = tk.Label(
    vysledok_karta,
    text="0 W",
    font=("Arial", 23, "bold"),
    bg=KARTA,
    fg=ZELENA
)
vysledok_label.pack(pady=3)


# STATISTIKA
stat_karta = tk.Frame(okno, bg=KARTA, padx=12, pady=10)
stat_karta.pack(fill="x", padx=35, pady=7)

tk.Label(
    stat_karta,
    text="STATISTICKA ANALYZA - 50 MERANI",
    font=("Arial", 11, "bold"),
    bg=KARTA,
    fg=ORANZOVA
).pack(pady=(0, 8))

statistiky = tk.Frame(stat_karta, bg=KARTA)
statistiky.pack(fill="x")

stat_labels = []

for nazov in ["Priemer", "Minimum", "Maximum", "Pocet merani"]:
    blok = tk.Frame(statistiky, bg="#26364b", padx=12, pady=7)
    blok.pack(side="left", expand=True, fill="x", padx=4)

    tk.Label(
        blok,
        text=nazov,
        font=("Arial", 9),
        bg="#26364b",
        fg=SEDA
    ).pack()

    hodnota = tk.Label(
        blok,
        text="-",
        font=("Arial", 13, "bold"),
        bg="#26364b",
        fg=BIELA
    )
    hodnota.pack()

    stat_labels.append(hodnota)


# GRAF
graf_karta = tk.Frame(okno, bg=KARTA, padx=10, pady=7)
graf_karta.pack(fill="both", expand=True, padx=35, pady=7)

tk.Label(
    graf_karta,
    text="POROVNANIE NAPATIA A VYKONU",
    font=("Arial", 11, "bold"),
    bg=KARTA,
    fg=ORANZOVA
).pack(pady=(0, 3))

graf = Figure(figsize=(8, 2.3), dpi=90, facecolor=KARTA)
os = graf.add_subplot(111)
os.set_facecolor("#26364b")

platno = FigureCanvasTkAgg(graf, master=graf_karta)
platno.get_tk_widget().pack(fill="both", expand=True)


# FORMULA
def vypocitaj_vykon(napatie, prud):
    return napatie * prud


# HLAVNY VYPOCET
def vypocitat():
    try:
        prud = float(vstup_prud.get())
        napatie = float(vstup_napatie.get())

        if prud <= 0 or napatie <= 0:
            messagebox.showwarning(
                "Upozornenie",
                "Zadajte kladne hodnoty!"
            )
            return

        vykon = vypocitaj_vykon(napatie, prud)
        vysledok_label.config(text=f"{vykon:.2f} W")

        napatie_hodnoty = [
            random.randint(100, 240) for _ in range(50)
        ]

        vykon_hodnoty = [
            vypocitaj_vykon(u, prud)
            for u in napatie_hodnoty
        ]

        zoradene = sorted(napatie_hodnoty)
        priemer = statistics.mean(napatie_hodnoty)
        minimum = min(napatie_hodnoty)
        maximum = max(napatie_hodnoty)

        stat_labels[0].config(text=f"{priemer:.2f}")
        stat_labels[1].config(text=str(minimum))
        stat_labels[2].config(text=str(maximum))
        stat_labels[3].config(text="50")

        os.clear()

        os.plot(
            range(1, 51),
            napatie_hodnoty,
            color=MODRA,
            linewidth=2,
            label="Napatie U (V)"
        )

        os.plot(
            range(1, 51),
            vykon_hodnoty,
            color=ORANZOVA,
            linewidth=2,
            label="Vykon P (W)"
        )

        os.set_xlabel("Cislo merania", color=BIELA)
        os.set_ylabel("Hodnota", color=BIELA)
        os.tick_params(colors=BIELA, labelsize=8)
        os.grid(True, alpha=0.2)
        os.legend(
            facecolor=KARTA,
            labelcolor=BIELA,
            fontsize=8,
            loc="upper right"
        )

        graf.tight_layout()
        platno.draw_idle()

    except ValueError:
        messagebox.showerror(
            "Chyba",
            "Zadajte platne ciselne hodnoty!"
        )


# TLACIDLO
tlacidlo = tk.Button(
    vstupy,
    text="VYPOCITAT VYKON",
    command=vypocitat,
    font=("Arial", 10, "bold"),
    bg=ORANZOVA,
    fg="#101827",
    activebackground="#ffc078",
    relief="flat",
    padx=18,
    pady=7,
    cursor="hand2"
)
tlacidlo.grid(row=0, column=4, padx=15)


# SPODNY TEXT
tk.Label(
    okno,
    text="Priemyselna analyza | Formula: P = U x I",
    font=("Arial", 9),
    bg=POZADIE,
    fg=SEDA
).pack(pady=(0, 8))


# UVODNY GRAF A VYPOCET
vypocitat()

okno.mainloop()
