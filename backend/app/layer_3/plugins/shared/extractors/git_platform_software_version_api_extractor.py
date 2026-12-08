"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformSoftwareVersionApiExtractor(GitPlatformBaseExtractor):
    """schema:softwareVersion from platform API tags"""

    extracts = {'https://schema.org/softwareVersion', 'https://schema.org/version'}
    source = Source.platform_api
    name = "git_platform.software_version_api_extractor"

    def extract(self, context, state):
        result = self.get_client(context, state).get_tags()
        if result and len(result) > 0:
            tag_name = result[0].get("name")
            if tag_name:
                state.metadata_collector.collect(self.source, "https://schema.org/softwareVersion", tag_name, 0.85)
                state.metadata_collector.collect(self.source, "https://schema.org/version", tag_name, 0.85)
        return state
