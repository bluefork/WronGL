import customtkinter as ctk
import tkinter as tk
from wrongl.config import Config, ConfigManager, resource_path

class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent, cfg: Config, cfg_mgr: ConfigManager):
        super().__init__(parent)
        self.cfg = cfg
        self.cfg_mgr = cfg_mgr

        self.title("WronGL - Settings")
        self.geometry("400x320")
        self.resizable(False, False)
        
        self.transient(parent)
        self.grab_set()
        
        try:
            icon_path = resource_path("wrongl/resources/icon.ico")
            self.iconbitmap(icon_path)
        except Exception:
            try:
                self.icon_img = tk.PhotoImage(file=resource_path("wrongl/resources/icon.png"))
                self.iconphoto(True, self.icon_img)
            except Exception:
                pass
            
        self._build_ui()

    def _build_ui(self):
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(main_frame, text="Application Settings", font=("Arial", 16, "bold")).pack(anchor="w", pady=(0, 20))

        ctk.CTkLabel(main_frame, text="Theme:", font=("Arial", 14)).pack(anchor="w", pady=(0, 5))
        self.theme_var = ctk.StringVar(value=self.cfg.theme.capitalize())
        self.theme_selector = ctk.CTkSegmentedButton(
            main_frame, values=["Light", "Dark"], variable=self.theme_var
        )
        self.theme_selector.pack(fill="x", pady=(0, 20))

        self.enable_history_var = ctk.BooleanVar(value=getattr(self.cfg, 'enable_history', True))
        ctk.CTkCheckBox(
            main_frame, 
            text="Enable History", 
            variable=self.enable_history_var,
            font=("Arial", 12)
        ).pack(anchor="w", pady=(0, 10))

        self.smart_clip_var = ctk.BooleanVar(value=getattr(self.cfg, 'smart_clipboard', True))
        ctk.CTkCheckBox(
            main_frame, 
            text="Enable Smart Clipboard", 
            variable=self.smart_clip_var,
            font=("Arial", 12)
        ).pack(anchor="w", pady=(0, 20))

        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", side="bottom")
        
        ctk.CTkButton(btn_frame, text="Cancel", fg_color="gray", command=self.destroy).pack(side="right", padx=5)
        ctk.CTkButton(btn_frame, text="Save", command=self._save).pack(side="right")

    def _save(self):
        self.cfg.theme = self.theme_var.get().lower()
        self.cfg.enable_history = self.enable_history_var.get()
        self.cfg.smart_clipboard = self.smart_clip_var.get()
        self.cfg_mgr.save()
        
        ctk.set_appearance_mode(self.cfg.theme)
        self.destroy()