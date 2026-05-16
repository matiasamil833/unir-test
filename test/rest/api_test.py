import http.client
import os
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError

import pytest

MSG_ERROR_API = "Error en la petición API a {url}"

BASE_URL = os.environ.get("BASE_URL")
DEFAULT_TIMEOUT = 2  # in secs


@pytest.mark.api
class TestApi(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(BASE_URL, "URL no configurada")
        self.assertTrue(len(BASE_URL) > 8, "URL no configurada")
    
    # Root API test
    def test_api_root(self):
        url = f"{BASE_URL}"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(
            response.status, http.client.OK, f"Error en el estado de la petición API a {url}"
        )
        self.assertEqual(
            response.read().decode("utf-8"),
            "Hello from The Calculator!\n",
            f"Error en el contenido de la petición API a {url}",
        )

    # Add tests
    def test_api_add_int(self):
        url = f"{BASE_URL}/calc/add/2/2"
        expected_result = "4"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(
            expected_result,
            response.read().decode("utf-8"),
            f"Error en el contenido de la petición API a {url}",
        )

    def test_api_add_float(self):
        url = f"{BASE_URL}/calc/add/2.0/2.0"
        expected_result = "4.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(
            expected_result,
            response.read().decode("utf-8"),
            f"Error en el contenido de la petición API a {url}",
        )

    def test_api_add_mix(self):
        url = f"{BASE_URL}/calc/add/2/2.0"
        expected_result = "4.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(
            expected_result,
            response.read().decode("utf-8"),
            f"Error en el contenido de la petición API a {url}",
        )

    def test_api_add_fail_by_type_first_pathvar(self):
        url = f"{BASE_URL}/calc/add/x/0.5"
        self.__fail_by_type_pathvar(url)
 
    def test_api_add_fail_by_type_second_pathvar(self):
        url = f"{BASE_URL}/calc/add/3.5/y"
        self.__fail_by_type_pathvar(url)

    def test_api_add_fail_by_type_both_pathvars(self):
        url = f"{BASE_URL}/calc/add/3,14/Pi"
        self.__fail_by_type_pathvar(url)

    # Substract tests
    def test_api_substract_int(self):
        url = f"{BASE_URL}/calc/substract/24/119"
        expected_result = "-95"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_substract_float(self):
        url = f"{BASE_URL}/calc/substract/24.0/119.0"
        expected_result = "-95.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_substract_mix(self):
        url = f"{BASE_URL}/calc/substract/24/119.0"
        expected_result = "-95.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_substract_fail_by_type_first_pathvar(self):
        url = f"{BASE_URL}/calc/substract/x/46"
        self.__fail_by_type_pathvar(url)

    def test_api_substract_fail_by_type_second_pathvar(self):
        url = f"{BASE_URL}/calc/substract/93/y"
        self.__fail_by_type_pathvar(url)

    def test_api_substract_fail_by_type_both_pathvars(self):
        url = f"{BASE_URL}/calc/substract/2,71828183/e"
        self.__fail_by_type_pathvar(url)

    # Multiply tests
    def test_api_multiply_int(self):
        url = f"{BASE_URL}/calc/multiply/8/-7"
        expected_result = "-56"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_multiply_float(self):
        url = f"{BASE_URL}/calc/multiply/8.0/-7.0"
        expected_result = "-56.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_multiply_mix(self):
        url = f"{BASE_URL}/calc/multiply/8.0/-7"
        expected_result = "-56.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_multiply_fail_by_type_first_pathvar(self):
        url = f"{BASE_URL}/calc/multiply/x/29.3"
        self.__fail_by_type_pathvar(url)

    def test_api_multiply_fail_by_type_second_pathvar(self):
        url = f"{BASE_URL}/calc/multiply/13/y"
        self.__fail_by_type_pathvar(url)

    def test_api_multiply_fail_by_type_both_pathvars(self):
        url = f"{BASE_URL}/calc/multiply/1,41421356/squad_root_of_2"
        self.__fail_by_type_pathvar(url)

    # Division tests
    def test_api_divide(self):
        url = f"{BASE_URL}/calc/divide/-11/-2"
        expected = "5.5"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected, body)

    def test_api_divide_fail_divide_by_zero(self):
        url = f"{BASE_URL}/calc/divide/2.354728/0"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST, MSG_ERROR_API.format(url=url))
        body = cm.exception.read().decode("utf-8")
        self.assertEqual("Division by zero is not possible", body, MSG_ERROR_API.format(url=url))
    
    def test_api_divide_fail_by_type_first_pathvar(self):
        url = f"{BASE_URL}/calc/divide/x/99"
        self.__fail_by_type_pathvar(url)

    def test_api_divide_fail_by_type_second_pathvar(self):
        url = f"{BASE_URL}/calc/divide/100/y"
        self.__fail_by_type_pathvar(url)

    def test_api_divide_fail_by_type_both_pathvar(self):
        url = f"{BASE_URL}/calc/divide/cos(Pi*0.25)/0,70710678"
        self.__fail_by_type_pathvar(url)

    # Power Test
    def test_api_power_int(self):
        url = f"{BASE_URL}/calc/power/2/3"
        expected_result = "8"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_power_float(self):
        url = f"{BASE_URL}/calc/power/2.0/-3.0"
        expected_result = "0.125"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_power_fail_by_type_first_pathvar(self):
        url = f"{BASE_URL}/calc/power/x/0.333333333"
        self.__fail_by_type_pathvar(url)

    def test_api_power_fail_by_type_second_pathvar(self):
        url = f"{BASE_URL}/calc/power/-1/y"
        self.__fail_by_type_pathvar(url)

    def test_api_power_fail_by_type_both_pathvar(self):
        url = f"{BASE_URL}/calc/power/e^(-i*Pi)/-1,0"
        self.__fail_by_type_pathvar(url)

    # Square root test
    def test_api_square_root(self):
        url = f"{BASE_URL}/calc/square-root/81"
        expected_result = "9.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_square_root_fail_square_root_of_negative_number(self):
        url = f"{BASE_URL}/calc/square-root/-81"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST, MSG_ERROR_API.format(url=url))
        body = cm.exception.read().decode("utf-8")
        self.assertEqual("Cannot calculate square root of a negative number", body, MSG_ERROR_API.format(url=url))

    def test_api_square_root_fail_by_type(self):
        url = f"{BASE_URL}/calc/square-root/-i*-1,0"
        self.__fail_by_type_pathvar(url)

    # Logarithm base 10 test
    def test_api_log10(self):
        url = f"{BASE_URL}/calc/log10/1000"
        expected_result = "3.0"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        body = response.read().decode("utf-8")
        self.assertEqual(response.status, http.client.OK, MSG_ERROR_API.format(url=url))
        self.assertEqual(expected_result, body, MSG_ERROR_API.format(url=url))

    def test_api_log10_fail_by_zero(self):
        url = f"{BASE_URL}/calc/log10/0"
        self.__fail_by_business_logic(url, "Cannot calculate logarithm of non-positive numbers")

    def test_api_log10_fail_by_negative(self):
        url = f"{BASE_URL}/calc/log10/-1000"
        self.__fail_by_business_logic(url, "Cannot calculate logarithm of non-positive numbers")

    def test_api_square_root_fail_by_type(self):
        url = f"{BASE_URL}/calc/log10/e*2,0"
        self.__fail_by_type_pathvar(url)

    def __fail_by_type_pathvar(self, url):
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST, MSG_ERROR_API.format(url=url))
        body = cm.exception.read().decode("utf-8")
        self.assertEqual("Operator cannot be converted to number", body, MSG_ERROR_API.format(url=url))

    def __fail_by_business_logic(self, url, msg_error: str = None):
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST, MSG_ERROR_API.format(url=url))
        body = cm.exception.read().decode("utf-8")
        self.assertEqual(msg_error, body, MSG_ERROR_API.format(url=url))
