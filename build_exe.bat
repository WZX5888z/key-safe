@echo off
chcp 65001 >nul
echo ========================================
echo   Key 保险箱 - 一键打包脚本
echo ========================================
echo.

where pyinstaller >nul 2>nul
if errorlevel 1 (
    echo [信息] 未检测到 PyInstaller，正在安装...
    pip install pyinstaller
    if errorlevel 1 (
        echo [错误] PyInstaller 安装失败
        pause
        exit /b 1
    )
)

echo [信息] 开始打包...
pyinstaller --onefile --windowed --name KeySafe key_safe.py

if errorlevel 1 (
    echo [错误] 打包失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo   打包完成！exe 文件位置：dist\KeySafe.exe
echo ========================================
pause
