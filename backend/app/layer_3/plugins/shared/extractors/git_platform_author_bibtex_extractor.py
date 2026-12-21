"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.types.person import Person
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformAuthorBibtexExtractor(GitPlatformBaseExtractor):
    """schema:author from BibTeX entries"""

    extracts = {"https://schema.org/author"}
    source = Source.bibtex
    name = "git_platform.author_bibtex_extractor"

    CONFIDENCE = 0.85

    def extract(self, context, state):
        client = self.get_client(context, state)

        for bibtex in client.get_parsed_bibtex():
            author_field = bibtex.get('fields', {}).get('author')
            if not author_field:
                continue

            persons = []
            for entry in author_field.split(" and "):
                entry = entry.strip()
                if not entry:
                    continue

                if "," in entry:
                    last, given = (part.strip() for part in entry.split(",", 1))
                    person = Person(familyName=last or None, givenName=given or None)
                else:
                    person = Person(name=entry)

                if any([person.name, person.givenName, person.familyName]):
                    persons.append(person.to_jsonld_dict())

            if persons:
                state.metadata_collector.collect(
                    self.source, "https://schema.org/author", persons, self.CONFIDENCE
                )
        return state
