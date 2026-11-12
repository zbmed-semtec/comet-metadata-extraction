from abc import ABC
from app.layer_2.extraction_plugin import ExtractionPlugin
from app.layer_3.steps.contracts.step import ExtractionContext, ExtractionState
from app.layer_3.plugins.shared.git_platform_client import GitPlatformClient

class GitPlatformBaseExtractor(ExtractionPlugin, ABC):

    platforms = {'github.com', 'gitlab.com', 'bitbucket.org', 'codeberg.org'}

    def get_client(self, context : ExtractionContext, state: ExtractionState) -> GitPlatformClient:
        if 'github.com' in context.repo_url:
            from app.layer_3.plugins.github.client import GitHubClient
            return GitHubClient.get_or_create(context, state)
        elif 'gitlab.com' in context.repo_url:
            from app.layer_3.plugins.gitlab.gitlab_client import GitLabClient
            return GitLabClient.get_or_create(context, state)
        elif 'bitbucket.org' in context.repo_url:
            from app.layer_3.plugins.bitbucket.client import BitbucketClient
            return BitbucketClient.get_or_create(context, state)
        elif 'codeberg.org' in context.repo_url:
            from app.layer_3.plugins.codeberg.codeberg_client import CodebergClient
            return CodebergClient.get_or_create(context, state)
        else:
            raise ValueError(f"Unsupported platform '{context.platform}' for plugin '{self.name}'")