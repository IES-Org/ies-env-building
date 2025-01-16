# This is a common justfile shared across all IES projects
# It provides equivalent functionality to the github.py script

# Set shell for commands
set shell := ["bash", "-c"]

# Default recipe to show help
default:
    @just --list

# Check required tools are installed
check-tools:
    #!/usr/bin/env bash
    echo "🔧 Checking required tools..."

    # Check gh CLI
    if ! command -v gh &> /dev/null; then
        echo "❌ GitHub CLI (gh) is not installed"

        # Get platform-specific instructions
        if [[ "$OSTYPE" == "darwin"* ]]; then
            echo "To install on macOS:"
            echo "  brew install gh"
        elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
            echo "To install on Linux:"
            echo "  curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg"
            echo "  echo \"deb [signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main\" | sudo tee /etc/apt/sources.list.d/github-cli.list"
            echo "  sudo apt update"
            echo "  sudo apt install gh"
        elif [[ "$OSTYPE" == "msys"* ]]; then
            echo "To install on Windows:"
            echo "  winget install GitHub.cli"
            echo "  # or"
            echo "  choco install gh"
        fi
        exit 1
    else
        echo "✓ GitHub CLI is installed"
    fi

    # Check gh auth status
    if ! gh auth status &> /dev/null; then
        echo "❌ Not authenticated with GitHub"
        echo "Please run 'gh auth login' first"
        exit 1
    else
        echo "✓ GitHub CLI authenticated"
    fi

# Setup repository with required configuration
setup-repo: check-tools
    #!/usr/bin/env bash
    echo "🔧 Setting up repository..."

    # Setup submodules
    repo_name=$(basename $(git rev-parse --show-toplevel))
    if [[ "$repo_name" != "ies-common" && "$repo_name" != "ies-ontology-template" ]]; then
        echo "🔗 Setting up submodules..."
        git submodule add https://github.com/IES-Org/ies-common.git common || true
        git submodule update --init --recursive
    else
        echo "ℹ️ Skipping submodule setup in $repo_name repository"
    fi

    # Setup labels
    echo "🏷️ Setting up labels..."
    gh workflow run setup-labels.yml

    echo "✨ Repository setup completed"

# Validate branch name safety
validate-branch-name branch_name:
    #!/usr/bin/env bash
    pattern="^(develop|bugfix|hotfix)/[a-zA-Z0-9][-a-zA-Z0-9]*-[0-9]+$"
    if ! [[ "$branch_name" =~ $pattern ]]; then
        echo "❌ Invalid branch name: $branch_name"
        echo "Branch names must:"
        echo "- Start with develop/, bugfix/, or hotfix/"
        echo "- Contain only letters, numbers, and hyphens"
        echo "- Not start with a hyphen after the prefix"
        echo "- End with an issue number"
        exit 1
    fi

