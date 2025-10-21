import requests
import json


def test_get_method():
    url = "https://data.police.uk/api/forces"
    response = requests.get(url)
    assert response.status_code == 200


def test_get_method_with_params():
    url = "https://data.police.uk/api/crime-categories"
    payload = {
        "date": "2024-01"
    }
    response = requests.get(url, params=payload)
    assert response.status_code == 200


def test_get_method_with_additional_params():
    url = "https://data.police.uk/api/crimes-no-location"
    payload = {
        "category": "all-crime",
        "date": "2024-01",
        "force": "leicestershire"
    }
    response = requests.get(url, params=payload)
    assert response.status_code == 200


def test_get_method_add_params():
    url = "https://data.police.uk/api/outcomes-at-location"
    payload = {
        "date": "2024-01",
        "location_id": "1737432"
    }
    response = requests.get(url, params=payload)
    assert response.status_code == 200


def test_demowebshop_post_method():
    url = "https://demowebshop.tricentis.com/addproducttocart/details/31/1"
    payload = {
        "addtocart_31.EnteredQuantity": "1"
    }
    response = requests.post(url, data=payload)
    assert response.status_code == 200


def test_2_demowebshop_post_method():
    url = "https://demowebshop.tricentis.com/addproducttocart/details/16/1"
    payload = {
        "product_attribute_16_5_4": "14",
        "product_attribute_16_6_5": "16",
        "product_attribute_16_3_6": "19",
        "product_attribute_16_4_7": "21",
        "product_attribute_16_8_8": "22",
        "addtocart_16.EnteredQuantity": "2"
    }
    response = requests.post(url, data=payload)
    assert response.status_code == 200


def test_image_charts():
    url = "https://image-charts.com/chart"
    payload = {
        "chs": "700x190",
        "chd": "t:60,40",
        "cht": "p3",
        "chl": "Hello|World",
        "chan": None,
        "chf": "ps0-0,lg,45,ffeb3b,0.2,f44336,1|ps0-1,lg,45,8bc34a,0.2,009688,1"
    }
    response = requests.post(url, data=payload)
    print(response.status_code.text)


def test_try():
    url = "https://reqres.in/api/users"
    payload = {
        "name": "morpheus",
        "job": "leader"
    }
    response = requests.post(url, payload)
    assert response.status_code == 201
