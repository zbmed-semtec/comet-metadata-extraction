"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.utils import iso_dt_to_str

class GitPlatformDateApiExtractor(GitPlatformBaseExtractor):
    """extracts creation, modification, and publication dates from the Platform API"""

    extracts = {'https://schema.org/dateCreated', 'https://schema.org/datePublished', 'https://schema.org/dateModified'}
    source = Source.platform_api
    name = "git_platform.date_api_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)

        created = client.get_date_created()
        if created:
            state.metadata_collector.collect(self.source, 'https://schema.org/dateCreated', iso_dt_to_str(created), 0.95)
        modified = client.get_date_modified()
        if modified:
            state.metadata_collector.collect(self.source, 'https://schema.org/dateModified', iso_dt_to_str(modified), 0.95)
        published = client.get_date_published()
        if published:
            state.metadata_collector.collect(self.source, 'https://schema.org/datePublished', iso_dt_to_str(published), 0.95)
        return state
