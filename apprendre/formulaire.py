import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Formulaire d'inscription")
root.geometry("350x350")

# ====== TITRE ======
tk.Label(root, text="Formulaire d'inscription", font=("Arial", 16, "bold")).pack(pady=10)

# ====== NOM ======
tk.Label(root, text="Nom :").pack()
nom_entry = tk.Entry(root, width=30)
nom_entry.pack()

# ====== EMAIL ======
tk.Label(root, text="Email :").pack()
email_entry = tk.Entry(root, width=30)
email_entry.pack()

# ====== TELEPHONE ======
tk.Label(root, text="Téléphone :").pack()
tel_entry = tk.Entry(root, width=30)
tel_entry.pack()

# ====== GENRE ======
tk.Label(root, text="Genre :").pack()
genre_var = tk.StringVar(value="Homme")

tk.Radiobutton(root, text="Homme", variable=genre_var, value="Homme").pack()
tk.Radiobutton(root, text="Femme", variable=genre_var, value="Femme").pack()

# ====== BOUTON ======
def envoyer():
    nom = nom_entry.get()
    email = email_entry.get()
    tel = tel_entry.get()
    genre = genre_var.get()

    if nom == "" or email == "" or tel == "":
        messagebox.showerror("Erreur", "Tous les champs doivent être remplis !")
        return

    message = f"Nom : {nom}\nEmail : {email}\nTéléphone : {tel}\nGenre : {genre}"
    messagebox.showinfo("Informations envoyées", message)

tk.Button(root, text="Envoyer", command=envoyer, width=20, bg="#0078FF", fg="white").pack(pady=15)

root.mainloop()
