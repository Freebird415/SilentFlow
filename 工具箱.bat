@echo off
chcp 936 >nul
title SilentFlow - 工具箱
cd /d "%~dp0"

rem ============================================================
rem  SilentFlow · 工具箱（给不想敲命令的人用）
rem  GBK 编码 + CRLF；Windows 双击运行
rem ============================================================

set "HAS_PY=1"
where python >nul 2>&1
if errorlevel 1 set "HAS_PY="

:menu
cls
echo ============================================
echo    SilentFlow  ·  工具箱
echo ============================================
echo.
echo    1   仓库自检（check_repo.py --strict）
echo    2   运行单元测试
echo    3   查看 git 状态 + 最近提交
echo    4   拉取最新（走 拉取.bat）
echo    5   提交我的改动（走 提交.bat）
echo.
echo    6   打开 README
echo    7   打开 docs 目录
echo    8   打开 hardware 目录
echo    9   打开决策登记
echo    A   打开参考资料
echo    B   打开 logs 目录
echo    C   打开 GitHub 仓库网页
echo.
echo    0   退出
echo.
set "act="
set /p act="请输入序号后回车："
if "%act%"=="1" goto :selfcheck
if "%act%"=="2" goto :tests
if "%act%"=="3" goto :status
if "%act%"=="4" goto :pull
if "%act%"=="5" goto :commit
if "%act%"=="6" goto :readme
if "%act%"=="7" goto :docs
if "%act%"=="8" goto :hardware
if "%act%"=="9" goto :decisions
if /i "%act%"=="A" goto :refs
if /i "%act%"=="B" goto :logs
if /i "%act%"=="C" goto :github
if "%act%"=="0" exit /b 0
goto :menu

:selfcheck
if not defined HAS_PY (
    echo.
    echo [提示] 没有检测到 Python；请先安装 Python 3.10+ 并加入 PATH。
    echo.
    pause
    goto :menu
)
echo.
chcp 65001 >nul
python tools\check_repo.py --strict
chcp 936 >nul
echo.
pause
goto :menu

:tests
if not defined HAS_PY (
    echo.
    echo [提示] 没有检测到 Python；请先安装 Python 3.10+ 并加入 PATH。
    echo.
    pause
    goto :menu
)
echo.
chcp 65001 >nul
python -m unittest discover -s tools\tests -v
chcp 936 >nul
echo.
pause
goto :menu

:status
echo.
chcp 65001 >nul
git status --short
echo.
echo ---- 最近提交 ----
git log --oneline -5
chcp 936 >nul
echo.
pause
goto :menu

:pull
echo.
call "拉取.bat"
goto :menu

:commit
echo.
call "提交.bat"
goto :menu

:readme
start "" "README.md"
goto :menu

:docs
explorer "docs"
goto :menu

:hardware
explorer "hardware"
goto :menu

:decisions
start "" "项目记录\决策登记.md"
goto :menu

:refs
explorer "参考资料"
goto :menu

:logs
explorer "logs"
goto :menu

:github
start "" "https://github.com/Freebird415/SilentFlow"
goto :menu
