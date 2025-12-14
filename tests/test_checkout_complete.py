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
from pages.overview_page import OverviewPage
from pages.checkout_complete_page import CheckoutCompletePage


@pytest.mark.smoke
@pytest.mark.parametrize("usuario,password,nombre,apellido,codigo_postal",[("standard_user","secret_sauce","Luz","Fox","1030")])
def test_checkout(login_in_driver,usuario: Literal['standard_user'],password: Literal['secret_sauce'],nombre:Literal['LUz'],apellido:Literal['LUz'],codigo_postal:Literal['LUz']):
    logger.info("=== INICIANDO TEST CHECKOUT OVERVIEW COMPLETO ===")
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


        #VERIFICAR 1 PRODUCTO EN CARRITO
        
        productos_en_carrito = cartPage.obtener_productos_carrito()
        assert len(productos_en_carrito) == 1       

        #IR AL CHECHKOUT
        cartPage.go_to_checkout()
        assert "/checkout-step-one.html" in driver.current_url, "No se redirgio al checkout"
        time.sleep(5)

        checkoutPage = CheckoutPage(driver)

        checkoutPage.completar_checkout_form(nombre,apellido,codigo_postal)

        time.sleep(5)

        #VERIFCAR IR AL PASO 2 DEL CHECKOUT

        assert "/checkout-step-two.html" in driver.current_url, "No se redirgio al checkout: Overview"

        overviewPage = OverviewPage(driver)

        #VERIFICAR IR AL PASO DEL CHECKOUT COMPLETO

        overviewPage.hacer_click_button_finish()

        assert "/checkout-complete.html" in driver.current_url, "No se redirgio al checkout: complete "

        time.sleep(5)

        #VERIFICAR CHECKOUT COMPLETO

        checkoutCompletePage = CheckoutCompletePage(driver)
        
        actual_header = checkoutCompletePage.get_header_text()
        assert "Thank you for your order!" in actual_header, "No es correcto el hesder"

        actual_texto = checkoutCompletePage.get_complete_text()
        assert "Your order has been dispatched, and will arrive just as fast as the pony can get there!" in actual_texto, "No es correcto el textor"

        checkoutCompletePage.hacer_click_button_backhome()

        #VERIFICAR REOTRNO AL INVENTARIO

        assert "/inventory.html" in driver.current_url, "No se redirgio al home"

        time.sleep(5)


    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise
