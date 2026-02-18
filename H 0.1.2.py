import tkinter as tk
from tkinter import simpledialog, messagebox

degiskenler = {}

# ======================
# ÇIKTI YAZDIR
# ======================
def yazdir(metin):
    cikti_alani.insert(tk.END, str(metin) + "\n")
    cikti_alani.see(tk.END)


# ======================
# H KODUNU ÇALIŞTIR
# ======================
def h_calistir():
    global degiskenler
    degiskenler = {}

    cikti_alani.delete("1.0", tk.END)
    kod = kod_alani.get("1.0", tk.END).splitlines()

    for satir_no, satir in enumerate(kod, start=1):
        satir = satir.strip()

        if not satir:
            continue

        if satir.startswith("#"):
            continue

        try:
            # ======================
            # YAZ KOMUTU
            # ======================
            if satir.startswith("yaz "):
                ifade = satir[4:].strip()

                if ifade in degiskenler:
                    yazdir(degiskenler[ifade])
                else:
                    yazdir(ifade.replace('"', ""))

            # ======================
            # INPUT KOMUTU
            # ======================
            elif satir.startswith("input "):
                degisken = satir[6:].strip()

                deger = simpledialog.askstring(
                    "H Input",
                    f"{degisken} gir:"
                )

                if deger is None:
                    raise Exception("Input iptal edildi")

                degiskenler[degisken] = deger

            # ======================
            # DEĞİŞKEN ATAMA
            # ======================
            elif "=" in satir:
                parcalar = satir.split("=")

                if len(parcalar) != 2:
                    raise Exception("Geçersiz atama")

                degisken = parcalar[0].strip()
                deger = parcalar[1].strip()

                if deger.isdigit():
                    degiskenler[degisken] = int(deger)

                elif deger in degiskenler:
                    degiskenler[degisken] = degiskenler[deger]

                else:
                    degiskenler[degisken] = deger.replace('"', '')

            else:
                raise Exception("Bilinmeyen komut")

        except Exception as e:
            messagebox.showerror(
                "H Hatası",
                f"Satır {satir_no}:\n{str(e)}"
            )
            return


# ======================
# GUI
# ======================
pencere = tk.Tk()
pencere.title("H 0.1.2")
pencere.geometry("800x600")

baslik = tk.Label(
    pencere,
    text="Hello",
    font=("Arial", 18, "bold")
)
baslik.pack(pady=5)

kod_alani = tk.Text(
    pencere,
    height=15,
    font=("Consolas", 12)
)
kod_alani.pack(fill="both", expand=True, padx=10, pady=5)

calistir_btn = tk.Button(
    pencere,
    text="ÇALIŞTIR",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    command=h_calistir
)
calistir_btn.pack(pady=5)

cikti_label = tk.Label(pencere, text="Çıktı:")
cikti_label.pack()

cikti_alani = tk.Text(
    pencere,
    height=10,
    bg="black",
    fg="lime",
    font=("Consolas", 12)
)
cikti_alani.pack(fill="both", expand=True, padx=10, pady=5)

pencere.mainloop()
