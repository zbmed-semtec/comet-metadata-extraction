from enum import StrEnum, auto

class Source(StrEnum):
    platform_api = "Platform API"
    pattern = "Pattern"
    cff_file = "CFF File"
    readme = "README"
    bibtex = "BibTeX"
    open_alex = "OpenAlex"
    constant = "Constant"
    license_file = "License File"
    wayback_machine = "Wayback Machine"
    software_heritage = "Software Heritage"
    contributors_file = "Contributors File"
    changelog_file = "Changelog File"
    codemeta_json = "Codemeta JSON"
    connoss_file = "Connoss JSON"