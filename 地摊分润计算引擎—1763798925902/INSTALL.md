# 安装和使用指南

## 📦 安装指南

### 系统要求
- **操作系统**: Windows 7+, macOS 10.12+, Linux (Ubuntu 18.04+)
- **Python版本**: Python 3.7 或更高版本
- **内存**: 最少 512MB RAM
- **存储空间**: 最少 50MB 可用空间

### 安装步骤

#### 1. 检查Python版本
```bash
python --version
# 或者
python3 --version
```

#### 2. 下载项目文件
```bash
# 方式1: 直接下载
- 下载 happiness_engine.py 文件到本地目录

# 方式2: 克隆仓库（如果有Git）
git clone <repository-url>
cd happiness-engine
```

#### 3. 验证安装
```bash
python happiness_engine.py
```

如果看到以下输出，说明安装成功：
```
=== 幸福引擎测试 ===

1. 创建普通订单测试
...
=== 测试完成 ===
```

## 🚀 快速开始

### 基础示例

创建一个简单的分润计算：

```python
from happiness_engine import StallProfitEngine

# 创建引擎
engine = StallProfitEngine()
engine.initialize_sample_data()

# 创建订单（2串羊肉串 + 1瓶啤酒 = 16元）
order_items = [
    {"product_id": "prod1", "quantity": 2},  # 羊肉串 5元/串
    {"product_id": "prod3", "quantity": 1}   # 啤酒 6元/瓶
]
order = engine.create_order("user1", "stall1", order_items)

# 计算分润
profits = engine.calculate_order_profit(order.id)

# 显示结果
print(f"订单总金额: {order.total_amount}元")
for profit in profits:
    user = engine.users[profit.target_user_id]
    print(f"{user.nickname}: {profit.profit_amount}元")
```

输出：
```
订单总金额: 16.0元
摊主B: 9.6元
合伙人C: 4.8元
平台: 1.6元
```

### 拼单示例

```python
# 创建拼单（目标100元）
group_order = engine.create_group_order("user1", "stall1", 100.0)

# 创建拼单订单
group_items = [{"product_id": "prod2", "quantity": 3}]  # 3个鸡翅 = 24元
group_order1 = engine.create_order("user1", "stall1", group_items)

# 加入拼单
engine.join_group_order(group_order.id, group_order1.id)

# 计算拼单分润（含1%奖励）
group_profits = engine.calculate_order_profit(group_order1.id)

print("拼单分润结果:")
for profit in group_profits:
    user = engine.users[profit.target_user_id]
    print(f"{user.nickname}: {profit.profit_amount}元")
```

## ⚙️ 配置说明

### 修改分润规则

在 `initialize_sample_data()` 方法中修改分润规则：

```python
# 创建分润规则
self.profit_rules = {
    "rule1": ProfitRule("rule1", "stall1", "vendor", 0.7, "order_total"),   # 摊主70%
    "rule2": ProfitRule("rule2", "stall1", "partner", 0.2, "order_total"), # 合伙人20%
    "rule3": ProfitRule("rule3", "stall1", "platform", 0.1, "order_total") # 平台10%
}
```

### 修改配送费计算

在 `calculate_delivery_fee()` 方法中调整参数：

```python
def calculate_delivery_fee(self, distance_km: float, 
                         base_fee: float = 5.0,     # 基础费用
                         per_km_fee: float = 2.0) -> float:  # 每公里费用
```

### 修改拼单奖励

在 `_get_group_order_bonus_rate()` 方法中调整奖励梯度：

```python
if amount >= 200:
    return 0.05  # 满200奖励5%
elif amount >= 100:
    return 0.03  # 满100奖励3%
else:
    return 0.01  # 基础奖励1%
```

## 🔧 自定义使用

### 添加新的商品

```python
# 添加新商品
new_product = Product(
    id="prod4",
    stall_id="stall1",
    name="烤茄子",
    price=12.0,
    stock=30,
    category="烧烤"
)
engine.products["prod4"] = new_product
```

