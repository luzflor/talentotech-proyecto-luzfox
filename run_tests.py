import pytest

pytest_args = [
    "tests",                 # Ejecuta TODA la carpeta de tests
    "--html=reports/report.html",
    "--self-contained-html",
    "-v"
]

pytest.main(pytest_args)