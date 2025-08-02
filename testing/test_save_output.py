#!/usr/bin/env python3
"""
Test Save Output Button
Quick test to verify the save output functionality works.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import datetime

def test_save_output():
    """Test the save output functionality."""
    try:
        print("Testing save output...")
        
        filename = filedialog.asksaveasfilename(
            title="Save Output Test",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"test_output_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        
        if filename:
            try:
                test_content = f"""Test Output Content
Generated at: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
This is a test of the save output functionality.

[14:35:22] [INFO] Test message 1
[14:35:23] [WARNING] Test warning message
[14:35:24] [ERROR] Test error message
[14:35:25] [INFO] Save output test completed
"""
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(test_content)
                print(f"✅ Output saved to: {filename}")
                messagebox.showinfo("Success", f"Test output saved successfully to:\n{filename}")
            except Exception as e:
                error_msg = f"❌ Failed to save: {str(e)}"
                print(error_msg)
                messagebox.showerror("Error", error_msg)
        else:
            print("Save cancelled by user")
    except Exception as e:
        error_msg = f"❌ Error in test: {str(e)}"
        print(error_msg)
        messagebox.showerror("Error", error_msg)

def main():
    root = tk.Tk()
    root.title("Save Output Test")
    root.geometry("300x150")
    
    ttk.Label(root, text="Save Output Functionality Test", font=('Arial', 12, 'bold')).pack(pady=20)
    
    ttk.Button(root, text="Test Save Output", command=test_save_output).pack(pady=10)
    ttk.Button(root, text="Close", command=root.quit).pack(pady=5)
    
    root.mainloop()

if __name__ == "__main__":
    main()
