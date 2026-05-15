#!/usr/bin/env pwsh
# Git extension: create-worktree.ps1
# Creates or reuses a feature branch worktree under .worktrees/.
[CmdletBinding()]
param(
    [switch]$Json,
    [switch]$DryRun,
    [string]$ShortName,
    [Parameter()]
    [long]$Number = 0,
    [switch]$Timestamp,
    [switch]$Help,
    [Parameter(Position = 0, ValueFromRemainingArguments = $true)]
    [string[]]$FeatureDescription
)
$ErrorActionPreference = 'Stop'

if ($Help) {
    Write-Host "Usage: ./create-worktree.ps1 [-Json] [-DryRun] [-ShortName <name>] [-Number N] [-Timestamp] <feature description>"
    Write-Host ""
    Write-Host "Environment variables:"
    Write-Host "  GIT_BRANCH_NAME     Use this exact branch name, bypassing prefix/suffix generation"
    exit 0
}

if (-not $FeatureDescription -or $FeatureDescription.Count -eq 0) {
    Write-Error "Usage: ./create-worktree.ps1 [-Json] [-DryRun] [-ShortName <name>] [-Number N] [-Timestamp] <feature description>"
    exit 1
}

$featureDesc = ($FeatureDescription -join ' ').Trim()
if ([string]::IsNullOrWhiteSpace($featureDesc)) {
    Write-Error "Error: Feature description cannot be empty or contain only whitespace"
    exit 1
}

function Find-ProjectRoot {
    param([string]$StartDir)
    $current = Resolve-Path $StartDir
    while ($true) {
        foreach ($marker in @('.specify', '.git')) {
            if (Test-Path (Join-Path $current $marker)) { return $current }
        }
        $parent = Split-Path $current -Parent
        if ($parent -eq $current) { return $null }
        $current = $parent
    }
}

$projectRoot = Find-ProjectRoot -StartDir $PSScriptRoot
if (-not $projectRoot) { throw "Could not determine project root." }

$common = Join-Path $projectRoot ".specify/scripts/powershell/common.ps1"
if (Test-Path $common) { . $common }

if (Get-Command Get-RepoRoot -ErrorAction SilentlyContinue) {
    $repoRoot = Get-RepoRoot
} else {
    $repoRoot = $projectRoot
}

Set-Location $repoRoot
$specsDir = Join-Path $repoRoot 'specs'
$worktreesDir = Join-Path $repoRoot '.worktrees'

function Test-RepoHasGit {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { return $false }
    try {
        git -C $repoRoot rev-parse --is-inside-work-tree 2>$null | Out-Null
        return ($LASTEXITCODE -eq 0)
    } catch {
        return $false
    }
}

function ConvertTo-CleanBranchName {
    param([string]$Name)
    return $Name.ToLower() -replace '[^a-z0-9]', '-' -replace '-{2,}', '-' -replace '^-', '' -replace '-$', ''
}

function Get-BranchName {
    param([string]$Description)
    $stopWords = @(
        'i', 'a', 'an', 'the', 'to', 'for', 'of', 'in', 'on', 'at', 'by', 'with', 'from',
        'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had',
        'do', 'does', 'did', 'will', 'would', 'should', 'could', 'can', 'may', 'might', 'must', 'shall',
        'this', 'that', 'these', 'those', 'my', 'your', 'our', 'their', 'want', 'need', 'add', 'get', 'set'
    )
    $words = ($Description.ToLower() -replace '[^a-z0-9\s]', ' ') -split '\s+' | Where-Object { $_ }
    $meaningfulWords = @()
    foreach ($word in $words) {
        if ($stopWords -contains $word) { continue }
        if ($word.Length -ge 3 -or $Description -match "\b$($word.ToUpper())\b") {
            $meaningfulWords += $word
        }
    }
    if ($meaningfulWords.Count -gt 0) {
        $maxWords = if ($meaningfulWords.Count -eq 4) { 4 } else { 3 }
        return ($meaningfulWords | Select-Object -First $maxWords) -join '-'
    }
    return ((ConvertTo-CleanBranchName -Name $Description) -split '-' | Where-Object { $_ } | Select-Object -First 3) -join '-'
}

function Get-HighestNumberFromNames {
    param([string[]]$Names)
    [long]$highest = 0
    foreach ($name in $Names) {
        if ($name -match '^(\d{3,})-' -and $name -notmatch '^\d{8}-\d{6}-') {
            [long]$num = 0
            if ([long]::TryParse($matches[1], [ref]$num) -and $num -gt $highest) { $highest = $num }
        }
    }
    return $highest
}

function Get-HighestNumberFromDirectory {
    param([string]$Directory)
    if (-not (Test-Path $Directory)) { return 0 }
    $names = Get-ChildItem -Path $Directory -Directory | ForEach-Object { $_.Name }
    return Get-HighestNumberFromNames -Names $names
}

