"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformIssueTrackerExtractor(GitPlatformBaseExtractor):
    """extracts the issue tracker URL for a Platform repository"""

    extracts = {'https://schema.org/issueTracker','https://codemeta.github.io/terms/issueTracker'}
    source = Source.platform_api
    name = "git_platform.issue_tracker_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        repo = client.get_repository()
        if repo.get('has_issues', False) and 'html_url' in repo:
            issue_tracker_url = f"{repo['html_url']}/issues"
            state.metadata_collector.collect("Platform API", 'https://schema.org/issueTracker', issue_tracker_url, 0.95)
            state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/issueTracker', issue_tracker_url, 0.95)
        return state
