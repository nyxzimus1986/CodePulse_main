# Import redirection for backward compatibility
# Redirect all utils imports to src.utils

from src.utils.logger import *
from src.utils.helpers import *

try:
    from src.utils.performance_analytics import *
except ImportError:
    pass

try:
    from src.utils.gamification import *
except ImportError:
    pass
