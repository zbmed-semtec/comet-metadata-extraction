"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformContributorsApiExtractor(GitPlatformBaseExtractor):
    """schema:contributor from the platform API"""

    extracts = {'https://schema.org/contributor'}
    source = Source.platform_api
    name = "git_platform.contributors_api_extractor"
    
    def extract(self, context, state):
        contributors = [person.to_jsonld_dict() for person in self.get_client(context, state).get_contributors()]
        state.metadata_collector.collect(self.source, "https://schema.org/contributor", contributors, 0.95)

        return state
