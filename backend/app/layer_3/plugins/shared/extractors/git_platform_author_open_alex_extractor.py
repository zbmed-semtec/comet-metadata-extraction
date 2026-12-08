"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.external_services.open_alex_client import OpenAlexClient

class GitPlatformAuthorOpenAlexExtractor(GitPlatformBaseExtractor):
    """schema:author from OpenAlex, resolved via DOIs found in CFF files and READMEs"""

    extracts = {"https://schema.org/author"}
    source = Source.open_alex
    name = "git_platform.author_open_alex_extractor"

    CONFIDENCE = 0.95

    def extract(self, context, state):
        client = self.get_client(context, state)

        dois = client.get_dois_from_parsed_citations().union(
            client.get_dois_from_readmes()
        )
        for doi in dois:
            authors = OpenAlexClient.get_or_create(context, state).get_authors(doi)
            authors = [author.to_jsonld_dict() for author in authors]
            if authors:
                state.metadata_collector.collect(
                    self.source, "https://schema.org/author", authors, self.CONFIDENCE
                )
        return state
