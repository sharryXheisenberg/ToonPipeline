from rich.console import Console
from rich.logging import RichHandler
import logging

console = Console()
logging.basicConfig(level="INFO", handlers=[RichHandler(console=console, rich_tracebacks=True)])
logger = logging.getLogger("json2toon")