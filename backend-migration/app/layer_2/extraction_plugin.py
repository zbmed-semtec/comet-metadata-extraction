from abc import ABC, abstractmethod
from app.config import settings
from app.layer_2.base_plugin import BasePlugin
from app.layer_2.contracts import ExtractionStep, ExtractionContext
from app.layer_3.plugins.shared.sources import Source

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
        not_blacklisted = not self.source in settings.comet_source_blacklist
        return platform_match and not_blacklisted