@echo off
echo 运行 Hartree-Fock 计算程序...
echo.

cd /d %~dp0
call .venv\Scripts\python.exe hartree_fock.py

echo.
echo 程序执行完毕。
pause