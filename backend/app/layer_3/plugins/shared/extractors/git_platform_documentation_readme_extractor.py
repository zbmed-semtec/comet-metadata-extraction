"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

import re
from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDocumentationReadmeExtractor(GitPlatformBaseExtractor):
    """schema:documentation - scans the README for links to external documentation sites"""

    extracts = {'https://schema.org/documentation'}
    source = Source.readme
    name = "git_platform.documentation_readme_extractor"

    # known documentation hosting domains, used to scan README links
    doc_url_pattern = re.compile(
        r'https?://[^\s\)"\']*'
        r'(?:readthedocs\.(?:io|org)'
        r'|\.github\.io'
        r'|docs\.rs'
        r'|pkg\.go\.dev'
        r'|godoc\.org'
        r'|gitbook\.(?:io|com)'
        r'|docusaurus\.io'
        r'|readme\.io'
        r'|/docs?(?:/|$|[\?#])'
        r'|/wiki(?:/|$|[\?#])'
        r'|/documentation(?:/|$|[\?#])'
        r')[^\s\)"\']*',
        re.IGNORECASE
    )

    def extract(self, context, state):
        client = self.get_client(context, state)

        readme_doc_urls = set()
        for readme in client.get_readme_candidate_files():
            content = readme.get_content()
            if not content:
                continue
            for match in self.doc_url_pattern.finditer(content):
                url = match.group(0).rstrip('.,;:)')
                readme_doc_urls.add(url)

        if readme_doc_urls:
            state.metadata_collector.collect(
                self.source, "https://schema.org/documentation", list(readme_doc_urls), 0.7
            )

        return state
