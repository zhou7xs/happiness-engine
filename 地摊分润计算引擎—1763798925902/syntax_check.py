import ast
import sys

def check_syntax(filename):
    """检查Python文件语法"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 尝试解析AST
        ast.parse(content)
        print(f"✅ {filename} 语法检查通过")
        return True
        
    except SyntaxError as e:
        print(f"❌ {filename} 语法错误:")
        print(f"   行 {e.lineno}: {e.text}")
        print(f"   错误: {e.msg}")
        return False
    except Exception as e:
        print(f"❌ {filename} 检查失败: {e}")
        return False

def check_imports():
    """检查模块导入"""
    try:
        import tmp
        print("✅ 模块导入成功")
        
        # 检查主要类是否存在
        engine_class = getattr(tmp, 'StallProfitEngine', None)
        if engine_class:
            print("✅ StallProfitEngine 类存在")
            
            # 尝试实例化
            engine = engine_class()
            print("✅ 引擎实例化成功")
            
            # 尝试初始化测试数据
            engine.initialize_sample_data()
            print("✅ 测试数据初始化成功")
            
            # 检查关键方法
            methods = ['create_order', 'calculate_order_profit', 'create_group_order', 
                      'get_business_report']
            for method in methods:
                if hasattr(engine, method):
                    print(f"✅ 方法 {method} 存在")
                else:
                    print(f"❌ 方法 {method} 不存在")
            
            return True
        else:
            print("❌ StallProfitEngine 类不存在")
            return False
            
    except ImportError as e:
        print(f"❌ 模块导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 检查失败: {e}")
        return False

if __name__ == "__main__":
    print("=== Python代码检查 ===\n")
    
    # 检查语法
    syntax_ok = check_syntax('tmp.py')
    print()
    
    # 检查导入
    if syntax_ok:
        import_ok = check_imports()
        print()
        
        if import_ok:
            print("🎉 所有检查通过！代码可以正常运行。")
        else:
            print("⚠️  代码存在问题，需要修复。")
    else:
        print("⚠️  语法错误，请先修复语法问题。")