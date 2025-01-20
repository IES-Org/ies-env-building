import os
import sys
import platform
import json
import re
import subprocess
from dataclasses import dataclass
from enum import Enum
from typing import Optional, Tuple, List

import click


class PriorityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class IssueType(str, Enum):
    DEVELOP = "develop"
    BUGFIX = "bugfix"
    HOTFIX = "hotfix"


@dataclass
class IssueMetadata:
    number: str
    title: str
    issue_type: IssueType
    branch_name: str


def verify_gh_cli():
    """Verify GitHub CLI is available and authenticated"""
    try:
        subprocess.run(["gh", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise click.ClickException(
            "GitHub CLI (gh) not found. Please install it first."
        )

    try:
        subprocess.run(["gh", "auth", "status"], check=True, capture_output=True)
    except subprocess.CalledProcessError:
        raise click.ClickException(
            "Not authenticated with GitHub. Please run 'gh auth login' first."
        )


def debug_graphql(cmd: List[str], error: subprocess.CalledProcessError):
    """Debug a GraphQL command failure"""
    click.echo("\nDebug Information:")
    click.echo("Command:", " ".join(cmd))
    click.echo("\nError Output:", error.stderr)
    click.echo("\nStandard Output:", error.stdout)

    # Try to get more info about the current state
    try:
        owner = get_repo_owner()
        repo = get_repo_name()
        click.echo(f"\nRepository: {owner}/{repo}")

        # Test basic API access
        test_cmd = ["gh", "api", f"/repos/{owner}/{repo}"]
        result = subprocess.run(test_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            click.echo("\nAPI Access Test Failed:")
            click.echo(result.stderr)
        else:
            click.echo("\nAPI Access Test Succeeded")
    except Exception as e:
        click.echo(f"Could not get repository info: {e}")


def verify_git_clean():
    """Verify git working directory is clean"""
    result = subprocess.run(
        ["git", "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    if result.stdout.strip():
        if not click.confirm(
                "Working directory has uncommitted changes. Continue anyway?",
                default=False,
        ):
            raise click.Abort()


def get_default_branch() -> str:
    """Get the default branch (usually 'main')"""
    try:
        result = subprocess.run(
            ["gh", "repo", "view", "--json", "defaultBranchRef"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(result.stdout)
        return data["defaultBranchRef"]["name"]
    except (subprocess.CalledProcessError, KeyError, json.JSONDecodeError):
        return "develop"  # Fallback to develop


def get_repo_owner() -> str:
    """Get repository owner from git remote"""
    try:
        remote_url = subprocess.check_output(
            ["git", "remote", "get-url", "origin"],
            text=True
        ).strip()
        # Handle both HTTPS and SSH URLs
        if "github.com:" in remote_url:  # SSH
            owner = remote_url.split("github.com:")[1].split("/")[0]
        else:  # HTTPS
            owner = remote_url.split("github.com/")[1].split("/")[0]
        return owner
    except (subprocess.CalledProcessError, IndexError):
        raise click.ClickException("Could not determine repository owner")


def get_repo_name() -> str:
    """Get repository name from git remote"""
    try:
        remote_url = subprocess.check_output(
            ["git", "remote", "get-url", "origin"],
            text=True
        ).strip()
        # Handle both HTTPS and SSH URLs
        name = remote_url.split("/")[-1].replace(".git", "")
        return name
    except (subprocess.CalledProcessError, IndexError):
        raise click.ClickException("Could not determine repository name")


def get_project_id() -> Optional[str]:
    """Get project ID from repository variables"""
    try:
        result = subprocess.run(
            ["gh", "variable", "list", "--json", "name,value"],
            capture_output=True,
            text=True,
            check=True,
        )
        variables = json.loads(result.stdout)
        for var in variables:
            if var["name"] == "PROJECT_ID":
                return var["value"]
        return None
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        return None


def setup_submodules() -> bool:
    """Initialize and update required git submodules"""
    try:
        # Skip if we are in the ies-common or ies-ontology-template repository
        repo_name = get_repo_name()
        if repo_name == "ies-common" or repo_name == "ies-ontology-template":
            click.echo(f"ℹ️  Skipping submodule setup in {repo_name} repository")
            return True

        common_repo = "https://github.com/IES-Org/ies-common.git"
        submodule_path = "common"

        click.echo("🔍 Checking submodules...")

        # Check if submodule already exists
        if not os.path.exists(os.path.join(submodule_path, ".git")):
            click.echo("🔗 Adding common submodule...")
            subprocess.run(
                ["git", "submodule", "add", common_repo, submodule_path],
                check=True,
                capture_output=True,
            )

        # Update the submodule
        subprocess.run(
            ["git", "submodule", "update", "--init", "--recursive"],
            check=True,
            capture_output=True,
        )

        click.echo("✨ Submodules setup completed")
        return True

    except subprocess.CalledProcessError as e:
        click.echo(f"❌ Failed to setup submodules: {e.stderr}", err=True)
        return False


def setup_required_branches(title: str) -> Tuple[str, str]:
    """Create and push qa-ready/* and rc-ready/* branches if they don't exist"""
    try:
        # Get default branch (usually main)
        default_branch = get_default_branch()

        # Get list of existing branches
        result = subprocess.run(
            ["git", "branch", "-a"],  # Include remote branches
            capture_output=True,
            text=True,
            check=True,
        )
        existing_branches = result.stdout.strip().split('\n')
        existing_branches = [b.strip('* ').strip() for b in existing_branches]

        # Create branch names from title
        safe_title = re.sub(r"[^a-zA-Z0-9]", "-", title.lower())
        qa_ready_branch = f"qa-ready/{safe_title}"
        rc_ready_branch = f"rc-ready/{safe_title}"

        # Setup qa-ready branch
        if not any(b.endswith(qa_ready_branch) for b in existing_branches):
            click.echo(f"🌱 Creating {qa_ready_branch} branch...")
            subprocess.run(
                ["git", "checkout", f"origin/{default_branch}"],
                check=True,
                capture_output=True,
            )
            subprocess.run(
                ["git", "checkout", "-b", qa_ready_branch],
                check=True,
                capture_output=True,
            )
            click.echo(f"⬆️  Pushing {qa_ready_branch} branch to remote...")
            subprocess.run(
                ["git", "push", "-u", "origin", qa_ready_branch],
                check=True,
                capture_output=True,
            )
        else:
            click.echo(f"ℹ️  Branch {qa_ready_branch} already exists")

        # Setup rc-ready branch
        if not any(b.endswith(rc_ready_branch) for b in existing_branches):
            click.echo(f"🌱 Creating {rc_ready_branch} branch...")
            subprocess.run(
                ["git", "checkout", f"origin/{default_branch}"],
                check=True,
                capture_output=True,
            )
            subprocess.run(
                ["git", "checkout", "-b", rc_ready_branch],
                check=True,
                capture_output=True,
            )
            click.echo(f"⬆️  Pushing {rc_ready_branch} branch to remote...")
            subprocess.run(
                ["git", "push", "-u", "origin", rc_ready_branch],
                check=True,
                capture_output=True,
            )
        else:
            click.echo(f"ℹ️  Branch {rc_ready_branch} already exists")

        click.echo("✨ Branches setup completed")
        return qa_ready_branch, rc_ready_branch

    except subprocess.CalledProcessError as e:
        click.echo(f"❌ Failed to setup branches: {e.stderr}", err=True)
        return False


def setup_implementation_branch(issue_number: str, title: str, issue_type: IssueType, qa_ready_branch: str) -> str:
    """Create and switch to a new implementation branch"""
    try:
        # Generate branch name
        safe_title = re.sub(r"[^a-zA-Z0-9]", "-", title.lower())
        branch_name = f"{issue_type.value}/{safe_title}-{issue_number}"

        # Create branch from issue using GitHub CLI
        subprocess.run(
            [
                "gh", "issue", "develop",
                issue_number,
                "--base", qa_ready_branch,
                "--name", branch_name,
                "--checkout"
            ],
            check=True,
            capture_output=True,
        )

        return branch_name

    except subprocess.CalledProcessError as e:
        click.echo(f"Error creating branch: {e.stderr}", err=True)
        raise click.ClickException("Failed to create implementation branch")


def setup_labels() -> bool:
    """Run the labels setup workflow"""
    try:
        workflow_path = ".github/workflows/setup-labels.yml"

        # Check if workflow file exists
        if not os.path.exists(workflow_path):
            click.echo(f"❌ Workflow file not found: {workflow_path}", err=True)
            return False

        click.echo("🏷️  Running labels setup workflow...")
        subprocess.run(
            ["gh", "workflow", "run", "setup-labels.yml"],
            check=True,
            capture_output=True,
        )
        click.echo("✨ Labels setup workflow triggered successfully")
        return True

    except subprocess.CalledProcessError as e:
        click.echo(f"❌ Failed to run labels workflow: {e.stderr}", err=True)
        return False


def get_platform_type() -> str:
    """Determine the platform type more accurately"""
    system = platform.system().lower()
    if system == "darwin":
        return "macos"
    elif system == "linux":
        return "linux"
    elif system == "windows":
        return "windows"
    else:
        return "unknown"


def check_gh_cli() -> bool:
    """Check if GitHub CLI is installed"""
    try:
        subprocess.run(["gh", "--version"], check=True, capture_output=True)
        click.echo("✓ GitHub CLI is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        click.echo("❌ GitHub CLI (gh) is not installed", err=True)

        # Provide installation instructions based on platform
        platform_type = get_platform_type()
        if platform_type == "macos":
            click.echo("To install on macOS:")
            click.echo("  brew install gh")
        elif platform_type == "linux":
            click.echo("To install on Linux:")
            click.echo(
                "  curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg")
            click.echo(
                "  echo \"deb [signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main\" | sudo tee /etc/apt/sources.list.d/github-cli.list")
            click.echo("  sudo apt update")
            click.echo("  sudo apt install gh")
        elif platform_type == "windows":
            click.echo("To install on Windows:")
            click.echo("  winget install GitHub.cli")
            click.echo("  # or")
            click.echo("  choco install gh")
        return False


def check_just() -> bool:
    """Check if just is installed"""
    try:
        subprocess.run(["just", "--version"], check=True, capture_output=True)
        click.echo("✓ just is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        click.echo("❌ just is not installed", err=True)

        # Provide installation instructions based on platform
        platform_type = get_platform_type()
        if platform_type == "macos":
            click.echo("To install on macOS:")
            click.echo("  brew install just")
        elif platform_type == "linux":
            click.echo("To install on Linux:")
            click.echo("  curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s")
        elif platform_type == "windows":
            click.echo("To install on Windows:")
            click.echo("  winget install just")
            click.echo("  # or")
            click.echo("  choco install just")
        else:
            click.echo("Please visit https://just.systems/man/en/chapter_4.html for installation instructions")
        return False


def validate_branch_safe_title(title: str) -> bool:
    """
    Validate that a title will result in a valid git branch name.
    Raises ClickException if invalid.
    """
    # Convert title to branch-name format
    safe_title = re.sub(r"[^a-zA-Z0-9]", "-", title.lower())

    # Test if it would make a valid branch name when combined with type prefix
    test_branch = f"develop/{safe_title}-123"  # Using dummy issue number
    pattern = r"^(?!.*\.\.)(develop|bugfix)/(?![-./])[-a-zA-Z0-9]+(?:[-a-zA-Z0-9]+)*-(\d+)(?<!\.lock)$"

    if not re.match(pattern, test_branch):
        raise click.ClickException(
            "Issue title would result in invalid branch name. "
            "Title must only contain letters, numbers, and spaces. "
            "When converted to a branch name, it must not: "
            "start with '.', '-', or '/', "
            "contain '..', or "
            "end in '.lock'"
        )
    return True


def create_github_issue(
        title: str, body: str, labels: List[str], issue_type: IssueType
) -> IssueMetadata:
    """
    Create an issue and return its metadata

    Args:
        title (str): Issue title
        body (str): Issue body
        labels (List[str]): List of labels to add to the issue

    Returns:
        IssueMetadata: Metadata for the created issue
    """
    # Validate title will result in valid branch name
    validate_branch_safe_title(title)

    try:
        # Create the issue with appropriate prefix
        if issue_type == IssueType.DEVELOP:
            type_prefix = "[Development]"
        elif issue_type == IssueType.BUGFIX:
            type_prefix = "[Bugfix]"
        else:
            type_prefix = "[Hotfix]"

        result = subprocess.run(
            [
                "gh",
                "issue",
                "create",
                "--title",
                f"{type_prefix} {title}",
                "--body",
                body,
                *sum([["-l", label] for label in labels], []),  # Flatten label args
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        # Extract issue number from the URL in the output
        issue_url = result.stdout.strip()
        issue_number = issue_url.split("/")[-1]

        # Get the Project ID and add to project board
        project_id = get_project_id()

        if project_id:
            try:
                # Get issue node ID using REST API
                click.echo("🔍 Getting issue ID...")
                issue_query = subprocess.run(
                    ["gh", "api", f"/repos/{get_repo_owner()}/{get_repo_name()}/issues/{issue_number}"],
                    capture_output=True,
                    text=True,
                    check=True
                )

                issue_data = json.loads(issue_query.stdout)
                issue_id = issue_data["node_id"]  # GitHub's node ID for GraphQL

                # Add to project
                click.echo("📌 Adding to project board...")
                project_mutation_cmd = [
                    "gh", "api", "graphql",
                    "--raw-field",
                    f'query=mutation($projectId: ID!, $contentId: ID!) {{ addProjectV2ItemById(input: {{ projectId: $projectId, contentId: $contentId }}) {{ item {{ id }} }} }}',
                    "--raw-field", f'projectId={project_id}',
                    "--raw-field", f'contentId={issue_id}'
                ]

                project_mutation = subprocess.run(
                    project_mutation_cmd,
                    capture_output=True,
                    text=True,
                    check=True
                )

                if project_mutation.returncode == 0:
                    click.echo("✨ Added issue to project board")

            except subprocess.CalledProcessError as e:
                click.echo(f"Warning: Failed to add issue to project: {e.stderr}")
                # Continue since issue was created successfully
        else:
            click.echo("⚠️  Warning: PROJECT_ID not found. Issue won't be added to project board.")

    # Generate branch name (this will be done in setup_implementation_branch)
        safe_title = re.sub(r"[^a-zA-Z0-9]", "-", title.lower())
        branch_name = f"{issue_type.value}/{safe_title}-{issue_number}"

        return IssueMetadata(
            number=issue_number,
            title=title,
            issue_type=issue_type,
            branch_name=branch_name,
        )

    except subprocess.CalledProcessError as e:
        click.echo(f"Error creating issue: {e.stderr}", err=True)
        if "could not create issue" in str(e.stderr):
            click.echo(
                "Please check that you're authenticated with 'gh auth status'"
            )
        raise


def check_branch_status() -> Tuple[bool, bool, bool]:
    """Check branch status returning (has_local_changes, has_unpushed, has_unmerged)"""
    # Check for local changes
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    has_local_changes = bool(status.stdout.strip())

    # Check for unpushed commits
    unpushed = subprocess.run(
        ["git", "log", "@{u}..HEAD", "--oneline"],
        capture_output=True,
        text=True,
        check=True,
    )
    has_unpushed = bool(unpushed.stdout.strip())

    # Check for unmerged changes
    unmerged = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        capture_output=True,
        text=True,
        check=True,
    )
    has_unmerged = bool(unmerged.stdout.strip())

    return has_local_changes, has_unpushed, has_unmerged


def sync_remote_branch(branch_name: str, force: bool = False):
    """Sync local branch with remote"""
    try:
        # Fetch the latest from remote
        click.echo("📡 Fetching remote changes...")
        subprocess.run(
            ["git", "fetch", "origin"], check=True, capture_output=True
        )

        # Check if branch exists remotely
        remote_exists = subprocess.run(
            ["git", "ls-remote", "--heads", "origin", branch_name],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

        if not remote_exists:
            raise click.ClickException(f"Branch {branch_name} does not exist on remote")

        # Check branch status
        has_local_changes, has_unpushed, has_unmerged = check_branch_status()

        # Handle local changes
        if has_local_changes:
            if force:
                click.echo("⚠️ Stashing local changes...")
                subprocess.run(["git", "stash"], check=True)
            else:
                raise click.ClickException(
                    "You have local changes. Commit, stash, or use --force to proceed"
                )

        # Handle unpushed commits
        if has_unpushed:
            if force:
                click.echo("⚠️ Resetting to remote branch...")
                subprocess.run(
                    ["git", "reset", "--hard", f"origin/{branch_name}"],
                    check=True
                )
            else:
                raise click.ClickException(
                    "You have unpushed commits. Push them or use --force to proceed"
                )

        # Handle unmerged changes
        if has_unmerged:
            raise click.ClickException(
                "You have unmerged changes. Resolve conflicts first"
            )

        # Create/update local branch tracking remote
        click.echo("🔄 Updating local branch...")
        subprocess.run(
            ["git", "checkout", "-B", branch_name, f"origin/{branch_name}"],
            check=True,
            capture_output=True,
        )

        # Pop stashed changes if we stashed them
        if force and has_local_changes:
            click.echo("📝 Reapplying local changes...")
            subprocess.run(["git", "stash", "pop"], check=True)

        click.echo("✨ Branch synchronized successfully")

    except subprocess.CalledProcessError as e:
        raise click.ClickException(f"Failed to sync branch: {e}")


@click.group()
def cli():
    """CLI for managing GitHub issues and workflows"""
    pass


@cli.command()
def setup_repo():
    """Set up repository with develop branch and required tools"""
    success_count = 0
    total_steps = 2  # Minimum required steps

    click.echo("🔧 Setting up repository...")

    # Check for gh CLI installation
    check_gh_cli()

    # Check for just installation
    check_just()

    # Verify GitHub CLI authentication
    try:
        verify_gh_cli()
        click.echo("✓ GitHub CLI authenticated")
    except click.ClickException as e:
        click.echo(f"❌ {str(e)}", err=True)
        return

    # Setup submodules
    if setup_submodules():
        success_count += 1

    # Setup labels
    if setup_labels():
        success_count += 1

    # Final status report
    if success_count == total_steps:
        click.echo("🎉 Repository setup completed successfully!")
    else:
        click.echo(f"⚠️  Repository setup completed with {total_steps - success_count} failures")
        click.echo("Please check the logs above and fix any issues manually")


@cli.command()
@click.option(
    "--issue_type",
    "-t",
    type=click.Choice([t.value for t in IssueType], case_sensitive=False),
    prompt="Issue type",
    help="Type of issue to create",
)
@click.option(
    "--title",
    prompt="Issue title",
    help="Title of the issue"
)
@click.option(
    "--review",
    "-r",
    prompt="Review branch suffix (not required for hotfixes)",
    default="",
    help="Suffix for qa-ready and rc-ready branches. Uses issue title if not provided.",
)
@click.option(
    "--description",
    "-d",
    prompt="Issue description",
    help="Detailed description of the issue",
)
@click.option(
    "--acceptance",
    "-a",
    prompt="Acceptance criteria",
    help="What needs to be true for this issue to be complete",
)
@click.option(
    "--priority",
    "-p",
    type=click.Choice([p.value for p in PriorityLevel], case_sensitive=False),
    prompt="Priority level",
    help="Priority level of the issue",
)
@click.option(
    "--size",
    "-s",
    type=click.Choice(["xs", "s", "m", "l", "xl"], case_sensitive=False),
    prompt="Size estimate",
    help="Estimated size of the issue",
)
def create_issue(
        issue_type: str,
        title: str,
        review: str,
        description: str,
        acceptance: str,
        priority: str,
        size: str,
):
    """Create a new issue and set up implementation branch"""
    # Convert to enum first
    issue_type_enum = IssueType(issue_type)

    # Warn if review provided for hotfix
    if issue_type_enum == IssueType.HOTFIX and review:
        click.echo("Note: --review option is ignored for hotfix issues", err=True)
        review = ""  # Clear it

    verify_gh_cli()
    verify_git_clean()

    issue_type = IssueType(issue_type)

    # Use review suffix if provided, otherwise use title
    branch_suffix = review if review else title

    # Create implementation section based on issue type
    if issue_type == IssueType.HOTFIX:
        implementation_text = """## Implementation
🔄 Implementation branch will be created and linked to the issue.
🔄 PRs should target `main` branch."""
    else:
        implementation_text = f"""## Implementation
🔄 Implementation branch will be created and linked to the issue.
🔄 PRs should target `qa-ready/{branch_suffix}` branch."""

    body = f"""## Description
{description}

## Acceptance Criteria
{acceptance}

## Type
{'Development' if issue_type == IssueType.DEVELOP else 'Bugfix' if issue_type == IssueType.BUGFIX else 'Hotfix'}

## Priority
{priority}

## Size
{size}

{implementation_text}"""

    try:
        # Create issue
        metadata = create_github_issue(
            title=title,
            body=body,
            labels=[
                "enhancement" if issue_type == IssueType.DEVELOP else "bug" if issue_type == IssueType.BUGFIX else "hotfix",
                f"priority:{priority}",
                f"size:{size}",
            ],
            issue_type=issue_type,
        )
        click.echo(
            f"✨ {issue_type.value.title()} issue '{title}' created as issue #{metadata.number}"
        )

        # For hotfixes, we don't create qa/rc branches, just the implementation branch
        if issue_type == IssueType.HOTFIX:
            # Create and switch to hotfix branch from main
            branch_name = setup_implementation_branch(
                qa_ready_branch="main",  # Use main as base for hotfixes
                issue_number=metadata.number,
                title=title,
                issue_type=issue_type,
            )
        else:
            # Set up required branches with provided suffix or title
            qa_ready_branch, rc_ready_branch = setup_required_branches(branch_suffix)

            # Create and switch to the implementation branch from the qa-ready branch
            branch_name = setup_implementation_branch(
                qa_ready_branch=qa_ready_branch,
                issue_number=metadata.number,
                title=title,
                issue_type=issue_type,
            )

        click.echo(f"🌿 Created and switched to branch '{branch_name}'")

    except click.ClickException as e:
        click.echo(f"Error: {e}", err=True)


@cli.command()
@click.option(
    "--base-suffix",
    "-b",
    help="Suffix for qa-ready target branch (ignored for hotfix)",
    default="",
    prompt="Review suffix - leave blank for default (ignored for hotfix)"
)
@click.option("--draft/--no-draft", default=False, help="Create as draft PR")
def create_pr(base_suffix: str = "", draft: bool = False):
    """Create a pull request for the current branch"""
    verify_gh_cli()

    try:
        # Get current branch name
        current_branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], text=True
        ).strip()

        # Extract branch type and title from branch name
        match = re.match(r"(develop|bugfix|hotfix)/(.*)-(\d+)", current_branch)
        if not match:
            raise click.ClickException(
                "Current branch doesn't follow the naming convention (develop/title-number, bugfix/title-number, or hotfix/title-number)"
            )

        branch_type = match.group(1)
        title = match.group(2)
        issue_number = match.group(3)

        # Determine target branch
        if branch_type in ['develop', 'bugfix']:
            # Use provided suffix or extract from current branch
            suffix = base_suffix if base_suffix else title
            target_branch = f"qa-ready/{suffix}"

            # Check if target branch exists
            check_branch = subprocess.run(
                ["git", "rev-parse", "--verify", f"origin/{target_branch}"],
                capture_output=True,
                text=True,
            )
            if check_branch.returncode != 0:
                raise click.ClickException(
                    f"Target branch '{target_branch}' does not exist"
                )
        else:  # hotfix
            if base_suffix:
                click.echo("Note: --base-suffix is ignored for hotfix PRs", err=True)

            # Get default branch for hotfix target
            result = subprocess.run(
                ["gh", "repo", "view", "--json", "defaultBranchRef"],
                capture_output=True,
                text=True,
                check=True,
            )
            default_branch = json.loads(result.stdout)["defaultBranchRef"]["name"]
            target_branch = default_branch

        # Get issue details
        issue_data = subprocess.run(
            ["gh", "issue", "view", issue_number, "--json", "title,labels"],
            capture_output=True,
            text=True,
            check=True,
        )
        issue = json.loads(issue_data.stdout)

        # Create PR with reference to issue
        cmd = [
            "gh",
            "pr",
            "create",
            "--base",
            target_branch,
            "--title",
            issue["title"],
            "--body",
            f"Closes #{issue_number}",
        ]

        # Add appropriate labels based on branch type and draft status
        type_label = "enhancement" if branch_type == "develop" else "bug" if branch_type == "bugfix" else "hotfix"
        cmd.extend(["-l", type_label])

        if draft:
            # Add WIP label and create PR as draft
            cmd.extend(["-l", "wip"])
            cmd.append("--draft")
        else:
            # Add ready-for-review label
            cmd.extend(["-l", "ready-for-review"])

        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        pr_url = result.stdout.strip()

        # Extract PR number from URL
        pr_number = pr_url.split('/')[-1]

        click.echo(f"🎉 Pull request created: {pr_url}")

    except subprocess.CalledProcessError as e:
        # Display the actual error message from GitHub CLI
        error_msg = e.stderr if e.stderr else str(e)
        click.echo(f"Error creating PR: {error_msg}", err=True)
    except json.JSONDecodeError as e:
        click.echo(f"Error parsing JSON response: {e}", err=True)


@cli.command()
@click.argument("branch_name", required=False)
@click.option(
    "--force",
    "-f",
    is_flag=True,
    help="Force sync, stashing local changes",
)
def sync(branch_name: Optional[str] = None, force: bool = False):
    """Sync local repository with remote changes"""
    verify_gh_cli()

    try:
        if not branch_name:
            # Get current branch
            branch_name = subprocess.check_output(
                ["git", "rev-parse", "--abbrev-ref", "HEAD"],
                text=True
            ).strip()

        click.echo(f"🔍 Checking branch: {branch_name}")

        # Sync the branch
        sync_remote_branch(branch_name, force)

    except click.ClickException as e:
        click.echo(f"Error: {e}", err=True)


if __name__ == "__main__":
    cli()
