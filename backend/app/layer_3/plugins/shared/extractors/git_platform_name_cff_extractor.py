"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformNameCffExtractor(GitPlatformBaseExtractor):
    """schema:name from CFF files"""

    extracts = {'https://schema.org/name'}
    source = Source.cff_file
    name = "git_platform.name_cff_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        for cff in client.get_parsed_citations():
            if 'title' in cff:
                state.metadata_collector.collect(self.source, "https://schema.org/name", cff['title'], 0.90)
        return state
