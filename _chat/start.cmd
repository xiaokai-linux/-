@echo off
chcp 65001 >nul
title 线性代数 · AI 助教 本地服务
cd /d "%~dp0"

where node >nul 2>nul
if errorlevel 1 (
  echo.
  echo   没有找到 Node.js。
  echo   装一个 LTS 版本即可：https://nodejs.org/zh-cn
  echo.
  pause
  exit /b 1
)

node server.mjs --open

echo.
echo   服务已停止。
pause
