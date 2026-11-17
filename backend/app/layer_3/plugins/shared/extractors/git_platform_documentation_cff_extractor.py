"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDocumentationCffExtractor(GitPlatformBaseExtractor):
    """schema:documentation - checks CFF files for an explicit documentation field"""

    extracts = {'https://schema.org/documentation'}
    source = Source.cff_file
    name = "git_platform.documentation_cff_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        citations = client.get_parsed_citations()
        for cff in citations:
            # non-standard, but sometimes present in the wild
            doc_url = cff.get('documentation') or cff.get('docs-url')
            if doc_url:
                state.metadata_collector.collect(
                    self.source, "https://schema.org/documentation", doc_url, 0.75
                )

        return state
