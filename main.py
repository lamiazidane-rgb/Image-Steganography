import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import struct
import os
import cesar, vigenere, playfair

# ── LSB : cacher / extraire ──────────────────────────────────────

MAGIC = b'\xAB\xCD'

def cacher(img, texte):
    img = img.convert('RGB')
    w, h = img.size
    data = texte.encode('utf-8')
    entete = MAGIC + struct.pack('>I', len(data))
    bits = entete + data
    raw = bytearray(img.tobytes())
    idx = 0
    for octet in bits:
        for b in range(7, -1, -1):
            raw[idx] = (raw[idx] & 0xFE) | ((octet >> b) & 1)
            idx += 1
    return Image.frombytes('RGB', (w, h), bytes(raw))

def extraire(img):
    img = img.convert('RGB')
    raw = img.tobytes()
    def lire_octet(debut):
        val = 0
        for b in range(8):
            val = (val << 1) | (raw[debut + b] & 1)
        return val
    if bytes([lire_octet(0), lire_octet(8)]) != MAGIC:
        raise ValueError("Aucun message trouvé dans cette image.")
    n = struct.unpack('>I', bytes([lire_octet(16 + i*8) for i in range(4)]))[0]
    debut = 6 * 8
    return bytes([lire_octet(debut + i*8) for i in range(n)]).decode('utf-8')

