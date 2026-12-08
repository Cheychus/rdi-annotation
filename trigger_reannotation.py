"""
Trigger reannotation of affected ARCs when a central
SSSOM mapping file has been updated.
"""

import os

# Map mapping filenames to GitLab project topics
MAPPING_TOPICS = {
    "bonares.sssom.tsv": "bonares",
    "edal.sssom.tsv": "e!dal",
    "lims.sssom.tsv": "lims",
}

# GitLab connection details
GITLAB_URL = os.getenv("GITLAB_URL")
GITLAB_TOKEN = os.getenv("GITLAB_API_TOKEN")
GITLAB_GROUP = os.getenv("GITLAB_GROUP")


def get_changed_mappings() -> list[str]:
    """
    Identify SSSOM mapping files changed in the GitHub push.
    """

    # TODO: Compare Git commit before and after the push
    # TODO: Filter for files in the mappings directory
    # TODO: Handle deleted mapping files separately

    return []


def get_affected_topics(mappings: list[str]) -> set[str]:
    """
    Determine which pRDIs are affected by the mapping changes.
    """

    return {
        MAPPING_TOPICS[mapping] for mapping in mappings if mapping in MAPPING_TOPICS
    }


def get_arc_projects(topic: str) -> list[dict]:
    """
    Retrieve ARC projects with the corresponding GitLab topic.
    """

    # TODO: Connect to the GitLab API
    # TODO: Retrieve projects within the specified GitLab group
    # TODO: Handle pagination and subgroups
    # TODO: Filter projects by topic
    # TODO: Exclude archived projects
    # TODO: Check whether annotation is enabled for the project

    return []


def trigger_pipeline(project: dict):
    """
    Start the existing ARC pipeline with annotation enabled.
    """

    # TODO: Retrieve project ID and default branch
    # TODO: Create pipeline via GitLab API
    # TODO: Pass APPLY_ANNOTATION=true
    # TODO: Pass the mapping version (Git commit SHA)
    # TODO: Check API response and log pipeline ID
    # TODO: Handle missing permissions and API errors

    pass


def main():
    changed_mappings = get_changed_mappings()

    if not changed_mappings:
        print("No mapping changes detected.")
        return

    affected_topics = get_affected_topics(changed_mappings)

    processed_projects = set()

    for topic in affected_topics:
        print(f"Processing topic: {topic}")

        projects = get_arc_projects(topic)

        for project in projects:

            # Avoid triggering the same project multiple times
            if project["id"] in processed_projects:
                continue

            trigger_pipeline(project)
            processed_projects.add(project["id"])


if __name__ == "__main__":
    main()
