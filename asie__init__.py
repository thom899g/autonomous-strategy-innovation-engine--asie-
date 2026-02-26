"""
Autonomous Strategy Innovation Engine (ASIE)
An AI system for autonomously generating, testing, and implementing trading strategies
using evolutionary computation and reinforcement learning.
"""

__version__ = "1.0.0"
__author__ = "ASIE Development Team"

from .config import ASIEConfig
from .firebase_client import FirebaseClient
from .data_fetcher import DataFetcher
from .strategy import TradingStrategy
from .evolutionary_generator import EvolutionaryStrategyGenerator
from .backtester import Backtester
from .rl_optimizer import RLOptimizer
from .live_trader import LiveTrader
from .orchestrator import ASIEOrchestrator

__all__ = [
    'ASIEConfig',
    'FirebaseClient',
    'DataFetcher',
    'TradingStrategy',
    'EvolutionaryStrategyGenerator',
    'Backtester',
    'RLOptimizer',
    'LiveTrader',
    'ASIEOrchestrator'
]