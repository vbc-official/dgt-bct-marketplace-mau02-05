<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-bct-marketplace-mau02-05.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-bct-marketplace-mau02-05'
)

$ErrorActionPreference = 'Stop'
$SkillId = '077'
$SkillSlug = 'dgt-bct-marketplace-mau02-05'
$RepoUrl = 'https://github.com/vbc-official/dgt-bct-marketplace-mau02-05.git'

$RequiredInputs = @(
    @{ Field = 'Hồ sơ pháp nhân sàn'; Detail = 'ĐKKD có ngành nghề phù hợp (dịch vụ sàn giao dịch TMĐT/cổng thông tin/trung gian), điều lệ hoặc quyết định thành lập.' },
    @{ Field = 'Kiến trúc kỹ thuật hệ thống'; Detail = 'Mô tả máy chủ, cơ sở dữ liệu, quy trình vận hành tài khoản người bán, người mua và cơ chế thanh toán.' },
    @{ Field = 'Quy chế hoạt động sàn'; Detail = 'Quy chế quản lý hoạt động sàn TMĐT, quy trình kiểm duyệt người bán, xử lý vi phạm và giải quyết tranh chấp.' },
    @{ Field = 'Mẫu hợp đồng dịch vụ'; Detail = 'Hợp đồng khung hoặc điều khoản điện tử giữa sàn TMĐT và thương nhân/tổ chức/cá nhân bán hàng.' }
)
$Checklist = @(
    'Đơn đăng ký thiết lập sàn TMĐT theo Mẫu 02 NĐ 248/2026/NĐ-CP.',
    'Đề án cung cấp dịch vụ TMĐT theo Mẫu 05 kèm sơ đồ kỹ thuật và nhân sự.',
    'Quy chế hoạt động sàn TMĐT và Mẫu hợp đồng cung cấp dịch vụ với người bán.',
    'Bộ tài khoản test (Buyer/Seller/Admin) và mã nhúng logo Tích đỏ sau khi được duyệt.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Đăng ký Sàn TMĐT trung gian (Tích đỏ Mẫu 02 và Đề án Mẫu 05 NĐ 248/2026)'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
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
