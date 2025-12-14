from typing import Literal
from selenium.webdriver.common.by import By
from selenium import webdriver
from utils.logger import logger
import pytest
import time


from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.mark.parametrize("usuario,password,nombre,apellido,codigo_postal",[("standard_user","secret_sauce","Luz","Fox","1030")])
def test_checkout(login_in_driver,usuario: Literal['standard_user'],password: Literal['secret_sauce'],nombre:Literal['LUz'],apellido:Literal['LUz'],codigo_postal:Literal['LUz']):
    logger.info("=== INICIANDO TEST CHECKOUT ===")
    try:
        driver = login_in_driver

        LoginPage(driver).login_completo(usuario,password)


        inventory_page = InventoryPage(driver)

        # Agregar al carrito el producto
        inventory_page.agregar_primer_producto()

        # Abrir el carrito
        inventory_page.abrir_carrito()

        # Validar el producto
        cartPage = CartPage(driver)
        
        productos_en_carrito = cartPage.obtener_productos_carrito()
        assert len(productos_en_carrito) == 1       

        cartPage.go_to_checkout()
        assert "/checkout-step-one.html" in driver.current_url, "No se redirgio al checkout"
        time.sleep(5)

        checkoutPage = CheckoutPage(driver)

        checkoutPage.completar_checkout_form(nombre,apellido,codigo_postal)

        time.sleep(5)

        assert "/checkout-step-two.html" in driver.current_url, "No se redirgio al checkout: Overviewpy -m pytest tests/test_checkout.pypy -m pytest tests/test_checkout.py"


    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise
   