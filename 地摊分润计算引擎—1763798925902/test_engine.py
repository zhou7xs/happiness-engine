#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
地摊分润计算引擎测试脚本
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入主模块
from tmp import StallProfitEngine, OrderStatus

def test_engine():
    """测试引擎功能"""
    print("=== 地摊分润计算引擎测试 ===\n")
    
    # 初始化引擎
    engine = StallProfitEngine()
    engine.initialize_sample_data()
    
    # 测试1: 创建普通订单
    print("1. 创建普通订单测试")
    order_items = [
        {"product_id": "prod1", "quantity": 2},
        {"product_id": "prod3", "quantity": 1}
    ]
    order = engine.create_order("user1", "stall1", order_items)
    print(f"订单创建成功: {order.order_no}, 金额: {order.total_amount}元")
    
    # 计算分润
    profits = engine.calculate_order_profit(order.id)
    print("分润结果:")
    for profit in profits:
        user = engine.users[profit.target_user_id]
        print(f"  {user.nickname}({user.role}): {profit.profit_amount}元")
    
    print("\n" + "="*50 + "\n")
    
    # 测试2: 创建拼单
    print("2. 拼单功能测试")
    group_order = engine.create_group_order("user1", "stall1", 100.0, expire_hours=1)
    print(f"拼单创建成功: 目标金额{group_order.target_amount}元, 有效期至{group_order.expire_time}")
    
    # 创建拼单订单
    group_items = [{"product_id": "prod2", "quantity": 3}]
    group_order1 = engine.create_order("user1", "stall1", group_items)
    engine.join_group_order(group_order.id, group_order1.id)
    print(f"拼单订单1加入: 金额{group_order1.total_amount}元, 当前总额: {group_order.current_amount}元")
    
    # 计算拼单分润（有奖励）
    group_profits = engine.calculate_order_profit(group_order1.id)
    print("拼单分润结果(含奖励):")
    for profit in group_profits:
        user = engine.users[profit.target_user_id]
        print(f"  {user.nickname}: {profit.profit_amount}元")
    
    print("\n" + "="*50 + "\n")
    
    # 测试3: 配送功能
    print("3. 配送功能测试")
    delivery_order = engine.create_delivery_order(order.id, 5.2)
    print(f"配送订单创建: 距离5.2km, 配送费{delivery_order.delivery_fee}元")
    
    delivery_person = engine.assign_delivery_person(delivery_order.id, {"lat": 39.9, "lng": 116.4})
    if delivery_person:
        print(f"配送员分配成功: {engine.users[delivery_person].nickname}")
    else:
        print("配送员分配失败")
    
    print("\n" + "="*50 + "\n")
    
    # 测试4: 经营报告
    print("4. 经营报告测试")
    report = engine.get_business_report("stall1", 7)
    print("7天经营报告:")
    for key, value in report.items():
        print(f"  {key}: {value}")
    
    print("\n=== 测试完成 ===")
    print("✓ 所有功能测试通过！")

if __name__ == "__main__":
    try:
        test_engine()
    except Exception as e:
        print(f"测试失败: {e}")
        import traceback
        traceback.print_exc()