# ── Interface ────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Stéganographie")
        self.geometry("500x650")
        self.resizable(False, False)
        self.configure(bg="#ffffff")
        self.img_pil = None
        self._construire()

    def _label(self, parent, texte):
        return tk.Label(parent, text=texte, bg="#ffffff", fg="#4b5563",
                        font=("Segoe UI", 10, "bold"))

    def _construire(self):
        pad = dict(padx=20, pady=6)

        # ── Actions rapides ──
        top = tk.Frame(self, bg="#ffffff")
        top.pack(fill='x', padx=20, pady=(14, 6))
        tk.Button(top, text="Effacer / Réinitialiser", command=self._reinitialiser,
                  bg="#ef4444", fg="white", relief='flat', padx=12, pady=6,
                  font=("Segoe UI", 10, "bold"), cursor="hand2").pack(anchor='e')

        # ── Algo ──
        self._label(self, "Algorithme").pack(anchor='w', **pad)
        self.algo = tk.StringVar(value="cesar")
        row = tk.Frame(self, bg="#ffffff")
        row.pack(anchor='w', padx=20)
        for val, txt in [("cesar","César"), ("vigenere","Vigenère"), ("playfair","Playfair")]:
            tk.Radiobutton(row, text=txt, variable=self.algo, value=val,
                           bg="#ffffff", fg="#111827", selectcolor="#dbeafe",
                           activebackground="#ffffff", font=("Segoe UI", 10)
                           ).pack(side='left', padx=8)

        # ── Image ──
        self._label(self, "Image").pack(anchor='w', **pad)
        tk.Button(self, text="Choisir une image", command=self._charger_image,
                  bg="#2563eb", fg="white", relief='flat', padx=10, pady=6,
                  font=("Segoe UI", 10, "bold"), cursor="hand2").pack(anchor='w', padx=20)
        self.info_img = tk.Label(self, text="Aucune image", bg="#ffffff",
                                 fg="#6b7280", font=("Segoe UI", 9))
        self.info_img.pack(anchor='w', padx=20)
        self.apercu = tk.Label(self, bg="#ffffff")
        self.apercu.pack(padx=20, pady=4)

        # ── Message ──
        self._label(self, "Message").pack(anchor='w', **pad)
        self.txt_msg = tk.Text(self, height=4, width=55,
                               bg="#f9fafb", fg="#111827", insertbackground="#111827",
                               relief='solid', bd=1, font=("Segoe UI", 10), padx=6, pady=6)
        self.txt_msg.pack(padx=20)

        # ── Clé ──
        self._label(self, "Clé  (entier pour César, mot pour Vigenère/Playfair)").pack(anchor='w', **pad)
        self.txt_cle = tk.Entry(self, width=30, bg="#f9fafb", fg="#111827",
                                insertbackground="#111827", relief='solid', bd=1,
                                font=("Segoe UI", 10))
        self.txt_cle.pack(anchor='w', padx=20, ipady=4)

        # ── Boutons ──
        row2 = tk.Frame(self, bg="#ffffff")
        row2.pack(pady=16)
        tk.Button(row2, text="Chiffrer", command=self._encoder,
                  bg="#22c55e", fg="white", relief='flat', padx=16, pady=8,
                  font=("Segoe UI", 11, "bold"), cursor="hand2").pack(side='left', padx=8)
        tk.Button(row2, text="Déchiffrer", command=self._decoder,
                  bg="#f59e0b", fg="white", relief='flat', padx=16, pady=8,
                  font=("Segoe UI", 11, "bold"), cursor="hand2").pack(side='left', padx=8)

        # ── Résultat ──
        self._label(self, "Message déchiffré").pack(anchor='w', padx=20)
        self.txt_res = tk.Text(self, height=4, width=55,
                               bg="#f9fafb", fg="#065f46", insertbackground="#111827",
                               relief='solid', bd=1, font=("Segoe UI", 10), padx=6, pady=6,
                               state='disabled')
        self.txt_res.pack(padx=20, pady=(0, 10))

    def _reinitialiser(self):
        self.img_pil = None
        self.info_img.config(text="Aucune image", fg="#6b7280")
        self.apercu.config(image='')
        self.apercu.image = None
        self.txt_msg.delete("1.0", "end")
        self.txt_cle.delete(0, "end")
        self.txt_res.config(state='normal')
        self.txt_res.delete("1.0", "end")
        self.txt_res.config(state='disabled')
        self.algo.set("cesar")

    def _charger_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Images PNG/BMP", "*.png *.bmp"), ("Tous", "*.*")])
        if not path:
            return
        self.img_pil = Image.open(path)
        w, h = self.img_pil.size
        self.info_img.config(text=f"{os.path.basename(path)}  -  {w}x{h} px", fg="#4b5563")
        thumb = self.img_pil.copy()
        thumb.thumbnail((400, 150))
        self._tk = ImageTk.PhotoImage(thumb)
        self.apercu.config(image=self._tk)

    def _get_module(self):
        return {"cesar": cesar, "vigenere": vigenere, "playfair": playfair}[self.algo.get()]

    def _encoder(self):
        if not self.img_pil:
            messagebox.showerror("Erreur", "Choisissez une image.")
            return
        msg = self.txt_msg.get("1.0", "end").strip()
        cle = self.txt_cle.get().strip()
        if not msg or not cle:
            messagebox.showerror("Erreur", "Message et clé requis.")
            return
        try:
            chiffre = self._get_module().chiffrer(msg, cle)
            payload = self.algo.get() + "|" + chiffre
            result = cacher(self.img_pil, payload)
            path = filedialog.asksaveasfilename(defaultextension=".png",
                filetypes=[("PNG", "*.png")], initialfile="stego.png")
            if path:
                result.save(path, "PNG")
                messagebox.showinfo("OK", f"Image enregistrée :\n{path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def _decoder(self):
        if not self.img_pil:
            messagebox.showerror("Erreur", "Choisissez l'image à décoder.")
            return
        cle = self.txt_cle.get().strip()
        if not cle:
            messagebox.showerror("Erreur", "Entrez la clé.")
            return
        try:
            raw = extraire(self.img_pil)
            algo_nom, chiffre = raw.split("|", 1)
            module = {"cesar": cesar, "vigenere": vigenere, "playfair": playfair}[algo_nom]
            plain = module.dechiffrer(chiffre, cle)
            self.txt_res.config(state='normal')
            self.txt_res.delete("1.0", "end")
            self.txt_res.insert("end", plain)
            self.txt_res.config(state='disabled')
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

if __name__ == "__main__":
    App().mainloop()
