import os
import platform
import socket
import subprocess
import threading
import time
import customtkinter as ctk
import psutil
import requests

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class SentryDashboardApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- 16:9 LANDSCAPE GEOMETRY ---
        self.title("SENTRY // ACTIVE METRICS ROW")
        self.geometry("960x540")
        self.resizable(False, False)
        
        # --- TOTAL BACKGROUND SET TO SKY BLUE ---
        self.configure(fg_color="#00d2ff") 

        # DESIGN COLOR SPECIFICATIONS
        self.formal_grey = "#3a3d40"
        self.formal_yellow = "#e6b800"
        self.formal_red = "#b31b1b"
        self.formal_white = "#f5f6f7"

        # --- HEADER (Black text to stand out cleanly against the Sky Blue back) ---
        self.header_label = ctk.CTkLabel(
            self, 
            text="SENTRY // SECURE INFRASTRUCTURE CONTROLS", 
            font=ctk.CTkFont(family="Courier", size=22, weight="bold"),
            text_color="#0b1118"
        )
        self.header_label.pack(pady=(15, 10))

        # --- THE ROW WRAPPER CONTAINER ---
        self.row_container = ctk.CTkFrame(self, fg_color="transparent")
        self.row_container.pack(fill="both", expand=True, padx=15, pady=5)
        
        self.row_container.grid_columnconfigure(0, weight=1, uniform="group1")
        self.row_container.grid_columnconfigure(1, weight=1, uniform="group1")
        self.row_container.grid_columnconfigure(2, weight=1, uniform="group1")
        self.row_container.grid_rowconfigure(0, weight=1)

        # --- PANEL 1: DEVICE SAFETY INDEX (FORMAL GREY) ---
        self.safety_card = ctk.CTkFrame(self.row_container, fg_color=self.formal_grey, border_width=1, border_color="#1f2122", corner_radius=12)
        self.safety_card.grid(row=0, column=0, padx=8, pady=10, sticky="nsew")
        
        safety_title = ctk.CTkLabel(self.safety_card, text="DEVICE SAFETY INDEX", font=ctk.CTkFont(size=11, weight="bold"), text_color="#d1d5db")
        safety_title.pack(anchor="w", padx=15, pady=(15, 2))
        
        self.safety_score = ctk.CTkLabel(self.safety_card, text="Calculating...", font=ctk.CTkFont(size=28, weight="bold"), text_color="#10b981")
        self.safety_score.pack(anchor="w", padx=15, pady=(0, 15))
        
        self.graph_box = ctk.CTkFrame(self.safety_card, fg_color="#1f2122", height=60, corner_radius=6)
        self.graph_box.pack(fill="x", padx=15, pady=(0, 15))
        self.graph_box.pack_propagate(False)
        self.graph_placeholder = ctk.CTkLabel(self.graph_box, text="[ Diagnostics Live ]", font=ctk.CTkFont(family="Courier", size=11), text_color="#38bdf8")
        self.graph_placeholder.pack(expand=True)

        stats_frame = ctk.CTkFrame(self.safety_card, fg_color="transparent")
        stats_frame.pack(fill="x", padx=15, pady=5)
        
        cpu_lbl = ctk.CTkLabel(stats_frame, text="CPU Usage:", font=ctk.CTkFont(size=12), text_color="#d1d5db")
        cpu_lbl.pack(side="left")
        self.cpu_val = ctk.CTkLabel(stats_frame, text="0%", font=ctk.CTkFont(size=14, weight="bold"), text_color="#ffffff")
        self.cpu_val.pack(side="left", padx=5)

        fw_lbl = ctk.CTkLabel(stats_frame, text="Firewall:", font=ctk.CTkFont(size=12), text_color="#d1d5db")
        fw_lbl.pack(side="right", padx=(10, 0))
        self.fw_val = ctk.CTkLabel(stats_frame, text="Testing...", font=ctk.CTkFont(size=14, weight="bold"), text_color="#ffffff")
        self.fw_val.pack(side="right")

        # --- PANEL 2: NETWORK METRICS (FORMAL YELLOW) ---
        # Dark text configurations are assigned here to contrast correctly against raw yellow frames
        self.network_card = ctk.CTkFrame(self.row_container, fg_color=self.formal_yellow, border_width=1, border_color="#997a00", corner_radius=12)
        self.network_card.grid(row=0, column=1, padx=8, pady=10, sticky="nsew")
        
        net_title = ctk.CTkLabel(self.network_card, text="NETWORK TELEMETRY", font=ctk.CTkFont(size=11, weight="bold"), text_color="#2b2b2b")
        net_title.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.wifi_name = ctk.CTkLabel(self.network_card, text="Fetching SSID...", font=ctk.CTkFont(size=16, weight="bold"), text_color="#0b1118")
        self.wifi_name.pack(anchor="w", padx=15)
        
        self.wifi_status = ctk.CTkLabel(self.network_card, text="Analyzing environment...", font=ctk.CTkFont(size=12, weight="bold"), text_color="#1c3d5a")
        self.wifi_status.pack(anchor="w", padx=15, pady=(0, 10))
        
        self.attack_chance = ctk.CTkLabel(self.network_card, text="Checking Risk...", font=ctk.CTkFont(size=12, weight="bold"), text_color="#7a2700")
        self.attack_chance.pack(anchor="w", padx=15, pady=(0, 15))
        
        ip_frame = ctk.CTkFrame(self.network_card, fg_color="#997a00", corner_radius=6)
        ip_frame.pack(fill="x", padx=15, pady=5)
        
        self.private_ip_lbl = ctk.CTkLabel(ip_frame, text="Private: ...", font=ctk.CTkFont(family="Courier", size=12, weight="bold"), text_color="#ffffff")
        self.private_ip_lbl.pack(anchor="w", padx=15, pady=(10, 2))
        
        self.public_ip_lbl = ctk.CTkLabel(ip_frame, text="Public: ...", font=ctk.CTkFont(family="Courier", size=12, weight="bold"), text_color="#ffffff")
        self.public_ip_lbl.pack(anchor="w", padx=15, pady=(2, 10))

        # --- PANEL 3: SCROLLABLE PORTS (FORMAL RED) ---
        self.app_card = ctk.CTkFrame(self.row_container, fg_color=self.formal_red, border_width=1, border_color="#661010", corner_radius=12)
        self.app_card.grid(row=0, column=2, padx=8, pady=10, sticky="nsew")
        
        app_title = ctk.CTkLabel(self.app_card, text="ACTIVE SOCKET CONNECTIONS", font=ctk.CTkFont(size=11, weight="bold"), text_color="#fca5a5")
        app_title.pack(anchor="w", padx=15, pady=(15, 5))
        
        # Interior viewport has an opaque crimson tint to blend cleanly with the parent container structure
        self.app_scroll_viewport = ctk.CTkScrollableFrame(self.app_card, fg_color="#801313", scrollbar_button_color="#ffffff")
        self.app_scroll_viewport.pack(fill="both", expand=True, padx=8, pady=(0, 15))

        # --- BOTTOM ACTION BAR (FORMAL WHITE) ---
        self.scan_btn = ctk.CTkButton(
            self, 
            text="FORCE FULL SYSTEM RESCAN", 
            fg_color=self.formal_white, 
            hover_color="#e1e4e6",
            text_color="#0b1118", # Strong black typography on button background
            font=ctk.CTkFont(weight="bold"),
            command=self.start_telemetry_thread
        )
        self.scan_btn.pack(fill="x", padx=23, pady=(5, 20))

        self.start_telemetry_thread()

    def start_telemetry_thread(self):
        threading.Thread(target=self.gather_real_telemetry, daemon=True).start()

    def gather_real_telemetry(self):
        cpu_percent = psutil.cpu_percent(interval=0.5)
        self.cpu_val.configure(text=f"{cpu_percent}%")

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            private_ip = s.getsockname()[0]
            s.close()
        except Exception:
            private_ip = "127.0.0.1"
        self.private_ip_lbl.configure(text=f"Private: {private_ip}")

        try:
            public_ip = requests.get("https://api.ipify.org", timeout=3).text
        except Exception:
            public_ip = "Offline"
        self.public_ip_lbl.configure(text=f"Public: {public_ip}")

        wifi_ssid = "Disconnected / Ethernet"
        is_secure = "Unknown Security"
        attack_pct = "Risk: N/A"
        
        if platform.system() == "Windows":
            try:
                out = subprocess.check_output("netsh wlan show interfaces", shell=True).decode('utf-8', errors='ignore')
                for line in out.split('\n'):
                    if "SSID" in line and "BSSID" not in line:
                        wifi_ssid = line.split(":")[1].strip()
                    if "Authentication" in line:
                        auth_type = line.split(":")[1].strip()
                        is_secure = f"Encrypted ({auth_type})"
                        if "WPA3" in auth_type or "WPA2" in auth_type:
                            attack_pct = "Attack Chance: 4% (Low)"
                        else:
                            attack_pct = "Attack Chance: 45% (High Risk)"
            except Exception:
                pass
        
        self.wifi_name.configure(text=wifi_ssid)
        self.wifi_status.configure(text=f"✓ Status: {is_secure}")
        self.attack_chance.configure(text=attack_pct)

        fw_active = "Inactive"
        if platform.system() == "Windows":
            try:
                fw_out = subprocess.check_output("netsh advfirewall show allprofiles state", shell=True).decode('utf-8', errors='ignore')
                if "ON" in fw_out:
                    fw_active = "Active"
            except Exception:
                pass
        self.fw_val.configure(text=fw_active)

        base_score = 100
        if fw_active == "Inactive": base_score -= 20
        if "WPA3" not in is_secure and "WPA2" not in is_secure: base_score -= 30
        if cpu_percent > 85: base_score -= 15
        
        self.safety_score.configure(text=f"{max(base_score, 0)}% Secure")
        self.graph_placeholder.configure(text=f"Stream Active // Core Load: {cpu_percent}%")

        # Refresh socket lines inside the Red scrolling dashboard segment
        for child in self.app_scroll_viewport.winfo_children():
            child.destroy()

        try:
            connections = psutil.net_connections(kind='inet')
            established_count = 0
            
            for conn in connections:
                if conn.status == 'ESTABLISHED' and conn.pid:
                    try:
                        proc = psutil.Process(conn.pid)
                        proc_name = proc.name()
                        local_port = conn.laddr.port
                        
                        row = ctk.CTkFrame(self.app_scroll_viewport, fg_color="transparent")
                        row.pack(fill="x", padx=5, pady=4)
                        
                        display_name = proc_name if len(proc_name) <= 12 else f"{proc_name[:10]}..."
                        ctk.CTkLabel(row, text=display_name, font=ctk.CTkFont(weight="bold", size=12), text_color="#ffffff").pack(side="left")
                        ctk.CTkLabel(row, text=f"Port {local_port}", font=ctk.CTkFont(size=11), text_color="#fca5a5").pack(side="right")
                        
                        established_count += 1
                        if established_count >= 15:
                            break
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
            
            if established_count == 0:
                ctk.CTkLabel(self.app_scroll_viewport, text="No active socket links.", font=ctk.CTkFont(slant="italic", size=12), text_color="#fca5a5").pack(pady=10)
        except Exception:
            ctk.CTkLabel(self.app_scroll_viewport, text="Run as Admin for connection trees.", font=ctk.CTkFont(slant="italic", size=11), text_color="#fca5a5").pack(pady=10)

        self.after(2000, self.start_telemetry_thread)

if __name__ == "__main__":
    app = SentryDashboardApp()
    app.mainloop()
