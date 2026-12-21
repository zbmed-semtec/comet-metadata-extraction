"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.types.person import Person
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformAuthorCffExtractor(GitPlatformBaseExtractor):
    """schema:author from CFF files"""

    extracts = {"https://schema.org/author"}
    source = Source.cff_file
    name = "git_platform.author_cff_extractor"

    CONFIDENCE = 0.90

    def extract(self, context, state):
        client = self.get_client(context, state)

        for cff in client.get_parsed_citations():
            authors = []
            for cff_author in cff.get("authors", []):
                orcid = cff_author.get("orcid")
                person = Person(
                    familyName=cff_author.get("family-names"),
                    givenName=cff_author.get("given-names"),
                    identifier=self._normalize_orcid(orcid) if orcid else None,
                    name=cff_author.get("name"),
                )
                if any([person.name, person.givenName, person.familyName]):
                    authors.append(person.to_jsonld_dict())
            if authors:
                state.metadata_collector.collect(
                    self.source, "https://schema.org/author", authors, self.CONFIDENCE
                )
        return state

    @staticmethod
    def _normalize_orcid(orcid: str) -> str:
        return orcid if orcid.startswith("http") else f"https://orcid.org/{orcid}"
