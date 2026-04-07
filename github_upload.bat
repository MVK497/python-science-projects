@echo off
echo GitHub 上传助手
echo ===============
echo.
echo 请按照以下步骤操作：
echo.
echo 1. 打开浏览器访问: https://github.com/new
echo 2. 仓库名称填写: python-science-projects
echo 3. 描述填写: Python科学计算项目集合 - 猜数字游戏和Hartree-Fock量子化学计算
echo 4. 选择 Public 或 Private
echo 5. 不要勾选 "Add a README file"
echo 6. 点击 "Create repository"
echo.
echo 创建完成后，复制仓库的 URL (类似: https://github.com/your-username/python-science-projects.git)
echo.
set /p repo_url="请输入你的 GitHub 仓库 URL: "
echo.
echo 设置远程仓库...
"C:\Program Files\Git\bin\git.exe" remote remove origin 2>nul
"C:\Program Files\Git\bin\git.exe" remote add origin %repo_url%
echo.
echo 推送代码到 GitHub...
"C:\Program Files\Git\bin\git.exe" push -u origin master
echo.
echo 完成！请检查你的 GitHub 仓库。
pause