@echo off
chcp 65001 >nul
title Fast Subtitle Generator

echo ===============================================
echo      Fast Subtitle Generator - No Delay
echo ===============================================
echo Features:
echo   - Millisecond-level time control
echo   - Smart delay compensation
echo   - Preview function
echo   - Multiple video editor presets
echo   - Fully local processing, no API required
echo ===============================================
echo.

REM Check Python environment
echo [1/3] Checking Python environment...

python --version >nul 2>&1
if %errorlevel% == 0 (
    echo OK Python found: python
    set PYTHON_CMD=python
    goto :check_file
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    echo OK Python found: py
    set PYTHON_CMD=py
    goto :check_file
)

python3 --version >nul 2>&1
if %errorlevel% == 0 (
    echo OK Python found: python3
    set PYTHON_CMD=python3
    goto :check_file
)

echo ERROR: Python not found!
echo.
echo Please install Python 3.6 or higher:
echo https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation
echo.
pause
exit /b 1

:check_file
REM Check subtitle generator file
echo [2/3] Checking program file...
if exist "subtitle_generator_fast.py" (
    echo OK Found fast subtitle generator file
    set SUBTITLE_FILE=subtitle_generator_fast.py
    goto :check_tkinter
) else (
    echo ERROR: subtitle_generator_fast.py not found!
    echo.
    echo Please make sure these files are in the same directory:
    echo   - Fast Subtitle Generator.bat
    echo   - subtitle_generator_fast.py
    echo.
    pause
    exit /b 1
)

:check_tkinter
REM Check tkinter
echo [3/3] Checking GUI components...
%PYTHON_CMD% -c "import tkinter; print('OK tkinter components normal')" 2>nul
if %errorlevel% neq 0 (
    echo ERROR: tkinter components missing!
    echo.
    echo Solutions:
    echo 1. Reinstall Python, make sure to check "tcl/tk and IDLE"
    echo 2. Or try: pip install tk
    echo.
    pause
    exit /b 1
)

echo.
echo ===============================================
echo Starting Fast Subtitle Generator...
echo ===============================================
echo Tips:
echo   • First time users: try "Preview first 3 sentences"
echo   • If delayed: click corresponding video editor preset
echo   • Supports millisecond-level precision adjustment
echo ===============================================
echo.

REM Start program
%PYTHON_CMD% %SUBTITLE_FILE%

REM Check program exit status
if %errorlevel% neq 0 (
    echo.
    echo ===============================================
    echo Program exited abnormally
    echo ===============================================
    echo Possible causes:
    echo   1. Python environment issues
    echo   2. Program code errors
    echo   3. System permission issues
    echo.
    echo Suggestions:
    echo   1. Reinstall Python
    echo   2. Check program file integrity
    echo   3. Run as administrator
    echo.
    echo Technical support: Test with direct command
    echo   %PYTHON_CMD% %SUBTITLE_FILE%
    echo ===============================================
) else (
    echo.
    echo ===============================================
    echo Program closed normally
    echo ===============================================
)

pause

:check_file
REM 检查字幕生成器文件
echo [2/3] 检查程序文件...
if exist "subtitle_generator_fast.py" (
    echo ✓ 找到精准字幕生成器文件
    set SUBTITLE_FILE=subtitle_generator_fast.py
    goto :check_tkinter
) else (
    echo ✗ ERROR: 未找到 subtitle_generator_fast.py 文件!
    echo.
    echo 请确保以下文件在同一目录：
    echo   - 启动精准字幕生成器.bat
    echo   - subtitle_generator_fast.py
    echo.
    pause
    exit /b 1
)

:check_tkinter
REM 检查tkinter
echo [3/3] 检查GUI组件...
%PYTHON_CMD% -c "import tkinter; print('✓ tkinter组件正常')" 2>nul
if errorlevel 1 (
    echo ✗ ERROR: tkinter组件缺失!
    echo.
    echo 解决方案：
    echo 1. 重新安装Python，确保勾选 "tcl/tk and IDLE"
    echo 2. 或者尝试：pip install tk
    echo.
    pause
    exit /b 1
)

echo.
echo ===============================================
echo 🚀 启动精准字幕生成器...
echo ===============================================
echo 提示：
echo   • 首次使用建议先"预览前3句"测试时间
echo   • 如有延迟，点击对应剪辑软件预设按钮
echo   • 支持毫秒级精确调整
echo ===============================================
echo.

REM 启动程序
%PYTHON_CMD% %SUBTITLE_FILE%

REM 检查程序退出状态
if errorlevel 1 (
    echo.
    echo ===============================================
    echo ⚠️  程序异常退出
    echo ===============================================
    echo 可能的原因：
    echo   1. Python环境问题
    echo   2. 程序代码错误
    echo   3. 系统权限问题
    echo.
    echo 建议：
    echo   1. 重新安装Python
    echo   2. 检查程序文件完整性
    echo   3. 以管理员身份运行
    echo.
    echo 技术支持：直接运行命令测试
    echo   %PYTHON_CMD% %SUBTITLE_FILE%
    echo ===============================================
) else (
    echo.
    echo ===============================================
    echo ✓ 程序正常关闭
    echo ===============================================
)

pause