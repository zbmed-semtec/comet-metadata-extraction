from app.layer_3.plugins.gitlab.gitlab_base_extractor import GitLabBaseExtractor
from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.json_files.connoss_json import GitPlatformConnossExtractor
from app.layer_3.plugins.shared.json_files.codemeta_json import GitPlatformCodemetaExtractor
from app.layer_3.plugins.shared.collection import (
    GitPlatformNameApiExtractor,
    GitPlatformDescriptionApiExtractor,
    GitPlatformUrlApiExtractor,
    GitPlatformCodeRepositoryExtractor,
    GitPlatformProgrammingLanguageExtractor,
    GitPlatformKeywordsExtractor,
    GitPlatformAuthorCffExtractor,
    GitPlatformLicenseFileExtractor,
    GitPlatformIdentifierCffExtractor,
    GitPlatformCitationCffExtractor,
    GitPlatformReadmeExtractor,
    GitPlatformVersionControlSystemExtractor,
    GitPlatformContributorsApiExtractor,
    GitPlatformSoftwareVersionApiExtractor,
    GitPlatformHasSourceCodeExtractor,
    GitPlatformConditionsOfAccessExtractor,
    GitPlatformIsAccessibleForFreeExtractor,
    GitPlatformDateApiExtractor,
    GitPlatformIssueTrackerExtractor,
    GitPlatformChangelogExtractor,
    GitPlatformSoftwareRequirementExtractor,
    GitPlatformArchivedAtReadmeExtractor,
    GitPlatformLicenseCopyrightHolderExtractor,
    GitPlatformStorageReqExtractor,
    GitPlatformDownloadUrlExtractor,
    GitPlatformDeveloperDocumentationExtractor,
    GitPlatformDocumentationPatternExtractor,
    GitPlatformNameCffExtractor,
    GitPlatformNameBibtexExtractor,
    GitPlatformDescriptionCffExtractor,
    GitPlatformUrlCffExtractor,
    GitPlatformAuthorOpenAlexExtractor,
    GitPlatformAuthorBibtexExtractor,
    GitPlatformLicenseCffExtractor,
    GitPlatformIdentifierReadmeExtractor,
    GitPlatformIdentifierBibtexExtractor,
    GitPlatformCitationBibtexExtractor,
    GitPlatformArchivedAtWaybackExtractor,
    GitPlatformArchivedAtSoftwareHeritageExtractor,
    GitPlatformContributorsFileExtractor,
    GitPlatformSoftwareVersionCffExtractor,
    GitPlatformDateCffExtractor,
    GitPlatformDocumentationReadmeExtractor,
    GitPlatformDocumentationCffExtractor,
)


class GitLabNameExtractor(GitPlatformNameApiExtractor, GitLabBaseExtractor):
    """Extracts the repository name from GitLab."""

    name = "gitlab.name_extractor"


class GitLabDescriptionExtractor(GitPlatformDescriptionApiExtractor, GitLabBaseExtractor):
    """Extracts the repository description from GitLab."""

    name = "gitlab.description_extractor"


class GitLabUrlExtractor(GitPlatformUrlApiExtractor, GitLabBaseExtractor):
    """Extracts the repository URL from GitLab."""

    name = "gitlab.url_extractor"


class GitLabCloneUrlExtractor(GitPlatformCodeRepositoryExtractor, GitLabBaseExtractor):
    """Extracts the code repository URL from GitLab."""

    name = "gitlab.code_repository_extractor"


class GitLabProgrammingLanguageExtractor(GitPlatformProgrammingLanguageExtractor, GitLabBaseExtractor):
    """Extracts programming languages from GitLab."""

    name = "gitlab.programming_language_extractor"


class GitLabKeywordsExtractor(GitPlatformKeywordsExtractor, GitLabBaseExtractor):
    """Extracts repository keywords from GitLab."""

    name = "gitlab.keywords_extractor"


class GitLabAuthorExtractor(GitPlatformAuthorCffExtractor, GitLabBaseExtractor):
    """Extracts authors from CITATION.cff on GitLab."""

    name = "gitlab.author_extractor"


class GitLabLicenseExtractor(GitPlatformLicenseFileExtractor, GitLabBaseExtractor):
    """Extracts the license from GitLab."""

    name = "gitlab.license_extractor"


class GitLabIdentifierExtractor(GitPlatformIdentifierCffExtractor, GitLabBaseExtractor):
    """Extracts identifiers from CITATION.cff on GitLab."""

    name = "gitlab.identifier_extractor"


