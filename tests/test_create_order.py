import requests
import pytest

from constants import CREATE_ORDER_URL
from data import (
    ORDER_DATA_WITH_BLACK,
    ORDER_DATA_WITH_GREY,
    ORDER_DATA_WITH_TWO_COLORS,
    ORDER_DATA_WITHOUT_COLOR
)


class TestCreateOrder:

    @pytest.mark.parametrize(
        "order_data",
        [
            ORDER_DATA_WITH_BLACK,
            ORDER_DATA_WITH_GREY,
            ORDER_DATA_WITH_TWO_COLORS,
            ORDER_DATA_WITHOUT_COLOR
        ]
    )
    def test_create_order(self, order_data, order_for_cleanup):

        response = requests.post(CREATE_ORDER_URL, json=order_data)

        order_for_cleanup.append(response.json().get("track"))

        assert response.status_code == 201
        assert "track" in response.json()