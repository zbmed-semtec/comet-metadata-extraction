"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformIdentifierBibtexExtractor(GitPlatformBaseExtractor):
    """schema:identifier from BibTeX entries"""

    extracts = {'https://schema.org/identifier'}
    source = Source.bibtex
    name = "git_platform.identifier_bibtex_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)

        identifiers = []
        for entry in client.get_parsed_bibtex():
            fields = entry.get("fields", {})
            if 'doi' in fields:
                identifiers.append(fields['doi'])
        if len(identifiers) > 0:
            state.metadata_collector.collect(self.source, "https://schema.org/identifier", identifiers, 0.85)

        return state
