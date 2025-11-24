@echo off
echo 正在运行修复后的测试...
python test_fixed.py > fixed_test_output.txt 2>&1
if %errorlevel% equ 0 (
    echo 测试完成，查看输出结果:
    type fixed_test_output.txt
) else (
    echo 测试失败，查看错误信息:
    type fixed_test_output.txt
)
pause