#!/usr/bin/env python3
"""
Hybrid GUI + Console Script
This script creates both a GUI window AND prints to console,
so you can test console window management.
"""

from tkinter import Tk, Label, Button, Entry, Text, Scrollbar
import threading
import time
import sys
import os

def console_worker():
    """Function that runs in background and prints to console."""
    counter = 0
    while True:
        counter += 1
        print(f"[{time.strftime('%H:%M:%S')}] Console output #{counter} - This appears in console window")
        print(f"    → Script is running with PID: {os.getpid()}")
        time.sleep(5)  # Print every 5 seconds

def main():
    # Print initial console messages
    print("=" * 60)
    print("  HYBRID GUI + CONSOLE TEST SCRIPT")
    print("=" * 60)
    print(f"Process ID: {os.getpid()}")
    print(f"This script creates BOTH a GUI window AND console output")
    print(f"You can test hiding this console window with CodePulse Monitor")
    print("=" * 60)
    print()
    
    # Start background console output thread
    console_thread = threading.Thread(target=console_worker, daemon=True)
    console_thread.start()
    
    # Create the GUI window
    root = Tk()
    root.title("GUI + Console Test - PID: " + str(os.getpid()))
    root.geometry("400x300")
    
    # GUI Components
    Label(root, text="Hybrid GUI + Console Script", font=("Helvetica", 14, "bold")).pack(pady=10)
    Label(root, text=f"Process ID: {os.getpid()}", font=("Helvetica", 10)).pack(pady=5)
    Label(root, text="Check console window for output!", font=("Helvetica", 10)).pack(pady=5)
    
    # Entry and button for GUI interaction
    entry = Entry(root, font=("Helvetica", 12), width=30)
    entry.pack(pady=5)
    entry.insert(0, "Type something here...")
    
    def on_button_click():
        text = entry.get()
        print(f"[GUI] User entered: '{text}'")  # This goes to console
        status_label.config(text=f"Last input: {text}")
    
    Button(root, text="Send to Console", command=on_button_click).pack(pady=5)
    
    status_label = Label(root, text="Status: Ready", font=("Helvetica", 9))
    status_label.pack(pady=5)
    
    # Console output display in GUI
    Label(root, text="Recent Console Output:", font=("Helvetica", 10)).pack(pady=(10,5))
    
    console_display = Text(root, height=8, width=50, font=("Consolas", 8))
    scrollbar = Scrollbar(root, command=console_display.yview)
    console_display.config(yscrollcommand=scrollbar.set)
    
    console_display.pack(side="left", fill="both", expand=True, padx=(10,0), pady=5)
    scrollbar.pack(side="right", fill="y", pady=5, padx=(0,10))
    
    # Update console display periodically
    def update_console_display():
        current_time = time.strftime('%H:%M:%S')
        console_display.insert("end", f"[{current_time}] GUI refresh - Console window should be visible\n")
        console_display.see("end")
        root.after(10000, update_console_display)  # Update every 10 seconds
    
    # Start console display updates
    root.after(1000, update_console_display)
    
    # Quit button
    Button(root, text="Quit", command=root.quit, bg="red", fg="white").pack(pady=10)
    
    print(f"[GUI] Starting GUI event loop...")
    print(f"[GUI] Try hiding this console window using CodePulse Monitor!")
    print()
    
    # Start the GUI event loop
    root.mainloop()
    
    print(f"[GUI] GUI closed, script ending...")

if __name__ == "__main__":
    main()
