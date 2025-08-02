"""
Theme Manager Module

Advanced theme management system with dark mode support.
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, Any, Optional
import json
import os

from utils.logger import get_logger

logger = get_logger(__name__)

class ThemeManager:
    """Advanced theme management system."""
    
    # Theme definitions
    THEMES = {
        'light': {
            'bg': '#ffffff',
            'fg': '#000000',
            'select_bg': '#0078d4',
            'select_fg': '#ffffff',
            'entry_bg': '#ffffff',
            'entry_fg': '#000000',
            'button_bg': '#f0f0f0',
            'button_fg': '#000000',
            'text_bg': '#ffffff',
            'text_fg': '#000000',
            'treeview_bg': '#ffffff',
            'treeview_fg': '#000000',
            'treeview_select': '#0078d4',
            'menu_bg': '#f0f0f0',
            'menu_fg': '#000000',
            'status_bg': '#f0f0f0',
            'status_fg': '#000000',
            'error_fg': '#d13438',
            'warning_fg': '#ff8c00',
            'success_fg': '#107c10',
            'accent': '#0078d4',
            'border': '#d1d1d1'
        },
        'dark': {
            'bg': '#1e1e1e',
            'fg': '#ffffff',
            'select_bg': '#0e639c',
            'select_fg': '#ffffff',
            'entry_bg': '#2d2d30',
            'entry_fg': '#ffffff',
            'button_bg': '#3c3c3c',
            'button_fg': '#ffffff',
            'text_bg': '#1e1e1e',
            'text_fg': '#ffffff',
            'treeview_bg': '#252526',
            'treeview_fg': '#cccccc',
            'treeview_select': '#094771',
            'menu_bg': '#2d2d30',
            'menu_fg': '#ffffff',
            'status_bg': '#007acc',
            'status_fg': '#ffffff',
            'error_fg': '#f14c4c',
            'warning_fg': '#ffcc02',
            'success_fg': '#89d185',
            'accent': '#007acc',
            'border': '#464647'
        },
        'auto': {
            # Will be determined based on system preference
        }
    }
    
    def __init__(self):
        """Initialize theme manager."""
        self.current_theme = 'light'
        self.theme_change_callbacks = []
        self._custom_themes = {}
        self._load_custom_themes()
        
    def _load_custom_themes(self):
        """Load custom themes from file."""
        try:
            themes_file = os.path.join(os.path.dirname(__file__), '..', '..', 'config', 'themes.json')
            if os.path.exists(themes_file):
                with open(themes_file, 'r') as f:
                    self._custom_themes = json.load(f)
                logger.info(f"Loaded {len(self._custom_themes)} custom themes")
        except Exception as e:
            logger.warning(f"Failed to load custom themes: {e}")
    
    def save_custom_themes(self):
        """Save custom themes to file."""
        try:
            themes_file = os.path.join(os.path.dirname(__file__), '..', '..', 'config', 'themes.json')
            os.makedirs(os.path.dirname(themes_file), exist_ok=True)
            with open(themes_file, 'w') as f:
                json.dump(self._custom_themes, f, indent=2)
            logger.info("Custom themes saved")
        except Exception as e:
            logger.error(f"Failed to save custom themes: {e}")
    
    def get_available_themes(self) -> list:
        """Get list of available themes."""
        themes = list(self.THEMES.keys())
        themes.extend(self._custom_themes.keys())
        return themes
    
    def set_theme(self, theme_name: str):
        """Set the current theme."""
        if theme_name == 'auto':
            theme_name = self._detect_system_theme()
        
        if theme_name not in self.get_available_themes():
            logger.warning(f"Theme '{theme_name}' not found, using light theme")
            theme_name = 'light'
        
        self.current_theme = theme_name
        self._notify_theme_change()
        logger.info(f"Theme changed to: {theme_name}")
    
    def _detect_system_theme(self) -> str:
        """Detect system theme preference."""
        try:
            import winreg
            registry = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
            key = winreg.OpenKey(registry, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize")
            value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
            winreg.CloseKey(key)
            return 'light' if value else 'dark'
        except Exception:
            return 'light'  # Default fallback
    
    def get_theme_colors(self, theme_name: Optional[str] = None) -> Dict[str, str]:
        """Get color scheme for specified theme."""
        if theme_name is None:
            theme_name = self.current_theme
        
        if theme_name in self.THEMES:
            return self.THEMES[theme_name].copy()
        elif theme_name in self._custom_themes:
            return self._custom_themes[theme_name].copy()
        else:
            return self.THEMES['light'].copy()
    
    def apply_theme_to_widget(self, widget, widget_type: str = 'default'):
        """Apply current theme to a specific widget."""
        colors = self.get_theme_colors()
        
        try:
            if isinstance(widget, tk.Tk) or isinstance(widget, tk.Toplevel):
                widget.configure(bg=colors['bg'])
            elif isinstance(widget, ttk.Widget):
                self._apply_ttk_theme(widget, colors)
            elif isinstance(widget, tk.Text):
                widget.configure(
                    bg=colors['text_bg'],
                    fg=colors['text_fg'],
                    insertbackground=colors['fg'],
                    selectbackground=colors['select_bg'],
                    selectforeground=colors['select_fg']
                )
            elif isinstance(widget, tk.Listbox):
                widget.configure(
                    bg=colors['text_bg'],
                    fg=colors['text_fg'],
                    selectbackground=colors['select_bg'],
                    selectforeground=colors['select_fg']
                )
            elif isinstance(widget, (tk.Entry, tk.Spinbox)):
                widget.configure(
                    bg=colors['entry_bg'],
                    fg=colors['entry_fg'],
                    insertbackground=colors['fg'],
                    selectbackground=colors['select_bg'],
                    selectforeground=colors['select_fg']
                )
            elif isinstance(widget, tk.Button):
                widget.configure(
                    bg=colors['button_bg'],
                    fg=colors['button_fg'],
                    activebackground=colors['select_bg'],
                    activeforeground=colors['select_fg']
                )
            else:
                # Generic widget
                try:
                    widget.configure(bg=colors['bg'], fg=colors['fg'])
                except tk.TclError:
                    pass  # Widget doesn't support these options
                    
        except Exception as e:
            logger.debug(f"Failed to apply theme to widget: {e}")
    
    def _apply_ttk_theme(self, widget, colors):
        """Apply theme to TTK widgets using styles."""
        style = ttk.Style()
        
        # Configure main TTK theme
        style.theme_use('clam')  # Base theme that works well with customization
        
        # Configure styles for different widget types
        style.configure('TLabel', background=colors['bg'], foreground=colors['fg'])
        style.configure('TButton', background=colors['button_bg'], foreground=colors['button_fg'])
        style.configure('TEntry', fieldbackground=colors['entry_bg'], foreground=colors['entry_fg'])
        style.configure('TFrame', background=colors['bg'])
        style.configure('TNotebook', background=colors['bg'])
        style.configure('TNotebook.Tab', background=colors['button_bg'], foreground=colors['button_fg'])
        
        # Treeview styling
        style.configure('Treeview', 
                       background=colors['treeview_bg'],
                       foreground=colors['treeview_fg'],
                       fieldbackground=colors['treeview_bg'])
        style.map('Treeview', 
                 background=[('selected', colors['treeview_select'])],
                 foreground=[('selected', colors['select_fg'])])
    
    def apply_theme_recursively(self, widget):
        """Apply theme to widget and all its children."""
        self.apply_theme_to_widget(widget)
        
        # Apply to all children
        try:
            for child in widget.winfo_children():
                self.apply_theme_recursively(child)
        except Exception as e:
            logger.debug(f"Error applying theme recursively: {e}")
    
    def register_theme_change_callback(self, callback):
        """Register a callback for theme changes."""
        self.theme_change_callbacks.append(callback)
    
    def _notify_theme_change(self):
        """Notify all registered callbacks of theme change."""
        for callback in self.theme_change_callbacks:
            try:
                callback(self.current_theme)
            except Exception as e:
                logger.error(f"Error in theme change callback: {e}")
    
    def create_custom_theme(self, name: str, base_theme: str = 'light', modifications: Dict[str, str] = None):
        """Create a custom theme based on an existing theme."""
        if base_theme not in self.THEMES:
            raise ValueError(f"Base theme '{base_theme}' not found")
        
        # Start with base theme
        custom_theme = self.THEMES[base_theme].copy()
        
        # Apply modifications
        if modifications:
            custom_theme.update(modifications)
        
        self._custom_themes[name] = custom_theme
        self.save_custom_themes()
        logger.info(f"Created custom theme: {name}")
    
    def get_syntax_colors(self) -> Dict[str, str]:
        """Get syntax highlighting colors for current theme."""
        colors = self.get_theme_colors()
        
        if self.current_theme == 'dark':
            return {
                'keyword': '#569cd6',      # Blue
                'string': '#ce9178',       # Orange
                'comment': '#6a9955',      # Green
                'number': '#b5cea8',       # Light green
                'operator': '#d4d4d4',     # Light gray
                'function': '#dcdcaa',     # Yellow
                'class': '#4ec9b0',        # Cyan
                'error': colors['error_fg'],
                'warning': colors['warning_fg'],
                'success': colors['success_fg']
            }
        else:
            return {
                'keyword': '#0000ff',      # Blue
                'string': '#a31515',       # Red
                'comment': '#008000',      # Green
                'number': '#098658',       # Dark green
                'operator': '#000000',     # Black
                'function': '#795e26',     # Brown
                'class': '#267f99',        # Teal
                'error': colors['error_fg'],
                'warning': colors['warning_fg'],
                'success': colors['success_fg']
            }

# Global theme manager instance
_theme_manager = None

def get_theme_manager() -> ThemeManager:
    """Get the global theme manager instance."""
    global _theme_manager
    if _theme_manager is None:
        _theme_manager = ThemeManager()
    return _theme_manager
