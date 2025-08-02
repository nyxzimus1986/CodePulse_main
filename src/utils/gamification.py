"""
Gamification Module

Achievement system and gamification features for CodePulse Monitor.
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from pathlib import Path
from enum import Enum

from utils.logger import get_logger

logger = get_logger(__name__)

class AchievementType(Enum):
    """Types of achievements."""
    MILESTONE = "milestone"
    STREAK = "streak"
    SPECIAL = "special"
    HIDDEN = "hidden"

class AchievementRarity(Enum):
    """Achievement rarity levels."""
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"

@dataclass
class Achievement:
    """Achievement definition."""
    id: str
    name: str
    description: str
    icon: str
    points: int
    type: AchievementType
    rarity: AchievementRarity
    requirements: Dict[str, Any]
    unlocked: bool = False
    unlock_date: Optional[str] = None
    progress: float = 0.0
    hidden: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['type'] = self.type.value
        data['rarity'] = self.rarity.value
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Achievement':
        """Create from dictionary."""
        data['type'] = AchievementType(data['type'])
        data['rarity'] = AchievementRarity(data['rarity'])
        return cls(**data)

@dataclass
class UserStats:
    """User statistics for gamification."""
    total_points: int = 0
    level: int = 1
    experience: int = 0
    achievements_unlocked: int = 0
    scripts_run: int = 0
    files_monitored: int = 0
    restarts_triggered: int = 0
    uptime_hours: float = 0.0
    errors_fixed: int = 0
    streak_days: int = 0
    last_activity_date: Optional[str] = None
    session_start: Optional[str] = None
    custom_stats: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.custom_stats is None:
            self.custom_stats = {}

class GamificationSystem:
    """Gamification and achievement system."""
    
    # Experience points needed for each level
    LEVEL_THRESHOLDS = [
        0, 100, 250, 500, 1000, 1750, 2750, 4000, 5500, 7500, 10000,
        13000, 16500, 20500, 25000, 30000, 35500, 41500, 48000, 55000, 62500
    ]
    
    def __init__(self, data_dir: str = None):
        """Initialize gamification system."""
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'gamification')
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.achievements: Dict[str, Achievement] = {}
        self.user_stats = UserStats()
        self.achievement_callbacks: Dict[str, List[Callable]] = {}
        
        self._load_user_stats()
        self._initialize_achievements()
        
        # Start session tracking
        if self.user_stats.session_start is None:
            self.user_stats.session_start = datetime.now().isoformat()
    
    def _load_user_stats(self):
        """Load user statistics."""
        stats_file = self.data_dir / 'user_stats.json'
        if stats_file.exists():
            try:
                with open(stats_file, 'r') as f:
                    data = json.load(f)
                self.user_stats = UserStats(**data)
            except Exception as e:
                logger.error(f"Failed to load user stats: {e}")
    
    def _save_user_stats(self):
        """Save user statistics."""
        stats_file = self.data_dir / 'user_stats.json'
        try:
            with open(stats_file, 'w') as f:
                json.dump(asdict(self.user_stats), f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save user stats: {e}")
    
    def _load_achievements(self):
        """Load achievements from file."""
        achievements_file = self.data_dir / 'achievements.json'
        if achievements_file.exists():
            try:
                with open(achievements_file, 'r') as f:
                    data = json.load(f)
                
                for achievement_data in data:
                    achievement = Achievement.from_dict(achievement_data)
                    self.achievements[achievement.id] = achievement
                    
            except Exception as e:
                logger.error(f"Failed to load achievements: {e}")
    
    def _save_achievements(self):
        """Save achievements to file."""
        achievements_file = self.data_dir / 'achievements.json'
        try:
            data = [achievement.to_dict() for achievement in self.achievements.values()]
            with open(achievements_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save achievements: {e}")
    
    def _initialize_achievements(self):
        """Initialize achievement definitions."""
        # Load existing achievements
        self._load_achievements()
        
        # Define builtin achievements
        builtin_achievements = [
            # First Steps
            Achievement(
                id="first_script",
                name="Hello World",
                description="Run your first script",
                icon="🎯",
                points=10,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.COMMON,
                requirements={"scripts_run": 1}
            ),
            Achievement(
                id="first_restart",
                name="Quick Reload",
                description="Experience your first auto-restart",
                icon="🔄",
                points=15,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.COMMON,
                requirements={"restarts_triggered": 1}
            ),
            
            # Productivity Milestones
            Achievement(
                id="script_runner_10",
                name="Script Runner",
                description="Run 10 different scripts",
                icon="⚡",
                points=50,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.UNCOMMON,
                requirements={"scripts_run": 10}
            ),
            Achievement(
                id="script_master_100",
                name="Script Master",
                description="Run 100 scripts",
                icon="🏆",
                points=200,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.RARE,
                requirements={"scripts_run": 100}
            ),
            Achievement(
                id="restart_king_50",
                name="Restart King",
                description="Trigger 50 auto-restarts",
                icon="👑",
                points=150,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.RARE,
                requirements={"restarts_triggered": 50}
            ),
            
            # Time-based Achievements
            Achievement(
                id="early_bird",
                name="Early Bird",
                description="Use CodePulse before 6 AM",
                icon="🌅",
                points=25,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.UNCOMMON,
                requirements={"special": "early_bird"}
            ),
            Achievement(
                id="night_owl",
                name="Night Owl",
                description="Use CodePulse after midnight",
                icon="🦉",
                points=25,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.UNCOMMON,
                requirements={"special": "night_owl"}
            ),
            Achievement(
                id="marathon_session",
                name="Marathon Session",
                description="Keep CodePulse running for 8+ hours",
                icon="🏃‍♂️",
                points=100,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.EPIC,
                requirements={"uptime_hours": 8}
            ),
            
            # Streak Achievements
            Achievement(
                id="streak_3",
                name="Getting Started",
                description="Use CodePulse for 3 days in a row",
                icon="🔥",
                points=30,
                type=AchievementType.STREAK,
                rarity=AchievementRarity.COMMON,
                requirements={"streak_days": 3}
            ),
            Achievement(
                id="streak_7",
                name="Weekly Warrior",
                description="Use CodePulse for 7 days in a row",
                icon="🔥",
                points=75,
                type=AchievementType.STREAK,
                rarity=AchievementRarity.UNCOMMON,
                requirements={"streak_days": 7}
            ),
            Achievement(
                id="streak_30",
                name="Monthly Master",
                description="Use CodePulse for 30 days in a row",
                icon="🔥",
                points=300,
                type=AchievementType.STREAK,
                rarity=AchievementRarity.LEGENDARY,
                requirements={"streak_days": 30}
            ),
            
            # Special Achievements
            Achievement(
                id="error_hunter",
                name="Error Hunter",
                description="Fix 25 errors caught by monitoring",
                icon="🐛",
                points=100,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.RARE,
                requirements={"errors_fixed": 25}
            ),
            Achievement(
                id="file_watcher",
                name="File Watcher",
                description="Monitor 1000 file changes",
                icon="👁️",
                points=75,
                type=AchievementType.MILESTONE,
                rarity=AchievementRarity.UNCOMMON,
                requirements={"files_monitored": 1000}
            ),
            
            # Hidden/Easter Egg Achievements
            Achievement(
                id="konami_code",
                name="Secret Code",
                description="You found the secret!",
                icon="🎮",
                points=500,
                type=AchievementType.HIDDEN,
                rarity=AchievementRarity.LEGENDARY,
                requirements={"special": "konami_code"},
                hidden=True
            ),
            Achievement(
                id="speed_demon",
                name="Speed Demon",
                description="Trigger 10 restarts in under 1 minute",
                icon="💨",
                points=50,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.RARE,
                requirements={"special": "speed_demon"}
            ),
            Achievement(
                id="perfectionist",
                name="Perfectionist",
                description="Run 50 scripts without any errors",
                icon="✨",
                points=200,
                type=AchievementType.SPECIAL,
                rarity=AchievementRarity.EPIC,
                requirements={"special": "perfectionist"}
            )
        ]
        
        # Add builtin achievements if they don't exist
        for achievement in builtin_achievements:
            if achievement.id not in self.achievements:
                self.achievements[achievement.id] = achievement
        
        # Save achievements
        self._save_achievements()
    
    def record_event(self, event_type: str, **kwargs):
        """Record an event and update statistics."""
        logger.debug(f"Recording gamification event: {event_type}")
        
        # Update statistics based on event type
        if event_type == "script_run":
            self.user_stats.scripts_run += 1
            self._award_experience(5)
        
        elif event_type == "file_change":
            self.user_stats.files_monitored += 1
            self._award_experience(1)
        
        elif event_type == "restart_triggered":
            self.user_stats.restarts_triggered += 1
            self._award_experience(10)
        
        elif event_type == "error_fixed":
            self.user_stats.errors_fixed += 1
            self._award_experience(15)
        
        elif event_type == "session_time":
            hours = kwargs.get('hours', 0)
            self.user_stats.uptime_hours += hours
        
        elif event_type == "daily_activity":
            self._update_streak()
        
        # Check for special events
        if event_type == "time_check":
            hour = datetime.now().hour
            if hour < 6:
                self._trigger_special_achievement("early_bird")
            elif hour >= 0:  # After midnight
                self._trigger_special_achievement("night_owl")
        
        # Check achievements
        self._check_achievements()
        
        # Save updated stats
        self._save_user_stats()
    
    def _award_experience(self, points: int):
        """Award experience points and check for level up."""
        old_level = self.user_stats.level
        self.user_stats.experience += points
        
        # Calculate new level
        new_level = self._calculate_level(self.user_stats.experience)
        
        if new_level > old_level:
            self.user_stats.level = new_level
            self._on_level_up(old_level, new_level)
    
    def _calculate_level(self, experience: int) -> int:
        """Calculate level based on experience."""
        for level, threshold in enumerate(self.LEVEL_THRESHOLDS):
            if experience < threshold:
                return max(1, level)
        return len(self.LEVEL_THRESHOLDS)  # Max level
    
    def _on_level_up(self, old_level: int, new_level: int):
        """Handle level up event."""
        logger.info(f"Level up! {old_level} -> {new_level}")
        
        # Award bonus points for level up
        bonus_points = new_level * 10
        self.user_stats.total_points += bonus_points
        
        # Emit level up event
        self._emit_achievement_event("level_up", {
            'old_level': old_level,
            'new_level': new_level,
            'bonus_points': bonus_points
        })
    
    def _update_streak(self):
        """Update daily activity streak."""
        today = datetime.now().date().isoformat()
        
        if self.user_stats.last_activity_date == today:
            return  # Already recorded today
        
        if self.user_stats.last_activity_date:
            last_date = datetime.fromisoformat(self.user_stats.last_activity_date).date()
            days_diff = (datetime.now().date() - last_date).days
            
            if days_diff == 1:
                # Consecutive day
                self.user_stats.streak_days += 1
            else:
                # Streak broken
                self.user_stats.streak_days = 1
        else:
            # First day
            self.user_stats.streak_days = 1
        
        self.user_stats.last_activity_date = today
    
    def _trigger_special_achievement(self, special_type: str):
        """Trigger a special achievement."""
        for achievement in self.achievements.values():
            if (not achievement.unlocked and
                achievement.requirements.get("special") == special_type):
                self._unlock_achievement(achievement.id)
    
    def _check_achievements(self):
        """Check all achievements for completion."""
        for achievement in self.achievements.values():
            if achievement.unlocked:
                continue
            
            if self._is_achievement_completed(achievement):
                self._unlock_achievement(achievement.id)
    
    def _is_achievement_completed(self, achievement: Achievement) -> bool:
        """Check if an achievement is completed."""
        requirements = achievement.requirements
        
        # Check standard requirements
        for stat_name, required_value in requirements.items():
            if stat_name == "special":
                continue  # Special achievements are triggered manually
            
            current_value = getattr(self.user_stats, stat_name, 0)
            if current_value < required_value:
                return False
        
        return True
    
    def _unlock_achievement(self, achievement_id: str):
        """Unlock an achievement."""
        if achievement_id not in self.achievements:
            return
        
        achievement = self.achievements[achievement_id]
        if achievement.unlocked:
            return
        
        achievement.unlocked = True
        achievement.unlock_date = datetime.now().isoformat()
        achievement.progress = 100.0
        
        # Award points
        self.user_stats.total_points += achievement.points
        self.user_stats.achievements_unlocked += 1
        
        # Award experience
        self._award_experience(achievement.points)
        
        logger.info(f"Achievement unlocked: {achievement.name} (+{achievement.points} points)")
        
        # Emit achievement event
        self._emit_achievement_event("achievement_unlocked", achievement.to_dict())
        
        # Save achievements
        self._save_achievements()
    
    def _emit_achievement_event(self, event_type: str, data: Any):
        """Emit an achievement event to registered callbacks."""
        callbacks = self.achievement_callbacks.get(event_type, [])
        for callback in callbacks:
            try:
                callback(data)
            except Exception as e:
                logger.error(f"Error in achievement callback: {e}")
    
    def register_achievement_callback(self, event_type: str, callback: Callable):
        """Register a callback for achievement events."""
        if event_type not in self.achievement_callbacks:
            self.achievement_callbacks[event_type] = []
        self.achievement_callbacks[event_type].append(callback)
    
    def get_user_stats(self) -> UserStats:
        """Get current user statistics."""
        return self.user_stats
    
    def get_achievements(self, include_locked: bool = True, 
                        include_hidden: bool = False) -> List[Achievement]:
        """Get achievements list."""
        achievements = []
        
        for achievement in self.achievements.values():
            if achievement.hidden and not include_hidden:
                continue
            
            if not include_locked and not achievement.unlocked:
                continue
            
            achievements.append(achievement)
        
        # Sort by rarity and points
        rarity_order = {
            AchievementRarity.COMMON: 1,
            AchievementRarity.UNCOMMON: 2,
            AchievementRarity.RARE: 3,
            AchievementRarity.EPIC: 4,
            AchievementRarity.LEGENDARY: 5
        }
        
        achievements.sort(key=lambda a: (rarity_order[a.rarity], a.points), reverse=True)
        return achievements
    
    def get_progress_summary(self) -> Dict[str, Any]:
        """Get progress summary."""
        total_achievements = len([a for a in self.achievements.values() if not a.hidden])
        unlocked_achievements = len([a for a in self.achievements.values() 
                                   if a.unlocked and not a.hidden])
        
        next_level_exp = 0
        if self.user_stats.level < len(self.LEVEL_THRESHOLDS):
            next_level_exp = self.LEVEL_THRESHOLDS[self.user_stats.level]
        
        return {
            'level': self.user_stats.level,
            'experience': self.user_stats.experience,
            'next_level_exp': next_level_exp,
            'total_points': self.user_stats.total_points,
            'achievements_unlocked': unlocked_achievements,
            'total_achievements': total_achievements,
            'achievement_percentage': (unlocked_achievements / total_achievements * 100) if total_achievements > 0 else 0,
            'streak_days': self.user_stats.streak_days,
            'scripts_run': self.user_stats.scripts_run,
            'uptime_hours': self.user_stats.uptime_hours
        }
    
    def create_custom_achievement(self, achievement_data: Dict[str, Any]) -> str:
        """Create a custom achievement."""
        achievement = Achievement.from_dict(achievement_data)
        self.achievements[achievement.id] = achievement
        self._save_achievements()
        return achievement.id
    
    def export_progress(self, filepath: str):
        """Export user progress to file."""
        data = {
            'user_stats': asdict(self.user_stats),
            'achievements': [a.to_dict() for a in self.achievements.values()],
            'export_date': datetime.now().isoformat()
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        logger.info(f"Progress exported to: {filepath}")

# Global gamification system instance
_gamification_system = None

def get_gamification_system() -> GamificationSystem:
    """Get the global gamification system instance."""
    global _gamification_system
    if _gamification_system is None:
        _gamification_system = GamificationSystem()
    return _gamification_system
