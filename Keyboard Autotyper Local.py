import sys
import os
import time
import threading
import tkinter as tk

try:
    import customtkinter as ctk
except ImportError:
    import os
    print("Instaluji potřebnou knihovnu 'customtkinter'...")
    os.system(f"{sys.executable} -m pip install customtkinter")
    import customtkinter as ctk

try:
    import keyboard
except ImportError:
    import os
    print("Instaluji potřebnou knihovnu 'keyboard'...")
    os.system(f"{sys.executable} -m pip install keyboard")
    import keyboard

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class KeyboardTyper(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("GAMING & KEYBOARD AUTO-TYPER PRO v1.2")
        self.geometry("1100x850")
        self.resizable(True, True)
        
        self.COLOR_BG = "#0B0B0B"          
        self.COLOR_PANEL = "#161616"       
        self.COLOR_GOLD = "#FFD700"        
        self.COLOR_RED_DARK = "#4A000A"    
        self.COLOR_RED_BRIGHT = "#990011"  

        self.configure(fg_color=self.COLOR_BG)
        self.running = False

        self.init_ui()
        keyboard.add_hotkey('ctrl+alt+s', self.stop_typing)

    def init_ui(self):
        main_frame = ctk.CTkScrollableFrame(
            self, 
            fg_color=self.COLOR_PANEL, 
            corner_radius=15, 
            border_width=2, 
            border_color=self.COLOR_GOLD,
            scrollbar_button_color=self.COLOR_GOLD,
            scrollbar_button_hover_color=self.COLOR_RED_BRIGHT
        )
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        title_lbl = ctk.CTkLabel(main_frame, text="⚡ GAMING HARDWARE AUTO-TYPER (ROBLOX READY) ⚡", font=("Arial", 22, "bold"), text_color=self.COLOR_GOLD)
        title_lbl.pack(pady=20)

        info_frame = ctk.CTkFrame(main_frame, fg_color="#220005", border_width=1, border_color=self.COLOR_RED_BRIGHT)
        info_frame.pack(fill=tk.X, padx=40, pady=10)
        
        info_lbl1 = ctk.CTkLabel(info_frame, text="⚠️ TIP PRO ROBLOX: Po spuštění ihned klikněte do okna hry, aby byla aktivní!", font=("Arial", 13, "bold"), text_color="#FF3333")
        info_lbl1.pack(pady=5, padx=10)
        
        info_lbl2 = ctk.CTkLabel(info_frame, text="🛑 NOUZOVÉ ZASTAVENÍ POHYBU: Stiskněte CTRL + ALT + S", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD)
        info_lbl2.pack(pady=5, padx=10)

        # --- Sekce: Výběr Kláves ---
        keys_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        keys_frame.pack(fill=tk.X, padx=40, pady=15)
        
        ctk.CTkLabel(keys_frame, text="Klávesy pro pohyb/akce (oddělené čárkou, např: w,a,s,d nebo space):", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD).pack(anchor=tk.W, pady=5)
        self.entry_keys = ctk.CTkEntry(keys_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, height=45, font=("Courier New", 14, "bold"))
        self.entry_keys.pack(fill=tk.X, pady=5)
        self.entry_keys.insert(0, "w,s,w,space") # Ukázka: krok dopředu, krok dozadu, dopředu, skok

        # --- Mřížka pro nastavení parametrů ---
        grid_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        grid_frame.pack(fill=tk.X, padx=40, pady=20)
        grid_frame.columnconfigure((0, 1), weight=1)

        # 1. Doba držení klávesy (Důležité pro délku kroku ve hře)
        ctk.CTkLabel(grid_frame, text="Doba držení / zmáčknutí každé klávesy (s):", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_hold_time = ctk.CTkEntry(grid_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, width=300, height=40, font=("Arial", 13))
        self.entry_hold_time.grid(row=1, column=0, sticky=tk.W, pady=5, padx=(0, 20))
        self.entry_hold_time.insert(0, "0.5") # Půl vteřiny držet klávesu "w" = postava popojde

        # 2. Počet opakování
        self.lbl_reps = ctk.CTkLabel(grid_frame, text="Počet opakování celého cyklu:", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD)
        self.lbl_reps.grid(row=0, column=1, sticky=tk.W, pady=5)
        self.entry_reps = ctk.CTkEntry(grid_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, width=300, height=40, font=("Arial", 13))
        self.entry_reps.grid(row=1, column=1, sticky=tk.W, pady=5)
        self.entry_reps.insert(0, "5")

        # --- Sekce: Přepínače ---
        switch_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        switch_frame.pack(fill=tk.X, padx=40, pady=15)

        self.switch_infinite = ctk.CTkSwitch(switch_frame, text="Nekonečná herní smyčka (Anti-AFK bot)", font=("Arial", 13, "bold"), text_color=self.COLOR_GOLD, progress_color=self.COLOR_RED_BRIGHT, button_color=self.COLOR_GOLD, command=self.toggle_infinite)
        self.switch_infinite.pack(anchor=tk.W, pady=10)

        # --- Tlačítka Spustit / Zastavit ---
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill=tk.X, padx=40, pady=20)
        btn_frame.columnconfigure((0, 1), weight=1)

        self.btn_run = ctk.CTkButton(
            btn_frame, 
            text="🚀 SPUSTIT DO HRY", 
            font=("Arial", 16, "bold"),
            fg_color=self.COLOR_RED_BRIGHT, 
            text_color=self.COLOR_GOLD,
            hover_color=self.COLOR_GOLD,
            corner_radius=12,
            height=60,
            command=self.on_submit
        )
        self.btn_run.grid(row=0, column=0, sticky=tk.EW, padx=(0, 10))

        self.btn_stop = ctk.CTkButton(
            btn_frame, 
            text="🛑 ZASTAVIT (Ctrl+Alt+S)", 
            font=("Arial", 16, "bold"),
            fg_color="#333333", 
            text_color="#FFFFFF",
            hover_color=self.COLOR_RED_BRIGHT,
            corner_radius=12,
            height=60,
            command=self.stop_typing
        )
        self.btn_stop.grid(row=0, column=1, sticky=tk.EW, padx=(10, 0))

        self.lbl_status = ctk.CTkLabel(main_frame, text="Stav: Připraven poslat instrukce hardwaru", font=("Arial", 13, "bold"), text_color="#00FF66")
        self.lbl_status.pack(pady=10)

    def toggle_infinite(self):
        if self.switch_infinite.get() == 1:
            self.entry_reps.configure(state="disabled", fg_color="#222222")
        else:
            self.entry_reps.configure(state="normal", fg_color=self.COLOR_RED_DARK)

    def stop_typing(self):
        if self.running:
            self.running = False
            self.lbl_status.configure(text="Stav: Herní bot ZASTAVEN", text_color="#FF3333")
            self.btn_run.configure(state="normal")
            
            # Bezpečnostní uvolnění všech kláves (aby postava po stopnutí nezůstala běžet dopředu)
            raw_keys = self.entry_keys.get().strip()
            keys_list = raw_keys.split(",") if "," in raw_keys else [raw_keys]
            for key in keys_list:
                try: keyboard.release(key.strip())
                except: pass

    def gaming_worker(self, keys_list, repetitions, hold_time, infinite):
        # 3 vteřiny odpočet na přepnutí do Robloxu
        for i in range(3, 0, -1):
            if not self.running: return
            self.lbl_status.configure(text=f"Stav: Přepněte do hry! Začínám za {i} s...", text_color=self.COLOR_GOLD)
            time.sleep(1.0)
        
        self.lbl_status.configure(text="Stav: Simuluji hardwarové stisky ve hře...", text_color="#00FF66")
        
        def execute_cycle():
            for key in keys_list:
                if not self.running: break
                clean_key = key.strip()
                
                # Simulace fyzického stlačení klávesy na základní desce (DirectX kompatibilní)
                keyboard.press(clean_key)
                # Doba, po kterou postava klávesu drží (např. běží)
                time.sleep(hold_time)
                # Fyzické puštění klávesy
                keyboard.release(clean_key)
                
                # Kratičká mikropauza mezi akcemi, aby hra stíhala registrovat změnu
                time.sleep(0.05)

        try:
            if infinite:
                while self.running:
                    execute_cycle()
            else:
                for _ in range(repetitions):
                    if not self.running: break
                    execute_cycle()
                        
        except Exception as e:
            print(f"Chyba ve hře: {e}")
        
        if self.running:
            self.running = False
            self.lbl_status.configure(text="Stav: Herní cyklus dokončen", text_color="#00FF66")
            self.btn_run.configure(state="normal")

    def on_submit(self):
        if self.running: return 
        
        raw_keys = self.entry_keys.get().strip()
        if not raw_keys: return

        keys_list = raw_keys.split(",") if "," in raw_keys else [raw_keys]

        try:
            hold_time = float(self.entry_hold_time.get().replace(',', '.')) 
            infinite = self.switch_infinite.get() == 1
            repetitions = 0 if infinite else int(self.entry_reps.get())
            
            if hold_time < 0.01 or (not infinite and repetitions <= 0):
                raise ValueError
        except ValueError:
            self.entry_hold_time.configure(border_color="red")
            return
        
        self.entry_hold_time.configure(border_color=self.COLOR_GOLD)
        self.running = True
        self.btn_run.configure(state="disabled")

        threading.Thread(
            target=self.gaming_worker, 
            args=(keys_list, repetitions, hold_time, infinite), 
            daemon=True
        ).start()

if __name__ == "__main__":
    app = KeyboardTyper()
    app.mainloop()