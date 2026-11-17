"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformHasSourceCodeExtractor(GitPlatformBaseExtractor):
    """maSMP:hasSourceCode"""

    extracts = {'https://codemeta.github.io/terms/hasSourceCode'}
    source = Source.pattern
    name = "git_platform.has_source_code_extractor"

    def extract(self, context, state):
        c = self.get_client(context, state)
        hasSourceCodeUrl = c.get_html_url() 
        if hasSourceCodeUrl:
            state.metadata_collector.collect("Pattern", "https://codemeta.github.io/terms/hasSourceCode", hasSourceCodeUrl, 0.75)
        return state
