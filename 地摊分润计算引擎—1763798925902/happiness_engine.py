"""
幸福引擎 - 核心计算引擎
包含订单处理、分润计算、拼单逻辑、配送管理等功能
"""

import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class OrderStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    READY = "ready"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class DeliveryStatus(Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    PICKING = "picking"
    DELIVERING = "delivering"
    COMPLETED = "completed"


class GroupOrderStatus(Enum):
    GATHERING = "gathering"
    SUCCESS = "success"
    FAILED = "failed"
    TIMEOUT = "timeout"


@dataclass
class User:
    """用户实体"""
    id: str
    openid: str
    role: str  # customer, vendor, partner, delivery
    nickname: str
    balance: float = 0.0


@dataclass
class Stall:
    """摊位实体"""
    id: str
    vendor_id: str
    name: str
    description: str
    location: Dict[str, float]  # {lat: xx, lng: xx}
    status: str = "open"


@dataclass
class Product:
    """商品实体"""
    id: str
    stall_id: str
    name: str
    price: float
    stock: int
    category: str


@dataclass
class OrderItem:
    """订单项"""
    product_id: str
    quantity: int
    price: float
    specifications: Dict = None  # 规格信息


@dataclass
class Order:
    """订单实体"""
    id: str
    order_no: str
    customer_id: str
    stall_id: str
    items: List[OrderItem]
    total_amount: float
    status: OrderStatus
    created_at: datetime
    delivery_fee: float = 0.0
    delivery_address: Dict = None
    group_order_id: str = None


@dataclass
class ProfitRule:
    """分润规则"""
    id: str
    stall_id: str
    target_role: str
    profit_ratio: float
    base_calculation: str  # order_total, order_profit
    is_active: bool = True


@dataclass
class ProfitRecord:
    """分润记录"""
    id: str
    order_id: str
    rule_id: str
    target_user_id: str
    calc_base: float
    profit_ratio: float
    profit_amount: float
    status: str = "pending"
    created_at: datetime = None


@dataclass
class GroupOrder:
    """拼单实体"""
    id: str
    creator_id: str
    stall_id: str
    target_amount: float
    current_amount: float = 0.0
    status: GroupOrderStatus = GroupOrderStatus.GATHERING
    expire_time: datetime = None
    created_at: datetime = None


@dataclass
class DeliveryOrder:
    """配送订单"""
    id: str
    order_id: str
    delivery_person_id: str = None
    delivery_fee: float = 0.0
    estimated_time: int = 30  # 分钟
    status: DeliveryStatus = DeliveryStatus.PENDING
    actual_delivery_time: datetime = None


class StallProfitEngine:
    """幸福引擎 - 分润计算引擎"""
    
    def __init__(self):
        self.orders = {}
        self.profit_rules = {}
        self.group_orders = {}
        self.delivery_orders = {}
        self.users = {}
        self.stalls = {}
        self.products = {}
        
    def initialize_sample_data(self):
        """初始化测试数据"""
        # 创建测试用户
        self.users = {
            "user1": User("user1", "openid1", "customer", "顾客A"),
            "user2": User("user2", "openid2", "vendor", "摊主B"),
            "user3": User("user3", "openid3", "partner", "合伙人C"),
            "user4": User("user4", "openid4", "delivery", "配送员D"),
            "user5": User("user5", "openid5", "platform", "平台")
        }
        
        # 创建测试摊位
        self.stalls = {
            "stall1": Stall("stall1", "user2", "烧烤摊", "美味烧烤", {"lat": 39.9, "lng": 116.4})
        }
        
        # 创建测试商品
        self.products = {
            "prod1": Product("prod1", "stall1", "羊肉串", 5.0, 100, "烧烤"),
            "prod2": Product("prod2", "stall1", "鸡翅", 8.0, 50, "烧烤"),
            "prod3": Product("prod3", "stall1", "啤酒", 6.0, 200, "饮品")
        }
        
        # 创建分润规则
        self.profit_rules = {
            "rule1": ProfitRule("rule1", "stall1", "vendor", 0.6, "order_total"),
            "rule2": ProfitRule("rule2", "stall1", "partner", 0.3, "order_total"),
            "rule3": ProfitRule("rule3", "stall1", "platform", 0.1, "order_total")
        }
    
    def create_order(self, customer_id: str, stall_id: str, items: List[Dict]) -> Order:
        """创建订单"""
        order_id = str(uuid.uuid4())
        order_no = f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        # 计算订单总金额
        total_amount = 0
        order_items = []
        for item in items:
            product = self.products[item['product_id']]
            quantity = item['quantity']
            item_total = product.price * quantity
            total_amount += item_total
            
            order_items.append(OrderItem(
                product_id=product.id,
                quantity=quantity,
                price=product.price,
                specifications=item.get('specifications', {})
            ))
        
        order = Order(
            id=order_id,
            order_no=order_no,
            customer_id=customer_id,
            stall_id=stall_id,
            items=order_items,
            total_amount=total_amount,
            status=OrderStatus.PENDING,
            created_at=datetime.now()
        )
        
        self.orders[order_id] = order
        return order
    
    def update_order_status(self, order_id: str, new_status: OrderStatus) -> bool:
        """更新订单状态"""
        if order_id not in self.orders:
            return False
        
        self.orders[order_id].status = new_status
        return True
    
    def create_group_order(self, creator_id: str, stall_id: str, target_amount: float, 
                          expire_hours: int = 2) -> GroupOrder:
        """创建拼单"""
        group_order_id = str(uuid.uuid4())
        expire_time = datetime.now() + timedelta(hours=expire_hours)
        
        group_order = GroupOrder(
            id=group_order_id,
            creator_id=creator_id,
            stall_id=stall_id,
            target_amount=target_amount,
            expire_time=expire_time,
            created_at=datetime.now()
        )
        
        self.group_orders[group_order_id] = group_order
        return group_order
    
    def join_group_order(self, group_order_id: str, order_id: str) -> bool:
        """加入拼单"""
        if group_order_id not in self.group_orders:
            return False
        
        group_order = self.group_orders[group_order_id]
        order = self.orders[order_id]
        
        # 检查拼单是否过期
        if datetime.now() > group_order.expire_time:
            group_order.status = GroupOrderStatus.TIMEOUT
            return False
        
        # 更新拼单金额
        group_order.current_amount += order.total_amount
        
        # 检查是否达到目标金额
        if group_order.current_amount >= group_order.target_amount:
            group_order.status = GroupOrderStatus.SUCCESS
        
        # 关联订单到拼单
        order.group_order_id = group_order_id
        
        return True
    
    def calculate_delivery_fee(self, distance_km: float, base_fee: float = 5.0, 
                             per_km_fee: float = 2.0) -> float:
        """计算配送费"""
        if distance_km <= 3:
            return base_fee
        else:
            extra_km = distance_km - 3
            return base_fee + (extra_km * per_km_fee)
    
    def create_delivery_order(self, order_id: str, distance_km: float) -> DeliveryOrder:
        """创建配送订单"""
        delivery_order_id = str(uuid.uuid4())
        delivery_fee = self.calculate_delivery_fee(distance_km)
        
        delivery_order = DeliveryOrder(
            id=delivery_order_id,
            order_id=order_id,
            delivery_fee=delivery_fee
        )
        
        self.delivery_orders[delivery_order_id] = delivery_order
        return delivery_order
    
    def calculate_order_profit(self, order_id: str) -> List[ProfitRecord]:
        """计算订单分润"""
        if order_id not in self.orders:
            return []
        
        order = self.orders[order_id]
        stall_id = order.stall_id
        
        # 获取该摊位有效的分润规则
        active_rules = [
            rule for rule in self.profit_rules.values() 
            if rule.stall_id == stall_id and rule.is_active
        ]
        
        profit_records = []
        
        for rule in active_rules:
            # 获取分润目标用户ID（这里简化处理，实际需要根据规则查找具体用户）
            target_user_id = self._find_target_user(rule.target_role, stall_id)
            if not target_user_id:
                continue
            
            # 计算分润基数
            calc_base = self._get_calculation_base(rule.base_calculation, order)
            
            # 计算分润金额
            profit_amount = calc_base * rule.profit_ratio
            
            # 如果是拼单订单，只对摊主和合伙人计算拼单奖励
            if order.group_order_id and rule.target_role in ["vendor", "partner"]:
                bonus_rate = self._get_group_order_bonus_rate(order.group_order_id)
                profit_amount *= (1 + bonus_rate)
            
            profit_record = ProfitRecord(
                id=str(uuid.uuid4()),
                order_id=order_id,
                rule_id=rule.id,
                target_user_id=target_user_id,
                calc_base=calc_base,
                profit_ratio=rule.profit_ratio,
                profit_amount=round(profit_amount, 2),
                created_at=datetime.now()
            )
            
            profit_records.append(profit_record)
        
        return profit_records
    
    def _find_target_user(self, target_role: str, stall_id: str) -> Optional[str]:
        """根据角色查找目标用户ID"""
        for user in self.users.values():
            if user.role == target_role:
                return user.id
        return None
    
    def _get_calculation_base(self, base_calculation: str, order: Order) -> float:
        """获取计算基数"""
        if base_calculation == "order_total":
            return order.total_amount
        elif base_calculation == "order_profit":
            # 假设利润率为70%
            return order.total_amount * 0.7
        else:
            return order.total_amount
    
    def _get_group_order_bonus_rate(self, group_order_id: str) -> float:
        """获取拼单奖励比例"""
        if group_order_id not in self.group_orders:
            return 0.0
        
        group_order = self.group_orders[group_order_id]
        amount = group_order.current_amount
        
        if amount >= 200:
            return 0.05  # 满200奖励5%
        elif amount >= 100:
            return 0.03  # 满100奖励3%
        else:
            return 0.01  # 基础奖励1%
    
    def assign_delivery_person(self, delivery_order_id: str, stall_location: Dict[str, float]) -> str:
        """分配配送员（简化版智能派单）"""
        # 这里简化处理，实际应该根据距离、评分、负载等综合计算
        available_delivery = [
            user for user in self.users.values() 
            if user.role == "delivery"
        ]
        
        if available_delivery:
            # 选择第一个可用的配送员
            delivery_person = available_delivery[0]
            self.delivery_orders[delivery_order_id].delivery_person_id = delivery_person.id
            self.delivery_orders[delivery_order_id].status = DeliveryStatus.ACCEPTED
            return delivery_person.id
        
        return None
    
    def get_business_report(self, stall_id: str, days: int = 7) -> Dict:
        """生成经营报告"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        stall_orders = [
            order for order in self.orders.values()
            if order.stall_id == stall_id and start_date <= order.created_at <= end_date
        ]
        
        total_amount = sum(order.total_amount for order in stall_orders)
        completed_orders = [o for o in stall_orders if o.status == OrderStatus.COMPLETED]
        
        return {
            "period": f"{start_date.strftime('%Y-%m-%d')} 至 {end_date.strftime('%Y-%m-%d')}",
            "total_orders": len(stall_orders),
            "completed_orders": len(completed_orders),
            "total_amount": total_amount,
            "average_order_value": total_amount / len(stall_orders) if stall_orders else 0,
            "completion_rate": len(completed_orders) / len(stall_orders) if stall_orders else 0
        }


def main():
    """测试主函数"""
    engine = StallProfitEngine()
    engine.initialize_sample_data()
    
    print("=== 幸福引擎测试 ===\n")
    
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
    
    # 更新订单状态为已完成
    engine.update_order_status(order.id, OrderStatus.COMPLETED)
    engine.update_order_status(group_order1.id, OrderStatus.COMPLETED)
    
    # 测试3: 配送功能
    print("3. 配送功能测试")
    delivery_order = engine.create_delivery_order(order.id, 5.2)
    print(f"配送订单创建: 距离5.2km, 配送费{delivery_order.delivery_fee}元")
    
    delivery_person = engine.assign_delivery_person(delivery_order.id, {"lat": 39.9, "lng": 116.4})
    if delivery_person:
        print(f"配送员分配成功: {engine.users[delivery_person].nickname}")
    
    print("\n" + "="*50 + "\n")
    
    # 测试4: 经营报告
    print("4. 经营报告测试")
    report = engine.get_business_report("stall1", 7)
    print("7天经营报告:")
    for key, value in report.items():
        print(f"  {key}: {value}")
    
    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    main()