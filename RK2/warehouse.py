from dataclasses import dataclass
from datetime import date
from typing import Iterable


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


@dataclass
class OrderMaterial:
    id: int
    order_id: int
    material_id: int
    required_quantity: float


def get_stock_by_warehouse(
    stock_batches: Iterable[StockBatch],
    warehouses: Iterable[Warehouse],
    materials: Iterable[Material],
) -> list[dict]:
    """Возвращает остатки материалов с названиями склада и материала."""
    warehouses_by_id = {item.id: item for item in warehouses}
    materials_by_id = {item.id: item for item in materials}

    result = []
    for batch in stock_batches:
        if batch.warehouse_id not in warehouses_by_id:
            raise ValueError(f"Не найден склад с id={batch.warehouse_id}")
        if batch.material_id not in materials_by_id:
            raise ValueError(f"Не найден материал с id={batch.material_id}")

        warehouse = warehouses_by_id[batch.warehouse_id]
        material = materials_by_id[batch.material_id]
        result.append({
            "warehouse": warehouse.name,
            "material": material.name,
            "quantity": batch.quantity,
            "unit": material.unit,
        })
    return result


def get_order_requirements(
    production_orders: Iterable[ProductionOrder],
    order_materials: Iterable[OrderMaterial],
    materials: Iterable[Material],
) -> dict[int, list[dict]]:
    """Возвращает перечень требуемых материалов для каждого заказа."""
    orders = list(production_orders)
    lines = list(order_materials)
    materials_by_id = {item.id: item for item in materials}
    result = {order.id: [] for order in orders}

    for line in lines:
        if line.order_id not in result:
            continue
        if line.material_id not in materials_by_id:
            raise ValueError(f"Не найден материал с id={line.material_id}")

        material = materials_by_id[line.material_id]
        result[line.order_id].append({
            "material": material.name,
            "quantity": line.required_quantity,
            "unit": material.unit,
        })
    return result


def calculate_material_balances(
    materials: Iterable[Material],
    stock_batches: Iterable[StockBatch],
    order_materials: Iterable[OrderMaterial],
) -> list[dict]:
    """Считает общий остаток, потребность и результат по каждому материалу."""
    materials = list(materials)
    stock_batches = list(stock_batches)
    order_materials = list(order_materials)

    result = []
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

        result.append({
            "material": material.name,
            "stock": total_stock,
            "required": total_required,
            "balance": balance,
            "unit": material.unit,
            "status": "достаточно" if balance >= 0 else "не хватает",
        })
    return result


# Исходные тестовые данные из программы рубежного контроля №1.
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


if __name__ == "__main__":
    print("Запрос №1. Остатки материалов по складам:")
    for item in get_stock_by_warehouse(stock_batches, warehouses, materials):
        print(f'{item["warehouse"]}: {item["material"]} — '
              f'{item["quantity"]:g} {item["unit"]}')

    print("\nЗапрос №2. Материалы для производственных заказов:")
    requirements = get_order_requirements(
        production_orders, order_materials, materials
    )
    orders_by_id = {order.id: order for order in production_orders}
    for order_id, lines in requirements.items():
        order = orders_by_id[order_id]
        print(f"\nЗаказ №{order.id}: {order.product_name}")
        for line in lines:
            print(f'  {line["material"]}: {line["quantity"]:g} {line["unit"]}')

    print("\nЗапрос №3. Остатки и общая потребность:")
    for item in calculate_material_balances(materials, stock_batches, order_materials):
        if item["balance"] >= 0:
            conclusion = f'останется {item["balance"]:g} {item["unit"]}'
        else:
            conclusion = f'не хватает {-item["balance"]:g} {item["unit"]}'
        print(
            f'{item["material"]}: на складе {item["stock"]:g} {item["unit"]}, '
            f'требуется {item["required"]:g} {item["unit"]}; {conclusion}'
        )
