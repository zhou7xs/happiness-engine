#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复后的地摊分润计算引擎测试脚本
"""

def simple_test():
    """简化测试"""
    print("=== 修复验证测试 ===\n")
    
    try:
        from tmp import StallProfitEngine, OrderStatus
        
        # 初始化引擎
        engine = StallProfitEngine()
        engine.initialize_sample_data()
        
        print("✅ 引擎初始化成功")
        print(f"✅ 用户数量: {len(engine.users)}")
        print(f"✅ 摊位数量: {len(engine.stalls)}")
        print(f"✅ 商品数量: {len(engine.products)}")
        print(f"✅ 分润规则数量: {len(engine.profit_rules)}")
        
        # 测试订单创建
        order_items = [{"product_id": "prod1", "quantity": 2}]
        order = engine.create_order("user1", "stall1", order_items)
        print(f"✅ 订单创建: {order.order_no}, 金额: {order.total_amount}元")
        
        # 测试分润计算
        profits = engine.calculate_order_profit(order.id)
        print(f"✅ 分润计算成功，记录数: {len(profits)}")
        
        for profit in profits:
            user = engine.users[profit.target_user_id]
            print(f"  {user.nickname}({user.role}): {profit.profit_amount}元")
        
        # 测试拼单
        group_order = engine.create_group_order("user1", "stall1", 50.0)
        group_order1 = engine.create_order("user1", "stall1", [{"product_id": "prod2", "quantity": 2}])
        engine.join_group_order(group_order.id, group_order1.id)
        
        group_profits = engine.calculate_order_profit(group_order1.id)
        print(f"✅ 拼单分润成功，记录数: {len(group_profits)}")
        
        for profit in group_profits:
            user = engine.users[profit.target_user_id]
            print(f"  {user.nickname}: {profit.profit_amount}元")
        
        # 测试配送
        delivery_order = engine.create_delivery_order(order.id, 4.0)
        print(f"✅ 配送订单创建: 费用{delivery_order.delivery_fee}元")
        
        delivery_person = engine.assign_delivery_person(delivery_order.id, {"lat": 39.9, "lng": 116.4})
        if delivery_person:
            print(f"✅ 配送员分配: {engine.users[delivery_person].nickname}")
        
        # 测试报告
        report = engine.get_business_report("stall1", 7)
        print(f"✅ 经营报告生成: 总订单{report['total_orders']}个")
        
        print("\n🎉 所有修复验证通过！")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    simple_test()