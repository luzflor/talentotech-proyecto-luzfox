import requests
import pytest
from utils.logger import logger
import pytest_check as check

def test_api_validaciones_multiples(url_base,header_request):
    logger.info("=== INICIANDO TEST DE SOFT ASSERTS===")
    logger.info(f"Relizando la solitud GET a {url_base} ")
    resp = requests.get(f"{url_base}/2",headers=header_request)
# Verifica TODO aunque algo falle
    logger.info(f"Status code: {resp.status_code}")
    check.equal(resp.status_code, 200, "El status no es 200")
    data = resp.json()
    logger.info("Validando el id dentro del usuario")
    check.is_in('id', data["data"], "Falta la clave 'id'")
    logger.info("Validando el tiempo")
    elapsed = resp.elapsed.total_seconds()
    check.is_true(elapsed < 1, f"Demoró {elapsed:.2f}s > 1s")