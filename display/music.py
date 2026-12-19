import customtkinter as ctk 
# L'import exact du dépôt DeltaSigma7
from CTkKeyboard import keyboard

root = ctk.CTk()
root.title("MIKO-AI Player")
root.geometry("520x370")

def get_songs():
    chanson = entry_song.get()
    print(f"Hi! Recherche de : {chanson}")

def first_visit():
    global entry_song
    
    label_info = ctk.CTkLabel(root, text="Enter the song:", text_color="white", font=("Arial", 16))
    label_info.pack(pady=20) 
    
    entry_song = ctk.CTkEntry(root, placeholder_text="Ex: Bohemian Rhapsody", width=300)
    entry_song.pack(pady=10)
    
    btn_confirm = ctk.CTkButton(root, text="Confirm", command=get_songs)
    btn_confirm.pack(pady=10)

    # --- INITIALISATION ET LIAISON DU REPO DELTASIGMA7 ---
    # 1. On initialise le gestionnaire de clavier sur la fenêtre
    clavier_virtuel = keyboard.enum_keyboard(root)
    
    # 2. On l'attache à l'Entry (le clavier apparaîtra dès qu'on clique dedans)
    clavier_virtuel.attach_to_entry(entry_song)

first_visit()

root.mainloop()