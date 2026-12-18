<#
.SYNOPSIS
PowerShell runner for standalone skill repository web-typescript-strict-refactoring.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/web-typescript-strict-refactoring'
)

$ErrorActionPreference = 'Stop'
$SkillId = '003'
$SkillSlug = 'web-typescript-strict-refactoring'
$RepoUrl = 'https://github.com/vbc-official/web-typescript-strict-refactoring.git'

$RequiredInputs = @(
    @{ Field = 'tsconfig.json Configuration'; Detail = 'Current compiler options, path aliases, target/module settings, and desired strictness flags.' },
    @{ Field = 'Target Modules or Error Log'; Detail = 'Output of `tsc --noEmit` or the specific files/APIs containing `any` or complex generic issues.' },
    @{ Field = 'Runtime Validation Library'; Detail = 'Preferred schema tool (e.g., Zod, Valibot, ArkType) or whether custom type predicate guards should be written.' },
    @{ Field = 'Compatibility Constraints'; Detail = 'Public library semver constraints or third-party `.d.ts` type definitions that cannot be modified directly.' }
)
$Checklist = @(
    'Updated `tsconfig.json` with strict compiler flags enabled.',
    'Refactored modules free of unsafe `any` and blind type assertions.',
    'Runtime-validated API/storage boundaries and exhaustive discriminated unions.',
    'Clean `tsc --noEmit` and ESLint pass in CI.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'TypeScript Strict Mode Migration and Type-Safe Generics'
            Category = 'Frontend & Web Engineering'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
