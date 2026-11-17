"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.license_detection import match_spdx_license

class GitPlatformLicenseCffExtractor(GitPlatformBaseExtractor):
    """schema:license from CFF files"""

    extracts = {'https://schema.org/license'}
    source = Source.cff_file
    name = "git_platform.license_cff_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        citations = client.get_parsed_citations()
        for citation in citations:
            if 'license' in citation:
                license_value = citation.get('license')
                if license_value:
                    matches = match_spdx_license(license_value)
                    best_match = max(matches, key=lambda m: m.confidence) if matches else None

                    if best_match and best_match.license.spdx_id:
                        spdx_id = best_match.license.spdx_id
                        conf = best_match.confidence * 0.85
                        license_object = {
                            '@type': 'CreativeWork',
                            '@context': 'https://schema.org',
                            'name': spdx_id,
                            'url': f'https://spdx.org/licenses/{spdx_id}.html',
                        }
                    else:
                        # Fall back to using the raw citation value as the name
                        # if no SPDX match could be determined.
                        conf = 0.0
                        license_object = {
                            '@type': 'CreativeWork',
                            '@context': 'https://schema.org',
                            'name': license_value,
                        }

                    state.metadata_collector.collect(
                        self.source, 'https://schema.org/license', license_object, conf
                    )

            if 'license-url' in citation:
                license_url = citation.get('license-url')
                if license_url:
                    license_object = {
                        '@type': 'CreativeWork',
                        '@context': 'https://schema.org',
                        'url': license_url,
                    }
                    # license-url is an explicit, author-provided value, so we treat
                    # it with high confidence, similar to other direct metadata fields.
                    conf = 0.9
                    state.metadata_collector.collect(
                        self.source,
                        'https://schema.org/license',
                        license_object,
                        conf,
                    )

        return state
