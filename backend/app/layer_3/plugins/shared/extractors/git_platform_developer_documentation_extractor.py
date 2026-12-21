"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDeveloperDocumentationExtractor(GitPlatformBaseExtractor):
    """schema:developerDocumentation - looks for developer-facing documentation files such as
    HACKING.md, DEVELOPERS.md, CONTRIBUTING.md, etc."""

    extracts = {'https://codemeta.github.io/terms/developerDocumentation'}
    source = Source.pattern
    name = "git_platform.developer_documentation_extractor"

    developer_doc_filenames = {
        'hacking.md',
        'hacking.rst',
        'hacking.txt',
        'hacking',
        'developers.md',
        'developers.rst',
        'developers.txt',
        'developers',
        'developer.md',
        'developer.rst',
        'developer.txt',
        'developer',
        'contributing.md',
        'contributing.rst',
        'contributing.txt',
        'contributing',
        'development.md',
        'development.rst',
        'development.txt',
        'development',
    }

    def extract(self, context, state):
        client = self.get_client(context, state)
        found = []
        for entry in client.list_contents():
            if entry.name.lower() in self.developer_doc_filenames and not entry.is_dir:
                doc_file = client.get_file(entry.path)
                html_url = doc_file.get_html_url(client)
                if html_url:
                    found.append(html_url)
        if len(found) > 0:
            state.metadata_collector.collect("Pattern", 'https://codemeta.github.io/terms/developerDocumentation', found, 0.85)
        return state
