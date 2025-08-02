# CodePulse Monitor - Folder Structure Organizer
# Run this script to organize the project structure

Write-Host "🚀 CodePulse Monitor - Organizing Folder Structure..." -ForegroundColor Cyan
Write-Host "=" * 60

# Create directories if they don't exist
$directories = @("scripts", "tools", "docs")
foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "✅ Created directory: $dir" -ForegroundColor Green
    }
}

# Move build scripts to scripts/
$buildFiles = @("build_exe.py", "build_config.py", "build_launcher.py", "quick_build.py")
foreach ($file in $buildFiles) {
    if (Test-Path $file) {
        Move-Item $file "scripts\" -Force
        Write-Host "📦 Moved $file to scripts/" -ForegroundColor Yellow
    }
}

# Move tools to tools/
$toolFiles = @("check_deps.py", "status_check.py", "error_check.py", "verify_setup.py", "fix_summary.py")
foreach ($file in $toolFiles) {
    if (Test-Path $file) {
        Move-Item $file "tools\" -Force
        Write-Host "🔧 Moved $file to tools/" -ForegroundColor Yellow
    }
}

# Move test files to tests/
$testFiles = Get-ChildItem -Name "*.py" | Where-Object { 
    $_ -like "test_*" -or $_ -like "*test*" -or $_ -eq "demo.py" -or $_ -eq "nasa_grade_demo.py" -or $_ -eq "integration_test.py" -or $_ -eq "simple_test.py" 
}
foreach ($file in $testFiles) {
    if (Test-Path $file) {
        Move-Item $file "tests\" -Force
        Write-Host "🧪 Moved $file to tests/" -ForegroundColor Yellow
    }
}

# Move documentation to docs/
$docFiles = Get-ChildItem -Name "*.md" | Where-Object { 
    $_ -ne "README.md" -and $_ -ne "FOLDER_STRUCTURE.md"
}
foreach ($file in $docFiles) {
    if (Test-Path $file) {
        Move-Item $file "docs\" -Force
        Write-Host "📚 Moved $file to docs/" -ForegroundColor Yellow
    }
}

# Move utils contents to tools/ and remove utils/
if (Test-Path "utils") {
    if (Test-Path "utils\*") {
        Copy-Item "utils\*" "tools\" -Recurse -Force
        Write-Host "🔧 Moved utils/* to tools/" -ForegroundColor Yellow
    }
    Remove-Item "utils" -Recurse -Force
    Write-Host "🗑️  Removed empty utils directory" -ForegroundColor Red
}

# Remove empty documentation directory if it exists
if (Test-Path "documentation") {
    if (!(Test-Path "documentation\*")) {
        Remove-Item "documentation" -Force
        Write-Host "🗑️  Removed empty documentation directory" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "🎉 Folder structure organized successfully!" -ForegroundColor Green
Write-Host "📖 See FOLDER_STRUCTURE.md for the complete layout" -ForegroundColor Cyan
Write-Host ""
Write-Host "✨ Your CodePulse Monitor is now professionally organized!" -ForegroundColor Magenta

# Display summary
Write-Host ""
Write-Host "📊 Summary:" -ForegroundColor White
Write-Host "  📦 Scripts moved to: scripts/" -ForegroundColor Yellow
Write-Host "  🔧 Tools moved to: tools/" -ForegroundColor Yellow  
Write-Host "  🧪 Tests moved to: tests/" -ForegroundColor Yellow
Write-Host "  📚 Docs moved to: docs/" -ForegroundColor Yellow
Write-Host ""

Read-Host "Press Enter to continue..."
