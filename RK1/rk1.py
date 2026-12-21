from dataclasses import dataclass
from datetime import date


@dataclass
class Warehouse:
    id: int
    name: str
    address: str


@dataclass
class Material:
    id: int
    name: str
    unit: str


@dataclass
class StockBatch:
    id: int
    warehouse_id: int
    material_id: int
    quantity: float
    receipt_date: date


@dataclass
class ProductionOrder:
    id: int
    product_name: str
    start_date: date
    status: str


# Связующий класс: материалы, необходимые для производственного заказа
@dataclass
class OrderMaterial:
    id: int
    order_id: int
    material_id: int
    required_quantity: float


# Тестовые данные

warehouses = [
    Warehouse(1, "Склад сырья", "Цеховая, 1"),
    Warehouse(2, "Склад комплектующих", "Заводская, 5"),
]

materials = [
    Material(1, "Стальной лист", "кг"),
    Material(2, "Краска", "л"),
    Material(3, "Болт М8", "шт."),
]

stock_batches = [
    StockBatch(1, 1, 1, 50, date(2026, 10, 1)),
    StockBatch(2, 1, 2, 20, date(2026, 10, 5)),
    StockBatch(3, 2, 1, 80, date(2026, 10, 8)),
    StockBatch(4, 2, 3, 500, date(2026, 10, 10)),
]

production_orders = [
    ProductionOrder(101, "Металлический корпус", date(2026, 11, 5), "В работе"),
    ProductionOrder(102, "Редуктор", date(2026, 11, 8), "Запланирован"),
    ProductionOrder(103, "Корпус насоса", date(2026, 11, 12), "Запланирован"),
]

order_materials = [
    OrderMaterial(1, 101, 1, 70),
    OrderMaterial(2, 101, 3, 200),
    OrderMaterial(3, 102, 1, 40),
    OrderMaterial(4, 102, 2, 15),
    OrderMaterial(5, 103, 2, 10),
]


# Справочники для поиска объектов по идентификаторам

warehouses_by_id = {warehouse.id: warehouse for warehouse in warehouses}
materials_by_id = {material.id: material for material in materials}
orders_by_id = {order.id: order for order in production_orders}


# Запрос №1.
# Показать остатки материалов на каждом складе

print("Запрос №1. Остатки материалов по складам:")

for batch in stock_batches:
    warehouse = warehouses_by_id[batch.warehouse_id]
    material = materials_by_id[batch.material_id]

    print(
        f"{warehouse.name}: {material.name} — "
        f"{batch.quantity:g} {material.unit}"
    )


# Запрос №2.
# Подсчитать потребность в материалах для каждого производственного заказа.
# Количественный признак находится в классе OrderMaterial.

print("\nЗапрос №2. Материалы для производственных заказов:")

for order in production_orders:
    print(f"\nЗаказ №{order.id}: {order.product_name}")

    lines = [
        line
        for line in order_materials
        if line.order_id == order.id
    ]

    for line in lines:
        material = materials_by_id[line.material_id]
        print(
            f"  {material.name}: "
            f"{line.required_quantity:g} {material.unit}"
        )


# Запрос №3.
# Рассчитать общий остаток, потребность и доступное количество по каждому материалу

print("\nЗапрос №3. Остатки и общая потребность:")

for material in materials:
    total_stock = sum(
        batch.quantity
        for batch in stock_batches
        if batch.material_id == material.id
    )

    total_required = sum(
        line.required_quantity
        for line in order_materials
        if line.material_id == material.id
    )

    balance = total_stock - total_required

    if balance >= 0:
        result = f"после выполнения заказов останется {balance:g} {material.unit}"
    else:
        result = f"не хватает {-balance:g} {material.unit}"

    print(
        f"{material.name}: на складе {total_stock:g} {material.unit}, "
        f"требуется {total_required:g} {material.unit}; {result}"
    )
