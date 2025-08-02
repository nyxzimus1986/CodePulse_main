"""
Script Profiles Module

Advanced script profile management system with templates and inheritance.
"""

import json
import os
import shutil
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict, field
from pathlib import Path

from utils.logger import get_logger

logger = get_logger(__name__)

@dataclass
class ScriptProfile:
    """Script profile configuration."""
    name: str
    description: str = ""
    script_path: str = ""
    working_directory: str = ""
    arguments: List[str] = field(default_factory=list)
    environment_vars: Dict[str, str] = field(default_factory=dict)
    python_interpreter: str = "python"
    console_mode: str = "hidden"  # hidden, visible, minimized
    restart_on_change: bool = True
    file_patterns: List[str] = field(default_factory=lambda: ["*.py"])
    ignore_patterns: List[str] = field(default_factory=lambda: ["__pycache__", "*.pyc"])
    restart_delay: float = 0.5
    max_restarts: int = 10
    restart_window: int = 60  # seconds
    auto_install_deps: bool = False
    requirements_file: str = ""
    pre_run_commands: List[str] = field(default_factory=list)
    post_run_commands: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    created_date: str = field(default_factory=lambda: datetime.now().isoformat())
    last_used: str = field(default_factory=lambda: datetime.now().isoformat())
    use_count: int = 0
    parent_profile: str = ""  # For inheritance
    is_template: bool = False
    custom_settings: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert profile to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ScriptProfile':
        """Create profile from dictionary."""
        return cls(**data)

