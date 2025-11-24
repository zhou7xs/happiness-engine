@echo off
echo 正在运行地摊分润计算引擎测试...
python test_engine.py > test_output.txt 2>&1
echo.
echo 测试输出已保存到 test_output.txt
echo.
type test_output.txt
pause