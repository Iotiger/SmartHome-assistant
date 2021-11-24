from __future__ import annotations

from typing import Dict, Any, Optional

from app.devices.base import device_registry


def _is_pi_env() -> bool:
    try:
        import gpiozero  # noqa: F401
        return True
    except Exception:
        return False


if _is_pi_env():
    try:
        from gpiozero import PWMLED
    except Exception:  # pragma: no cover - fallback if PWM not available
        PWMLED = None  # type: ignore


class RPiGPIOLightAdapter:
    def __init__(self, gpio_pin: int, device_id: str | None = None) -> None:
        if not _is_pi_env():
            raise RuntimeError("RPi GPIO environment (gpiozero) not available")
        self._pin = gpio_pin
        self._device_id = device_id or f"light.gpio{gpio_pin}"
        # Use PWM if available for brightness control; otherwise emulate on/off
        if PWMLED is None:
            # Lazy import LED to avoid unused warnings
            from gpiozero import LED  # type: ignore

            self._led = LED(self._pin)  # type: ignore[attr-defined]
            self._pwm = False
            self._brightness = 100 if self._led.is_lit else 0
        else:
            self._led = PWMLED(self._pin)  # type: ignore[call-arg]
            self._pwm = True
            self._brightness = int(round(self._led.value * 100))

    def get_id(self) -> str:
        return self._device_id

    async def get_state(self) -> Dict[str, Any]:
        is_on = False
        if self._pwm:
            is_on = self._led.value > 0  # type: ignore[attr-defined]
            self._brightness = int(round(self._led.value * 100))  # type: ignore[attr-defined]
        else:
            is_on = bool(self._led.is_lit)  # type: ignore[attr-defined]
            self._brightness = 100 if is_on else 0
        return {
            "id": self._device_id,
            "type": "light",
            "on": is_on,
            "brightness": self._brightness,
            "gpio_pin": self._pin,
            "pwm": self._pwm,
        }

    async def execute(self, command: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        params = params or {}
        if command == "turn_on":
            if self._pwm:
                self._led.value = 1.0  # type: ignore[attr-defined]
                self._brightness = 100
            else:
                self._led.on()  # type: ignore[attr-defined]
                self._brightness = 100
        elif command == "turn_off":
            if self._pwm:
                self._led.value = 0.0  # type: ignore[attr-defined]
                self._brightness = 0
            else:
                self._led.off()  # type: ignore[attr-defined]
                self._brightness = 0
        elif command == "set_brightness":
            value = max(0, min(100, int(params.get("value", 100))))
            self._brightness = value
            if self._pwm:
                self._led.value = value / 100.0  # type: ignore[attr-defined]
            else:
                # Emulate with on/off threshold
                if value > 0:
                    self._led.on()  # type: ignore[attr-defined]
                else:
                    self._led.off()  # type: ignore[attr-defined]
        else:
            return {"ok": False, "error": "unknown_command"}
        return {"ok": True, "state": await self.get_state()}


# Auto-register a common pin (GPIO 18) if running on Pi. Adjust as needed.
if _is_pi_env():
    try:
        _default_gpio_light = RPiGPIOLightAdapter(gpio_pin=18)
        device_registry.register(_default_gpio_light)
    except Exception:
        # Fail-safe: do not crash app if GPIO cannot initialize
        pass



# tweak 17 at 2025-09-25 10:24:31