function Get-HighestNumberFromBranches {
    try {
        $branches = git branch -a 2>$null
        if ($LASTEXITCODE -ne 0 -or -not $branches) { return 0 }
        $names = $branches | ForEach-Object {
            $_.Trim() -replace '^\*?\s+', '' -replace '^remotes/[^/]+/', ''
        }
        return Get-HighestNumberFromNames -Names $names
    } catch {
        return 0
    }
}

function Get-NextFeatureNumber {
    [long]$highest = [Math]::Max(
        (Get-HighestNumberFromDirectory -Directory $specsDir),
        (Get-HighestNumberFromDirectory -Directory $worktreesDir)
    )
    if (Test-RepoHasGit) {
        $highest = [Math]::Max($highest, (Get-HighestNumberFromBranches))
    }
    return $highest + 1
}

if ($env:GIT_BRANCH_NAME) {
    $branchName = $env:GIT_BRANCH_NAME
    $branchNameUtf8ByteCount = [System.Text.Encoding]::UTF8.GetByteCount($branchName)
    if ($branchNameUtf8ByteCount -gt 244) {
        throw "GIT_BRANCH_NAME must be 244 bytes or fewer in UTF-8. Provided value is $branchNameUtf8ByteCount bytes."
    }
    if ($branchName -match '^(\d{8}-\d{6})-') {
        $featureNum = $matches[1]
    } elseif ($branchName -match '^(\d+)-') {
        $featureNum = $matches[1]
    } else {
        $featureNum = $branchName
    }
} else {
    $branchSuffix = if ($ShortName) { ConvertTo-CleanBranchName -Name $ShortName } else { Get-BranchName -Description $featureDesc }
    if ($Timestamp -and $Number -ne 0) {
        Write-Warning "[specify] Warning: -Number is ignored when -Timestamp is used"
        $Number = 0
    }
    if ($Timestamp) {
        $featureNum = Get-Date -Format 'yyyyMMdd-HHmmss'
    } else {
        if ($Number -eq 0) { $Number = Get-NextFeatureNumber }
        $featureNum = ('{0:000}' -f $Number)
    }
    $branchName = "$featureNum-$branchSuffix"
}

if ([System.Text.Encoding]::UTF8.GetByteCount($branchName) -gt 244) {
    throw "Branch name must be 244 bytes or fewer in UTF-8."
}

$worktreePath = Join-Path $worktreesDir $branchName
$featureDir = Join-Path (Join-Path $worktreePath 'specs') $branchName

function Get-ExistingWorktreePath {
    $currentPath = $null
    $targetBranch = "refs/heads/$branchName"
    $lines = git worktree list --porcelain 2>$null
    foreach ($line in $lines) {
        if ($line.StartsWith('worktree ')) {
            $currentPath = $line.Substring(9)
        } elseif ($line.StartsWith('branch ') -and $line.Substring(7) -eq $targetBranch) {
            return $currentPath
        }
    }
    return $null
}

if (-not $DryRun) {
    if (Test-RepoHasGit) {
        New-Item -ItemType Directory -Force -Path $worktreesDir | Out-Null
        $existingPath = Get-ExistingWorktreePath
        if ($existingPath) {
            $worktreePath = $existingPath
        } else {
            git show-ref --verify --quiet "refs/heads/$branchName"
            if ($LASTEXITCODE -eq 0) {
                git worktree add $worktreePath $branchName | Out-Null
            } else {
                git worktree add -b $branchName $worktreePath | Out-Null
            }
        }
        $featureDir = Join-Path (Join-Path $worktreePath 'specs') $branchName
    } else {
        [Console]::Error.WriteLine("[specify] Warning: Git repository not detected; skipped worktree creation for $branchName")
        $featureDir = Join-Path $specsDir $branchName
    }

    New-Item -ItemType Directory -Force -Path $featureDir | Out-Null
    @{ feature_directory = "specs/$branchName" } | ConvertTo-Json | Set-Content -Path (Join-Path $repoRoot '.specify/feature.json') -Encoding UTF8
}

if ($Json) {
    $obj = [PSCustomObject]@{
        BRANCH_NAME = $branchName
        FEATURE_NUM = $featureNum
        WORKTREE_PATH = $worktreePath
        FEATURE_DIR = $featureDir
    }
    if ($DryRun) { $obj | Add-Member -NotePropertyName 'DRY_RUN' -NotePropertyValue $true }
    $obj | ConvertTo-Json -Compress
} else {
    Write-Output "BRANCH_NAME: $branchName"
    Write-Output "FEATURE_NUM: $featureNum"
    Write-Output "WORKTREE_PATH: $worktreePath"
    Write-Output "FEATURE_DIR: $featureDir"
}
