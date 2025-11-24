@echo off
chcp 65001 >nul
echo 幸福引擎自动上传脚本
echo ========================

set /p GITHUB_USERNAME=请输入您的GitHub用户名: 
if "%GITHUB_USERNAME%"=="" (
    echo ❌ GitHub用户名不能为空
    pause
    exit /b 1
)

set PROJECT_NAME=happiness-engine
set VERSION=1.0.0

echo 正在初始化Git仓库...
git init
git config user.name "Happiness Engine"
git config user.email "support@happiness-engine.com"

echo 正在添加文件...
git add .
git commit -m "feat: initial release v%VERSION%

- 幸福引擎首次正式发布
- 完整的分润计算功能
- 拼单和配送管理系统
- 详细的文档和测试"

echo 正在添加远程仓库...
git remote add origin https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%.git

echo 正在推送到GitHub...
git push -u origin main

echo 正在创建版本标签...
git tag -a v%VERSION% -m "Release version %VERSION%"
git push origin v%VERSION%

echo.
echo ✅ 上传完成！
echo 📦 GitHub仓库: https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%
echo 🎯 请创建GitHub Release: https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%/releases/new
echo.
echo 📋 下一步:
echo 1. 访问GitHub仓库
echo 2. 点击"Releases" → "Create a new release"
echo 3. 输入标签: v%VERSION%
echo 4. 标题: 幸福引擎 v%VERSION%
echo 5. 复制RELEASE_NOTES.md的内容到描述
echo 6. 点击"Publish release"
echo.
pause