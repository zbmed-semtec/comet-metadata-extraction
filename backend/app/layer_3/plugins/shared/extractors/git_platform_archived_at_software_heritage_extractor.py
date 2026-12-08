"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.external_services.software_heritage_client import SoftwareHeritageClient

class GitPlatformArchivedAtSoftwareHeritageExtractor(GitPlatformBaseExtractor):
    """schema:archivedAt from Software Heritage"""

    extracts = {'https://schema.org/archivedAt'}
    source = Source.software_heritage
    name = "git_platform.archivedAt_software_heritage_extractor"

    def extract(self, context, state):
        softwareHeritageUrl = SoftwareHeritageClient.get_or_create(context, state).get_archive_url()
        if softwareHeritageUrl:
            state.metadata_collector.collect(self.source, "https://schema.org/archivedAt", [softwareHeritageUrl], 0.95)
        return state
