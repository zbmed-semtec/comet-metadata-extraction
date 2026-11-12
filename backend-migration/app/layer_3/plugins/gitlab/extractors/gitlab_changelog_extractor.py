from app.layer_3.plugins.gitlab.gitlab_base_extractor import GitLabBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class GitLabChangelogExtractor(GitLabBaseExtractor):
    """Extracts the changelog URL from GitLab releases."""

    name = "gitlab.changelog_extractor"
    extracts = {'https://discovery.biothings.io/ns/maSMP/changeLog'}
    source = Source.pattern

    def extract(self, context, state):
        client = self.get_client(context, state)
        releases = client.get_releases()
        if releases and len(releases) > 0:
            latest = releases[0]
            changelog_url = latest.get('_links', {}).get('self')
            if changelog_url:
                state.metadata_collector.collect('Pattern', 'https://discovery.biothings.io/ns/maSMP/changeLog', changelog_url, 0.75)
        return state
