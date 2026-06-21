# Sentry_Monitor

# Sentry // Active Device & Network Monitor

Sentry is a lightweight, real-time cyber telemetry dashboard built entirely in Python using **CustomTkinter**. Designed with a widescreen 16:9 widescreen layout, it directly queries internal operating system interfaces and network stacks to provide immediate, scannable endpoint security diagnostics.

## 🚀 Features

- **Side-by-Side Widescreen HUD:** Maps hardware loads and network parameters concurrently across a clean grid.
- **Live Outbound Socket Audit:** Tracks active `ESTABLISHED` internet transport channels, capturing matching Process IDs (PIDs) and port bindings in real-time.
- **Dynamic Threat Profiling:** Automatically runs a local security index assessment based on active Windows Firewall flags and Wi-Fi auth encryption protocols (WPA2/WPA3).
- **Multi-Threaded Engine:** Isolates active system tracking routines to independent background workers, ensuring a stutter-free 60FPS UI response.

## 📦 Core Dependencies
- **UI Engine:** CustomTkinter / Tkinter Core
- **Telemetry Hooks:** `psutil`, `socket`, `subprocess`, `requests`

## ⚙️ Installation & Usage

1. Clone this repository to your machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/sentry-monitor.git](https://github.com/YOUR_USERNAME/sentry-monitor.git)
   cd sentry-monitor
