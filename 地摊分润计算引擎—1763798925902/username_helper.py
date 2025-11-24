#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub用户名填写助手
"""

def check_username_format(username):
    """检查用户名格式"""
    if not username:
        return False, "用户名不能为空"
    
    if username.startswith('@'):
        return False, "用户名不需要@符号"
    
    if '://' in username or 'github.com' in username:
        return False, "只需要用户名部分，不需要完整URL"
    
    if ' ' in username:
        return False, "用户名不能包含空格"
    
    if len(username) < 3:
        return False, "用户名长度至少3位"
    
    if len(username) > 39:
        return False, "用户名长度不能超过39位"
    
    return True, "格式正确"

def show_examples():
    """显示示例"""
    print("📋 GitHub用户名示例:")
    print("=" * 40)
    print("✅ 正确格式:")
    print("  - zhangsan123")
    print("  - john_doe")
    print("  - hello-world")
    print("  - myname88")
    print()
    print("❌ 错误格式:")
    print("  - @zhangsan123 (不需要@)")
    print("  - https://github.com/zhangsan123 (只需要用户名)")
    print("  - My Name (不能有空格)")
    print("  - my@email.com (不能是邮箱)")
    print()

def main():
    """主函数"""
    print("=== GitHub用户名填写助手 ===\n")
    
    show_examples()
    
    while True:
        username = input("🎯 请输入您的GitHub用户名: ").strip()
        
        # 检查格式
        is_valid, message = check_username_format(username)
        
        if is_valid:
            print(f"✅ 用户名 '{username}' 格式正确！")
            print(f"🔗 您的仓库地址将是: https://github.com/{username}/happiness-engine")
            
            # 生成测试命令
            print(f"\n📝 测试Git命令:")
            print(f"git remote add origin https://github.com/{username}/happiness-engine.git")
            print(f"git push -u origin main")
            
            choice = input(f"\n确认使用这个用户名吗? (y/n): ").strip().lower()
            if choice == 'y':
                print(f"\n✨ 准备使用用户名: {username}")
                print(f"🚀 请保存这个用户名，稍后在上传脚本中输入")
                break
        else:
            print(f"❌ 格式错误: {message}")
            print(f"请重新输入")
        
        print("-" * 40)

if __name__ == "__main__":
    main()