"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.license_detection import match_spdx_license

class GitPlatformLicenseFileExtractor(GitPlatformBaseExtractor):
    """schema:license from license files"""

    extracts = {'https://schema.org/license'}
    source = Source.license_file
    name = "git_platform.license_file_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        license_candidates = client.get_license_candidate_files()
        for license_candidate in license_candidates:
            text = license_candidate.get_content()
            if not text:
                continue

            matches = match_spdx_license(text)
            if matches:
                # Pick the candidate with the highest confidence score
                best_match = max(matches, key=lambda m: m.confidence)
                spdx_id = best_match.license.spdx_id

                if spdx_id:
                    # best_match.confidence is in [0.0, 1.0], scaled by 0.95
                    conf = best_match.confidence * 0.95
                    license_object = {
                        '@type': 'CreativeWork',
                        '@context': 'https://schema.org',
                        'name': spdx_id,
                        'url': f'https://spdx.org/licenses/{spdx_id}.html',
                    }
                    state.metadata_collector.collect(
                        self.source,
                        'https://schema.org/license',
                        license_object,
                        conf,
                    )

        return state
