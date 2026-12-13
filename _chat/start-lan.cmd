@echo off
chcp 65001 >nul
title 线性代数 · AI 助教（手机访问）
cd /d "%~dp0"

where node >nul 2>nul
if errorlevel 1 (
  echo.
  echo   没有找到 Node.js。装一个 LTS 版本即可：https://nodejs.org/zh-cn
  echo.
  pause
  exit /b 1
)

echo   手机和电脑连同一个 Wi-Fi，手机浏览器打开下面打印的 http://192.168.x.x:8099/
echo   第一次会弹 Windows 防火墙，选「允许访问」（专用网络即可）。
echo.

set HOST=0.0.0.0
node server.mjs

echo.
echo   服务已停止。
pause
