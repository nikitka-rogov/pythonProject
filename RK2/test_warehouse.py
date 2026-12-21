from datetime import date

from warehouse import (
    Material,
    OrderMaterial,
    ProductionOrder,
    StockBatch,
    Warehouse,
    calculate_material_balances,
    get_order_requirements,
    get_stock_by_warehouse,
)


def test_get_stock_by_warehouse_returns_material_and_warehouse_names():
    warehouses = [Warehouse(1, "Основной склад", "ул. Заводская, 1")]
    materials = [Material(1, "Сталь", "кг")]
    batches = [StockBatch(1, 1, 1, 25, date(2026, 10, 1))]

    result = get_stock_by_warehouse(batches, warehouses, materials)

    assert result == [{
        "warehouse": "Основной склад",
        "material": "Сталь",
        "quantity": 25,
        "unit": "кг",
    }]


def test_get_order_requirements_groups_materials_by_order():
    orders = [
        ProductionOrder(101, "Корпус", date(2026, 11, 5), "В работе"),
        ProductionOrder(102, "Редуктор", date(2026, 11, 8), "Запланирован"),
    ]
    materials = [Material(1, "Сталь", "кг"), Material(2, "Краска", "л")]
    lines = [
        OrderMaterial(1, 101, 1, 10),
        OrderMaterial(2, 102, 2, 3),
    ]

    result = get_order_requirements(orders, lines, materials)

    assert result == {
        101: [{"material": "Сталь", "quantity": 10, "unit": "кг"}],
        102: [{"material": "Краска", "quantity": 3, "unit": "л"}],
    }


def test_calculate_material_balances_calculates_surplus_and_shortage():
    materials = [Material(1, "Сталь", "кг"), Material(2, "Краска", "л")]
    batches = [
        StockBatch(1, 1, 1, 50, date(2026, 10, 1)),
        StockBatch(2, 1, 2, 10, date(2026, 10, 2)),
        StockBatch(3, 2, 1, 30, date(2026, 10, 3)),
    ]
    requirements = [
        OrderMaterial(1, 101, 1, 60),
        OrderMaterial(2, 101, 2, 15),
    ]

    result = calculate_material_balances(materials, batches, requirements)

    assert result == [
        {
            "material": "Сталь",
            "stock": 80,
            "required": 60,
            "balance": 20,
            "unit": "кг",
            "status": "достаточно",
        },
        {
            "material": "Краска",
            "stock": 10,
            "required": 15,
            "balance": -5,
            "unit": "л",
            "status": "не хватает",
        },
    ]
