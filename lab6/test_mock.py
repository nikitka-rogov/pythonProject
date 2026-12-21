from unittest.mock import Mock

from factory import ShapeFactory


def test_mock_factory():
    factory = Mock()

    factory.create_shape.return_value = ShapeFactory.create_shape(
        "circle", 5
    )

    shape = factory.create_shape("circle", 5)

    factory.create_shape.assert_called_once_with("circle", 5)

    assert shape.area() == 78.5