# Create a new issue and associated branches
issue:
    #!/usr/bin/env bash
    echo "📝 Creating new issue request..."

    # Check for clean working directory
    if [[ -n $(git status --porcelain) ]]; then
        read -p "Working directory has uncommitted changes. Continue? [y/N] " response
        if [[ ! "$response" =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi

    # Prompt for issue details
    PS3="Select type: "
    select type in "develop" "bugfix" "hotfix"; do
        if [[ -n "$type" ]]; then break; fi
    done

    read -p "Title: " title
    read -p "Description: " description
    read -p "Acceptance criteria: " acceptance

    if [[ "$type" != "hotfix" ]]; then
        read -p "Review branch suffix (leave empty to use title): " review
    fi

    PS3="Select priority: "
    select priority in "low" "medium" "high"; do
        if [[ -n "$priority" ]]; then break; fi
    done

    PS3="Select size: "
    select size in "xs" "s" "m" "l" "xl"; do
        if [[ -n "$size" ]]; then break; fi
    done

    # Generate branch-safe title
    safe_title=$(echo "$title" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-zA-Z0-9]/-/g')

    # Validate that title will create valid branch names
    test_branch="$type/$safe_title-123"
    just validate-branch-name "$test_branch"

    # Set up required branches if not hotfix
    if [[ "$type" != "hotfix" ]]; then
        echo "🌱 Creating required branches..."
        git fetch origin main

        # Use review suffix if provided, otherwise use safe title
        branch_suffix="${review:-$safe_title}"

        qa_branch="qa-ready/$branch_suffix"
        rc_branch="rc-ready/$branch_suffix"

        # Create qa-ready branch if it doesn't exist
        if ! git ls-remote --heads origin "$qa_branch" | grep -q "$qa_branch"; then
            git checkout -b "$qa_branch" origin/main
            git push -u origin "$qa_branch"
            echo "✨ Created $qa_branch"
        else
            echo "ℹ️ Branch $qa_branch already exists"
        fi

        # Create rc-ready branch if it doesn't exist
        if ! git ls-remote --heads origin "$rc_branch" | grep -q "$rc_branch"; then
            git checkout -b "$rc_branch" origin/main
            git push -u origin "$rc_branch"
            echo "✨ Created $rc_branch"
        else
            echo "ℹ️ Branch $rc_branch already exists"
        fi
    fi

    # Create issue with labels
    type_prefix="[Development]"
    type_label="enhancement"
    if [[ "$type" == "bugfix" ]]; then
        type_prefix="[Bugfix]"
        type_label="bug"
    elif [[ "$type" == "hotfix" ]]; then
        type_prefix="[Hotfix]"
        type_label="hotfix"
    fi

    # Prepare implementation text based on type
    if [[ "$type" == "hotfix" ]]; then
        impl_text="🔄 Implementation branch will be created and linked to the issue.\n🔄 PRs should target \`main\` branch."
    else
        review_branch="${review:-$safe_title}"
        impl_text="🔄 Implementation branch will be created and linked to the issue.\n🔄 PRs should target \`qa-ready/$review_branch\` branch."
    fi

    issue_data=$(gh issue create \
        --title "$type_prefix $title" \
        --body "## Description
$description

## Type
$type

## Acceptance Criteria
$acceptance

## Priority
${priority^^}

## Size
${size^^}

## Implementation
$impl_text" \
        --label "$type_label" \
        --label "priority:$priority" \
        --label "size:$size" \
        --json number,url)

    # Extract issue number
    issue_number=$(echo $issue_data | jq -r .number)

    # Use gh issue develop to create and link implementation branch
    if [[ "$type" == "hotfix" ]]; then
        base_branch="main"
    else
        base_branch="$qa_branch"
    fi

    impl_branch="$type/$safe_title-$issue_number"
    gh issue develop "$issue_number" --base "$base_branch" --name "$impl_branch" --checkout

    # Create implementation file
    impl_file="$type-implementation-$issue_number.md"
    echo "# ${type^} Implementation for Issue #$issue_number" > "$impl_file"
    echo "" >> "$impl_file"
    echo "Implements #$issue_number" >> "$impl_file"
    echo "" >> "$impl_file"
    echo "## Overview" >> "$impl_file"
    echo "This branch implements the $([[ "$type" == "develop" ]] && echo "feature request" || echo "$type") from issue #$issue_number." >> "$impl_file"
    echo "" >> "$impl_file"
    echo "## Implementation Status" >> "$impl_file"
    echo "🚧 In Progress" >> "$impl_file"

    git add "$impl_file"
    git commit -m "$([[ "$type" == "develop" ]] && echo "feat" || echo "fix"): initial commit for #$issue_number"
    git push origin "$impl_branch"

    echo "✨ Issue created: #$issue_number"
    if [[ "$type" != "hotfix" ]]; then
        echo "🌿 Created branches:"
        echo "   - $qa_branch"
        echo "   - $rc_branch"
        echo "   - $impl_branch (current)"
    else
        echo "🌿 Created implementation branch: $impl_branch (current)"
    fi

# Create a pull request
create-pr base="" draft="false":
    #!/usr/bin/env bash
    echo "📝 Creating pull request..."

    # Get current branch
    current_branch=$(git rev-parse --abbrev-ref HEAD)

    # Extract branch type and issue number
    if [[ ! "$current_branch" =~ ^(develop|bugfix|hotfix)/([^-]+)-([0-9]+)$ ]]; then
        echo "❌ Current branch doesn't follow the naming convention"
        exit 1
    fi

    branch_type="${BASH_REMATCH[1]}"
    issue_number="${BASH_REMATCH[3]}"

    # Determine target branch based on type
    if [[ -z "$base" ]]; then
        if [[ "$branch_type" == "hotfix" ]]; then
            base="main"
        else
            read -p "Target qa-ready/* branch: " base
            if [[ ! "$base" =~ ^qa-ready/ ]]; then
                echo "❌ Invalid target branch. ${branch_type}/* branches must target a qa-ready/* branch"
                exit 1
            fi
        fi
    fi

    # Get issue details
    issue_title=$(gh issue view $issue_number --json title --jq .title)

    # Create PR
    draft_flag=""
    if [[ "$draft" == "true" ]]; then
        draft_flag="--draft"
    fi

    # Add appropriate labels
    type_label="enhancement"
    if [[ "$branch_type" == "bugfix" ]]; then
        type_label="bug"
    elif [[ "$branch_type" == "hotfix" ]]; then
        type_label="hotfix"
    fi

    gh pr create \
        --base "$base" \
        --title "$issue_title" \
        --body "Closes #$issue_number" \
        --label "$type_label" \
        --label "ready-for-review" \
        $draft_flag

# Sync current branch with remote
sync branch="" force="false":
    #!/usr/bin/env bash
    echo "🔄 Syncing with remote..."

    # Use current branch if none specified
    if [[ -z "$branch" ]]; then
        branch=$(git rev-parse --abbrev-ref HEAD)
    fi

    # Fetch latest changes
    git fetch origin

    # Check if branch exists remotely
    if ! git ls-remote --heads origin "$branch" | grep -q "$branch"; then
        echo "❌ Branch $branch does not exist on remote"
        exit 1
    fi

    # Handle local changes
    if [[ -n $(git status --porcelain) ]]; then
        if [[ "$force" == "true" ]]; then
            echo "⚠️ Stashing local changes..."
            git stash
        else
            echo "❌ You have local changes. Commit, stash, or use --force to proceed"
            exit 1
        fi
    fi

    # Check for unpushed commits
    if [[ -n $(git log @{u}..HEAD) ]]; then
        if [[ "$force" == "true" ]]; then
            echo "⚠️ Resetting to remote branch..."
            git reset --hard "origin/$branch"
        else
            echo "❌ You have unpushed commits. Push them or use --force to proceed"
            exit 1
        fi
    fi

    # Check for unmerged changes
    if [[ -n $(git diff --name-only --diff-filter=U) ]]; then
        echo "❌ You have unmerged changes. Resolve conflicts first"
        exit 1
    fi

    # Sync branch
    git checkout -B "$branch" "origin/$branch"

    # Restore stashed changes if necessary
    if [[ "$force" == "true" ]] && [[ -n $(git stash list) ]]; then
        echo "📝 Reapplying local changes..."
        git stash pop
    fi

    echo "✨ Branch synchronized successfully"

# Validate ontology files
validate:
    @echo "Validating ontology files..."
    gh workflow run ontology-validation.yml

# Run all tests
test: validate
    @echo "Running tests..."
    gh workflow run tests.yml

# Build documentation
docs:
    @echo "Building documentation..."
    gh workflow run doc-build.yml