class GitLabCitationExtractor(GitPlatformCitationCffExtractor, GitLabBaseExtractor):
    """Extracts schema:citation, derived from CITATION.cff preferred-citation entry on GitLab."""

    name = "gitlab.citation_extractor"


class GitLabReadmeExtractor(GitPlatformReadmeExtractor, GitLabBaseExtractor):
    """Extracts the README from GitLab."""

    name = "gitlab.readme_extractor"


class GitLabVersionControlSystemExtractor(GitPlatformVersionControlSystemExtractor, GitLabBaseExtractor):
    """Extracts the repository version control system."""

    name = "gitlab.version_control_system_extractor"


class GitLabContributorsExtractor(GitPlatformContributorsApiExtractor, GitLabBaseExtractor):
    """Extracts contributors from GitLab."""

    name = "gitlab.contributors_extractor"


class GitLabReleaseNotesExtractor(GitLabBaseExtractor):
    """Extracts release notes from GitLab releases."""

    name = "gitlab.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        result = self.get_client(context, state).get_releases()
        if isinstance(result, list) and len(result) > 0:
            url = result[0].get('_links', {}).get('self')
            if url:
                state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', url, 0.95)
                state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', url, 0.95)
        return state


class GitLabVersionExtractor(GitPlatformSoftwareVersionApiExtractor, GitLabBaseExtractor):
    """Extracts the software version from GitLab."""

    name = "gitlab.version_extractor"


class GitLabHasSourceCodeExtractor(GitPlatformHasSourceCodeExtractor, GitLabBaseExtractor):
    """Extracts source-code availability from GitLab."""

    name = "gitlab.has_source_code_extractor"


class GitLabConditionsOfAccessExtractor(GitPlatformConditionsOfAccessExtractor, GitLabBaseExtractor):
    """Extracts conditions of access from GitLab."""

    name = "gitlab.conditions_of_access_extractor"


class GitLabIsAccessibleForFreeExtractor(GitPlatformIsAccessibleForFreeExtractor, GitLabBaseExtractor):
    """Extracts free accessibility metadata from GitLab."""

    name = "gitlab.is_accessible_for_free_extractor"


class GitLabDateExtractor(GitPlatformDateApiExtractor, GitLabBaseExtractor):
    """Extracts date metadata from GitLab."""

    name = "gitlab.date_extractor"


class GitLabIssueTrackerExtractor(GitPlatformIssueTrackerExtractor, GitLabBaseExtractor):
    """Extracts the issue tracker URL from GitLab."""

    name = "gitlab.issue_tracker_extractor"


class GitLabChangelogExtractor(GitPlatformChangelogExtractor, GitLabBaseExtractor):
    """Extracts the changelog URL from GitLab releases."""

    name = "gitlab.changelog_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        releases = client.get_releases()
        if releases and len(releases) > 0:
            latest = releases[0]
            changelog_url = latest.get('_links', {}).get('self')
            if changelog_url:
                state.metadata_collector.collect('Pattern', 'https://discovery.biothings.io/ns/maSMP/changeLog', changelog_url, 0.75)
        return super().extract(context, state)


class GitLabSoftwareRequirementExtractor(GitPlatformSoftwareRequirementExtractor, GitLabBaseExtractor):
    """Extracts software requirements from GitLab."""

    name = "gitlab.software_requirements_extractor"


class GitLabArchivedAtExtractor(GitPlatformArchivedAtReadmeExtractor, GitLabBaseExtractor):
    """Extracts archived-at metadata from GitLab."""

    name = "gitlab.archived_at_extractor"


class GitLabLicenseCopyrightHolderExtractor(GitPlatformLicenseCopyrightHolderExtractor, GitLabBaseExtractor):
    """Extracts the license copyright holder from GitLab."""

    name = "gitlab.extract_copyright_year_and_holder"


class GitLabStorageRequirementExtractor(GitPlatformStorageReqExtractor, GitLabBaseExtractor):
    """Extracts storage requirements from GitLab repository size."""

    name = "gitlab.storage_requirement_extractor"


class GitLabDownloadUrlExtractor(GitPlatformDownloadUrlExtractor, GitLabBaseExtractor):
    """Extracts the download URL for the repository's default branch as a zip file."""

    name = "gitlab.download_url_extractor"


