import customtkinter as ctk
import pyperclip
import tkinter as tk
from tkinter import messagebox
import arabic_reshaper
from bidi.algorithm import get_display
from wrongl.config import resource_path

def fix_rtl(text):
    try:
        return get_display(arabic_reshaper.reshape(text))
    except Exception:
        return text

class HistoryWindow(ctk.CTkToplevel):
    def __init__(self, parent, cfg, cfg_mgr):
        super().__init__(parent)
        self.cfg = cfg
        self.cfg_mgr = cfg_mgr
        
        self.title("WronGL - History")
        self.geometry("550x500")
        
        self.transient(parent)
        self.grab_set()
        self.lift()
        self.focus_force()
        self.attributes('-topmost', True)
        self.after(200, lambda: self.attributes('-topmost', False))
        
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
        for widget in self.winfo_children():
            widget.destroy()

        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(header_frame, text="Recent Conversions", font=("Arial", 16, "bold")).pack(side="left")
        
        if self.cfg.history:
            ctk.CTkButton(
                header_frame, text="Clear All", width=70, fg_color="#e74c3c", hover_color="#c0392b", 
                command=self._clear_history
            ).pack(side="right")

        scrollable_frame = ctk.CTkScrollableFrame(main_frame)
        scrollable_frame.pack(fill="both", expand=True)

        if not self.cfg.history:
            ctk.CTkLabel(scrollable_frame, text="No history yet.", text_color="gray", font=("Arial", 14)).pack(pady=20)
            return

        for item in reversed(self.cfg.history):
            frame = ctk.CTkFrame(scrollable_frame)
            frame.pack(fill="x", pady=5, padx=5)
            
            inp = item.get("input", "").replace("\n", " ")[:25]
            raw_out = item.get("output", "")
            out = raw_out.replace("\n", " ")[:25]
            dir = item.get("direction", "")
            
            res_out = fix_rtl(out)
            lbl_text = f"[{dir}] {inp} | {res_out}"
            
            lbl = ctk.CTkLabel(frame, text=lbl_text, anchor="w", font=("Arial", 14))
            lbl.pack(side="left", padx=10, pady=10, fill="x", expand=True)
            
            btn = ctk.CTkButton(frame, text="Copy", width=60, command=lambda t=raw_out: pyperclip.copy(t))
            btn.pack(side="right", padx=10)

    def _clear_history(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all history?"):
            self.cfg.history.clear()
            self.cfg_mgr.save()
            self._build_ui()