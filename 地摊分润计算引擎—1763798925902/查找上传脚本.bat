@echo off
chcp 65001 >nul
echo 正在查找 upload_to_github.bat 文件...
echo.

if exist "upload_to_github.bat" (
    echo ✅ 找到文件！
    echo 📁 位置: %cd%
    echo 📄 文件名: upload_to_github.bat
    echo.
    echo 🚀 是否立即运行? (y/n)
    set /p choice=请选择: 
    if /i "%choice%"=="y" (
        echo.
        echo 正在运行上传脚本...
        call upload_to_github.bat
    ) else (
        echo.
        echo 💡 手动运行方法:
        echo 1. 双击 upload_to_github.bat
        echo 2. 或右键选择"以管理员身份运行"
    )
) else (
    echo ❌ 未找到 upload_to_github.bat 文件
    echo.
    echo 📋 当前目录下的文件:
    dir /b *.bat
    echo.
    echo 🔍 请确认文件名是否正确
)

echo.
pause