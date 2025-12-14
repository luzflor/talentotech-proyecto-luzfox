from selenium.webdriver.common.by import By
from selenium import webdriver
from utils.logger import logger

import pytest
import time

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

###Es mi archiuvo###

@pytest.mark.parametrize("usuario,password",[("standard_user","secret_sauce")])
def test_cart(login_in_driver,usuario,password):
    #  """Test para agregar un producto al carrito"""
    logger.info("=== INICIANDO TEST AGREGAR PRODUCTO ===")
    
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
        logger.info(f"Carrito actualizado")
              
        #Verificar redireccion al checkout    
        cartPage.go_to_checkout()
        assert "/checkout-step-one.html" in driver.current_url, "No se redirgio al checkout"
        time.sleep(5)
        logger.info("=== TEST AGREGAR PRODUCTO COMPLETADO ===")      



    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise
    
         