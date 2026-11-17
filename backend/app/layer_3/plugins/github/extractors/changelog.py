from app.layer_3.plugins.github.base_extractor import GitHubBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class GitHubChangelogExtractor(GitHubBaseExtractor):
    """Extracts the changelog URL from GitHub releases."""

    name = "github.changelog_extractor"
    extracts = {'https://discovery.biothings.io/ns/maSMP/changeLog'}
    source = Source.pattern

    def extract(self, context, state):
        repo = self.get_client(context, state).get_repository()
        if repo.get('has_releases') and 'html_url' in repo:
            state.metadata_collector.collect(
                "Pattern", 
                'https://discovery.biothings.io/ns/maSMP/changeLog', 
                f"{repo['html_url']}/releases", 0.75)
        return state
