<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-consumer-protection-law2023.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-consumer-protection-law2023'
)

$ErrorActionPreference = 'Stop'
$SkillId = '091'
$SkillSlug = 'dgt-consumer-protection-law2023'
$RepoUrl = 'https://github.com/vbc-official/dgt-consumer-protection-law2023.git'

$RequiredInputs = @(
    @{ Field = 'Bộ Điều khoản & Hợp đồng mẫu'; Detail = 'Terms of Service, Điều kiện giao dịch chung, Chính sách đổi trả/hoàn tiền và Chính sách bảo hành.' },
    @{ Field = 'Quy trình giao dịch từ xa'; Detail = 'Luồng đặt hàng, xác nhận, hủy đơn, hoàn tiền và cung cấp thông tin trước khi ký kết hợp đồng.' },
    @{ Field = 'Cơ chế giải quyết khiếu nại'; Detail = 'Hotline, kênh chat, quy trình tiếp nhận và thời hạn phản hồi khiếu nại của người tiêu dùng.' },
    @{ Field = 'Quy mô nền tảng số'; Detail = 'Số lượng tài khoản người dùng hoạt động hằng năm để xác định có thuộc nhóm Nền tảng số lớn hay không.' }
)
$Checklist = @(
    'Báo cáo kiểm toán tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng 2023 và NĐ 55/2024/NĐ-CP.',
    'Bản sửa đổi Điều kiện giao dịch chung / Điều khoản sử dụng đã loại bỏ các điều khoản vô hiệu.',
    'Quy trình tiếp nhận, ưu tiên xử lý khiếu nại và hoàn tiền trong giao dịch từ xa.',
    'Checklist minh bạch thuật toán xếp hạng/quảng cáo và bảo vệ nhóm khách hàng dễ bị tổn thương.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Rà soát tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng trên nền tảng số'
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
