from enum import StrEnum

class Source(StrEnum):
    bibtex = "BibTeX"
    cff_file = "CFF File"
    changelog_file = "Changelog File"
    codemeta_json = "Codemeta JSON"
    connoss_file = "Connoss JSON"
    constant = "Constant"
    contributors_file = "Contributors File"
    license_file = "License File"
    llm_readme = "LLM README"
    open_alex = "OpenAlex"
    pattern = "Pattern"
    platform_api = "Platform API"
    readme = "README"
    software_heritage = "Software Heritage"
    wayback_machine = "Wayback Machine"