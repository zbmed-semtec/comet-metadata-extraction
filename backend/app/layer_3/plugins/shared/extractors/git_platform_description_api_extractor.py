"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDescriptionApiExtractor(GitPlatformBaseExtractor):
    """schema:description from the platform API"""

    extracts = {'https://schema.org/description'}
    source = Source.platform_api
    name = "git_platform.description_api_extractor"

    def extract(self, context, state):
        result = self.get_client(context, state).get_repository()
        if result.get("description"):
            state.metadata_collector.collect(
                self.source,
                "https://schema.org/description",
                result['description'],
                0.95,
            )
        return state
