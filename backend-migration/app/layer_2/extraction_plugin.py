from abc import ABC, abstractmethod
from app.config import settings
from app.layer_2.base_plugin import BasePlugin
from app.layer_2.contracts import ExtractionStep, ExtractionContext
from app.layer_3.plugins.shared.sources import Source
import logging

logger = logging.getLogger(__name__)

class ExtractionPlugin(BasePlugin, ExtractionStep, ABC):

    @property
    @abstractmethod
    def source() -> Source:
        ...
    
    @property
    @abstractmethod
    def name() -> str:
        ...

    @abstractmethod
    def extract(self, context, state):
        ...

    def applicable(self, context : ExtractionContext):
        platform_match = any([platform in context.platform for platform in self.platforms])
        blacklisted = self.source in settings.comet_source_blacklist
        if blacklisted:
            logger.debug(f"Source {self.source} is blacklisted. Skipping plugin {self.name}.")
        return platform_match and not blacklisted