class ProfileManager:
    """Advanced script profile management system."""
    
    BUILTIN_TEMPLATES = {
        'python_basic': {
            'name': 'Python Basic',
            'description': 'Basic Python script profile',
            'python_interpreter': 'python',
            'file_patterns': ['*.py'],
            'ignore_patterns': ['__pycache__', '*.pyc', '.git'],
            'restart_on_change': True,
            'console_mode': 'hidden',
            'is_template': True,
            'tags': ['python', 'basic']
        },
        'python_web': {
            'name': 'Python Web App',
            'description': 'Python web application profile (Flask/Django)',
            'python_interpreter': 'python',
            'file_patterns': ['*.py', '*.html', '*.css', '*.js'],
            'ignore_patterns': ['__pycache__', '*.pyc', '.git', 'node_modules', 'static'],
            'restart_on_change': True,
            'console_mode': 'visible',
            'restart_delay': 1.0,
            'environment_vars': {
                'FLASK_ENV': 'development',
                'DJANGO_DEBUG': 'True'
            },
            'is_template': True,
            'tags': ['python', 'web', 'flask', 'django']
        },
        'python_ml': {
            'name': 'Python ML/Data Science',
            'description': 'Machine Learning and Data Science profile',
            'python_interpreter': 'python',
            'file_patterns': ['*.py', '*.ipynb', '*.csv', '*.json'],
            'ignore_patterns': ['__pycache__', '*.pyc', '.git', 'data', 'models'],
            'restart_on_change': False,  # Manual restart for ML scripts
            'console_mode': 'visible',
            'max_restarts': 3,
            'auto_install_deps': True,
            'is_template': True,
            'tags': ['python', 'ml', 'data-science', 'jupyter']
        },
        'nodejs_basic': {
            'name': 'Node.js Basic',
            'description': 'Basic Node.js application profile',
            'python_interpreter': 'node',
            'file_patterns': ['*.js', '*.json'],
            'ignore_patterns': ['node_modules', '.git', 'dist', 'build'],
            'restart_on_change': True,
            'console_mode': 'hidden',
            'is_template': True,
            'tags': ['nodejs', 'javascript', 'basic']
        },
        'nodejs_web': {
            'name': 'Node.js Web App',
            'description': 'Node.js web application profile (Express/React)',
            'python_interpreter': 'node',
            'file_patterns': ['*.js', '*.jsx', '*.ts', '*.tsx', '*.css', '*.html'],
            'ignore_patterns': ['node_modules', '.git', 'dist', 'build', 'coverage'],
            'restart_on_change': True,
            'console_mode': 'visible',
            'restart_delay': 2.0,
            'environment_vars': {
                'NODE_ENV': 'development'
            },
            'is_template': True,
            'tags': ['nodejs', 'web', 'express', 'react']
        }
    }
    
    def __init__(self, profiles_dir: str = None):
        """Initialize profile manager."""
        if profiles_dir is None:
            profiles_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'config', 'profiles')
        
        self.profiles_dir = Path(profiles_dir)
        self.profiles_dir.mkdir(parents=True, exist_ok=True)
        
        self.profiles: Dict[str, ScriptProfile] = {}
        self.load_profiles()
        self._ensure_builtin_templates()
    
    def _ensure_builtin_templates(self):
        """Ensure builtin templates exist."""
        for template_id, template_data in self.BUILTIN_TEMPLATES.items():
            if template_id not in self.profiles:
                profile = ScriptProfile(**template_data)
                self.profiles[template_id] = profile
                self.save_profile(template_id)
                logger.info(f"Created builtin template: {template_id}")
    
    def load_profiles(self):
        """Load all profiles from disk."""
        self.profiles.clear()
        
        for profile_file in self.profiles_dir.glob('*.json'):
            try:
                with open(profile_file, 'r') as f:
                    data = json.load(f)
                
                profile = ScriptProfile.from_dict(data)
                profile_id = profile_file.stem
                self.profiles[profile_id] = profile
                
                logger.debug(f"Loaded profile: {profile_id}")
                
            except Exception as e:
                logger.error(f"Failed to load profile {profile_file}: {e}")
    
    def save_profile(self, profile_id: str):
        """Save a profile to disk."""
        if profile_id not in self.profiles:
            raise ValueError(f"Profile '{profile_id}' not found")
        
        profile = self.profiles[profile_id]
        profile_file = self.profiles_dir / f"{profile_id}.json"
        
        try:
            with open(profile_file, 'w') as f:
                json.dump(profile.to_dict(), f, indent=2)
            
            logger.debug(f"Saved profile: {profile_id}")
            
        except Exception as e:
            logger.error(f"Failed to save profile {profile_id}: {e}")
            raise
    
    def create_profile(self, profile_id: str, profile_data: Dict[str, Any], 
                      parent_profile: str = None) -> ScriptProfile:
        """Create a new profile."""
        if profile_id in self.profiles:
            raise ValueError(f"Profile '{profile_id}' already exists")
        
        # Handle inheritance
        if parent_profile and parent_profile in self.profiles:
            parent = self.profiles[parent_profile]
            # Start with parent profile data
            base_data = parent.to_dict()
            # Remove profile-specific fields
            for field in ['name', 'created_date', 'last_used', 'use_count']:
                base_data.pop(field, None)
            # Update with new data
            base_data.update(profile_data)
            base_data['parent_profile'] = parent_profile
            profile_data = base_data
        
        profile = ScriptProfile.from_dict(profile_data)
        self.profiles[profile_id] = profile
        self.save_profile(profile_id)
        
        logger.info(f"Created profile: {profile_id}")
        return profile
    
    def update_profile(self, profile_id: str, updates: Dict[str, Any]):
        """Update an existing profile."""
        if profile_id not in self.profiles:
            raise ValueError(f"Profile '{profile_id}' not found")
        
        profile = self.profiles[profile_id]
        profile_dict = profile.to_dict()
        profile_dict.update(updates)
        
        self.profiles[profile_id] = ScriptProfile.from_dict(profile_dict)
        self.save_profile(profile_id)
        
        logger.info(f"Updated profile: {profile_id}")
    
    def delete_profile(self, profile_id: str):
        """Delete a profile."""
        if profile_id not in self.profiles:
            raise ValueError(f"Profile '{profile_id}' not found")
        
        profile = self.profiles[profile_id]
        if profile.is_template and profile_id in self.BUILTIN_TEMPLATES:
            raise ValueError(f"Cannot delete builtin template: {profile_id}")
        
        del self.profiles[profile_id]
        
        profile_file = self.profiles_dir / f"{profile_id}.json"
        if profile_file.exists():
            profile_file.unlink()
        
        logger.info(f"Deleted profile: {profile_id}")
    
    def duplicate_profile(self, source_id: str, new_id: str, new_name: str = None) -> ScriptProfile:
        """Duplicate an existing profile."""
        if source_id not in self.profiles:
            raise ValueError(f"Source profile '{source_id}' not found")
        
        if new_id in self.profiles:
            raise ValueError(f"Target profile '{new_id}' already exists")
        
        source_profile = self.profiles[source_id]
        profile_data = source_profile.to_dict()
        
        # Update profile-specific fields
        profile_data['name'] = new_name or f"{source_profile.name} (Copy)"
        profile_data['created_date'] = datetime.now().isoformat()
        profile_data['last_used'] = datetime.now().isoformat()
        profile_data['use_count'] = 0
        profile_data['is_template'] = False
        
        return self.create_profile(new_id, profile_data)
    
    def create_from_template(self, template_id: str, new_id: str, 
                           overrides: Dict[str, Any] = None) -> ScriptProfile:
        """Create a profile from a template."""
        if template_id not in self.profiles:
            raise ValueError(f"Template '{template_id}' not found")
        
        template = self.profiles[template_id]
        if not template.is_template:
            logger.warning(f"Profile '{template_id}' is not marked as a template")
        
        profile_data = template.to_dict()
        profile_data['is_template'] = False
        profile_data['parent_profile'] = template_id
        profile_data['created_date'] = datetime.now().isoformat()
        profile_data['last_used'] = datetime.now().isoformat()
        profile_data['use_count'] = 0
        
        if overrides:
            profile_data.update(overrides)
        
        return self.create_profile(new_id, profile_data)
    
    def get_profile(self, profile_id: str) -> Optional[ScriptProfile]:
        """Get a profile by ID."""
        return self.profiles.get(profile_id)
    
    def list_profiles(self, include_templates: bool = True, 
                     tags: List[str] = None) -> List[Tuple[str, ScriptProfile]]:
        """List all profiles with optional filtering."""
        profiles = []
        
        for profile_id, profile in self.profiles.items():
            # Filter templates
            if not include_templates and profile.is_template:
                continue
            
            # Filter by tags
            if tags:
                if not any(tag in profile.tags for tag in tags):
                    continue
            
            profiles.append((profile_id, profile))
        
        # Sort by last used, then by name
        profiles.sort(key=lambda x: (x[1].last_used, x[1].name), reverse=True)
        return profiles
    
    def get_templates(self) -> List[Tuple[str, ScriptProfile]]:
        """Get all template profiles."""
        return [(pid, profile) for pid, profile in self.profiles.items() 
                if profile.is_template]
    
    def get_recent_profiles(self, limit: int = 5) -> List[Tuple[str, ScriptProfile]]:
        """Get recently used profiles."""
        profiles = [(pid, profile) for pid, profile in self.profiles.items() 
                   if not profile.is_template]
        profiles.sort(key=lambda x: x[1].last_used, reverse=True)
        return profiles[:limit]
    
    def get_popular_profiles(self, limit: int = 5) -> List[Tuple[str, ScriptProfile]]:
        """Get most used profiles."""
        profiles = [(pid, profile) for pid, profile in self.profiles.items() 
                   if not profile.is_template]
        profiles.sort(key=lambda x: x[1].use_count, reverse=True)
        return profiles[:limit]
    
    def record_profile_use(self, profile_id: str):
        """Record that a profile was used."""
        if profile_id in self.profiles:
            profile = self.profiles[profile_id]
            profile.last_used = datetime.now().isoformat()
            profile.use_count += 1
            self.save_profile(profile_id)
    
    def search_profiles(self, query: str) -> List[Tuple[str, ScriptProfile]]:
        """Search profiles by name, description, or tags."""
        query = query.lower()
        results = []
        
        for profile_id, profile in self.profiles.items():
            if (query in profile.name.lower() or 
                query in profile.description.lower() or
                any(query in tag.lower() for tag in profile.tags)):
                results.append((profile_id, profile))
        
        return results
    
    def export_profile(self, profile_id: str, filepath: str):
        """Export a profile to a file."""
        if profile_id not in self.profiles:
            raise ValueError(f"Profile '{profile_id}' not found")
        
        profile = self.profiles[profile_id]
        export_data = {
            'profile_id': profile_id,
            'profile_data': profile.to_dict(),
            'export_timestamp': datetime.now().isoformat(),
            'export_version': '1.0'
        }
        
        with open(filepath, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        logger.info(f"Exported profile '{profile_id}' to {filepath}")
    
    def import_profile(self, filepath: str, profile_id: str = None) -> str:
        """Import a profile from a file."""
        with open(filepath, 'r') as f:
            import_data = json.load(f)
        
        # Use provided ID or original ID
        new_profile_id = profile_id or import_data.get('profile_id', 'imported_profile')
        
        # Handle ID conflicts
        if new_profile_id in self.profiles:
            counter = 1
            while f"{new_profile_id}_{counter}" in self.profiles:
                counter += 1
            new_profile_id = f"{new_profile_id}_{counter}"
        
        profile_data = import_data['profile_data']
        profile_data['created_date'] = datetime.now().isoformat()
        profile_data['last_used'] = datetime.now().isoformat()
        profile_data['use_count'] = 0
        
        self.create_profile(new_profile_id, profile_data)
        logger.info(f"Imported profile as '{new_profile_id}' from {filepath}")
        
        return new_profile_id
    
    def get_profile_stats(self) -> Dict[str, Any]:
        """Get statistics about profiles."""
        total_profiles = len(self.profiles)
        templates = len([p for p in self.profiles.values() if p.is_template])
        active_profiles = total_profiles - templates
        
        # Tag statistics
        tag_counts = {}
        for profile in self.profiles.values():
            for tag in profile.tags:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
        
        # Usage statistics
        total_uses = sum(p.use_count for p in self.profiles.values())
        
        return {
            'total_profiles': total_profiles,
            'templates': templates,
            'active_profiles': active_profiles,
            'total_uses': total_uses,
            'popular_tags': sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        }

# Global profile manager instance
_profile_manager = None

def get_profile_manager() -> ProfileManager:
    """Get the global profile manager instance."""
    global _profile_manager
    if _profile_manager is None:
        _profile_manager = ProfileManager()
    return _profile_manager
