# Installs this setup on Windows by COPYING it into ~/.claude (links need admin rights).
# After "git pull", run it again. Replaced files are moved to a backup folder, never deleted.
$ErrorActionPreference = 'Stop'
$src = $PSScriptRoot
$dest = if ($env:CLAUDE_HOME) { $env:CLAUDE_HOME } else { Join-Path $HOME '.claude' }
$skills = Join-Path $dest 'skills'
$backup = Join-Path $dest ('backup-' + (Get-Date -Format 'yyyyMMddHHmmssfff'))

function Backup-Item([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return }
    New-Item -ItemType Directory -Force -Path $backup | Out-Null
    Move-Item -LiteralPath $path -Destination $backup
    Write-Host "backup   $path -> $backup"
}

New-Item -ItemType Directory -Force -Path $skills | Out-Null

# skills from earlier versions of this setup
foreach ($old in 'khanh-project-architecture', 'git-workflow') {
    Backup-Item (Join-Path $skills $old)
}

$claudeMd = Join-Path $dest 'CLAUDE.md'
Backup-Item $claudeMd
Copy-Item -LiteralPath (Join-Path (Join-Path $src 'global') 'CLAUDE.md') -Destination $claudeMd
Write-Host "copied   $claudeMd"

foreach ($skill in Get-ChildItem -LiteralPath (Join-Path $src 'skills') -Directory) {
    $target = Join-Path $skills $skill.Name
    Backup-Item $target
    Copy-Item -LiteralPath $skill.FullName -Destination $target -Recurse
    Write-Host "copied   $target"
}

Write-Host "`nDone. Restart Claude Code / VS Code."
