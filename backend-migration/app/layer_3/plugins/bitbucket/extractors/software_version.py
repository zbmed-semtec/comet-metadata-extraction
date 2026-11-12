from app.layer_3.plugins.bitbucket.bitbucket_base_extractor import BitbucketBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class BitbucketSoftwareVersionExtractor(BitbucketBaseExtractor):
    """Extracts the software version from Bitbucket."""

    name = "bitbucket.software_version_extractor"
    extracts = {'https://schema.org/softwareVersion', 'https://schema.org/version'}
    source = Source.platform_api

    def extract(self, context, state):
        client = self.get_client(context, state)
        releases = client.get_releases()
        version = releases[0]['tag_name'] if releases else None
        if not version:
            tags = client.get_tags()
            version = tags[0]['name'] if tags else None
        if version:
            state.metadata_collector.collect(self.source, 'https://schema.org/softwareVersion', version, 0.95)
            state.metadata_collector.collect(self.source, 'https://schema.org/version', version, 0.95)
        return state