class GitLabDeveloperDocumentationExtractor(GitPlatformDeveloperDocumentationExtractor, GitLabBaseExtractor):
    """Extracts developer documentation URLs from GitLab."""

    name = "gitlab.developer_documentation_extractor"


class GitLabDocumentationExtractor(GitPlatformDocumentationPatternExtractor, GitLabBaseExtractor):
    """Extracts documentation URLs from GitLab."""

    name = "gitlab.documentation_extractor"


class GitLabCodemetaExtractor(GitPlatformCodemetaExtractor, GitLabBaseExtractor):
    """Extracts codemeta metadata from GitLab."""

    name = "gitlab.codemeta_extractor"


class GitLabConnossExtractor(GitPlatformConnossExtractor, GitLabBaseExtractor):
    """Extracts ConnOSS metadata from GitLab."""

    name = "gitlab.connoss_extractor"


class GitLabNameCffExtractor(GitPlatformNameCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/name from GitLab (NameCffExtractor source)."""

    name = "gitlab.name_cff_extractor"

class GitLabNameBibtexExtractor(GitPlatformNameBibtexExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/name from GitLab (NameBibtexExtractor source)."""

    name = "gitlab.name_bibtex_extractor"

class GitLabDescriptionCffExtractor(GitPlatformDescriptionCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/description from GitLab (DescriptionCffExtractor source)."""

    name = "gitlab.description_cff_extractor"

class GitLabUrlCffExtractor(GitPlatformUrlCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/url from GitLab (UrlCffExtractor source)."""

    name = "gitlab.url_cff_extractor"

class GitLabAuthorOpenAlexExtractor(GitPlatformAuthorOpenAlexExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/author from GitLab (AuthorOpenAlexExtractor source)."""

    name = "gitlab.author_open_alex_extractor"

class GitLabAuthorBibtexExtractor(GitPlatformAuthorBibtexExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/author from GitLab (AuthorBibtexExtractor source)."""

    name = "gitlab.author_bibtex_extractor"

class GitLabLicenseCffExtractor(GitPlatformLicenseCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/license from GitLab (LicenseCffExtractor source)."""

    name = "gitlab.license_cff_extractor"

class GitLabIdentifierReadmeExtractor(GitPlatformIdentifierReadmeExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/identifier from GitLab (IdentifierReadmeExtractor source)."""

    name = "gitlab.identifier_readme_extractor"

class GitLabIdentifierBibtexExtractor(GitPlatformIdentifierBibtexExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/identifier from GitLab (IdentifierBibtexExtractor source)."""

    name = "gitlab.identifier_bibtex_extractor"

class GitLabCitationBibtexExtractor(GitPlatformCitationBibtexExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/citation from GitLab (CitationBibtexExtractor source)."""

    name = "gitlab.citation_bibtex_extractor"

class GitLabArchivedAtWaybackExtractor(GitPlatformArchivedAtWaybackExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/archivedAt from GitLab (ArchivedAtWaybackExtractor source)."""

    name = "gitlab.archived_at_wayback_extractor"

class GitLabArchivedAtSoftwareHeritageExtractor(GitPlatformArchivedAtSoftwareHeritageExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/archivedAt from GitLab (ArchivedAtSoftwareHeritageExtractor source)."""

    name = "gitlab.archived_at_software_heritage_extractor"

class GitLabContributorsFileExtractor(GitPlatformContributorsFileExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/contributor from GitLab (ContributorsFileExtractor source)."""

    name = "gitlab.contributors_file_extractor"

class GitLabSoftwareVersionCffExtractor(GitPlatformSoftwareVersionCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/softwareVersion, https://schema.org/version from GitLab (SoftwareVersionCffExtractor source)."""

    name = "gitlab.software_version_cff_extractor"

class GitLabDateCffExtractor(GitPlatformDateCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/datePublished from GitLab (DateCffExtractor source)."""

    name = "gitlab.date_cff_extractor"

class GitLabDocumentationReadmeExtractor(GitPlatformDocumentationReadmeExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/documentation from GitLab (DocumentationReadmeExtractor source)."""

    name = "gitlab.documentation_readme_extractor"

class GitLabDocumentationCffExtractor(GitPlatformDocumentationCffExtractor, GitLabBaseExtractor):
    """Extracts https://schema.org/documentation from GitLab (DocumentationCffExtractor source)."""

    name = "gitlab.documentation_cff_extractor"