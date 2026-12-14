import tkinter as tk
from tkinter import ttk, messagebox
import minecraft_launcher_lib
import subprocess
import threading

minecraft_dir = minecraft_launcher_lib.utils.get_minecraft_directory()

def get_all_versions():
    try:
        versions = minecraft_launcher_lib.utils.get_version_list()
        return [v["id"] for v in versions if v["type"] == "release"]
    except:
        return ["1.21.4", "1.20.1", "1.16.5", "1.12.2", "1.8.9"]

def launch_game():
    username = name_entry.get().strip()
    version = version_combo.get()
    loader = loader_combo.get()
    
    if not username:
        messagebox.showerror("خطأ", "يرجى كتابة اسم اللاعب (حساب أوفلاين)")
        return

    play_btn.config(state="disabled", text="جاري التحميل...")
    status_label.config(text="جاري تحميل وتجهيز الإصدار...")

    def run():
        try:
            target_version = version
            if "Fabric" in loader:
                minecraft_launcher_lib.fabric.install_fabric(version, minecraft_dir)
                installed = minecraft_launcher_lib.utils.get_installed_versions(minecraft_dir)
                for v in installed:
                    if "fabric" in v["id"] and version in v["id"]:
                        target_version = v["id"]
                        break
            else:
                minecraft_launcher_lib.install.install_minecraft_version(version, minecraft_dir)

            options = {
                "username": username,
                "uuid": "00000000-0000-0000-0000-000000000000",
                "token": ""
            }
            
            status_label.config(text="جاري تشغيل ماين كرافت...")
            cmd = minecraft_launcher_lib.command.get_minecraft_command(target_version, minecraft_dir, options)
            subprocess.Popen(cmd)
            status_label.config(text="تم تشغيل اللعبة بنجاح!")
        except Exception as e:
            messagebox.showerror("خطأ", str(e))
            status_label.config(text="حدث خطأ أثناء التحميل")
        finally:
            play_btn.config(state="normal", text="PLAY (العب الآن)")

    threading.Thread(target=run, daemon=True).start()

root = tk.Tk()
root.title("Bertois Launcher - All Versions & Offline")
root.geometry("460x360")
root.configure(bg="#181825")

tk.Label(root, text="BERTOIS LAUNCHER", font=("Arial", 20, "bold"), fg="#a6e3a1", bg="#181825").pack(pady=15)

tk.Label(root, text="اسم اللاعب (حساب أوفلاين):", fg="white", bg="#181825", font=("Arial", 10)).pack()
name_entry = tk.Entry(root, font=("Arial", 12), justify="center", width=25)
name_entry.insert(0, "Player")
name_entry.pack(pady=5)

tk.Label(root, text="اختر الإصدار (جميع الإصدارات):", fg="white", bg="#181825", font=("Arial", 10)).pack()
version_combo = ttk.Combobox(root, values=get_all_versions(), state="readonly", font=("Arial", 11), width=23)
version_combo.set("1.20.1")
version_combo.pack(pady=5)

tk.Label(root, text="نوع المشغل (المودات):", fg="white", bg="#181825", font=("Arial", 10)).pack()
loader_combo = ttk.Combobox(root, values=["Vanilla (عادي)", "Fabric (مودات)"], state="readonly", font=("Arial", 11), width=23)
loader_combo.set("Vanilla (عادي)")
loader_combo.pack(pady=5)

play_btn = tk.Button(root, text="PLAY (العب الآن)", font=("Arial", 13, "bold"), bg="#89b4fa", fg="#11111b", command=launch_game, width=22, cursor="hand2")
play_btn.pack(pady=20)

status_label = tk.Label(root, text="جاهز للعب", fg="#cdd6f4", bg="#181825", font=("Arial", 10))
status_label.pack()

root.mainloop()
  
