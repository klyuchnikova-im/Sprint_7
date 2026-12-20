import pytest

from helpers import register_new_courier_and_return_login_password, delete_courier, cancel_order


@pytest.fixture
def courier():

    courier_data = register_new_courier_and_return_login_password()

    yield courier_data

    if courier_data:
        delete_courier(courier_data[0], courier_data[1])


@pytest.fixture
def order_for_cleanup():

    order_track = []

    yield order_track

    if order_track and order_track[0]:
        cancel_order(order_track[0])

@pytest.fixture
def courier_for_cleanup():

    courier_data = []

    yield courier_data

    if courier_data:
        delete_courier(courier_data[0], courier_data[1])
