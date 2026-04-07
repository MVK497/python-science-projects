@echo off
echo 运行 Hartree-Fock 测试程序...
echo.

cd /d %~dp0
call .venv\Scripts\python.exe test_hf.py

echo.
echo 测试执行完毕。
pause