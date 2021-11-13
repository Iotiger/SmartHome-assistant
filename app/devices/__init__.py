# Register demo adapters on import
from app.devices.adapters.demo_light import demo_light  # noqa: F401
# Try to import Raspberry Pi adapters; ignore on non-Pi environments
try:
    from app.devices.adapters.rpi_gpio_light import _default_gpio_light  # noqa: F401
except Exception:
    pass



# tweak 13 at 2025-09-25 10:24:29

