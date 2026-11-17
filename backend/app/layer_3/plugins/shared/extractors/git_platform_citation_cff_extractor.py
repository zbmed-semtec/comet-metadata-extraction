"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformCitationCffExtractor(GitPlatformBaseExtractor):
    """schema:citation from CFF files"""

    extracts = {'https://schema.org/citation', "https://schema.org/alternateName", "https://codemeta.github.io/terms/referencePublication"}
    source = Source.cff_file
    name = "git_platform.citation_cff_extractor"

    def _build_citation_entry(self, ref: dict) -> dict:
        """Build a citation entry (@type Article/Software/etc) from a CFF reference-like dict."""
        ref_type = ref.get("type")
        type_map = {
            "article": "Article",
            "software": "SoftwareApplication",
            "book": "Book",
            "conference-paper": "Article",
            "dataset": "Dataset",
        }
        citation_entry = {"@type": type_map.get(ref_type, "CreativeWork")}

        doi_value = ref.get("doi")
        if doi_value:
            citation_entry["@id"] = f"https://doi.org/{str(doi_value)}"

        title = ref.get("title")
        if title:
            citation_entry["title"] = str(title)

        authors_field = ref.get("authors") or []
        author_list: list[dict] = []
        for author in authors_field:
            if not isinstance(author, dict):
                continue
            given = author.get("given-names")
            family = author.get("family-names")
            if not given and not family and not author.get("orcid"):
                continue
            person: dict[str, str] = {"@type": "Person"}
            if given:
                person["givenName"] = given
            if family:
                person["familyName"] = family
            if author.get("orcid"):
                person["@id"] = author["orcid"]
            author_list.append(person)
        if author_list:
            citation_entry["author"] = author_list

        return citation_entry

    def extract(self, context, state):
        client = self.get_client(context, state)
        citations = client.get_parsed_citations()
        for cff in citations:
            preferred_citation = cff.get("preferred-citation")
            if preferred_citation and isinstance(preferred_citation, dict):
                citation_entry = {"@type": "Article"}
                doi_value = preferred_citation.get("doi")
                if doi_value:
                    doi_url = f"https://doi.org/{str(doi_value)}"
                    citation_entry["@id"] = doi_url
                title = preferred_citation.get("title")
                if title:
                    citation_entry["title"] = str(title)
                    state.metadata_collector.collect(self.source, "https://schema.org/alternateName", str(title), 0.90)
                authors_field = preferred_citation.get("authors") or []
                author_list: list[dict] = []
                for author in authors_field:
                    if not isinstance(author, dict):
                        continue
                    given = author.get("given-names")
                    family = author.get("family-names")
                    if not given and not family and not author.get("orcid"):
                        continue
                    person: dict[str, str] = {"@type": "Person"}
                    if given:
                        person["givenName"] = given
                    if family:
                        person["familyName"] = family
                    if author.get("orcid"):
                        person["@id"] = author["orcid"]
                    author_list.append(person)
                if author_list:
                    citation_entry["author"] = author_list
                state.metadata_collector.collect(self.source, "https://codemeta.github.io/terms/referencePublication", citation_entry, 0.90)
            else:
                # If no preferred-citation, we can still try to extract a DOI from the CFF file
                doi_value = cff.get("doi")
                if doi_value:
                    doi_url = f"https://doi.org/{str(doi_value)}"
                    citation_entry = {"@type": "Software", "@id": doi_url}
                    state.metadata_collector.collect(self.source, "https://schema.org/citation", citation_entry, 0.90)

            # Extract 'references' field from CFF (list of related works/citations)
            references_field = cff.get("references") or []
            for ref in references_field:
                if not isinstance(ref, dict):
                    continue
                ref_citation_entry = self._build_citation_entry(ref)
                state.metadata_collector.collect(self.source, "https://schema.org/citation", ref_citation_entry, 0.90)

        return state
