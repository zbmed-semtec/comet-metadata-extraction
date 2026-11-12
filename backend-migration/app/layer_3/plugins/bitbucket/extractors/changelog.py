from app.layer_3.plugins.bitbucket.bitbucket_base_extractor import BitbucketBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class BitbucketChangelogExtractor(BitbucketBaseExtractor):
    """Extracts the changelog URL from Bitbucket releases."""

    name = "bitbucket.changelog_extractor"
    extracts = {'https://discovery.biothings.io/ns/maSMP/changeLog'}
    source = Source.pattern

    def extract(self, context, state):
        repo = self.get_client(context, state).get_repository()
        if repo.get('has_releases') and 'html_url' in repo:
            state.metadata_collector.collect(self.source, 'https://discovery.biothings.io/ns/maSMP/changeLog', f"{repo['html_url']}/releases", 0.75)
        return state
