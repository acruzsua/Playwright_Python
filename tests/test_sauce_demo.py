from pathlib import Path

from pytest_bdd import scenarios

ROOT = Path(__file__).resolve().parents[1]
scenarios(str(ROOT / "features" / "login.feature"))
scenarios(str(ROOT / "features" / "checkout.feature"))
