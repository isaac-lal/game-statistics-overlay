import psutil, time, tkinter as tk
from pynvml import nvmlInit, nvmlDeviceGetHandleByIndex, nvmlDeviceGetUtilizationRates

nvmlInit()
gpu_handle = nvmlDeviceGetHandleByIndex(0)

last_time = time.time()
fps = 0

def update_stats():
  global last_time, fps
  current_time = time.time()
  fps = round(1 / (current_time - last_time))
  last_time = current_time

  cpu = psutil.cpu_percent()
  ram_used = psutil.virtual_memory().used // (1024 * 1024)
  gpu = nvmlDeviceGetUtilizationRates(gpu_handle).gpu

  stats = f"CPU: {cpu}%\nGPU: {gpu}%\nRAM: {ram_used} MB\nFPS: {fps}"
  label.config(text=stats)

  root.after(1000 // 60, update_stats)

  root = tk.Tk()
  root.overrideredirect(True)
  root.attributes("-topmost", True)
  root.attributes("-alpha", 0.7)
  root.configure(bg='black')
  root.geometry("180x80+50+50")

  label = tk.Label(root, font=("Consolas", 12), fg="white", bg="black", justify="left")
  label.pack()

  update_stats()
  root.mainloop()