### 添加新的用户

```python
# 添加新用户
new_user = User(
    id="user6",
    openid="openid6",
    role="vendor",
    nickname="新摊主",
    balance=100.0
)
engine.users["user6"] = new_user
```

### 创建新的摊位

```python
# 创建新摊位
new_stall = Stall(
    id="stall2",
    vendor_id="user6",
    name="麻辣烫摊",
    description="正宗川味麻辣烫",
    location={"lat": 39.8, "lng": 116.3}
)
engine.stalls["stall2"] = new_stall
```

## 📊 API参考

### 核心方法

#### create_order(customer_id, stall_id, items)
创建订单
- `customer_id`: 顾客ID
- `stall_id`: 摊位ID
- `items`: 商品列表 `[{"product_id": "xxx", "quantity": 1}]`
- 返回: `Order` 对象

#### calculate_order_profit(order_id)
计算订单分润
- `order_id`: 订单ID
- 返回: `ProfitRecord` 列表

#### create_group_order(creator_id, stall_id, target_amount, expire_hours=2)
创建拼单
- `creator_id`: 创建者ID
- `stall_id`: 摊位ID
- `target_amount`: 目标金额
- `expire_hours`: 过期时间（小时）
- 返回: `GroupOrder` 对象

#### create_delivery_order(order_id, distance_km)
创建配送订单
- `order_id`: 订单ID
- `distance_km`: 配送距离（公里）
- 返回: `DeliveryOrder` 对象

#### get_business_report(stall_id, days=7)
生成经营报告
- `stall_id`: 摊位ID
- `days`: 统计天数
- 返回: 报告字典

### 数据模型

#### 订单状态
- `PENDING`: 待确认
- `CONFIRMED`: 已确认
- `PREPARING`: 准备中
- `READY`: 已完成
- `COMPLETED`: 已送达
- `CANCELLED`: 已取消

#### 配送状态
- `PENDING`: 待接单
- `ACCEPTED`: 已接单
- `PICKING`: 取货中
- `DELIVERING`: 配送中
- `COMPLETED`: 已送达

#### 拼单状态
- `GATHERING`: 拼单中
- `SUCCESS`: 拼单成功
- `FAILED`: 拼单失败
- `TIMEOUT`: 拼单超时

## 🛠️ 故障排除

### 常见问题

#### 1. Python版本不兼容
**问题**: `SyntaxError` 或其他版本相关错误
**解决**: 确保使用 Python 3.7+ 版本

#### 2. 找不到模块
**问题**: `ModuleNotFoundError: No module named 'xxx'`
**解决**: 项目仅使用Python标准库，无需额外安装

#### 3. 分润计算错误
**问题**: 分润金额计算不正确
**解决**: 检查分润规则配置是否正确

#### 4. 拼单失败
**问题**: 拼单加入失败
**解决**: 确认拼单未过期且目标金额正确

### 调试技巧

#### 1. 启用详细输出
```python
# 在方法中添加调试信息
print(f"创建订单: {order_id}, 金额: {total_amount}")
print(f"分润规则数量: {len(active_rules)}")
```

#### 2. 检查数据完整性
```python
# 验证数据
print(f"用户数量: {len(engine.users)}")
print(f"商品数量: {len(engine.products)}")
print(f"订单数量: {len(engine.orders)}")
```

#### 3. 分润计算验证
```python
# 手动验证计算
order = engine.orders[order_id]
print(f"订单总额: {order.total_amount}")
for rule in engine.profit_rules.values():
    calc_base = order.total_amount
    profit = calc_base * rule.profit_ratio
    print(f"{rule.target_role}: {profit}")
```

## 📞 技术支持

如遇到问题，请：
1. 检查本文档的故障排除部分
2. 查看代码注释和示例
3. 提交Issue到项目仓库

---

**安装完成后，您就可以开始使用幸福引擎进行分润计算了！🎉**